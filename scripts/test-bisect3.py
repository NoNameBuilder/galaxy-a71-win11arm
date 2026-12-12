#!/usr/bin/env python3
"""BISECT3 harness (stdlib only, nice -n 10, <=60s).

Asserts BISECT3-AUDIT.md tokens (incl. AP-PRESENT: YES, 67108864,
SPEC-CURRENT, BISECT-PROTOCOL.md sha256) and live BISECT-PROTOCOL.md
tokens post GUIDE45 fold (AP-PRESENT: YES, meta AP name, 5853721210,
BOOT gate line verbatim, 543 lines, stale AP-absent tokens absent,
Stage 1 print-pit/pit-parse + bisect flash literals).

Usage: python3 scripts/test-bisect3.py [--seed]
--seed: copy BISECT3-AUDIT.md to tmp/phase-bisect3/, flip
AP-PRESENT: YES -> AP-PRESENT: NO in copy, validate copy
-> FAIL rc1 expected; production audit untouched; scratch self-cleaned.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-bisect3"
AUDIT_PATH = ROOT / "BISECT3-AUDIT.md"
BISECT_PATH = ROOT / "BISECT-PROTOCOL.md"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_NONMETA = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
GATE = "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."

AUDIT_TOKENS = [
    "BISECT3-AUDIT",
    "SPEC-CURRENT",
    "AP-PRESENT: YES",
    "67108864",
    "5853721210",
    AP_META,
    "6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585",
    "543 lines",
    GATE,
    "present locally yet",
    "STILL LIVE in `BISECT-PROTOCOL.md` Safety",
    "RESULT passes=53 fails=0",
    "tmp/phase-bisect3/",
    "test-bisect3",
    "BOOT-SIZE-NOT-FOUND",
]

BISECT_TOKENS = [
    "AP-PRESENT: YES",
    AP_META,
    "present locally now (5853721210 B)",
    "stock AP present (`AP-PRESENT: YES`)",
    GATE,
    "python3 scripts/pit-parse.py tmp/phase-flash-pit.txt",
    "heimdall flash --BOOT out/Mu-a71-boot-bisect.img",
]

BISECT_ABSENT = [
    "stock AP is absent",
    AP_NONMETA,
    "present locally yet",
    "Until it arrives",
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


def validate_audit(text, prefix=""):
    for tok in AUDIT_TOKENS:
        check(tok in text, f"{prefix}audit token: {tok[:60]}")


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
    if not AUDIT_PATH.exists() or not BISECT_PATH.exists():
        print(f"BLOCKED audit/bisect absent: audit={AUDIT_PATH} bisect={BISECT_PATH}")
        return 2
    try:
        audit_text = AUDIT_PATH.read_text(errors="replace")
        if seed:
            if "AP-PRESENT: YES" not in audit_text:
                print("FAIL seed token AP-PRESENT: YES not in BISECT3-AUDIT")
                return 1
            before = hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "BISECT3-AUDIT.md"
            flipped = audit_text.replace("AP-PRESENT: YES", "AP-PRESENT: NO")
            copy_path.write_text(flipped)
            print(f"seed: flipped AP-PRESENT: YES -> AP-PRESENT: NO in {copy_path.relative_to(ROOT)}")
            validate_audit(flipped, prefix="seed ")
            check(hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest() == before,
                  "seed production BISECT3-AUDIT untouched")
        else:
            validate_audit(audit_text)
            validate_bisect(BISECT_PATH.read_text(errors="replace"))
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
