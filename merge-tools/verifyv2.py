import sys, struct, hashlib
sys.path.insert(0,'/tmp/work')
from apkv2sign import content_digest
def le32(v): return struct.pack('<I',v)
class C:
    def __init__(s,b): s.b=b; s.o=0
    def u32(s): v=struct.unpack_from('<I',s.b,s.o)[0]; s.o+=4; return v
    def lp(s):
        n=s.u32(); v=s.b[s.o:s.o+n]; s.o+=n; return v

path=sys.argv[1]
data=open(path,'rb').read()
assert data[-22:-18]==b'PK\x05\x06', "EOCD not at EOF"
cd_size=struct.unpack_from('<I',data,len(data)-22+12)[0]
cd_off=struct.unpack_from('<I',data,len(data)-22+16)[0]
eocd=data[-22:]
magic_off=cd_off-16
assert data[magic_off:magic_off+16]==b'APK Sig Block 42', "magic missing"
size2=struct.unpack_from('<Q',data,magic_off-8)[0]
block_start=cd_off-size2-8
# sanity: size2 must equal block content after first 8 bytes
assert struct.unpack_from('<Q',data,block_start)[0]==size2
entries=data[:block_start]; cd=data[cd_off:cd_off+cd_size]
digest=content_digest(entries, cd, eocd, block_start)
print(f"file size={len(data)} block=[{block_start},{cd_off}) len={cd_off-block_start} (mod4096={(cd_off-block_start)%4096})")
p=block_start+8; end=block_start+8+size2-24
pairs=[]
while p<end:
    plen=struct.unpack_from('<Q',data,p)[0]; pid=struct.unpack_from('<I',data,p+8)[0]
    pairs.append((pid,plen)); p+=8+plen
print("pairs:", [(hex(i),l) for i,l in pairs])
# extract v2
p=block_start+8
plen=struct.unpack_from('<Q',data,p)[0]
body=data[p+12:p+8+plen]
c=C(body); signers=c.lp()
c2=C(signers); signer=c2.lp()
c3=C(signer); sd=c3.lp(); sigs=c3.lp(); pub=c3.lp()
c4=C(sd); dig=c4.lp(); certs=c4.lp(); attrs=c4.lp()
c5=C(dig); entry=c5.lp(); ce=C(entry); a1=ce.u32(); stored=ce.lp()
c6=C(certs); cert=c6.lp()
c7=C(sigs); sentry=c7.lp(); se=C(sentry); a2=se.u32(); sig=se.lp()
print("stored digest:", stored.hex())
print("computed     :", digest.hex())
print("digest match:", stored==digest)
from cryptography import x509
from cryptography.hazmat.primitives.asymmetric import padding as asympad
from cryptography.hazmat.primitives import hashes
pk=x509.load_der_x509_certificate(cert).public_key()
try:
    pk.verify(sig, sd, asympad.PKCS1v15(), hashes.SHA256()); print("RSA signature: VALID")
except Exception as e:
    print("RSA signature: INVALID", e)
print("cert subject:", x509.load_der_x509_certificate(cert).subject.rfc4514_string())
