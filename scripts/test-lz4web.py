#!/usr/bin/env python3
"""LZ4WEB harness. Stdlib only, local reads only (no network, no device).

default   validate LZ4WEB-AUDIT.md tokens (verdict word, upstream URLs,
          exact quotes), internal flipped-verdict seed check.
<path>    validate that audit copy instead.
--seed    copy audit to tmp/phase-lz4web/, flip verdict token, validate
          the copy -> FAIL rc1 expected; scratch copy removed.
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "LZ4WEB-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-lz4web"
NEEDLES = [
    "LZ4WEB_VERDICT=UNSUPPORTED",
    "https://github.com/Benjamin-Dobell/Heimdall/issues/502",
    "https://git.sr.ht/~grimler/Heimdall",
    "https://github.com/tiann/KernelSU/issues/1743",
    "You can't send the compressed file to the device",
    "could be automatically extracted on-the-fly by heimdall",
    "lz4 -dm *.lz4",
    "boot.img.lz4",
    "17972985",
    "odin and heimdall both support boot.img without lz4",
    "no liblz4",
]
FORBIDDEN = [
    "LZ4WEB_VERDICT=SUPPORTED",
    "LZ4WEB_VERDICT=UNKNOWN-WEB",
]


def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    for n in FORBIDDEN:
        if n in text:
            fails.append(f"forbidden token present: {n[:80]}")
    if text.count("LZ4WEB_VERDICT=UNSUPPORTED") != 1:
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
    return text.replace("LZ4WEB_VERDICT=UNSUPPORTED",
                          "LZ4WEB_VERDICT=SUPPORTED")


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        try:
            text = AUDIT.read_text(errors="replace")
        except Exception as e:
            print(f"FAIL cannot read {AUDIT}: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "LZ4WEB-AUDIT-seed.md"
        seed.write_text(flipped(text))
        print(f"seed copy {seed} verdict flipped UNSUPPORTED->SUPPORTED")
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
