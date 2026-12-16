"""Shared pieces for the A71 winboot device harnesses.

Everything here works on bytes that came from the device or from the build: the
GPT dumps, the ESP dump, the built FD. Nothing here talks to the phone and
nothing writes to it.

A harness check is (name, ok, detail). `--self-test` corrupts one input at a
time and requires the check to fail: a harness that cannot fail proves nothing.
"""

import lzma
import os
import struct
import subprocess

PROJECT = "/home/signalss/galaxy-a71-win11arm"
UEFI = "/home/signalss/a71/uefi"
PKG = os.path.join(UEFI, "Platforms/Samsung/a71Pkg")
BLD = os.path.join(UEFI, "Build/a71Pkg/DEBUG_CLANGPDB")
FD = os.path.join(BLD, "FV/SILICIUM_UEFI.fd")
IMG = os.path.join(UEFI, "Build/a71Pkg/DEBUG_CLANGPDB/FV/Mu-a71.img")


class Checks:
    """Collect failures instead of stopping at the first one."""

    def __init__(self):
        self.rows = []
        self.skips = []

    def check(self, ok, name, detail=""):
        self.rows.append((name, bool(ok), detail))
        return bool(ok)

    def equal(self, got, want, name):
        return self.check(got == want, name, "got %r want %r" % (got, want))

    def skip(self, name, why):
        self.skips.append((name, why))

    @property
    def failed(self):
        return [r for r in self.rows if not r[1]]

    def report(self):
        for name, ok, detail in self.rows:
            print("%s %-44s %s" % ("ok  " if ok else "FAIL", name, detail))
        for name, why in self.skips:
            print("SKIP %-44s %s" % (name, why))
        return not self.failed


def mutate_runner(cs, mutate, checks_fn, label):
    """Run checks_fn once more with the input corrupted; require at least one failure."""
    saved = list(cs.rows)
    cs.rows = []
    try:
        checks_fn()
    finally:
        rows = cs.rows
        cs.rows = saved
    if not any(not ok for _, ok, _ in rows):
        print("SELF-TEST FAIL: mutant '%s' passed every check" % label)
        return False
    return True



# --------------------------------------------------------- PE signature ----

TEST_CERT = "/home/signalss/galaxy-a71-win11arm/windrv/test-sign/A71-test.cer"


def pe_signature(data, cert_path=TEST_CERT, scratch=None):
    """Return (ok, detail) for an embedded Authenticode test signature."""
    if len(data) < 0x40 or data[:2] != b"MZ":
        return False, "not a PE image"
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    if pe + 24 > len(data) or data[pe:pe + 4] != b"PE\0\0":
        return False, "bad PE header"
    opt = pe + 24
    magic = struct.unpack_from("<H", data, opt)[0]
    if magic not in (0x10B, 0x20B):
        return False, "bad optional header magic"
    dirs = opt + (112 if magic == 0x20B else 96)
    off, size = struct.unpack_from("<II", data, dirs + 32)
    if off == 0 or size == 0:
        return False, "no certificate table"
    if off + size > len(data) or size < 16:
        return False, "certificate table outside file"
    wlen, rev, typ = struct.unpack_from("<IHH", data, off)
    if wlen != size or rev != 0x0200 or typ != 0x0002:
        return False, "bad WIN_CERTIFICATE header (%d %#x %d)" % (wlen, rev, typ)
    der = data[off + 8:off + wlen]
    if len(der) < 32 or der[0] != 0x30:
        return False, "certificate table is not PKCS#7"
    try:
        cert = open(cert_path, "rb").read()
    except OSError as e:
        return False, "test certificate unreadable: %s" % e
    if cert not in der:
        return False, "signature does not carry the A71 test certificate"
    # Mono chktrust verifies the PE Authenticode digest; rc is 1 only because
    # the throw-away test root is not trusted.
    scratch = scratch or "/home/signalss/galaxy-a71-win11arm/tmp"
    os.makedirs(scratch, exist_ok=True)
    tmp = os.path.join(scratch, "sig-check-%d.sys" % os.getpid())
    try:
        open(tmp, "wb").write(data)
        r = subprocess.run(["chktrust", "-v", tmp], capture_output=True,
                           text=True, timeout=30)
        out = r.stdout + r.stderr
    finally:
        if os.path.exists(tmp):
            os.remove(tmp)
    if "digital signature is invalid" in out or "not signed" in out.lower():
        return False, "chktrust rejected the image"
    if "trusted root" not in out and "signature is valid" not in out.lower():
        return False, "chktrust did not verify the signature: " + out[-120:]
    return True, "PKCS#7 %d bytes, cert matches, chktrust digest ok" % size


# -------------------------------------------------------- catalog signature --

def _cat_len(n):
    if n < 128:
        return bytes([n])
    b = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return bytes([0x80 | len(b)]) + b


def _cat_tlv(tag, content):
    return bytes([tag]) + _cat_len(len(content)) + content


def _cat_parse(data, off):
    if off + 2 > len(data):
        raise ValueError("short DER item")
    tag = data[off]
    n = data[off + 1]
    hdr = 2
    if n & 0x80:
        cnt = n & 0x7F
        if cnt == 0 or cnt > 4 or off + 2 + cnt > len(data):
            raise ValueError("bad DER length")
        n = int.from_bytes(data[off + 2:off + 2 + cnt], "big")
        hdr = 2 + cnt
    start = off + hdr
    end = start + n
    if end > len(data):
        raise ValueError("DER item past end")
    return tag, data[off:end], data[start:end], start, end


def _cat_kids(buf):
    items = []
    pos = 0
    while pos < len(buf):
        item = _cat_parse(buf, pos)
        items.append(item)
        if item[4] <= pos:
            raise ValueError("DER no progress")
        pos = item[4]
    return items


def _cat_oid_bytes(text):
    parts = [int(x) for x in text.split(".")]
    out = bytearray([40 * parts[0] + parts[1]])
    for value in parts[2:]:
        chunk = [value & 0x7F]
        value >>= 7
        while value:
            chunk.append(0x80 | (value & 0x7F))
            value >>= 7
        out.extend(reversed(chunk))
    return bytes(out)


def _cat_oid(item, text):
    return item[0] == 0x06 and item[2] == _cat_oid_bytes(text)


def _cat_uint(item):
    if item[0] != 0x02 or not item[2] or item[2][0] & 0x80:
        raise ValueError("bad DER integer")
    return int.from_bytes(item[2], "big")


def _cat_alg(item, oid_text):
    kids = _cat_kids(item[2])
    return (item[0] == 0x30 and len(kids) == 2 and
            _cat_oid(kids[0], oid_text) and kids[1][0] == 0x05 and kids[1][2] == b"")


def catalog_signature(data, file_blobs, cert_path=TEST_CERT):
    """Verify a v2 SHA-256 A71 catalog and its CMS test signature.

    Checks every DER layer, the catalog's SHA-1+SHA-256 member entries for
    `file_blobs`, the CTL message digest and the RSA PKCS#1 v1.5 signature
    against the exact A71 test certificate embedded in the catalog.
    Returns (ok, detail).
    """
    try:
        from cryptography import x509
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.asymmetric import padding
        import hashlib

        cert_der = open(cert_path, "rb").read()
        root = _cat_parse(data, 0)
        if root[0] != 0x30 or root[4] != len(data):
            return False, "catalog root is not one DER SEQUENCE"
        ci = _cat_kids(root[2])
        if len(ci) != 2 or not _cat_oid(ci[0], "1.2.840.113549.1.7.2") or ci[1][0] != 0xA0:
            return False, "not a PKCS#7 SignedData ContentInfo"
        sd_kids = _cat_kids(ci[1][2])
        if len(sd_kids) != 1 or sd_kids[0][0] != 0x30:
            return False, "SignedData is not one SEQUENCE"
        sd = _cat_kids(sd_kids[0][2])
        if len(sd) != 5:
            return False, "SignedData has unexpected fields"
        if _cat_uint(sd[0]) != 1:
            return False, "SignedData version is not 1"
        digest_algs = _cat_kids(sd[1][2])
        if sd[1][0] != 0x31 or len(digest_algs) != 1 or not _cat_alg(
                digest_algs[0], "2.16.840.1.101.3.4.2.1"):
            return False, "digestAlgorithms is not exactly SHA-256"
        eci = _cat_kids(sd[2][2])
        if (sd[2][0] != 0x30 or len(eci) != 2 or
                not _cat_oid(eci[0], "1.3.6.1.4.1.311.10.1") or
                eci[1][0] != 0xA0):
            return False, "encapsulated content is not a CTL"
        ctl_box = _cat_kids(eci[1][2])
        if len(ctl_box) != 1 or ctl_box[0][0] != 0x30:
            return False, "CTL is not one SEQUENCE"
        ctl = _cat_kids(ctl_box[0][2])
        ctl_body = ctl_box[0][2]

        # Certificates [0] IMPLICIT: exactly the A71 test certificate here.
        certs = _cat_kids(sd[3][2])
        if sd[3][0] != 0xA0 or len(certs) != 1 or certs[0][1] != cert_der:
            return False, "catalog does not embed exactly the A71 test certificate"
        cert = x509.load_der_x509_certificate(cert_der)

        # CTL: subjectUsage, listIdentifier, thisUpdate, subjectAlgorithm,
        # trustedSubjects. Version/sequenceNumber/nextUpdate/extensions omitted.
        if len(ctl) != 5:
            return False, "CTL has unexpected fields"
        usage = _cat_kids(ctl[0][2])
        if (ctl[0][0] != 0x30 or len(usage) != 1 or
                not _cat_oid(usage[0], "1.3.6.1.4.1.311.12.1.1")):
            return False, "CTL subjectUsage is not CATALOG_LIST"
        if ctl[1][0] != 0x04 or len(ctl[1][2]) != 16:
            return False, "CTL listIdentifier is not 16 bytes"
        if ctl[2][0] != 0x17 or len(ctl[2][2]) != 13:
            return False, "CTL thisUpdate is not a UTCTime"
        if not _cat_alg(ctl[3], "1.3.6.1.4.1.311.12.1.3"):
            return False, "CTL subjectAlgorithm is not CATALOG_LIST_MEMBER_V2"
        if ctl[4][0] != 0x30:
            return False, "CTL trustedSubjects is not a SEQUENCE"

        expected = {}
        for blob in file_blobs:
            expected[hashlib.sha1(blob).digest()] = None
            sha = hashlib.sha256(blob).digest()
            expected[sha] = sha
        seen = {}
        last_id = b""
        members = _cat_kids(ctl[4][2])
        for member in members:
            if member[0] != 0x30:
                return False, "CTL member is not a SEQUENCE"
            mk = _cat_kids(member[2])
            if len(mk) != 2 or mk[0][0] != 0x04 or mk[1][0] != 0x31:
                return False, "CTL member shape is wrong"
            ident = mk[0][2]
            if ident < last_id:
                return False, "CTL members are not sorted"
            last_id = ident
            if ident in seen:
                return False, "duplicate CTL member identifier"
            info2 = None
            indirect = None
            for attr in _cat_kids(mk[1][2]):
                ak = _cat_kids(attr[2])
                if attr[0] != 0x30 or len(ak) != 2 or ak[1][0] != 0x31:
                    return False, "CTL attribute shape is wrong"
                if _cat_oid(ak[0], "1.3.6.1.4.1.311.12.2.3"):
                    info2 = ak[1]
                elif _cat_oid(ak[0], "1.3.6.1.4.1.311.2.1.4"):
                    indirect = ak[1]
                else:
                    return False, "unknown CTL member attribute"
            if info2 is None or len(_cat_kids(info2[2])) != 1:
                return False, "CTL member lacks CAT_MEMBERINFO2"
            marker = _cat_kids(info2[2])[0]
            if marker[0] != 0x82 or marker[2] != b"":
                return False, "CAT_MEMBERINFO2 marker is malformed"
            digest = None
            if indirect is not None:
                vals = _cat_kids(indirect[2])
                if len(vals) != 1 or vals[0][0] != 0x30:
                    return False, "SPC_INDIRECT_DATA is malformed"
                spc = _cat_kids(vals[0][2])
                if len(spc) != 2 or spc[0][0] != 0x30 or spc[1][0] != 0x30:
                    return False, "SpcIndirectDataContent shape is wrong"
                link = _cat_kids(spc[0][2])
                if len(link) != 2 or not _cat_oid(link[0], "1.3.6.1.4.1.311.2.1.25"):
                    return False, "SpcLinkData OID is wrong"
                if link[1][0] != 0xA2 or len(_cat_kids(link[1][2])) != 1:
                    return False, "SpcLinkData file tag is wrong"
                if _cat_kids(link[1][2])[0][0] != 0x80 or _cat_kids(link[1][2])[0][2] != b"":
                    return False, "SpcLinkData unicode tag is wrong"
                detail = _cat_kids(spc[1][2])
                if (len(detail) != 2 or not _cat_alg(detail[0], "2.16.840.1.101.3.4.2.1") or
                        detail[1][0] != 0x04):
                    return False, "SpcIndirectData digest is malformed"
                digest = detail[1][2]
                if digest != ident or len(digest) != 32:
                    return False, "SPC digest does not match its member identifier"
            seen[ident] = digest
        if seen != expected:
            return False, "CTL members do not match INF+SYS hashes"

        # SignerInfos SET: one SignerInfo, issuerAndSerialNumber + SHA-256.
        signers = _cat_kids(sd[4][2])
        if sd[4][0] != 0x31 or len(signers) != 1 or signers[0][0] != 0x30:
            return False, "expected exactly one SignerInfo"
        si = _cat_kids(signers[0][2])
        if (len(si) != 6 or _cat_uint(si[0]) != 1 or si[1][0] != 0x30 or
                si[3][0] != 0xA0 or si[5][0] != 0x04):
            return False, "SignerInfo shape is wrong"
        sid = _cat_kids(si[1][2])
        if (len(sid) != 2 or sid[0][1] != cert.issuer.public_bytes() or
                sid[1][0] != 0x02 or _cat_uint(sid[1]) != cert.serial_number):
            return False, "SignerInfo issuer/serial does not match the cert"
        if not _cat_alg(si[2], "2.16.840.1.101.3.4.2.1"):
            return False, "SignerInfo digest algorithm is not SHA-256"
        if not _cat_alg(si[4], "1.2.840.113549.1.1.1"):
            return False, "SignerInfo signature algorithm is not RSA"

        attrs = _cat_kids(si[3][2])
        raw_attrs = []
        content_type = None
        message_digest = None
        pos = 0
        for attr in attrs:
            raw_attrs.append(si[3][2][pos:pos + len(attr[1])])
            pos += len(attr[1])
            ak = _cat_kids(attr[2])
            if attr[0] != 0x30 or len(ak) != 2 or ak[1][0] != 0x31:
                return False, "signed attribute shape is wrong"
            vals = _cat_kids(ak[1][2])
            if len(vals) != 1:
                return False, "signed attribute must have one value"
            if _cat_oid(ak[0], "1.2.840.113549.1.9.3"):
                content_type = vals[0]
            elif _cat_oid(ak[0], "1.2.840.113549.1.9.4"):
                message_digest = vals[0]
        if raw_attrs != sorted(raw_attrs):
            return False, "signed attributes are not DER sorted"
        if content_type is None or not _cat_oid(content_type, "1.3.6.1.4.1.311.10.1"):
            return False, "signed contentType attribute is not the CTL"
        if (message_digest is None or message_digest[0] != 0x04 or
                message_digest[2] != hashlib.sha256(ctl_body).digest()):
            return False, "signed messageDigest does not match the CTL"
        signed = _cat_tlv(0x31, si[3][2])
        cert.public_key().verify(si[5][2], signed, padding.PKCS1v15(),
                                 hashes.SHA256())
        return True, "CMS SignedData %d bytes, %d members, cert %s, digest+sig ok" % (
            len(data), len(seen), cert.subject.rfc4514_string())
    except Exception as e:
        return False, "catalog verify failed: %s" % e

# ---------------------------------------------------------------- LZMA (EFI) --

def efi_lzma_decompress(blob):
    """EFI LZMA stream: props(1) dict(4) size(8) then an LZMA1 raw stream."""
    if len(blob) < 14:
        raise ValueError("short LZMA stream")
    props = blob[0]
    if props >= 9 * 5 * 5:
        raise ValueError("bad LZMA props 0x%02x" % props)
    # EFI LZMA is the LZMA-alone stream (props, dict size, u64 size, data)
    return lzma.decompress(blob, format=lzma.FORMAT_ALONE)


# -------------------------------------------------------------- FV / FFS ----

class FvFile:
    def __init__(self, pos, guid, size, ftype, body, sections):
        self.pos = pos            # offset in the file the FV was read from
        self.guid = guid
        self.size = size
        self.type = ftype
        self.body = body
        self.sections = sections  # [(type, payload)]
        self.name = ""
        for st, payload in sections:
            if st == 0x15 and payload:
                self.name = payload.decode("utf-16-le", "replace").rstrip("\x00")


def _sections(data, start=0):
    """FFS sections: sizes count from the section header, sections are 4-byte aligned."""
    out = []
    pos = start
    while pos + 4 <= len(data):
        size = int.from_bytes(data[pos:pos + 3], "little")
        stype = data[pos + 3]
        if size < 4 or pos + size > len(data):
            break
        out.append((stype, data[pos + 4:pos + size]))
        pos += (size + 3) & ~3
    return out


def read_fv(buf, base=0):
    """Parse one FV whose header starts at `base`. Returns (files, fv_length)."""
    if buf[base + 0x28:base + 0x2C] != b"_FVH":
        raise ValueError("no _FVH at 0x%x" % (base + 0x28))
    fv_len = struct.unpack_from("<Q", buf, base + 0x20)[0]
    head = struct.unpack_from("<H", buf, base + 0x30)[0]
    end = base + fv_len
    pos = base + head
    files = []
    while pos + 24 <= end:
        guid = buf[pos:pos + 16]
        if guid == b"\xff" * 16 or guid == b"\x00" * 16:
            pos += 8
            continue
        ftype = buf[pos + 18]
        size = int.from_bytes(buf[pos + 20:pos + 23], "little")
        if size < 24 or pos + size > end:
            pos += 8
            continue
        body = buf[pos:pos + size]
        files.append(FvFile(pos, guid, size, ftype, body, _sections(body, 24)))
        pos = (pos + size + 7) & ~7
    return files, fv_len


def load_image(fd_bytes):
    """FD -> (fvmain_bytes, files[]). The compact FV holds one LZMA FV image section."""
    outer, _ = read_fv(fd_bytes)
    inner = []
    for f in outer:
        for stype, payload in f.sections:
            if stype == 0x02 and payload[0:16] == bytes.fromhex("98584eee143959429d6edc7bd79403cf"):
                start = struct.unpack_from("<H", payload, 16)[0] - 4   # DataOffset counts the common header
                inner.append(efi_lzma_decompress(payload[start:]))
            elif stype == 0x19 and payload[0x28:0x2C] == b"_FVH":
                inner.append(payload)
            elif stype == 0x17 and payload[0x28:0x2C] == b"_FVH":
                inner.append(payload)
    if not inner:
        raise ValueError("no inner FV")
    fv = inner[0]
    # the decompressed stream can carry a short prefix; find the header itself
    base = fv.find(b"_FVH") - 0x28
    if base < 0:
        raise ValueError("no _FVH in the inner FV")
    files, _ = read_fv(fv, base)
    return fv, files


def acpi_tables(files):
    """The RAW ACPI tables of the AcpiTables FFS file."""
    for f in files:
        if f.name != "AcpiTables":
            continue
        out = []
        for stype, payload in f.sections:
            if stype != 0x19 or len(payload) < 36:
                continue
            sig = payload[0:4]
            length = struct.unpack_from("<I", payload, 4)[0]
            if length != len(payload):
                continue
            out.append((sig, payload))
        return out
    raise ValueError("no AcpiTables file in the image")


def acpi_ok(table):
    """Standard ACPI table sanity: header length, checksum zero."""
    length = struct.unpack_from("<I", table, 4)[0]
    if length != len(table) or length < 36:
        return False
    return (sum(table) & 0xFF) == 0


# ------------------------------------------------------------------ GPT -----

def gpt_entries(dump, block=4096, slots=36):
    ents = dump[block * 2:block * 2 + slots * 128]
    out = []
    for i in range(slots):
        e = ents[i * 128:(i + 1) * 128]
        if e[:16] == b"\x00" * 16:
            out.append(None)
            continue
        first, last = struct.unpack_from("<QQ", e, 32)
        out.append({
            "index": i + 1,
            "type": e[:16],
            "unique": e[16:32],
            "first": first,
            "last": last,
            "name": e[56:128].decode("utf-16-le").rstrip("\x00"),
        })
    return out
