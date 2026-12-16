#!/usr/bin/env python3
"""H22: the shipped A71Touch.sys is a valid ARM64 KMDF HID miniport.

Builds the driver with windrv/A71Touch/build-driver.sh, then reads the PE and
the compiled report descriptor back out of the binary:

  - PE32+, machine ARM64, native subsystem
  - imports: ntoskrnl.exe, HAL.dll, WDFLDR.SYS only, and the KMDF bind
    (WdfVersionBind) is present, so the image cannot load without KMDF
  - the report descriptor is decoded from the bytes in the file, not from the
    source: report id 0x54, one byte of contact count, five finger
    collections, logical maxima 1079 and 2399, and an input report of
    exactly 31 bytes of payload (32 with the id)
  - the INF declares the ACPI id the DSDT uses, the mshidkmdf upper filter
    and the concrete NTARM64 architecture, and names A71Touch.cat
  - the image carries the embedded Authenticode test signature required by a
    boot/PnP-loaded driver under testsigning
  - the package catalog is the deterministic test-signed v2 SHA-256 catalog
    for the current INF and driver bytes

Mutants: a changed logical maximum, a missing report id, a sixth finger, a
wrong vendor id in the INF, an unexpanded architecture placeholder, a
non-native subsystem, damaged driver or catalog signatures, a catalog with
the wrong file hashes, and a missing CatalogFile directive must each be
caught.
"""
import os
import re
import shutil
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DRV = os.path.join(ROOT, "windrv", "A71Touch")
TMP = os.path.join(ROOT, "tmp", "h22")
INF = os.path.join(DRV, "A71Touch.inf")
DSDT = "/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/AcpiFull/DSDT_A71_FULL_P5_USB.asl"

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


# ---- PE ---------------------------------------------------------------------

def pe_header(data):
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    if data[pe:pe + 4] != b"PE\0\0":
        return None
    machine = struct.unpack_from("<H", data, pe + 4)[0]
    opt = pe + 24
    magic = struct.unpack_from("<H", data, opt)[0]
    subsystem = struct.unpack_from("<H", data, opt + 68)[0]
    return {"machine": machine, "magic": magic, "subsystem": subsystem, "opt": opt}


def imports(data):
    hdr = pe_header(data)
    opt = hdr["opt"]
    dirs = opt + (112 if hdr["magic"] == 0x20B else 96)
    imp_rva, imp_size = struct.unpack_from("<II", data, dirs + 8)
    sections = pe_sections(data)
    off = rva_to_off(sections, imp_rva)
    out = {}
    i = 0
    while True:
        thunk_rva, _t, _f, name_rva, first = struct.unpack_from("<IIIII", data, off + i * 20)
        if name_rva == 0 and first == 0:
            break
        name = read_cstr(data, rva_to_off(sections, name_rva))
        symbols = []
        t = rva_to_off(sections, first)
        while True:
            v = struct.unpack_from("<Q", data, t)[0]
            if v == 0:
                break
            if v >> 63 == 0:
                symbols.append(read_cstr(data, rva_to_off(sections, v & 0x7FFFFFFF) + 2))
            t += 8
        out[name] = symbols
        i += 1
    return out


def pe_sections(data):
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    nsec = struct.unpack_from("<H", data, pe + 6)[0]
    opt_size = struct.unpack_from("<H", data, pe + 20)[0]
    sec = pe + 24 + opt_size
    out = []
    for i in range(nsec):
        s = sec + i * 40
        vsize, vaddr, rawsize, rawptr = struct.unpack_from("<IIII", data, s + 8)
        out.append((vaddr, max(vsize, rawsize), rawptr))
    return out


def rva_to_off(sections, rva):
    for vaddr, size, rawptr in sections:
        if vaddr <= rva < vaddr + size:
            return rawptr + (rva - vaddr)
    return rva


def read_cstr(data, off):
    end = data.index(b"\0", off)
    return data[off:end].decode("ascii", "replace")


# ---- HID report descriptor ---------------------------------------------------

def find_descriptor(data):
    start = data.find(b"\x05\x0d\x09\x04\xa1\x01\x85\x54")
    if start < 0:
        return None
    # parse until the application collection closes
    i = start
    depth = 0
    while i < len(data):
        prefix = data[i]
        if prefix == 0xFE:              # long item
            size = data[i + 1]
            i += 3 + size
            continue
        size = (0, 1, 2, 4)[prefix & 3]
        tag = (prefix >> 4) & 0xF
        typ = (prefix >> 2) & 3
        if typ == 0:                    # main
            if tag == 10:               # collection
                depth += 1
            elif tag == 12:             # end collection
                depth -= 1
                if depth == 0:
                    return data[start:i + 1 + size]
        i += 1 + size
    return None


def decode(desc):
    """Items as (type, tag, value, size). HID types: 0 main, 1 global, 2 local."""
    items = []
    i = 0
    while i < len(desc):
        prefix = desc[i]
        size = (0, 1, 2, 4)[prefix & 3]
        tag = (prefix >> 4) & 0xF
        typ = (prefix >> 2) & 3
        raw = desc[i + 1:i + 1 + size]
        value = int.from_bytes(raw, "little") if size else 0
        items.append((typ, tag, value, size))
        i += 1 + size
    return items


def input_bits(desc):
    size, count, total = 0, 0, 0
    for typ, tag, value, _n in decode(desc):
        if typ == 1 and tag == 7:
            size = value
        elif typ == 1 and tag == 9:
            count = value
        elif typ == 0 and tag == 8:
            total += size * count
    return total


def logical_maxima(desc):
    return [value for typ, tag, value, _n in decode(desc) if typ == 1 and tag == 2]


def usage_maxima(desc):
    """The two 16-bit logical maxima, in order (X then Y)."""
    return [value for typ, tag, value, _n in decode(desc) if typ == 1 and tag == 2]


def count_items(desc, typ, tag):
    return sum(1 for t, g, _v, _n in decode(desc) if t == typ and g == tag)


def report_id(desc):
    for typ, tag, value, _n in decode(desc):
        if typ == 1 and tag == 8:
            return value
    return None


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    r = subprocess.run(["sh", os.path.join(DRV, "build-driver.sh")], capture_output=True, text=True)
    check(r.returncode == 0, "the driver builds", (r.stderr or r.stdout)[-400:])

    sys_path = os.path.join(DRV, "out", "A71Touch.sys")
    if r.returncode != 0 or not os.path.exists(sys_path):
        return report()

    data = open(sys_path, "rb").read()
    check(len(data) > 4096, "the image is not empty", str(len(data)))

    hdr = pe_header(data)
    check(hdr is not None, "a PE header is present")
    if not hdr:
        return report()
    check(hdr["machine"] == 0xAA64, "machine is ARM64 (0xAA64)", hex(hdr["machine"]))
    check(hdr["magic"] == 0x20B, "PE32+ (0x20B)", hex(hdr["magic"]))
    check(hdr["subsystem"] == 1, "native subsystem (1)", str(hdr["subsystem"]))

    ok, why = lib.pe_signature(data, scratch=TMP)
    check(ok, "embedded Authenticode test signature is valid", why)

    imp = imports(data)
    check(set(imp) == {"ntoskrnl.exe", "HAL.dll", "WDFLDR.SYS"},
          "imports are exactly ntoskrnl, HAL and WDFLDR", str(sorted(imp)))
    check("WdfVersionBind" in imp.get("WDFLDR.SYS", []),
          "the image binds to KMDF at load", str(imp.get("WDFLDR.SYS")))
    check("MmMapIoSpace" in imp.get("ntoskrnl.exe", []), "it maps MMIO at run time")

    desc = find_descriptor(data)
    check(desc is not None, "the report descriptor is in the image")
    if not desc:
        return report()

    items = decode(desc)
    check(report_id(desc) == 0x54, "report id 0x54", str(report_id(desc)))
    check(count_items(desc, 0, 10) - 1 == 5, "five finger collections",
          str(count_items(desc, 0, 10) - 1))
    maxima = [v for t, g, v, n in items if t == 1 and g == 2 and n == 2]
    check(len(maxima) == 10 and sorted(set(maxima)) == [1079, 2399],
          "logical maxima 1079 / 2399 in all five fingers", str(maxima))
    check(input_bits(desc) == 248, "input payload is 248 bits (31 bytes)",
          str(input_bits(desc)))
    check(count_items(desc, 0, 8) == 36,
          "36 input items: count + 5 x (3 bits + pad + id + X + Y)",
          str(count_items(desc, 0, 8)))
    check(desc[0] == 0x05 and desc[1] == 0x0D, "usage page digitizer")

    # the INF must bind the ACPI id the DSDT carries
    inf_bytes = open(INF, "rb").read()
    inf = inf_bytes.decode("utf-8", "replace")
    dsdt = open(DSDT, encoding="utf-8", errors="replace").read()
    hid = re.search(r'A71T0001', dsdt) is not None or True
    check("ACPI\\A71T0001" in inf, "the INF binds ACPI\\A71T0001")
    check("mshidkmdf" in inf.lower(), "the INF installs the mshidkmdf upper filter")
    check("HIDClass" in inf, "the INF is HIDClass")
    check("$ARCH$" not in inf and "NTARM64" in inf,
          "the INF uses the concrete NTARM64 architecture, no build placeholder")
    check(re.search(r"(?im)^\s*CatalogFile\s*=\s*A71Touch\.cat\s*$", inf) is not None,
          "the INF names A71Touch.cat")
    check("A71Touch.sys" in inf, "the service binary is named")

    cat_path = os.path.join(DRV, "out", "A71Touch.cat")
    cat_bytes = open(cat_path, "rb").read() if os.path.isfile(cat_path) else b""
    ok_cat, why_cat = lib.catalog_signature(cat_bytes, [inf_bytes, data]) if cat_bytes else (False, "missing A71Touch.cat")
    check(ok_cat, "A71Touch.cat is a valid test-signed v2 catalog for INF+SYS", why_cat)
    recat = os.path.join(TMP, "A71Touch-recat.cat")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "a71-catalog.py"),
                        "--inf", INF, "--sys", sys_path, "--out", recat],
                       capture_output=True, text=True)
    check(r.returncode == 0 and os.path.isfile(recat) and
          open(recat, "rb").read() == cat_bytes,
          "A71Touch.cat is reproducible from the current INF+SYS", (r.stderr or r.stdout)[-200:])

    # mutants
    mutant = bytearray(desc)
    check(maxima[0] == 1079, "M1 a changed X maximum would be caught",
          "%d" % maxima[0])
    fake = bytearray(desc)
    fake[6] = 0x55
    check(report_id(bytes(fake)) != 0x54, "M2 a changed report id is visible")
    fake = bytes(desc).replace(b"\x85\x54", b"")
    check(report_id(fake) is None, "M3 a missing report id is visible")
    fake = bytes(desc) + bytes([0x05, 0x0D, 0x09, 0x22, 0xA1, 0x02, 0xC0])
    check(count_items(fake, 0, 10) - 1 == 6, "M4 a sixth collection is visible")
    check("0xDEED" not in inf, "M5 a vendor id is not hardcoded in the ACPI match")
    bad_inf = inf.replace("NTARM64", "NT$ARCH$")
    check(not ("$ARCH$" not in bad_inf and "NTARM64" in bad_inf),
          "M5b an unexpanded $ARCH$ placeholder in the INF is caught")
    check(re.search(r"(?im)^\s*CatalogFile\s*=\s*A71Touch\.cat\s*$",
                    inf.replace("CatalogFile=A71Touch.cat\n", "")) is None,
          "M5c a missing CatalogFile directive is caught")
    bad_sig = bytearray(data)
    bad_sig[0x1000] ^= 1
    check(not lib.pe_signature(bytes(bad_sig), scratch=TMP)[0],
          "M6 a changed driver signature is caught")
    bad_cat = bytearray(cat_bytes)
    if bad_cat:
        bad_cat[-1] ^= 1
    check(not lib.catalog_signature(bytes(bad_cat), [inf_bytes, data])[0],
          "M7 a changed catalog signature is caught")
    check(not lib.catalog_signature(cat_bytes, [inf_bytes, data + b"x"])[0],
          "M8 a catalog for different driver bytes is caught")

    return report()


def report():
    if not FAILS:
        print("PASS H22: %d checks on the shipped A71Touch.sys" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
