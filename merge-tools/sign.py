import sys; sys.path.insert(0,'/tmp/work')
from apkv2sign import sign_file
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding as asympad
from cryptography.hazmat.primitives.serialization import pkcs12

p12 = open('/tmp/work/keys/oclock-merge.p12','rb').read()
key, cert, _ = pkcs12.load_key_and_certificates(p12, b"oclockmerge")
cert_der = cert.public_bytes(serialization.Encoding.DER)
pub_der = key.public_key().public_bytes(serialization.Encoding.DER,
                                         serialization.PublicFormat.SubjectPublicKeyInfo)
def sign(data: bytes) -> bytes:
    return key.sign(data, asympad.PKCS1v15(), hashes.SHA256())
src, dst = sys.argv[1], sys.argv[2]
d = sign_file(src, dst, cert_der, pub_der, sign)
print("signed:", dst)
print("content digest:", d.hex())
