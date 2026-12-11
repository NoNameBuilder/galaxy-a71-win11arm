#!/usr/bin/env python3
"""test-release2.py — stdlib harness for RELEASE2-AUDIT.md (G1-G7 recheck).

Asserts: GATE-CRITERIA count vs G1-G7 rows sequential + verdicts all
BLOCKED, summary token PASS: 0 BLOCKED: 7 matches row count, tokens
(v0.1.0-alpha, e5b8ea1, bisect sha prefix c4ff708b cited from ASSETS3,
FEED_ABSENT/FETCH_ATTEMPT=0 feed tokens, AP size 5853721210), live
listdir checks only (bisect present 1517568 B, r09rev/boot12-fd12
absent, 13 out/*.img — names/sizes only, no re-hash).
--seed flips BLOCKED count token in a tmp copy (must FAIL rc1);
production audit untouched.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE2-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release2"

TOKENS = [
    "v0.1.0-alpha",
    "e5b8ea1",
    "GATE-CRITERIA: 7",
    "PASS: 0 BLOCKED: 7",
    "BLOCKED: 7",
    "c4ff708b",
    "1517568",
    "mu_basecore-8f10084c",
    "FEED_ABSENT",
    "FETCH_ATTEMPT=0",
    "STOP-NEGATIVE-NO-A71-DEVICE-TOKEN-FETCH-NOT-ATTEMPTED",
    "5853721210",
    "e965bdc6",
    "MemoryBaseAddress",
    "117/187",
    "STOCKAP-AUDIT.md",
    "scripts/fd-build-windows11.sh",
]

def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    rows = []
    for line in text.splitlines():
        m = re.match(r"\| (G\d+) \|", line)
        if m:
            rows.append((m.group(1), line))
    m = re.search(r"GATE-CRITERIA: (\d+)", text)
    req(m is not None, f"{label}: GATE-CRITERIA token present")
    if m:
        req(len(rows) == int(m.group(1)),
            f"{label}: criteria rows {len(rows)} == token {m.group(1)}")
    expect_ids = [f"G{i}" for i in range(1, 8)]
    req([r[0] for r in rows] == expect_ids,
        f"{label}: criteria ids sequential {expect_ids}")
    blocked = sum(1 for _, line in rows if "| BLOCKED |" in line)
    passed = sum(1 for _, line in rows if "| PASS |" in line)
    req(blocked == 7 and passed == 0,
        f"{label}: row verdicts PASS={passed} BLOCKED={blocked} expected 0/7")
    sm = re.search(r"PASS: (\d+) BLOCKED: (\d+)", text)
    req(sm is not None and int(sm.group(1)) == passed and int(sm.group(2)) == blocked,
        f"{label}: summary token matches row counts PASS={passed} BLOCKED={blocked}")
    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok[:60]!r} present")
    # live listdir only (no re-hash; bisect sha owned by ASSETS3 cite)
    bisect = ROOT / "out/Mu-a71-boot-bisect.img"
    req(bisect.is_file() and bisect.stat().st_size == 1517568,
        f"{label}: live bisect img present 1517568 B")
    req(not (ROOT / "out/Mu-a71-boot-r09rev.img").exists(),
        f"{label}: live r09rev ABSENT")
    req(not (ROOT / "out/Mu-a71-boot12-fd12.img").exists(),
        f"{label}: live boot12-fd12 ABSENT")
    imgs = list((ROOT / "out").glob("*.img"))
    req(len(imgs) == 13, f"{label}: live out/*.img count {len(imgs)} == 13")
    return fails

def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-RELEASE2-AUDIT.md"
        seeded = text.replace("BLOCKED: 7", "BLOCKED: 6", 1)
        seed.write_text(seeded)
        print(f"seed: flipped BLOCKED count token in {seed}")
        fails = check(seed.read_text(), "seed")
        try:
            seed.unlink()
        except OSError:
            pass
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
