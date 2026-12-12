#!/usr/bin/env python3
"""TMPIMAGE32 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE32-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage32")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7673591",
    "NONZERO_TOTAL_BYTES_DU 1366820615",
    "ALL_PHASE_DU_TOTAL 1367143446",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7673591-7666006=7585",
    "1366820615-1366813030=7585",
    "1367143446-1367135861=7585",
    "30-28=2",
    "8-6=2",
    "22-22=0",
    "2897+219+6640=9756",
    "9756-2171=7585",
    "1668659+11997+5816676+117808+48695+2897+219+6640=7673591",
    "929689528+430722241+6232587+117808+48695+2897+219+6640=1366820615",
    "1366820615+322831=1367143446",
    "9020645376-9029259264=-8613888",
    "9020645376-9031389184=-10743808",
    "9020645376-9030287360=-9641984",
    "9020645376-9035304960=-14659584",
    "9020645376-9031012352=-10366976",
    "9020645376-9033625600=-12980224",
    "9020645376-9041657856=-21012480",
    "9020645376-9041825792=-21180416",
    "9020645376-9059377152=-38731776",
    "9020645376",
    "9029259264",
    "9031389184",
    "9030287360",
    "9035304960",
    "9031012352",
    "9033625600",
    "9041657856",
    "9041825792",
    "9059377152",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "48695",
    "2897",
    "6640",
    "2171",
    "17018",
    "32832",
    "40773",
    "3592",
    "13485",
    "17574",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.262",
    "18.766",
    "17.266",
    "17.309",
    "18.813",
    "17.313",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-hangsynth38",
    "tmp/phase-release34",
    "tmp/phase-status43",
    "tmp/phase-assets42",
    "tmp/phase-push127",
    "tmp/phase-outcome2",
    "tmp/phase-tmpimage32",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage31",
    "tmp/phase-assets43",
    "tmp/phase-push128",
    "tmp/phase-status44",
    "tmp/phase-assets41",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 30(?!\d)",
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
        os.remove(seed)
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
