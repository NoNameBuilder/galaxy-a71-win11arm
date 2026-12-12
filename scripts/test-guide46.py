#!/usr/bin/env python3
"""test-guide46.py — stdlib harness for GUIDE46 narrow OUTCOME folds.

Asserts OUTCOME-AUDIT.md tokens: 48-line PHOTO token, boot12-fd12 §2
row token (1564672 B + FD12BUILD full sha), DECISION-ROWS: 27 token
with R-row count == 27, and 67108864 absent (web-only, no dump claim).
Live check: PHOTO-INTAKE.md == 48 lines.
--seed: copies OUTCOME-AUDIT.md to tmp/phase-guide46/, flips
48 lines -> 49 lines in copy, validates copy -> FAIL rc1 expected;
production audit untouched; scratch self-cleaned every exit.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-guide46"
OUTCOME_PATH = ROOT / "OUTCOME-AUDIT.md"
PHOTO_PATH = ROOT / "PHOTO-INTAKE.md"
FD12BUILD_PATH = ROOT / "FD12BUILD-AUDIT.md"
FD12_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
TOKENS = [
    "PRESENT (landed, 48 lines)",
    "`out/Mu-a71-boot12-fd12.img` | 1564672 | `" + FD12_SHA + "`",
    "Stage 3 late flash candidate, device-gated; pit gate still required",
    "DECISION-ROWS: 27",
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


def validate_outcome(text, prefix=""):
    for tok in TOKENS:
        check(tok in text, f"{prefix}outcome token: {tok[:60]}")
    check("37 lines" not in text, f"{prefix}outcome stale 37-lines token absent")
    check("67108864" not in text, f"{prefix}outcome 67108864 absent (web-only)")
    m = re.search(r"DECISION-ROWS: (\d+)", text)
    n = len(re.findall(r"\| R\d\d \|", text))
    check(m is not None and int(m.group(1)) == 27 and n == 27,
          f"{prefix}DECISION-ROWS {m.group(1) if m else '?'} == R rows {n} == 27")


def validate_live():
    pho = PHOTO_PATH.read_text(errors="replace")
    check(len(pho.splitlines()) == 48,
          f"live PHOTO lines ==48 (got {len(pho.splitlines())})")
    fd12 = FD12BUILD_PATH.read_text(errors="replace")
    check(FD12_SHA in fd12 and "1564672" in fd12,
          "live FD12BUILD boot12-fd12 sha+1564672 token present")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    needed = [OUTCOME_PATH, PHOTO_PATH, FD12BUILD_PATH]
    if not all(p.exists() for p in needed):
        print(f"BLOCKED missing inputs: {[str(p) for p in needed if not p.exists()]}")
        return 2
    try:
        text = OUTCOME_PATH.read_text(errors="replace")
        if seed:
            if "48 lines" not in text:
                print("FAIL seed token '48 lines' not in OUTCOME-AUDIT")
                return 1
            before = hashlib.sha256(OUTCOME_PATH.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "OUTCOME-AUDIT.md"
            flipped = text.replace("48 lines", "49 lines", 1)
            copy_path.write_text(flipped)
            print(f"seed: flipped 48 lines -> 49 lines in {copy_path.relative_to(ROOT)}")
            validate_outcome(flipped, prefix="seed ")
            check(hashlib.sha256(OUTCOME_PATH.read_bytes()).hexdigest() == before,
                  "seed production OUTCOME-AUDIT untouched")
        else:
            validate_outcome(text)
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
