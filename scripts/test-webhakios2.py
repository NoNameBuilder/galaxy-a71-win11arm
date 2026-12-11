#!/usr/bin/env python3
"""test-webhakios2.py — stdlib harness for WEBHAKIOS2-AUDIT.md.

Asserts: enumeration count token ENUM-FOUND-98 as found, e16149a head
token, fetch URLs, range shas, all 20 matching subjects verbatim,
Status.md tokens, per-token verdicts. --seed flips count token
in a tmp copy (must FAIL rc1); production untouched.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBHAKIOS2-AUDIT.md"
TMP = ROOT / "tmp" / "phase-webhakios2"

TOKENS = [
    "ENUM-FOUND-98",
    "e16149a",
    "e16149a92b6a666df0356ed06bb10ea2e389a557",
    "7f8ded7158576897706146550454d9d08b5d2837",
    "7f8ded7...e16149a",
    "https://api.github.com/repos/NoNameBuilder/hakios/compare/7f8ded7...HEAD",
    "https://raw.githubusercontent.com/Project-Silicium/Mu-Silicium/main/Status.md",
    "ahead_by: 98",
    "total_commits: 98",
    "Non-matching (primary literal tokens): 91 of 98",
    "Non-matching (split union): 78 of 98",
    "STATUS-A71: ABSENT-IN-FETCHED-STATUS",
    "Snapdragon 730/730G/732G Devices",
    "VERDICT-DxeCore: ABSENT-IN-ENUMERATED-98",
    "VERDICT-GCD: ABSENT-IN-ENUMERATED-98",
    "VERDICT-MemoryMap: ABSENT-IN-ENUMERATED-98",
    "VERDICT-Heap: ABSENT-IN-ENUMERATED-98",
    "VERDICT-memmap: ABSENT-IN-ENUMERATED-98",
    "VERDICT-Windows: ABSENT-IN-ENUMERATED-98",
    "VERDICT-A71: FOUND-7-IN-ENUMERATED-98",
    "VERDICT-hang: ABSENT-IN-ENUMERATED-98",
    "VERDICT-assert: ABSENT-IN-ENUMERATED-98",
    "VERDICT-fix-boot: ABSENT-LITERAL-IN-ENUMERATED-98",
    "VERDICT-fix: FOUND-9-SUBSTRING-IN-ENUMERATED-98",
    "VERDICT-boot: FOUND-7-IN-ENUMERATED-98",
    # 20 matching subjects verbatim (primary A71 + split fix/boot union)
    "a71: ramdisk jobs to /dev/null, drop syslogd",
    "docs: consolidated A71 bring-up status",
    "workbench: sync stale loader test fixes (tz sign, %u)",
    "a71: wifi-wcn3990 live wifi{} (radio-model 2, msa 0x97500000/0x180000)",
    "docs mirror: sync boot-args.md (322 args)",
    "docs: bringup.md second refresh (WiFi schema live, DCS/clocks-off, test fixes)",
    "board mirror: panel-s6e3fa9 schema + a71 panel{} row",
    "test mirror: fixture refresh (sec_ts stub, mkboot, porting)",
    "sec_ts mirror: touch_irq bootarg route select",
    "wifi3990 hyp mirror: SMC extra-buffer layout fix",
    "sec_ts mirror: irq_initialized publish-last race fix",
    "docs: bringup.md fifth refresh (panel/touch-irq/wifi3990, race fix)",
    "loader: no second screen on device; A71 log to boot slack by default",
    "docs: record cand70/INHERITDIAG state, fix doc links",
    "docs: record cand71 stall, diagmirror, framefix, candidates",
    "docs: record cand76 boot result and post-firmware audits",
    "board: add fail-closed rpmh placeholder for a71 wifi",
    "docs: record cand77 boot result and B2a gate root cause",
    "board: add blob-first rpmh fallback addresses for a71 wifi",
    "docs: record cand80v2 boot panic and timerfix-v3 pending",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    req(text.count("VERDICT-") >= 12, f"{label}: >=12 VERDICT- lines")
    return fails


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-WEBHAKIOS2-AUDIT.md"
        seeded = text.replace("ENUM-FOUND-98", "ENUM-ABSENT-98")
        flipped = seeded != text
        seed.write_text(seeded)
        print(f"seed: flipped count token in {seed} (flipped={flipped})")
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
