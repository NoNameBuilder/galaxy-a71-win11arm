#!/usr/bin/env python3
"""test-webhakios6.py — stdlib harness for WEBHAKIOS6-AUDIT.md.

Internal: asserts HEAD/count/base/subject/file/keyword/Silicium/verdict
tokens. Live: re-fetches hakios HEAD via gh api (<=30s); mismatch vs
audit HEAD token -> FAIL rc1; network/gh error -> UNVERIFIED skip,
internal consistency only. --seed flips HEAD prefix in tmp copy (FAIL rc1).
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "WEBHAKIOS6-AUDIT.md"
TMP = ROOT / "tmp" / "phase-webhakios6"
HEAD_FULL = "85f10e23b8185adf854df78f63a721a0012b6240"

TOKENS = [
    HEAD_FULL,
    "HAKIOS-HEAD-FULL-" + HEAD_FULL,
    "85f10e2",
    "HAKIOS-HEAD-85f10e2",
    "e16149a92b6a666df0356ed06bb10ea2e389a557",
    "7f8ded7158576897706146550454d9d08b5d2837",
    "NEW-COMMITS-3",
    "ENUM-PAST-e16149a-3",
    "PAST-7f8ded7-TOTAL-101",
    "API-CALLS-7-OK-8-ATTEMPTED",
    "dbdce752edacfe72dd6304ac68dd23f1bab3d696",
    "98866ceb1a42034d4f0aaa2bd1dcbdae3fd48eee",
    "[DOC] bringup status panel/wifi/DSI/cand88",
    "[DOC] bringup cand88 landed update",
    "[DOC] bringup queue-closed cand89 gates-ready update",
    "a71/docs/bringup.md",
    "Project-Silicium/Mu-Silicium",
    "08427148f2f344615b0106922aefdfaea6f1269c",
    "0842714",
    "nabu: Increase Initial Memory Size",
    "VERDICT-UNION-MEMMAP-TOUCH: NONE-ACROSS-20",
    "ENUM-FOUND-98",
    "NO-NEW-LEAD",
    "LEAD-COMMITS-0",
    "VERDICT: NO-NEW-LEAD",
]


def check(text, label):
    fails = []
    for tok in TOKENS:
        ok = tok in text
        print(f"{'ok  ' if ok else 'FAIL'}  {label}: token {tok[:70]!r} present")
        if not ok:
            fails.append(tok)
    return fails


def live_head():
    try:
        r = subprocess.run(
            ["gh", "api", "repos/NoNameBuilder/hakios/commits?per_page=1",
             "--jq", ".[0].sha"],
            capture_output=True, text=True, timeout=30,
        )
    except Exception as e:  # network/timeout -> UNVERIFIED skip
        print(f"live: UNVERIFIED ({e}) — internal consistency only")
        return None
    sha = r.stdout.strip()
    if r.returncode != 0 or len(sha) != 40:
        print(f"live: UNVERIFIED (rc={r.returncode} {r.stderr.strip()[:120]}) — internal consistency only")
        return None
    return sha


def main():
    text = AUDIT.read_text()
    target, label = text, "audit"
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-WEBHAKIOS6-AUDIT.md"
        seed.write_text(text.replace("85f10e2", "85f10eX"))
        print(f"seed: flipped HEAD prefix in {seed}")
        target, label = seed.read_text(), "seed"
    fails = check(target, label)
    live = live_head()
    if live is not None:
        ok = HEAD_FULL in target and live == HEAD_FULL
        print(f"{'ok  ' if ok else 'FAIL'}  live: HEAD {live[:7]} == audit {HEAD_FULL[:7]}")
        if not ok:
            fails.append("live-head-mismatch")
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
