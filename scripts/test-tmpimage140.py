#!/usr/bin/env python3
"""TMPIMAGE140 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE140-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage140")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618391",
    "NONZERO_TOTAL_BYTES_DU 1366765415",
    "ALL_PHASE_DU_TOTAL 1367088246",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7618391-7730545=-112154",
    "1366765415-1366877569=-112154",
    "1367088246-1367200400=-112154",
    "28-29=-1",
    "5-7=-2",
    "23-22=1",
    "2747+53896+58762=115405",
    "3251-115405=-112154",
    "7730545-115405=7615140",
    "7615140+3251=7618391",
    "1366877569-115405=1366762164",
    "1366762164+3251=1366765415",
    "1367200400-115405=1367084995",
    "1367084995+3251=1367088246",
    "3251+11997+1668659+117808+5816676=7618391",
    "3251+430722241+929689528+117808+6232587=1366765415",
    "1366765415+322831=1367088246",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7992934400-8008417280=-15482880",
    "7992934400-8010579968=-17645568",
    "7992934400-8018886656=-25952256",
    "7992934400-8017780736=-24846336",
    "7992934400-8023052288=-30117888",
    "7992934400-8030666752=-37732352",
    "7992934400-8034557952=-41623552",
    "7992934400-8042741760=-49807360",
    "7992934400-8050077696=-57143296",
    "7992934400-8066498560=-73564160",
    "7992934400",
    "8008417280",
    "8010579968",
    "8018886656",
    "8017780736",
    "8023052288",
    "8030666752",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 7992934400",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "115405",
    "3251",
    "-112154",
    "-15482880",
    "-17645568",
    "-25952256",
    "-24846336",
    "-30117888",
    "-37732352",
    "-41623552",
    "-49807360",
    "-57143296",
    "-73564160",
    "10.848",
    "10.724",
    "8.613",
    "11.470",
    "2026-12-12T06:33:38+02:00",
    "2026-12-11T06:33:38+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.883",
    "15.387",
    "13.887",
    "13.908",
    "15.412",
    "13.912",
    "13.941",
    "15.445",
    "13.945",
    "13.976",
    "15.481",
    "13.980",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS137-AUDIT.md",
    "TMPIMAGE139-AUDIT.md",
    "tmp/phase-status115",
    "tmp/phase-release115",
    "tmp/phase-hangsynth107",
    "tmp/phase-health142",
    "tmp/phase-assets137",
    "tmp/phase-phoneready23",
    "tmp/phase-push206",
    "tmp/phase-push207",
    "tmp/phase-tmpimage140",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets136",
    "tmp/phase-hangsynth106",
    "tmp/phase-health143",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 28(?!\d)",
    r"1366644356(?!\d)",
]

def check(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    fails = [t for t in TOKENS if t not in text]
    for pat in REGEX_TOKENS:
        if not re.search(pat, text):
            fails.append(pat)
    return list(dict.fromkeys(fails))

def live_fails():
    fails = []
    xbl = os.path.join(ROOT, "tmp", "stockxbl", "xbl.elf")
    if not os.path.isfile(xbl):
        fails.append("tmp/stockxbl/xbl.elf missing")
    elif os.path.getsize(xbl) != 4194304:
        fails.append("tmp/stockxbl/xbl.elf size != 4194304")
    return fails

def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read().replace(SIZE_TOKEN, SIZE_FLIPPED)
        open(seed, "w", encoding="utf-8").write(text)
        fails = check(seed)
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
        # ponytail: seed self-clean must not remove census scratch still needed pre-cleanup; rmdir only if empty (fails silently if census.py remains)
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
