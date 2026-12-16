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
