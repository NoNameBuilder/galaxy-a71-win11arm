#!/usr/bin/env python3
"""Stdlib harness: README2 status-refresh tokens (FD11/boot11, GCD, photo).

Asserts README.md carries the current status tokens:
- boot11 sha prefix `592331d9` (+ full sha, FD11 sha `5989059b`),
  `Mu-a71-boot11.img`, DWC3-in, NOT-a-flash-fix wording
- FD2 bisect sha prefix `c4ff708b` + `Mu-a71-boot-bisect.img`
- GCD NEGATIVE (no memmap patch justified), ASSERTSCAN 2 candidates
  (`MemoryProtectionSupport.c:529`, `Gcd.c:2791`), "Hang cause unknown"
- photo step (`photograph`, GUIDE2 pointer)
- validator merged8 exit 0 (74 pass / 0 fail), Moorea stack complete
  (`vendor/drivers` populated, 109 INFs), WinPE usable-with-manual-
  synthesis (`WINPECHK-AUDIT.md`), `WINDOWS-HOST-GUIDE.md` pointer,
  `fd-build-windows11.sh` pointer, DXE Heap regression token

--seed: writes a tmp copy of README with the boot11 sha stripped and
re-runs checks: must FAIL (exit 1). Seed subdir is removed after the run.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

BOOT11_SHA = "592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17"
FD11_SHA_PREFIX = "5989059b"
BISECT_SHA_PREFIX = "c4ff708b"

TOKENS = [
    ("boot11 sha prefix", "592331d9"),
    ("boot11 full sha", BOOT11_SHA),
    ("FD11 sha prefix", FD11_SHA_PREFIX),
    ("boot11 artifact name", "Mu-a71-boot11.img"),
    ("DWC3 in FD11", "XhciDxe"),
    ("FD11 not a flash-fix", "NOT a flash-fix"),
    ("bisect sha prefix", BISECT_SHA_PREFIX),
    ("bisect artifact name", "Mu-a71-boot-bisect.img"),
    ("GCD audit named", "GCD-AUDIT.md"),
    ("GCD negative verdict", "NEGATIVE"),
    ("no memmap patch justified", "no memmap patch justified"),
    ("hang cause unknown", "Hang cause unknown"),
    ("ASSERTSCAN audit named", "ASSERTSCAN-AUDIT.md"),
    ("candidate MemoryProtectionSupport.c:529", "MemoryProtectionSupport.c:529"),
    ("candidate Gcd.c:2791", "Gcd.c:2791"),
    ("photo step verb", "photograph"),
    ("GUIDE2 pointer", "GUIDE2"),
    ("validator merged8 exit 0", "validator on merged8 exit 0"),
    ("validator counts 74/0", "74 pass / 0 fail"),
    ("Moorea stack complete", "Moorea stack complete"),
    ("vendor/drivers populated 109 INFs", "109 INFs"),
    ("WinPE manual synthesis", "usable-with-manual-synthesis"),
    ("WinPECHK audit named", "WINPECHK-AUDIT.md"),
    ("Windows-host guide pointer", "WINDOWS-HOST-GUIDE.md"),
    ("windows11 build script pointer", "fd-build-windows11.sh"),
    ("same-env pointer", "same config/a71.env"),
    ("downloads pointer", "downloads still needed"),
    ("DXE Heap regression token", "DXE Heap"),
]

FAILS = []


def check(label, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(label)


def run_checks(readme_path):
    global FAILS
    FAILS = []
    if not readme_path.exists():
        print(f"BLOCKED: README missing: {readme_path}")
        return 2
    text = readme_path.read_text(encoding="utf-8", errors="replace")
    norm = re.sub(r"\s+", " ", text)
    low = norm.lower()
    for label, token in TOKENS:
        check(f"README contains {label} {token!r}", token in norm or token.lower() in low,
              f"missing {token!r}")
    return 1 if FAILS else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--readme", type=pathlib.Path, default=ROOT / "README.md")
    ap.add_argument("--seed", action="store_true",
                    help="strip boot11 sha in a tmp README copy; must FAIL")
    args = ap.parse_args()

    if args.seed:
        if not args.readme.exists():
            print(f"BLOCKED: README missing: {args.readme}")
            return 2
        text = args.readme.read_text(encoding="utf-8", errors="replace")
        if BOOT11_SHA not in text:
            print("BLOCKED: seed found no boot11 sha to strip")
            return 2
        seed_dir = ROOT / "tmp" / "phase-readme2" / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        tmp = seed_dir / "README-seed.md"
        tmp.write_text(text.replace(BOOT11_SHA, ""), encoding="utf-8")
        print(f"seed: stripped boot11 sha -> {tmp}")
        try:
            rc = run_checks(tmp)
        finally:
            shutil.rmtree(seed_dir, ignore_errors=True)
            print(f"seed: cleaned {seed_dir} (in tmp scratch)")
        if rc == 0:
            print("RESULT FAIL (seed unexpectedly passed)")
            return 1
        print("RESULT FAIL (seed, expected)")
        return 1

    rc = run_checks(args.readme)
    print("RESULT PASS" if rc == 0 else "RESULT FAIL")
    return rc


if __name__ == "__main__":
    sys.exit(main())
