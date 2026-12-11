#!/usr/bin/env python3
"""test-webhakios3.py — stdlib harness for WEBHAKIOS3-AUDIT.md.

Asserts each of 7 sha prefixes present, plus full shas, subjects,
fetch URLs, file counts, hunt tokens, verdicts. --seed flips one
sha prefix in tmp copy (must FAIL rc1); production untouched.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBHAKIOS3-AUDIT.md"
TMP = ROOT / "tmp" / "phase-webhakios3"

SHA_PREFIXES = ["ec42a8f", "8482d62", "5df496b", "45887cd", "789276b", "b401f96", "1a4556f"]

TOKENS = SHA_PREFIXES + [
    "ec42a8faaf563170256cc8602b7c45c55a732b9f",
    "8482d627a4440f62afd2683d365fb0667399f5b2",
    "5df496bc1f4fadaf14f849c4452e3e63a375b216",
    "45887cd2ed35516d122629a42cff92d28a9bf417",
    "789276b1bf0cea41d823e98d786b792c00e1ea42",
    "b401f961cc05537454c7f3ad3846ee5957c3b83c",
    "1a4556f4ae5a67000efa880b0f9551868147dc49",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/ec42a8f",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/8482d62",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/5df496b",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/45887cd",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/789276b",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/b401f96",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/1a4556f",
    "a71: ramdisk jobs to /dev/null, drop syslogd",
    "docs: consolidated A71 bring-up status",
    "a71: wifi-wcn3990 live wifi{} (radio-model 2, msa 0x97500000/0x180000)",
    "board mirror: panel-s6e3fa9 schema + a71 panel{} row",
    "loader: no second screen on device; A71 log to boot slack by default",
    "board: add fail-closed rpmh placeholder for a71 wifi",
    "board: add blob-first rpmh fallback addresses for a71 wifi",
    "a71/scripts/mk-ramdisk-userdata.py",
    "a71/docs/bringup.md",
    "a71/board.dts",
    "a71/soc.dtsi",
    "arch/arm64/boot/src/logstore.c",
    "drivers/board/regulator.c",
    "VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-7",
    "VERDICT-BODY-Windows: ABSENT-IN-FETCHED-7-BODIES",
    "VERDICT-BODY-Darwin: FOUND-1-CASE-INSENSITIVE-IN-FETCHED-7",
    "VERDICT-BODY-XNU: ABSENT-IN-FETCHED-7-BODIES",
    "VERDICT-BODY-heap: ABSENT-IN-FETCHED-7-BODIES",
    "VERDICT-BODY-GCD: ABSENT-IN-FETCHED-7-BODIES",
    "FETCHED-7-OF-7",
    "DARWIN_JOBS",
]

def check(text, label):
    fails = []
    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)
    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:70]!r} present")
    return fails

def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-WEBHAKIOS3-AUDIT.md"
        seeded = text.replace("ec42a8f", "ec42a8X")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped sha prefix in {seed} (flipped={flipped})")
        fails = check(seed.read_text(), "seed")
        if fails:
            print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
            return 1
        print("RESULT PASS (seed UNEXPECTED)")
        return 0
    fails = check(text, "audit")
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
