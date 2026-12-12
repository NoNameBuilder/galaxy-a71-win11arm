#!/usr/bin/env python3
"""WEBSTOCK1 harness. Stdlib only, local reads only (no network, no device).

default   validate WEBSTOCK1-AUDIT.md tokens (verdict token, SM-A715F,
          exact-device source URLs/quotes), internal flipped-verdict check.
<path>    validate that audit copy instead.
--seed    copy audit to tmp/phase-webstock1/, flip verdict token, validate
          the copy -> FAIL rc1 expected; scratch copy removed.
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBSTOCK1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-webstock1"
VERDICT = "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"
FLIPPED = "WEBSTOCK1_VERDICT=PARTIAL"
NEEDLES = [
    VERDICT,
    "SM-A715F",
    "A715FXXSBDXB1",
    "https://samfrew.com/download/Galaxy__A71__/ud3y/EUR/A715FXXSBDXB1/A715FOXMBDXB1",
    "BL, AP and CP go into the slots with the same names",
    "CSC erases the phone, HOME_CSC keeps your data",
    "https://sammobile.com/samsung/galaxy-a71/firmware/SM-A715F/SMA/download/A715FXXU3ATK1/1034539",
    "Load the files in their slots: BL, AP, CP and CSC",
    "boot.img.lz4",
    "https://github.com/Benjamin-Dobell/Heimdall/issues/502",
    "You can't send the compressed file to the device",
]
FORBIDDEN = [
    FLIPPED,
    "WEBSTOCK1_VERDICT=NO-EVIDENCE",
]


def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    for n in FORBIDDEN:
        if n in text:
            fails.append(f"forbidden token present: {n[:80]}")
    if text.count(VERDICT) != 1:
        fails.append("verdict token count != 1")
    return fails


def run_validate(label, text):
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    for n in FORBIDDEN:
        print(("ok  " if n not in text else "FAIL") + f" absent {n[:80]}")
    print("PASS" if not fails else "FAIL " + "; ".join(fails))
    return fails


def flipped(text):
    return text.replace(VERDICT, FLIPPED)


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        try:
            text = AUDIT.read_text(errors="replace")
        except Exception as e:
            print(f"FAIL cannot read {AUDIT}: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "WEBSTOCK1-AUDIT-seed.md"
        seed.write_text(flipped(text))
        print(f"seed copy {seed} verdict flipped SLOT-ORDER-PROVEN->PARTIAL")
        try:
            fails = run_validate("seed:", seed.read_text(errors="replace"))
        finally:
            seed.unlink(missing_ok=True)
            print("ok   seed copy removed")
        return 1 if fails else 0
    path = Path(arg) if arg else AUDIT
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path}")
    fails = run_validate("audit:", text)
    if validate(flipped(text)):
        print("ok   seed: flipped verdict token rejected")
    else:
        print("FAIL seed: flipped verdict token accepted")
        fails = fails + ["seed"]
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
