import datetime, sys
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.serialization import pkcs12
from cryptography import x509
from cryptography.x509.oid import NameOID

outdir = sys.argv[1] if len(sys.argv) > 1 else '/tmp/work/keys'
import os; os.makedirs(outdir, exist_ok=True)
key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "OClock Merge"),
                  x509.NameAttribute(NameOID.ORGANIZATION_NAME, "Launcher Merge Project"),
                  x509.NameAttribute(NameOID.COUNTRY_NAME, "IQ")])
cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name)
        .public_key(key.public_key()).serial_number(x509.random_serial_number())
        .not_valid_before(datetime.datetime(2026,1,1,tzinfo=datetime.timezone.utc))
        .not_valid_after(datetime.datetime(2056,1,1,tzinfo=datetime.timezone.utc))
        .sign(key, hashes.SHA256()))
p12 = pkcs12.serialize_key_and_certificates(b"oclock-merge", key, cert, None,
        serialization.BestAvailableEncryption(b"oclockmerge"))
open(outdir+'/oclock-merge.p12','wb').write(p12)
open(outdir+'/oclock-merge.key.pem','wb').write(key.private_bytes(
    serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8,
    serialization.NoEncryption(b"") if False else serialization.NoEncryption()))
open(outdir+'/oclock-merge.cert.pem','wb').write(cert.public_bytes(serialization.Encoding.PEM))
print("keystore written to", outdir)
print("cert SHA-256 fingerprint:", cert.fingerprint(hashes.SHA256()).hex())
