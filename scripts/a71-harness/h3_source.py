"""H3: the package sources must contain only the safe paths.

These are structural checks on the real sources in the package:

  - only read-only SCSI opcodes exist; no WRITE/FORMAT/UNMAP/MODE SELECT/ATA passthru;
  - the only write request that can be built is SET FLAG fPowerOnWPEn (0x03), never
    the permanent flag (0x02), and it takes no other parameter than the tag;
  - the published block device is read-only, its write entry point refuses;
  - the write protection is armed before the device is published and before any
    image is loaded, and the table is pinned before publishing;
  - LUN 0 only: no request for LUN 1..3, and the size pin rejects size + 1;
  - the winboot options this port needs are on, the WinPE RAM-disk patch is off.

--self-test injects each violation into a copy of the text and requires a failure.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")

READ_OPS = {0x00, 0x03, 0x12, 0x25, 0x28, 0x88, 0x1A, 0x23, 0x35}
FORBIDDEN_OPS = {0x0A, 0x2A, 0x2E, 0x04, 0x42, 0x15, 0x55, 0x08, 0x0B,
                 0x1E, 0xA0, 0xA1, 0x07, 0x1D, 0x93, 0x8A, 0x2F, 0x33}
FILES = ["UfsCore.h", "UfsRead.c", "UfsWp.h", "WinBoot.h", "WinBootCore.h",
         "WinBootPin.c", "A71Lun0Core.c", "Variant.h",
         "DeviceBootManagerLib.inf"]


def load():
    out = {}
    for name in FILES:
        with open(os.path.join(DIR, name), encoding="utf-8", errors="replace") as f:
            out[name] = f.read()
    return out


def opcodes(text):
    return {m.group(1): int(m.group(2), 16)
            for m in re.finditer(r"#define\s+(A71_(?:CDB|WP)_\w+)\s+(0x[0-9a-fA-F]+)", text)}


def run(src, dsdt_text=None):
    fails = []
    for name, val in opcodes(src["UfsCore.h"]).items():
        if val in FORBIDDEN_OPS:
            fails.append("%s defines forbidden opcode 0x%02x" % (name, val))
        if val not in READ_OPS:
            fails.append("%s is not on the read-only allow-list (0x%02x)" % (name, val))
    if not any(v == 0x12 for v in opcodes(src["UfsCore.h"]).values()):
        fails.append("no INQUIRY opcode: the reader is gone?")

    wp = opcodes(src["UfsWp.h"])
    if wp.get("A71_WP_FLAG_POWER_ON_WP") != 0x03:
        fails.append("power-on write protect flag is not 0x03")
    if any(v == 0x02 for k, v in wp.items() if "FLAG" in k):
        fails.append("a flag other than power-on is defined")
    if not re.search(r"A71BuildSetPowerOnWp\s*\(\s*OUT\s+UINT8\s*\*Upiu,\s*IN\s+UINT8\s+Tag\s*\)", src["UfsWp.h"]):
        fails.append("the write request builder takes more than a tag")

    wb = src["WinBoot.h"]
    if not re.search(r"BootWrite\s*\([^)]*\)\s*\{[^}]*EFI_WRITE_PROTECTED", wb, re.S):
        fails.append("the block device write entry does not return EFI_WRITE_PROTECTED")
    if not re.search(r"ReadOnly\s*=\s*TRUE", wb):
        fails.append("the published media is not marked read-only")
    if "A71BootWrite (&mBootState);" not in wb:
        fails.append("a write request is not counted")

    # every load is preceded by the AArch64 EFI application gate
    if "BootCheckImage (" not in wb or "0xAA64" not in wb or "Subsystem == 10" not in wb:
        fails.append("the AArch64 EFI application gate is missing")
    if not re.search(r"return\s+Machine\s*==\s*0xAA64\s*&&\s*Subsystem\s*==\s*10\s*;", wb):
        fails.append("BootCheckImage does not require machine 0xAA64 and EFI application")
    load_at = [m.start() for m in re.finditer(r"gBS->LoadImage", wb)]
    if len(load_at) != 2:
        fails.append("expected two LoadImage calls, found %d" % len(load_at))
    for at in load_at:
        if wb.rfind("BootCheckImage (", 0, at) < 0 or at - wb.rfind("BootCheckImage (", 0, at) > 800:
            fails.append("a LoadImage call has no nearby BootCheckImage")

    # temporal order in A71WinBootStart: write protection first, then the device
    start = wb.find("A71WinBootStart (")
    boot = wb.find("BootFromLun0 (", start) if start >= 0 else -1
    wp_at = wb.find("A71UfsWriteProtect (", start) if start >= 0 else -1
    if start < 0 or wp_at < 0 or boot < 0:
        fails.append("A71WinBootStart / write protect / BootFromLun0 not found")
    elif not (wp_at < boot):
        fails.append("write protection is not armed before the LUN 0 device is built")
    # and inside BootFromLun0: pin, publish, then load
    order = [wb.find(s) for s in ("A71WinBootPin (", "InstallMultipleProtocolInterfaces",
                                  "gBS->LoadImage")]
    if any(p < 0 for p in order):
        fails.append("one of pin / publish / load is missing")
    elif not (order[0] < order[1] < order[2]):
        fails.append("order is not pin, publish, load")
    if wb.find("A71UfsOpen ()", wb.find("A71UfsWriteProtect ()")) >= 0:
        fails.append("the controller is opened again after write protection")

    if wb.count("A71UfsSetRange (0,") < 2:
        fails.append("the exact-size pin (accept and reject) is missing")
    if re.search(r"A71UfsSetRange\s*\(\s*[1-9]", wb + src["UfsRead.c"]):
        fails.append("a request names LUN 1..3")

    v = src["Variant.h"]
    for opt in ("A71_WINBOOT", "A71_UFS_WP", "A71_OTG_ON", "A71_QUIET",
                "A71_SMEM_SOSI", "A71_WIN_CPU"):
        if not re.search(r"#define\s+%s\b" % opt, v):
            fails.append("option %s is off" % opt)
    for off in ("A71_BCD_PATCH", "A71_USB_BOOT", "A71_WP_RESET"):
        if re.search(r"#define\s+%s\b" % off, v):
            fails.append("option %s is on" % off)
    m = re.search(r"#define\s+A71_EXPECTED_CRC\s+\(?([0-9xXa-fA-F]+)[uUlL]*\)?", v)
    if not m or int(m.group(1), 0) == 0:
        fails.append("A71_EXPECTED_CRC is not pinned")

    # The default build must stay read-only: the generator adds both the macro
    # and UfsWrite.c only for the explicit write variant (H32 reads that FD).
    if re.search(r"#define\s+A71_UFS_WRITE_PATH\b", v):
        fails.append("the default build enables the UFS write path")
    inf = src["DeviceBootManagerLib.inf"]
    if "UfsWrite.c" in inf:
        fails.append("the default build links UfsWrite.c")
    if "UfsRead.c" not in inf:
        fails.append("the default build does not link UfsRead.c")

    # the UFS reset GPIO must not be described: a reset clears power-on write protection
    if dsdt_text is None:
        with open(os.path.join(lib.PKG, "AcpiFull/DSDT_A71_FULL_P5_USB.asl"),
                  encoding="utf-8", errors="replace") as f:
            dsdt_text = f.read()
    d = dsdt_text
    m = re.search(r"Device\s*\(UFS0\)\s*\{(.*?)\n\s{8}\}", d, re.S)
    if not m:
        fails.append("no UFS0 device in the DSDT")
    else:
        for bad in ("GpioIo", "GpioInt", "_DEP", "_RST", "Reset"):
            if bad in m.group(1):
                fails.append("UFS0 exposes %s" % bad)
    return fails


def main():
    src = load()
    fails = run(src)
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H3: read-only storage path, write protection before publish")

    if "--self-test" in sys.argv:
        muts = {
            "write opcode": ("UfsCore.h", "#define A71_CDB_WRITE10 0x2A\n"),
            "unknown opcode": ("UfsCore.h", "#define A71_CDB_ODD 0x99\n"),
            "permanent flag": ("UfsWp.h", "#define A71_WP_FLAG_PERMANENT 0x02\n"),
            "write returns success": ("WinBoot.h", "return EFI_WRITE_PROTECTED;"),
            "writable media": ("WinBoot.h", "ReadOnly         = TRUE;"),
            "LUN 1 access": ("WinBoot.h", "A71UfsSetRange (1,"),
            "winpe option on": ("Variant.h", "#define A71_BCD_PATCH\n"),
            "write path enabled": ("Variant.h", "#define A71_UFS_WRITE_PATH\n"),
            "write source linked": ("DeviceBootManagerLib.inf", "  UfsWrite.c\n"),
            "no image gate": ("WinBoot.h", None),
            "reset gpio": ("DSDT_A71_FULL_P5_USB.asl", None),
        }
        bad = 0
        for name, (fname, inject) in muts.items():
            m = dict(src)
            if fname == "DSDT_A71_FULL_P5_USB.asl":
                with open(os.path.join(lib.PKG, "AcpiFull/DSDT_A71_FULL_P5_USB.asl"),
                          encoding="utf-8", errors="replace") as f:
                    d = f.read()
                got = run(m, d.replace("Device (UFS0)\n        {",
                                       "Device (UFS0)\n        {\n            Name (_RST, Zero)"))
            elif name == "write returns success":
                m["WinBoot.h"] = m["WinBoot.h"].replace("return EFI_WRITE_PROTECTED;", "return EFI_SUCCESS;", 1)
                got = run(m)
            elif name == "writable media":
                m["WinBoot.h"] = m["WinBoot.h"].replace("ReadOnly         = TRUE;", "ReadOnly         = FALSE;", 1)
                got = run(m)
            elif name == "no image gate":
                m["WinBoot.h"] = re.sub(r"return\s+Machine\s*==\s*0xAA64\s*&&\s*Subsystem\s*==\s*10\s*;",
                                        "return TRUE;", m["WinBoot.h"])
                got = run(m)
            elif name == "no exact size pin":
                m["WinBoot.h"] = m["WinBoot.h"].replace("A71UfsSetRange (0, A71B_DISK_BLOCKS + 1)", "")
                got = run(m)
            else:
                m[fname] = m[fname] + "\n" + inject
                got = run(m)
            if not got:
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(muts) - bad, len(muts)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
