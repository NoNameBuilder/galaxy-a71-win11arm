#!/usr/bin/env python3
"""test-webhakios4.py — stdlib harness for WEBHAKIOS4-AUDIT.md.

Asserts each of 8 fetched sha prefixes present, plus full shas, subjects,
fetch URLs, files, hunt tokens, verdicts, union total. --seed flips
fetched-count token in tmp copy (must FAIL rc1); production untouched.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBHAKIOS4-AUDIT.md"
TMP = ROOT / "tmp" / "phase-webhakios4"

SHA_PREFIXES = ["d6da981", "a7d3482", "cc2e937", "2b7068f", "e430aa8", "5daff9f", "12557df", "939ab6b"]
UNFETCHED = ["9e2e6e7", "e22ae98", "a0caa28", "b73a0e7", "b332bc9"]
EXCLUDED = ["ec42a8f", "8482d62", "5df496b", "45887cd", "789276b", "b401f96", "1a4556f"]

TOKENS = SHA_PREFIXES + UNFETCHED + EXCLUDED + [
    "d6da981450dccea1a622bbfcd61530d196c70ab4",
    "a7d3482324604184b83beaeb44cd604567712c79",
    "cc2e937a0766aa1b39fedf7c8de55c7a2f836b30",
    "2b7068fedf553101f04252dc958198ae0808d2c9",
    "e430aa8f6a6c9b62fb7c6e2f6b5b586be0ebbbb7",
    "5daff9fc88eeff45b5f646d041982bbfbff2bd76",
    "12557dfc8452c71511c4ac1e10b51acfd905e60e",
    "939ab6b167166c473c7f20f3d116c0105db339d1",
    "ec42a8faaf563170256cc8602b7c45c55a732b9f",
    "8482d627a4440f62afd2683d365fb0667399f5b2",
    "5df496bc1f4fadaf14f849c4452e3e63a375b216",
    "45887cd2ed35516d122629a42cff92d28a9bf417",
    "789276b1bf0cea41d823e98d786b792c00e1ea42",
    "b401f961cc05537454c7f3ad3846ee5957c3b83c",
    "1a4556f4ae5a67000efa880b0f9551868147dc49",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/d6da981",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/a7d3482",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/cc2e937",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/2b7068f",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/e430aa8",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/5daff9f",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/12557df",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/939ab6b",
    "workbench: sync stale loader test fixes (tz sign, %u)",
    "docs mirror: sync boot-args.md (322 args)",
    "docs: bringup.md second refresh (WiFi schema live, DCS/clocks-off, test fixes)",
    "test mirror: fixture refresh (sec_ts stub, mkboot, porting)",
    "sec_ts mirror: touch_irq bootarg route select",
    "wifi3990 hyp mirror: SMC extra-buffer layout fix",
    "sec_ts mirror: irq_initialized publish-last race fix",
    "docs: bringup.md fifth refresh (panel/touch-irq/wifi3990, race fix)",
    "workbench/loader_test.c",
    "workbench/loader_window_test.c",
    "Documentation/boot-args.md",
    "a71/docs/bringup.md",
    "workbench/drivers_list_test.c",
    "workbench/mkboot_test.py",
    "workbench/porting_test.sh",
    "drivers/board/sec_ts.c",
    "workbench/touch_sec_ts_test.c",
    "drivers/board/scm.h",
    "drivers/board/wifi3990_platform.c",
    "workbench/wifi3990_platform_test.c",
    "Devices touch test 28 PASS.",
    "VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-8",
    "VERDICT-BODY-Windows: ABSENT-IN-FETCHED-8-BODIES",
    "VERDICT-BODY-memmap: ABSENT-IN-FETCHED-8-BODIES",
    "VERDICT-BODY-Heap: ABSENT-IN-FETCHED-8-BODIES",
    "VERDICT-BODY-GCD: ABSENT-IN-FETCHED-8-BODIES",
    "VERDICT-BODY-DxeCore: ABSENT-IN-FETCHED-8-BODIES",
    "FETCHED-8-OF-UNION-20",
    "UNION-TOTAL-20",
    "UNION-20",
    "UNFETCHED-5-OF-UNION-20",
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
        seed = TMP / "seed-WEBHAKIOS4-AUDIT.md"
        seeded = text.replace("FETCHED-8-OF-UNION-20", "FETCHED-9-OF-UNION-20")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped fetched-count token in {seed} (flipped={flipped})")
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
