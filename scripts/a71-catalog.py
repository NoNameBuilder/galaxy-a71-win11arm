#!/usr/bin/env python3
"""Create a deterministic, test-signed Windows driver catalog (.cat).

The driver packages are test-signed with the throw-away key in
windrv/test-sign.  Wine cannot run the WDK makecat.exe/Inf2Cat catalog
generator (msasn1 ASN1_SetEncoderOption is unimplemented), so this script
writes the catalog ASN.1 directly: a packet v2 SHA-256 CertificateTrustList
with SHA-1 and SHA-256 members for every file, wrapped in a CMS SignedData
and signed with the A71 test RSA key.

  scripts/a71-catalog.py --inf A71Touch.inf --sys out/A71Touch.sys \
      --cert windrv/test-sign/A71-test.cer \
      --pvk windrv/test-sign/A71-test.pvk --out out/A71Touch.cat

Multi-file packages (vendor BSP driver folders) use repeatable --file
arguments listing every staged file except the catalog itself.

The output is reproducible: timestamps and the list identifier are derived
from the inputs, and RSA PKCS#1 v1.5 signing is deterministic.
"""
import argparse
import hashlib
import os
import struct
import sys
from datetime import datetime, timezone

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding, rsa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_CERT = os.path.join(ROOT, "windrv", "test-sign", "A71-test.cer")
DEFAULT_PVK = os.path.join(ROOT, "windrv", "test-sign", "A71-test.pvk")

OID_SIGNED_DATA = "1.2.840.113549.1.7.2"
OID_CONTENT_TYPE = "1.2.840.113549.1.9.3"
OID_MESSAGE_DIGEST = "1.2.840.113549.1.9.4"
OID_SHA256 = "2.16.840.1.101.3.4.2.1"
OID_RSA = "1.2.840.113549.1.1.1"
OID_CTL = "1.3.6.1.4.1.311.10.1"
OID_CATALOG_LIST = "1.3.6.1.4.1.311.12.1.1"
OID_CATALOG_MEMBER_V2 = "1.3.6.1.4.1.311.12.1.3"
OID_SPC_INDIRECT_DATA = "1.3.6.1.4.1.311.2.1.4"
OID_SPC_LINK_DATA = "1.3.6.1.4.1.311.2.1.25"
OID_CAT_MEMBERINFO2 = "1.3.6.1.4.1.311.12.2.3"

FIXED_TIME = datetime(2020, 1, 1, 0, 0, 0, tzinfo=timezone.utc)


# ---- minimal DER encoder ----------------------------------------------------

def der_len(n):
    if n < 128:
        return bytes([n])
    b = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return bytes([0x80 | len(b)]) + b


def tlv(tag, content):
    return bytes([tag]) + der_len(len(content)) + content


def seq(*items):
    return tlv(0x30, b"".join(items))


def set_of(*items):
    return tlv(0x31, b"".join(sorted(items)))


def integer(n):
    if n < 0:
        raise ValueError("negative DER integer")
    b = n.to_bytes((n.bit_length() + 7) // 8 or 1, "big")
    if b[0] & 0x80:
        b = b"\x00" + b
    return tlv(0x02, b)


def oid(text):
    parts = [int(x) for x in text.split(".")]
    if len(parts) < 2 or parts[0] > 2 or parts[1] >= 40:
        raise ValueError("bad OID " + text)
    out = bytearray([40 * parts[0] + parts[1]])
    for value in parts[2:]:
        chunk = [value & 0x7F]
        value >>= 7
        while value:
            chunk.append(0x80 | (value & 0x7F))
            value >>= 7
        out.extend(reversed(chunk))
    return tlv(0x06, bytes(out))


def octets(data):
    return tlv(0x04, data)


def null():
    return b"\x05\x00"


def utctime(dt):
    return tlv(0x17, dt.strftime("%y%m%d%H%M%SZ").encode("ascii"))


def algid(algorithm_oid):
    return seq(oid(algorithm_oid), null())


# ---- key/certificate input --------------------------------------------------

def load_pvk(path):
    """Read a Microsoft PVK RSA private key (unencrypted, 2048-bit)."""
    data = open(path, "rb").read()
    if len(data) < 24 or struct.unpack_from("<I", data, 0)[0] != 0xB0B5F11E:
        raise ValueError("not a PVK file: " + path)
    version, keyspec = struct.unpack_from("<II", data, 4)
    encrypt, encrypted_len, key_len = struct.unpack_from("<III", data, 12)
    if version != 0 or encrypt != 0 or encrypted_len != 0:
        raise ValueError("encrypted or unsupported PVK key")
    if keyspec not in (1, 2):
        raise ValueError("bad PVK key spec %d" % keyspec)
    if len(data) != 24 + key_len:
        raise ValueError("bad PVK key length")
    blob = data[24:]
    if blob[0:4] != b"\x07\x02\x00\x00":
        raise ValueError("PVK blob is not a PRIVATEKEYBLOB")
    if blob[8:12] != b"RSA2":
        raise ValueError("PVK blob is not RSA2")
    bits = struct.unpack_from("<I", blob, 12)[0]
    if bits % 512:
        raise ValueError("unsupported RSA key size")
    public_exp = struct.unpack_from("<I", blob, 16)[0]
    off = 20

    def take(n):
        nonlocal off
        if off + n > len(blob):
            raise ValueError("short PVK key material")
        value = int.from_bytes(blob[off:off + n], "little")
        off += n
        return value

    n = bits // 8
    half = bits // 16
    modulus = take(n)
    p = take(half)
    q = take(half)
    dp = take(half)
    dq = take(half)
    qi = take(half)
    d = take(n)
    if off != len(blob):
        raise ValueError("unexpected PVK trailing bytes")
    return rsa.RSAPrivateNumbers(
        p, q, d, dp, dq, qi,
        rsa.RSAPublicNumbers(public_exp, modulus)).private_key()


# ---- catalog construction ---------------------------------------------------

def member_info2_attr():
    # Attribute { OID CAT_MEMBERINFO2, SET { [2] <empty> } }
    return seq(oid(OID_CAT_MEMBERINFO2),
               set_of(tlv(0x82, b"")))


def spc_indirect_data_attr(digest):
    # SpcIndirectDataContent: link data a2{80 ""} + SHA-256 digest
    data = seq(
        oid(OID_SPC_LINK_DATA),
        tlv(0xA2, tlv(0x80, b"")),
    )
    message = seq(
        seq(oid(OID_SHA256), null()),
        octets(digest),
    )
    return seq(oid(OID_SPC_INDIRECT_DATA),
               set_of(seq(data, message)))


def catalog_members(file_blobs):
    """Two v2 members per file: raw SHA-1 key (no digest) and SHA-256."""
    members = []
    for blob in file_blobs:
        sha1 = hashlib.sha1(blob).digest()
        sha256 = hashlib.sha256(blob).digest()
        members.append((sha1, None))
        members.append((sha256, sha256))
    members.sort(key=lambda item: item[0])
    out = []
    for identifier, digest in members:
        if out and out[-1][0] == identifier:
            continue
        out.append((identifier, digest))
    return out


def build_ctl(file_blobs, effective_time=FIXED_TIME):
    members = catalog_members(file_blobs)
    list_id = hashlib.sha256(b"".join(m[0] for m in members)).digest()[:16]
    subjects = []
    for identifier, digest in members:
        attrs = [member_info2_attr()]
        if digest is not None:
            attrs.append(spc_indirect_data_attr(digest))
        subjects.append(seq(octets(identifier), set_of(*attrs)))
    body = (
        seq(oid(OID_CATALOG_LIST)) +
        octets(list_id) +
        utctime(effective_time) +
        algid(OID_CATALOG_MEMBER_V2) +
        seq(*subjects)
    )
    return body, members


def build_catalog(file_blobs, key, cert_der, effective_time=FIXED_TIME):
    ctl_body, members = build_ctl(file_blobs, effective_time)
    ctl_full = seq(ctl_body)
    cert = x509.load_der_x509_certificate(cert_der)
    content_digest = hashlib.sha256(ctl_body).digest()

    attrs = [
        seq(oid(OID_CONTENT_TYPE), set_of(oid(OID_CTL))),
        seq(oid(OID_MESSAGE_DIGEST), set_of(octets(content_digest))),
    ]
    attrs = sorted(attrs)
    attrs_body = b"".join(attrs)
    signed_attrs = tlv(0xA0, attrs_body)
    attrs_for_signature = tlv(0x31, attrs_body)
    signature = key.sign(attrs_for_signature, padding.PKCS1v15(), hashes.SHA256())

    issuer_and_serial = seq(
        cert.issuer.public_bytes(),
        integer(cert.serial_number),
    )
    signer_info = seq(
        integer(1),
        issuer_and_serial,
        algid(OID_SHA256),
        signed_attrs,
        algid(OID_RSA),
        octets(signature),
    )
    signed_data = seq(
        integer(1),
        set_of(algid(OID_SHA256)),
        seq(oid(OID_CTL), tlv(0xA0, ctl_full)),
        tlv(0xA0, cert_der),
        set_of(signer_info),
    )
    return seq(oid(OID_SIGNED_DATA), tlv(0xA0, signed_data))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--inf")
    ap.add_argument("--sys")
    ap.add_argument("--file", action="append", default=[],
                    help="additional package file covered by the catalog "
                         "(repeatable; use for multi-file driver packages)")
    ap.add_argument("--cert", default=DEFAULT_CERT)
    ap.add_argument("--pvk", default=DEFAULT_PVK)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    if bool(a.inf) != bool(a.sys):
        sys.stderr.write("a71-catalog: --inf and --sys must be given together\n")
        return 2
    if not a.inf and not a.file:
        sys.stderr.write("a71-catalog: give --inf/--sys or at least one --file\n")
        return 2
    paths = []
    if a.inf:
        paths.extend([("INF", a.inf), ("driver", a.sys)])
    paths.extend(("file", path) for path in a.file)
    for label, path in paths + [("cert", a.cert), ("PVK", a.pvk)]:
        if not os.path.isfile(path):
            sys.stderr.write("a71-catalog: missing %s %s\n" % (label, path))
            return 2
    blobs = [open(path, "rb").read() for _, path in paths]
    cert_der = open(a.cert, "rb").read()
    key = load_pvk(a.pvk)
    cert = x509.load_der_x509_certificate(cert_der)
    if cert.public_key().public_numbers() != key.public_key().public_numbers():
        sys.stderr.write("a71-catalog: PVK does not match certificate\n")
        return 2
    catalog = build_catalog(blobs, key, cert_der)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    with open(a.out, "wb") as f:
        f.write(catalog)
    print("catalog %s (%d bytes, %d members)" %
          (a.out, len(catalog), len(catalog_members(blobs))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
