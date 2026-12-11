#!/usr/bin/env python3
"""test-webhakios5.py — stdlib harness for WEBHAKIOS5-AUDIT.md.

Asserts each of 5 sha prefixes present, plus full shas, subjects, fetch
URLs, files, hunt tokens, verdicts, completion token 20. --seed flips
one sha prefix in tmp copy (must FAIL rc1); production untouched.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBHAKIOS5-AUDIT.md"
TMP = ROOT / "tmp" / "phase-webhakios5"

SHA_PREFIXES = ["9e2e6e7", "e22ae98", "a0caa28", "b73a0e7", "b332bc9"]
A71_7 = ["ec42a8f", "8482d62", "5df496b", "45887cd", "789276b", "b401f96", "1a4556f"]
FETCHED_8 = ["d6da981", "a7d3482", "cc2e937", "2b7068f", "e430aa8", "5daff9f", "12557df", "939ab6b"]

TOKENS = SHA_PREFIXES + A71_7 + FETCHED_8 + [
    "9e2e6e7ba3ba60aeb557409a43776ded659e33e5",
    "e22ae98022ce0354e4b7f10edace698c151648ed",
    "a0caa284b67e38088a63a9866a7a24a1dc69a87c",
    "b73a0e7e47d335c7a96cc5005b56e3f49f94a0d1",
    "b332bc92d780798186d48c242ce77a57bea05e8a",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/9e2e6e7",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/e22ae98",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/a0caa28",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/b73a0e7",
    "https://api.github.com/repos/NoNameBuilder/hakios/commits/b332bc9",
    "docs: record cand70/INHERITDIAG state, fix doc links",
    "docs: record cand71 stall, diagmirror, framefix, candidates",
    "docs: record cand76 boot result and post-firmware audits",
    "docs: record cand77 boot result and B2a gate root cause",
    "docs: record cand80v2 boot panic and timerfix-v3 pending",
    "a71/README.md",
    "a71/docs/bringup.md",
    "a71/docs/darwin-root.md",
    "a71/docs/hardware-baseline.md",
    "cand77 heimdall --BOOT exact-sha BOOTED: init PASSED, hello fresh, MIGDIAG copyin/stub3403 -304, ENTERDIAG/INHERITDIAG 0 raw, heartbeat 1, ns7 pre-spawn panic. Root cause B2a size-equality gate ipc_kmsg.c:2944 (kernel 64 vs required 52 at dcnt=1). Next cand78v2 gatefix3403 bounded+normalize. Git-heads snapshot refreshed to 027de8c3/b401f961 at apply per docs77 report.",
    "VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-7",
    "VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-8",
    "VERDICT-MEMMAP-TOUCH: NONE-IN-FETCHED-5",
    "VERDICT-BODY-Windows: ABSENT-IN-FETCHED-5-BODIES",
    "VERDICT-BODY-memmap: ABSENT-IN-FETCHED-5-BODIES",
    "VERDICT-BODY-Heap: ABSENT-IN-FETCHED-5-BODIES",
    "VERDICT-BODY-GCD: ABSENT-IN-FETCHED-5-BODIES",
    "VERDICT-BODY-DxeCore: ABSENT-IN-FETCHED-5-BODIES",
    "VERDICT-UNION-MEMMAP-TOUCH: NONE-ACROSS-20",
    "FETCHED-5-OF-UNION-20",
    "FETCHED-20-OF-20",
    "COMPLETE-20-OF-20",
    "UNION-TOTAL-20",
    "UNION-20",
    "20",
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
        seed = TMP / "seed-WEBHAKIOS5-AUDIT.md"
        seeded = text.replace("9e2e6e7", "9e2e6eX")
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
