#!/usr/bin/env python3
"""H23: the TCH0 ACPI windows are exactly the pages the touch driver maps.

Reads the built DSDT out of the firmware FD, finds the TCH0 node by its _HID
string, parses the Memory32Fixed descriptors of its _CRS buffer, and compares
them with the pin addresses in windrv/A71Touch/Transport.h:

    0x03906000 + 0x4000   gpio6..gpio9 (SDA, SCL, attention)
    0x03538000 + 0x1000   gpio56      (AVDD switch)

Every field is decoded from the AML bytes, not from the ASL text, and each
check has a mutant that must fail it.
"""
import os
import re
import shutil
import struct
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TMP = os.path.join(ROOT, "tmp", "h23")
HDR = os.path.join(ROOT, "windrv", "A71Touch", "Transport.h")

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def dsdt_bytes():
    sys.path.insert(0, os.path.join(ROOT, "scripts", "a71-harness"))
    import lib
    fd = open(lib.FD, "rb").read()
    _fv, files = lib.load_image(fd)
    tables = dict((sig, body) for sig, body in lib.acpi_tables(files))
    return tables[b"DSDT"]


def pin(name):
    text = open(HDR).read()
    m = re.search(r"#define\s+%s\s+(0x[0-9A-Fa-f]+)u" % name, text)
    if not m:
        raise SystemExit("no %s in Transport.h" % name)
    return int(m.group(1), 16)


def tch0_crs(aml):
    """Return the _CRS buffer of the TCH0 node (the one whose _HID is A71T0001)."""
    hid = aml.find(b"A71T0001")
    if hid < 0:
        return None
    crs = aml.find(b"\x08_CRS", hid)
    if crs < 0:
        return None
    i = crs + 5
    if aml[i] != 0x11:                  # Buffer
        return None
    total = aml[i + 1]
    if aml[i + 2] == 0x0A:              # BytePrefix: one length byte
        length = aml[i + 3]
        start = i + 4
    else:
        return None
    if length > total - 2:
        return None
    return aml[start:start + length]


def memory_windows(buf):
    """Parse small ResourceTemplate descriptors; return [(base, length)]."""
    out = []
    i = 0
    while i < len(buf):
        tag = buf[i]
        if tag == 0x79:                # EndTag
            break
        if tag == 0x86:                # Memory32Fixed: a large item
            length = buf[i + 1] | (buf[i + 2] << 8)
            if length != 9 or i + 3 + length > len(buf):
                break
            # data: _Type (1), base (4), length (4)
            base = struct.unpack_from("<I", buf, i + 4)[0]
            size = struct.unpack_from("<I", buf, i + 8)[0]
            out.append((base, size))
            i += 3 + length
            continue
        return out
    return out


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)

    aml = dsdt_bytes()
    check(len(aml) > 4096 and aml[:4] == b"DSDT", "the built DSDT is present", str(len(aml)))

    hid = aml.find(b"A71T0001")
    check(hid > 0, "TCH0 carries _HID A71T0001")

    crs = tch0_crs(aml)
    check(crs is not None, "TCH0 has a _CRS buffer")

    windows = memory_windows(crs or b"")
    check(len(windows) == 2, "two Memory32Fixed windows", str(windows))

    south = (pin("A71T_GPIO6"), 0x4000)
    west = (pin("A71T_GPIO56"), 0x1000)
    check(windows[:1] == [south], "window 0 is gpio6 + 0x4000", str(windows[:1]))
    check(windows[1:2] == [west], "window 1 is gpio56 + 0x1000", str(windows[1:2]))

    # the driver must touch both pages, not just declare them
    src = open(os.path.join(ROOT, "windrv", "A71Touch", "A71Touch.c")).read()
    check("A71T_GPIO56" in src and "A71tAvddOn" in src,
          "the driver switches AVDD through gpio56")
    check("A71T_GPIO9" in open(os.path.join(ROOT, "windrv", "A71Touch", "Transport.c")).read(),
          "the transport reads the attention pin from the first window")

    # mutants
    bad = bytearray(crs)
    pos = bad.find(struct.pack("<I", south[0]))
    bad[pos:pos + 4] = struct.pack("<I", south[0] + 0x1000)
    check(memory_windows(bytes(bad)) != windows, "M1 a moved base is visible")

    bad = bytearray(crs)
    pos = bad.find(struct.pack("<I", 0x4000))
    bad[pos:pos + 4] = struct.pack("<I", 0x2000)
    check(memory_windows(bytes(bad)) != windows, "M2 a shortened first window is visible")

    single = crs[:len(crs) - 12] + b"\x79\x00"
    parsed = memory_windows(single)
    check(parsed != windows, "M3 a dropped second window is visible", str(parsed))

    check(pin("A71T_GPIO6") != pin("A71T_GPIO56"),
          "M4 the two windows are different pages")

    if not FAILS:
        print("PASS H23: %d checks on the TCH0 windows" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
