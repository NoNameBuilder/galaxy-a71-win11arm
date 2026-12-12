#!/usr/bin/env python3
"""GUIDE45 harness (stdlib only, nice -n 10, <=60s).

Asserts BISECT-PROTOCOL.md GUIDE45 fold tokens: `AP-PRESENT: YES`
as written post-edit + meta AP name + 5853721210 + present-locally-now
wording, BOOT gate token preserved verbatim, stale AP-absent tokens
absent, line count 543. Plus GUIDE45-AUDIT.md tokens.

Usage: python3 scripts/test-guide45.py [--seed]
Env: GUIDE45_BISECT=<path> overrides BISECT-PROTOCOL.md path.
--seed: copy BISECT-PROTOCOL.md to tmp/phase-guide45/, flip
AP-PRESENT: YES -> AP-PRESENT: NO in copy, validate copy
-> FAIL rc1 expected; production untouched; scratch self-cleaned.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import os
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide45"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"

BISECT_TOKENS = [
    "AP-PRESENT: YES",
    AP_META,
    "5853721210",
    "is **present locally now (5853721210 B)**",
    "may not boot Android after a bisect flash",
    "unbootable-to-Android until stock BOOT is restored from the AP file",
    "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash.",
]
BISECT_ABSENT = [
    "stock AP is absent",
    AP_NONMETA,
    "present locally yet",
    "Until it arrives",
]
AUDIT_TOKENS = [
    "GUIDE45",
    "AP-PRESENT: YES",
    "5853721210",
    "543 lines kept",
    "tmp/phase-guide45/",
    "test-guide45",
    "DEVSESS3-AUDIT.md:91",
]

fails = []
passes = 0


def norm(text):
    return re.sub(r"\s+", " ", text)


def check(cond, label):
    global passes
    if cond:
        passes += 1
        print(f"PASS {label}")
    else:
        fails.append(label)
        print(f"FAIL {label}")


def validate_bisect(text, prefix=""):
    n = norm(text)
    for tok in BISECT_TOKENS:
        check(tok in n, f"{prefix}BISECT token: {tok[:60]}")
    for tok in BISECT_ABSENT:
        check(tok not in n, f"{prefix}BISECT stale absent: {tok[:60]}")
    nlines = len(text.splitlines())
    check(nlines == 543, f"{prefix}lines ==543 unchanged (got {nlines})")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    bisect_env = os.environ.get("GUIDE45_BISECT")
    bisect_path = pathlib.Path(bisect_env) if bisect_env else ROOT / "BISECT-PROTOCOL.md"
    if not bisect_path.is_absolute():
        bisect_path = (ROOT / bisect_path).resolve()
    audit_path = ROOT / "GUIDE45-AUDIT.md"
    if not bisect_path.exists() or not audit_path.exists():
        print(f"BLOCKED bisect/audit absent: bisect={bisect_path} audit={audit_path}")
        return 2
    try:
        text = bisect_path.read_text(errors="replace")
        if seed:
            if "AP-PRESENT: YES" not in norm(text):
                print("FAIL seed token AP-PRESENT: YES not in BISECT-PROTOCOL")
                return 1
            before = hashlib.sha256(bisect_path.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "BISECT-PROTOCOL.md"
            flipped = text.replace("AP-PRESENT: YES", "AP-PRESENT: NO")
            copy_path.write_text(flipped)
            print(f"seed: flipped AP-PRESENT: YES -> AP-PRESENT: NO in {copy_path.relative_to(ROOT)}")
            validate_bisect(flipped, prefix="seed ")
            check(hashlib.sha256(bisect_path.read_bytes()).hexdigest() == before,
                  "seed production BISECT-PROTOCOL untouched")
        else:
            validate_bisect(text)
            audit = norm(audit_path.read_text(errors="replace"))
            for tok in AUDIT_TOKENS:
                check(tok in audit, f"audit token: {tok[:60]}")
    finally:
        cleanup()
    print(f"RESULT passes={passes} fails={len(fails)} scratch_absent={not SCRATCH.exists()}")
    if fails:
        print("OVERALL FAIL")
        return 1
    print("OVERALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
