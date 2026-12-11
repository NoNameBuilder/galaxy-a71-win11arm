#!/usr/bin/env python3
"""UPSTREAM-TEMPLATE harness for PITWEB-AUDIT.md (host-only, stdlib).

Fixture built strictly from Interface::PrintPit format strings quoted in
PITWEB-AUDIT.md (Benjamin-Dobell/Heimdall master Interface.cpp):
block size/count BEFORE Partition Name, --- Entry #N --- headers.
Sizes synthetic/invented, never device data. Scratch: tmp/phase-pitweb/.
--seed renames Partition Name BOOT -> BOOT_0 in fixture (expected FAIL rc1).
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRATCH = ROOT / "tmp" / "phase-pitweb"
PARSER = ROOT / "scripts" / "pit-parse.py"
AUDIT = ROOT / "PITWEB-AUDIT.md"

TEMPLATE = """Entry Count: 3
Unknown 1: 0
Unknown 2: 0
Unknown 3: 0
Unknown 4: 0
Unknown 5: 0
Unknown 6: 0
Unknown 7: 0
Unknown 8: 0


--- Entry #0 ---
Binary Type: 0 (AP)
Device Type: 2 (MMC)
Identifier: 0
Attributes: 1 (Read/Write)
Update Attributes: 0
Partition Block Size/Offset: 512
Partition Block Count: 8192
File Offset (Obsolete): 0
File Size (Obsolete): 0
Partition Name: BOOTLOADER
Flash Filename: sboot.bin
FOTA Filename: 


--- Entry #1 ---
Binary Type: 0 (AP)
Device Type: 2 (MMC)
Identifier: 1
Attributes: 1 (Read/Write)
Update Attributes: 0
Partition Block Size/Offset: 512
Partition Block Count: 32768
File Offset (Obsolete): 0
File Size (Obsolete): 0
Partition Name: BOOT
Flash Filename: boot.img
FOTA Filename: 


--- Entry #2 ---
Binary Type: 0 (AP)
Device Type: 2 (MMC)
Identifier: 2
Attributes: 1 (Read/Write)
Update Attributes: 0
Partition Block Size/Offset: 512
Partition Block Count: 65536
File Offset (Obsolete): 0
File Size (Obsolete): 0
Partition Name: RECOVERY
Flash Filename: recovery.img
FOTA Filename: 

"""

checks = failures = 0


def check(ok, label):
    global checks, failures
    checks += 1
    if not ok:
        failures += 1
    print(f"{'PASS' if ok else 'FAIL'} {label}")


def main():
    seed = "--seed" in sys.argv[1:]
    try:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        text = TEMPLATE
        if seed:
            text = text.replace("Partition Name: BOOT\n",
                                "Partition Name: BOOT_0\n", 1)
            check("Partition Name: BOOT_0\n" in text, "seed BOOT->BOOT_0")
        fixture = SCRATCH / "fixture.txt"
        fixture.write_text(text)
        r = subprocess.run([sys.executable, str(PARSER), str(fixture)],
                           capture_output=True, text=True, timeout=30)
        print(f"$ pit-parse.py {fixture} -> rc={r.returncode}")
        print(r.stdout, end="")
        if r.stderr:
            print(f"[stderr] {r.stderr}", end="")
        check(r.returncode == 0, "parser rc0")
        check("raw_token=32768" in r.stdout, "raw_token=32768")
        check("parsed_int=32768" in r.stdout, "parsed_int=32768")
        check("BOOT line: Partition Name: BOOT\n" in r.stdout
              or "BOOT line: Partition Name: BOOT\r" in r.stdout,
              "verbatim Partition Name BOOT line")
        check("Partition Block Count: 32768" in r.stdout,
              "verbatim Block Count size_line")
        check("8192" not in r.stdout, "decoy BOOTLOADER 8192 absent")
        check("65536" not in r.stdout, "next-entry RECOVERY 65536 absent")
        check("Traceback" not in r.stdout and "Traceback" not in r.stderr,
              "no traceback")
        audit = AUDIT.read_text(errors="replace") if AUDIT.exists() else ""
        for tok in ("Partition Block Count: %d", "Partition Name: %s",
                    "--- Entry #%d ---", "Partition Block Size/Offset: %d",
                    "UPSTREAM-TEMPLATE", "Interface::PrintPit",
                    "Benjamin-Dobell/Heimdall"):
            check(tok in audit, f"audit token {tok!r}")
        print(f"RESULT {'PASS' if failures == 0 else 'FAIL'}: "
              f"{failures} failure(s), {checks} checks"
              + (" (seed expected FAIL)" if seed else ""))
        return 0 if failures == 0 else 1
    finally:
        if SCRATCH.exists():
            shutil.rmtree(SCRATCH)
        print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


if __name__ == "__main__":
    sys.exit(main())
