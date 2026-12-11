#!/usr/bin/env python3
"""UPSTREAM-TEMPLATE regression harness PITPARSE3 (host-only, stdlib).

Fixtures F1-F5 built strictly from PITWEB-AUDIT.md quotes of upstream
Interface::PrintPit (Benjamin-Dobell/Heimdall master): per entry
'--- Entry #N ---' header, 'Partition Block Count:' BEFORE
'Partition Name:', obsolete File Offset/Size lines between them.
Sizes synthetic/invented, never device data. Parser run via subprocess
under nice -n 10 on each fixture. Scratch: tmp/phase-pitparse3/ (self-cleans).

--seed: F1 with 'Partition Name: BOOT' -> 'Partition Name: BOOT_0'
(exact-token excluded) -> parser rc2 -> found-assert FAIL -> exit 1 (expected).

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (parser missing / scratch escapes project).
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARSER = ROOT / "scripts" / "pit-parse.py"
PITWEB = ROOT / "PITWEB-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-pitparse3"
FIX = SCRATCH / "fixtures"

FAILS = []
CHECKS = 0

# counts are invented tokens, never device PIT data; BOOT fixtures use 32768
# except F2 (16384, distinct value proves returned count is BOOT's own).
F2_BOOT = 16384
BOOT_STD = 32768


def header(total):
    lines = [f"Entry Count: {total}"] + [f"Unknown {i}: 0" for i in range(1, 9)]
    return "\n".join(lines) + "\n"


def entry(i, name, count, flash):
    return (
        "\n\n"
        f"--- Entry #{i} ---\n"
        "Binary Type: 0 (AP)\n"
        "Device Type: 2 (MMC)\n"
        f"Identifier: {i}\n"
        "Attributes: 1 (Read/Write)\n"
        "Update Attributes: 0\n"
        "Partition Block Size/Offset: 512\n"
        f"Partition Block Count: {count}\n"
        "File Offset (Obsolete): 0\n"
        "File Size (Obsolete): 0\n"
        f"Partition Name: {name}\n"
        f"Flash Filename: {flash}\n"
        "FOTA Filename: \n"
    )


def build_fixtures():
    f1 = (
        header(3)
        + entry(0, "RECOVERY", 65536, "recovery.img")
        + entry(1, "BOOT", BOOT_STD, "boot.img")
        + entry(2, "MODEM", 131072, "modem.bin")
    )
    f2 = (
        header(3)
        + entry(0, "BOOT", F2_BOOT, "boot.img")
        + entry(1, "RECOVERY", 65536, "recovery.img")
        + entry(2, "MODEM", 131072, "modem.bin")
    )
    f3 = (
        header(3)
        + entry(0, "BOOTLOADER", 8192, "sboot.bin")
        + entry(1, "BOOT_0", 16384, "boot0.img")
        + entry(2, "BOOT", BOOT_STD, "boot.img")
    )
    f5 = (
        header(2)
        + entry(0, "RECOVERY", 65536, "recovery.img")
        + entry(1, "MODEM", 131072, "modem.bin")
    )
    return {
        "F1": (f1.encode(), 0, BOOT_STD),
        "F2": (f2.encode(), 0, F2_BOOT),
        "F3": (f3.encode(), 0, BOOT_STD),
        "F4": (f1.replace("\n", "\r\n").encode(), 0, BOOT_STD),
        "F5": (f5.encode(), 2, None),
    }


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def run_parser(path):
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(PARSER), str(path)],
                       capture_output=True, text=True, errors="replace",
                       timeout=30, cwd=str(ROOT))
    print(f"$ nice -n 10 pit-parse.py {path} -> rc={r.returncode}")
    if r.stdout.strip():
        print(r.stdout.rstrip())
    if r.stderr.strip():
        print(f"[stderr] {r.stderr.rstrip()}")
    return r


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")


def found_case(tag, r, expected):
    out = r.stdout + r.stderr
    check(f"{tag}: rc0", r.returncode == 0, f"rc={r.returncode}")
    check(f"{tag}: raw_token={expected}", f"raw_token={expected}" in out)
    check(f"{tag}: parsed_int={expected}", f"parsed_int={expected}" in out)
    check(f"{tag}: verbatim Partition Name: BOOT", "Partition Name: BOOT" in out)
    check(f"{tag}: verbatim Partition Block Count: {expected}",
          f"Partition Block Count: {expected}" in out)
    check(f"{tag}: no traceback", "Traceback" not in out)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="F1 BOOT->BOOT_0 renamed; must FAIL rc1")
    args = ap.parse_args()
    if not PARSER.is_file():
        print(f"BLOCKED: parser missing {PARSER}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    parser_before = sha(PARSER)
    fixtures = build_fixtures()
    try:
        FIX.mkdir(parents=True, exist_ok=True)
        if args.seed:
            data, _, _ = fixtures["F1"]
            text = data.decode()
            seeded = text.replace("Partition Name: BOOT\n",
                                  "Partition Name: BOOT_0\n", 1)
            check("seed: BOOT->BOOT_0 applied to F1 copy", seeded != text)
            path = FIX / "F1-seed.txt"
            path.write_bytes(seeded.encode())
            r = run_parser(path)
            out = r.stdout + r.stderr
            print(f"F1-seed expected rc0 parsed_int={BOOT_STD} | "
                  f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
            check("seed: parser finds BOOT (expected FAIL)",
                  r.returncode == 0 and f"parsed_int={BOOT_STD}" in out,
                  f"rc={r.returncode} (BOOT_0 correctly excluded)")
            check("seed: parser file untouched", sha(PARSER) == parser_before)
            print(f"RESULT {'FAIL' if FAILS else 'PASS'} (seed): "
                  f"{len(FAILS)} failure(s), {CHECKS} checks"
                  + (" - expected" if FAILS else " - UNEXPECTED"))
            return 1 if FAILS else 0

        check("PITWEB-AUDIT.md present", PITWEB.is_file())
        if PITWEB.is_file():
            a = PITWEB.read_text(errors="replace")
            for tok in ("UPSTREAM-TEMPLATE", "--- Entry #%d ---",
                        "Partition Block Count: %d", "Partition Name: %s",
                        "Partition Block Size/Offset: %d",
                        "Interface::PrintPit"):
                check(f"PITWEB audit token {tok!r}", tok in a)

        decoy_absent = {
            "F1": (65536, 131072),
            "F2": (65536, 131072),
            "F3": (8192, 16384),
            "F4": (65536, 131072),
        }
        for tag in ("F1", "F2", "F3", "F4", "F5"):
            data, exp_rc, exp_val = fixtures[tag]
            path = FIX / f"{tag}.txt"
            path.write_bytes(data)
            r = run_parser(path)
            if exp_rc == 0:
                print(f"{tag} expected rc0 parsed_int={exp_val} | "
                      f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
                found_case(tag, r, exp_val)
                for decoy in decoy_absent[tag]:
                    check(f"{tag}: decoy count {decoy} absent",
                          str(decoy) not in r.stdout)
            else:
                print(f"{tag} expected rc2 BOOT-SIZE-NOT-FOUND | "
                      f"actual rc={r.returncode} stdout={r.stdout.strip()!r}")
                out = r.stdout + r.stderr
                check(f"{tag}: rc2", r.returncode == 2, f"rc={r.returncode}")
                check(f"{tag}: BOOT-SIZE-NOT-FOUND token",
                      "BOOT-SIZE-NOT-FOUND" in out)
                check(f"{tag}: no traceback", "Traceback" not in out)

        check("parser file untouched", sha(PARSER) == parser_before)
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: "
              f"{len(FAILS)} failure(s), {CHECKS} checks")
        return 0 if not FAILS else 1
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
