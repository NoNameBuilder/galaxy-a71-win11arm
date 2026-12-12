#!/usr/bin/env python3
"""test-outcome2.py — stdlib harness for OUTCOME2-AUDIT.md.

Asserts OUTCOME2-AUDIT.md tokens (OUTCOME-STALE verdict, 67108864,
BOOT-SIZE-NOT-FOUND, R27 token 5b82dc20…ae5db15 as in OUTCOME-AUDIT.md,
boot12-fd12 full sha, DECISION-ROWS: 27, BISECT gate verbatim,
AP-PRESENT: YES / 5853721210 GUIDE45 form, SPEC-CURRENT) plus live
checks: OUTCOME-AUDIT.md R-row count == DECISION-ROWS token == 27,
BISECT-PROTOCOL.md gate/AP/fd12 tokens + 543 lines, PHOTO-INTAKE.md
48 lines + r09rev §5 token.
--seed: copies OUTCOME2-AUDIT.md to tmp/phase-outcome2/, flips
67108864 -> 67108865 in copy, validates copy -> FAIL rc1 expected;
production audit untouched; scratch self-cleaned every exit.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-outcome2"
AUDIT_PATH = ROOT / "OUTCOME2-AUDIT.md"
OUTCOME_PATH = ROOT / "OUTCOME-AUDIT.md"
BISECT_PATH = ROOT / "BISECT-PROTOCOL.md"
PHOTO_PATH = ROOT / "PHOTO-INTAKE.md"
GATE = "Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
FD12_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"

AUDIT_TOKENS = [
    "OUTCOME-STALE",
    "67108864",
    "BOOT-SIZE-NOT-FOUND",
    "5b82dc20…ae5db15",
    "out/Mu-a71-boot12-fd12.img",
    FD12_SHA,
    "DECISION-ROWS: 27",
    GATE,
    "AP-PRESENT: YES",
    "5853721210",
    "SPEC-CURRENT",
    "present locally now (5853721210 B)",
    "flash-gated-on-B1-photo-sequence",
    "sequence R08→R11→R09",
    "tmp/phase-outcome2/",
    "test-outcome2",
]

fails = []
passes = 0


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


def validate_live():
    out = OUTCOME_PATH.read_text(errors="replace")
    m = re.search(r"DECISION-ROWS: (\d+)", out)
    n = len(re.findall(r"\| R\d\d \|", out))
    check(m is not None and int(m.group(1)) == 27 and n == 27,
          f"live OUTCOME rows {n} == DECISION-ROWS token == 27")
    check(len(re.findall(r"\| AM\d \|", out)) == 8, "live AM rows == 8")
    check(len(re.findall(r"\| NF\d \|", out)) == 6, "live NF rows == 6")
    check("5b82dc20…ae5db15" in out, "live OUTCOME R27 token present")
    check("67108864" not in out, "live OUTCOME 67108864 absent (web candidate, not GO)")
    bis = BISECT_PATH.read_text(errors="replace")
    check(GATE in bis, "live BISECT gate verbatim")
    check("AP-PRESENT: YES" in bis, "live BISECT AP-PRESENT: YES (GUIDE45)")
    check(FD12_SHA in bis, "live BISECT fd12 sha present")
    check("present locally yet" not in bis, "live BISECT stale AP-absent absent")
    check(len(bis.splitlines()) == 543, f"live BISECT lines ==543 (got {len(bis.splitlines())})")
    pho = PHOTO_PATH.read_text(errors="replace")
    check(len(pho.splitlines()) == 48, f"live PHOTO lines ==48 (got {len(pho.splitlines())})")
    check("out/Mu-a71-boot-r09rev.img" in pho, "live PHOTO §5 r09rev token present")
    check("boot12-fd12" not in pho, "live PHOTO boot12-fd12 absent (MISSING-field)")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    needed = [AUDIT_PATH, OUTCOME_PATH, BISECT_PATH, PHOTO_PATH]
    if not all(p.exists() for p in needed):
        print(f"BLOCKED missing inputs: {[str(p) for p in needed if not p.exists()]}")
        return 2
    try:
        audit_text = AUDIT_PATH.read_text(errors="replace")
        if seed:
            if "67108864" not in audit_text:
                print("FAIL seed token 67108864 not in OUTCOME2-AUDIT")
                return 1
            before = hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "OUTCOME2-AUDIT.md"
            flipped = audit_text.replace("67108864", "67108865")
            copy_path.write_text(flipped)
            print(f"seed: flipped 67108864 -> 67108865 in {copy_path.relative_to(ROOT)}")
            validate_audit(flipped, prefix="seed ")
            check(hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest() == before,
                  "seed production OUTCOME2-AUDIT untouched")
        else:
            validate_audit(audit_text)
            validate_live()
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
