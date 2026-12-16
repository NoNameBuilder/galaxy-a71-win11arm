"""H2: the built FD may contain no Qualcomm storage/IOMMU driver and must contain the winboot path.

Reads the real 3 MiB FD, walks its FV/FFS files and sections, and asserts:

  - the compact FV holds the drivers this port expects;
  - UFSDxe, HALIOMMU and SdccDxe (names and bytes) appear nowhere;
  - the winboot strings are compiled in, so BdsDxe really carries the new path;
  - no IORT / CSRT / DBG2 / MCFG table bytes;
  - the FD fits the boot partition it is flashed to.

--self-test plants each forbidden thing into a copy of the decompressed FV and
requires the rule to fire; a truncated FD must be reported, not crash.
"""

import os
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

REQUIRED = ["DxeCore", "BdsDxe", "Fat", "PartitionRoDxe", "DiskIoDxe",
            "AcpiTableDxe", "AcpiPlatform", "AcpiTables", "EnvDxe", "SmemDxe",
            "GraphicsConsoleDxe", "UsbBusDxe", "UsbMassStorageDxe"]
FORBIDDEN = [b"UFSDxe", b"HALIOMMU", b"SdccDxe", b"UfsDxe", b"IORT", b"CSRT", b"DBG2", b"MCFG"]
WINBOOT = [b"A71: LUN 0 published READ-ONLY",
           b"\\EFI\\Microsoft\\Boot\\bootmgfw.efi",
           b"\\EFI\\Boot\\bootaa64.efi",
           b"A71: this is NOT the pinned table"]

BOOT_ROOM = (119818 - 103435 + 1) * 4096      # GPT entry 21 "boot", 64 MiB


def run_fv(fv, files, image_size):
    fails = []
    names = [f.name for f in files]

    for want in REQUIRED:
        if want not in names:
            fails.append("driver %s is missing" % want)
    for bad in FORBIDDEN:
        if fv.find(bad) >= 0:
            fails.append("forbidden bytes %r in the FV" % bad)
        if any(bad.decode("latin-1") in n for n in names):
            fails.append("forbidden driver name %r" % bad)
    for s in WINBOOT:
        if fv.find(s) < 0:
            fails.append("winboot string missing: %r" % s)
    if "AcpiTableDxe" not in names or "AcpiPlatform" not in names:
        fails.append("ACPI install path missing")
    if image_size > BOOT_ROOM:
        fails.append("FD is %d bytes, boot partition holds %d" % (image_size, BOOT_ROOM))
    try:
        sigs = [s for s, _ in lib.acpi_tables(files)]
    except ValueError as e:
        fails.append(str(e))
        sigs = []
    if b"DSDT" not in sigs:
        fails.append("no DSDT in AcpiTables")
    for bad in (b"IORT", b"CSRT", b"DBG2", b"MCFG"):
        if bad in sigs:
            fails.append("table %r is back" % bad)
    return fails


def run(fd_bytes):
    try:
        fv, files = lib.load_image(fd_bytes)
    except Exception as e:                                  # noqa: BLE001
        return ["the FD cannot be parsed: %s" % e]
    return run_fv(fv, files, len(fd_bytes))


def main():
    fd = open(lib.FD, "rb").read()
    fv, files = lib.load_image(fd)
    fails = run_fv(fv, files, len(fd))
    print("image: %d bytes, %d FFS files, %d tables"
          % (len(fd), len(files), len(lib.acpi_tables(files))))
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H2: no UFSDxe/HALIOMMU/SdccDxe/IORT, winboot path present")

    if "--self-test" in sys.argv:
        cases = [("planted " + t.decode(), fv + b"\0\0\0\0" + t, files, len(fd))
                 for t in FORBIDDEN]
        cases.append(("missing Fat", fv, [f for f in files if f.name != "Fat"], len(fd)))
        cases.append(("missing winboot string", fv.replace(b"\\EFI\\Boot\\bootaa64.efi", b""),
                      files, len(fd)))
        cases.append(("oversize image", fv, files, BOOT_ROOM + 1))
        cases.append(("truncated FD", None, None, None))

        bad = 0
        for name, mfv, mfiles, size in cases:
            got = ["the FD cannot be parsed"] if mfv is None else run_fv(mfv, mfiles, size)
            if not got:
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        # the truncated FD must be handled by run(), not by a crash
        try:
            got = run(fd[:0x20000])
        except Exception as e:                              # noqa: BLE001
            print("SELF-TEST FAIL: truncated FD raised %s" % e)
            bad += 1
        else:
            if not got:
                print("SELF-TEST FAIL: truncated FD passed")
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(cases) + 1 - bad, len(cases) + 1))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
