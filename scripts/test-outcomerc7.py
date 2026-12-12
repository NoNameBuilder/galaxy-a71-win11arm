#!/usr/bin/env python3
"""test-outcomerc7.py — stdlib harness for OUTCOMERC7-AUDIT.md.

Asserts OUTCOMERC7-AUDIT.md tokens (OUTCOME-CURRENT verdict, 67108864,
BOOT-SIZE-NOT-FOUND, boot12-fd12 token, boot12-fd12 sha-short token
5b82dc20…ae5db15, full fd12 sha, DECISION-ROWS: 27,
PRESENT (landed, 48 lines), SPEC-CURRENT) plus live checks:
OUTCOME-AUDIT.md DECISION-ROWS == R01-R27 sequential count == 27,
AM 8 / NF 6, 37-lines absent, 67108864 absent (web-only, correctly
absent), §2 boot12-fd12 row (1564672 + full sha + Stage 3 gate
wording), PHOTO-INTAKE.md == 48 lines, FD12BUILD token.
--seed: copies OUTCOMERC7-AUDIT.md to tmp/phase-outcomerc7/, flips
OUTCOME-CURRENT -> OUTCOME-STALE in copy, validates copy -> FAIL rc1
expected; production audit untouched; scratch self-cleaned every exit.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-outcomerc7"
AUDIT_PATH = ROOT / "OUTCOMERC7-AUDIT.md"
OUTCOME_PATH = ROOT / "OUTCOME-AUDIT.md"
PHOTO_PATH = ROOT / "PHOTO-INTAKE.md"
FD12BUILD_PATH = ROOT / "FD12BUILD-AUDIT.md"
FD12_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
FD12_SHORT = "5b82dc20…ae5db15"

AUDIT_TOKENS = [
    "OUTCOME-CURRENT",
    "67108864",
    "BOOT-SIZE-NOT-FOUND",
    "boot12-fd12",
    FD12_SHORT,
    "out/Mu-a71-boot12-fd12.img",
    FD12_SHA,
    "DECISION-ROWS: 27",
    "PRESENT (landed, 48 lines)",
    "SPEC-CURRENT",
    "cfdbd53",
    "cfdbd53255a7923924e467483b7e52ccb9d1950f",
    "36cbb96",
    "36cbb9636f2256aaafe85f37249f2a323549e95e",
    "9c3d5ff",
    "9c3d5ffa410b84f2a90885fe2502bff4c666758b",
    "093a3ae",
    "093a3aec29c966d0f660da13fcca2df228e27078",
    "1564672",
    "Stage 3 late flash candidate, device-gated; pit gate still required",
    "tmp/phase-outcomerc7/",
    "test-outcomerc7",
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
    rows = re.findall(r"\| (R\d\d) \|", out)
    check(m is not None and int(m.group(1)) == 27, "live DECISION-ROWS: 27 token")
    check(rows == [f"R{i:02d}" for i in range(1, 28)],
          f"live R01-R27 intact sequential count {len(rows)}")
    check(len(re.findall(r"\| AM\d \|", out)) == 8, "live AM rows == 8")
    check(len(re.findall(r"\| NF\d \|", out)) == 6, "live NF rows == 6")
    check("PRESENT (landed, 48 lines)" in out, "live OUTCOME §0 48-line token")
    check("37 lines" not in out, "live OUTCOME stale 37-lines token absent")
    check(FD12_SHORT in out, "live OUTCOME R27 sha-short token 5b82dc20…ae5db15")
    check("boot12-fd12" in out, "live OUTCOME boot12-fd12 token")
    sec2 = f"`out/Mu-a71-boot12-fd12.img` | 1564672 | `{FD12_SHA}`"
    check(sec2 in out, "live OUTCOME §2 boot12-fd12 row sha+size")
    check("Stage 3 late flash candidate, device-gated; pit gate still required" in out,
          "live OUTCOME §2 boot12-fd12 gate wording")
    check("67108864" not in out, "live OUTCOME 67108864 absent (web-only, correctly absent)")
    pho = PHOTO_PATH.read_text(errors="replace")
    check(len(pho.splitlines()) == 48, f"live PHOTO lines ==48 (got {len(pho.splitlines())})")
    fd12 = FD12BUILD_PATH.read_text(errors="replace")
    check(FD12_SHA in fd12 and "1564672" in fd12,
          "live FD12BUILD boot12-fd12 sha+1564672 token present")


def cleanup():
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)


def main():
    seed = "--seed" in sys.argv[1:]
    needed = [AUDIT_PATH, OUTCOME_PATH, PHOTO_PATH, FD12BUILD_PATH]
    if not all(p.exists() for p in needed):
        print(f"BLOCKED missing inputs: {[str(p) for p in needed if not p.exists()]}")
        cleanup()
        return 2
    try:
        audit_text = AUDIT_PATH.read_text(errors="replace")
        if seed:
            if "OUTCOME-CURRENT" not in audit_text:
                print("FAIL seed token OUTCOME-CURRENT not in OUTCOMERC7-AUDIT")
                return 1
            before = hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest()
            SCRATCH.mkdir(parents=True, exist_ok=True)
            copy_path = SCRATCH / "OUTCOMERC7-AUDIT.md"
            flipped = audit_text.replace("OUTCOME-CURRENT", "OUTCOME-STALE")
            copy_path.write_text(flipped)
            print(f"seed: flipped OUTCOME-CURRENT -> OUTCOME-STALE in {copy_path.relative_to(ROOT)}")
            validate_audit(flipped, prefix="seed ")
            check(hashlib.sha256(AUDIT_PATH.read_bytes()).hexdigest() == before,
                  "seed production OUTCOMERC7-AUDIT untouched")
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
