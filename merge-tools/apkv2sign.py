#!/usr/bin/env python3
"""Pure-Python APK Signature Scheme v2 signer (RSA PKCS#1 v1.5 + SHA-256).

Byte-exact construction verified against a real apksigner-produced block:
  * content digest: SHA-256 over [entries | CD | EOCD'] sections, 1 MiB chunks,
    chunk = H(0xA5 || le32(len) || data), final = H(0x5A || le32(n) || digests),
    EOCD' has its CD-offset field rewritten to the signing-block start.
  * digests  = lp( lp( le32(0x0103) || lp(digest) ) )
  * certs    = lp( lp(certDER) ) ; attrs = lp(b"")
  * signed_data content = digests||certs||attrs || 4 zero bytes (apksig quirk),
    signed directly (no outer length prefix).
  * signatures = lp( lp( le32(0x0103) || lp(sig) ) ), pubkey = lp(SPKI DER)
  * signer = lp(sd_wire||sigs_wire||pub_wire); signers = lp(signer)
  * pair = u64(len) || u32(0x7109871a) || value ; padding pair 0x42726577
    aligns the whole block to a multiple of 4096.
  * block = u64(size) || pairs || u64(size) || b"APK Sig Block 42",
    size = pairs_total + 24.
"""
import hashlib, struct

CHUNK = 1 << 20
V2_ID = 0x7109871A
PAD_ID = 0x42726577
SIG_ALGO = 0x0103  # RSA PKCS#1 v1.5 + SHA-256

def le32(v): return struct.pack('<I', v)
def lp(b): return le32(len(b)) + b

class ApkLayout:
    """Parse an unsigned APK whose EOCD is the final 22 bytes (no comment/ZIP64)."""
    def __init__(self, data: bytes):
        if len(data) < 22 or data[-22:-18] != b'PK\x05\x06':
            raise ValueError('expected plain APK ending with a 22-byte EOCD')
        e = len(data) - 22
        self.cd_size = struct.unpack_from('<I', data, e + 12)[0]
        self.cd_off  = struct.unpack_from('<I', data, e + 16)[0]
        self.eocd_off = e
        if self.cd_off + self.cd_size != e:
            raise ValueError(f'CD does not immediately precede EOCD '
                             f'(cd_off+cd_size={self.cd_off+self.cd_size}, eocd={e})')

def _chunk_digests(blob: bytes):
    return [hashlib.sha256(b'\xA5' + le32(len(c)) + c).digest()
            for c in (blob[i:i+CHUNK] for i in range(0, len(blob), CHUNK))]

def content_digest(entries: bytes, cd: bytes, eocd: bytes, block_start: int) -> bytes:
    e = bytearray(eocd); e[16:20] = le32(block_start)
    ch = _chunk_digests(entries) + _chunk_digests(cd) + _chunk_digests(bytes(e))
    return hashlib.sha256(b'\x5A' + le32(len(ch)) + b''.join(ch)).digest()

def build_block(digest: bytes, cert_der: bytes, pub_der: bytes, sign_func) -> bytes:
    sd_content = (lp(lp(le32(SIG_ALGO) + lp(digest)))          # digests field
                  + lp(lp(cert_der))                            # certs field
                  + lp(b'')                                     # attrs field
                  + b'\x00' * 4)                                # apksig quirk
    sig = sign_func(sd_content)
    signer = lp(lp(sd_content)
                + lp(lp(le32(SIG_ALGO) + lp(sig)))
                + lp(pub_der))
    v2_value = lp(signer)
    pair = struct.pack('<Q', 4 + len(v2_value)) + le32(V2_ID) + v2_value
    fixed = 8 + len(pair) + 12 + 8 + 16   # size + pair + padpair hdr + size + magic
    pad = (-fixed) % 4096
    if pad:
        pair += struct.pack('<Q', 4 + pad) + le32(PAD_ID) + b'\x00' * pad
    size = len(pair) + 24
    return struct.pack('<Q', size) + pair + struct.pack('<Q', size) + b'APK Sig Block 42'

def sign_file(unsigned_path, out_path, cert_der, pub_der, sign_func):
    data = open(unsigned_path, 'rb').read()
    lay = ApkLayout(data)
    entries = data[:lay.cd_off]
    cd = data[lay.cd_off:lay.cd_off + lay.cd_size]
    eocd = data[lay.eocd_off:]
    digest = content_digest(entries, cd, eocd, lay.cd_off)
    block = build_block(digest, cert_der, pub_der, sign_func)
    eocd_out = bytearray(eocd)
    eocd_out[16:20] = le32(lay.cd_off + len(block))
    with open(out_path, 'wb') as f:
        f.write(entries); f.write(block); f.write(cd); f.write(bytes(eocd_out))
    return digest
