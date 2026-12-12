#!/usr/bin/env python3
"""WEBSTOCK2 harness. Stdlib only, local reads only (no network, no device).

default   validate WEBSTOCK2-AUDIT.md tokens (verdict-as-found token,
          A715FXXSBDXB1 token, exact CP/CSC filenames, source URLs),
          internal flipped-verdict check.
<path>    validate that audit copy instead.
--seed    copy audit to tmp/phase-webstock2/, flip verdict token, validate
          the copy -> FAIL rc1 expected; scratch copy removed.
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBSTOCK2-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-webstock2"
VERDICT = "WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"
FLIPPED = "WEBSTOCK2_VERDICT=PARTIAL"
NEEDLES = [
    VERDICT,
    "A715FXXSBDXB1",
    "SM-A715F",
    "A715FOXMBDXB1",
    "https://samfrew.com/download/Galaxy__A71__/ud3y/EUR/A715FXXSBDXB1/A715FOXMBDXB1",
    "https://samfrew.com/files/z4d89aaee95c3/SM-A715F_4_20240304180150_8mip6zo96n_fac.zip",
    "https://samfw.com/firmware/SM-A715F/AUT/A715FXXSBDXB1",
    "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
    "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip",
    "39.84 MB",
    "VERSION-MISMATCH",
]
FORBIDDEN = [
    FLIPPED,
    "WEBSTOCK2_VERDICT=NO-EVIDENCE",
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
        seed = SCRATCH / "WEBSTOCK2-AUDIT-seed.md"
        seed.write_text(flipped(text))
        print(f"seed copy {seed} verdict flipped SUPPLY-SOURCE-FOUND->PARTIAL")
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
