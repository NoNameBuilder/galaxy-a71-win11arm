#!/usr/bin/env python3
"""TMPIMAGE33 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE33-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage33")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7658536",
    "NONZERO_TOTAL_BYTES_DU 1366805560",
    "ALL_PHASE_DU_TOTAL 1367128391",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7658536-7673591=-15055",
    "1366805560-1366820615=-15055",
    "1367128391-1367143446=-15055",
    "29-30=-1",
    "7-8=-1",
    "22-22=0",
    "32448+4308=36756",
    "48695+2897+219=51811",
    "36756-51811=-15055",
    "1668659+11997+5816676+117808+32448+4308+6640=7658536",
    "929689528+430722241+6232587+117808+32448+4308+6640=1366805560",
    "1366805560+322831=1367128391",
    "9017929728-9020645376=-2715648",
    "9017929728-9020731392=-2801664",
    "9017929728-9020936192=-3006464",
    "9017929728-9029259264=-11329536",
    "9017929728-9031389184=-13459456",
    "9017929728-9030287360=-12357632",
    "9017929728-9035304960=-17375232",
    "9017929728-9031012352=-13082624",
    "9017929728-9033625600=-15695872",
    "9017929728-9041657856=-23728128",
    "9017929728-9041825792=-23896064",
    "9017929728-9059377152=-41447424",
    "9017929728",
    "9020645376",
    "9020731392",
    "9020936192",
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
    "32448",
    "2897",
    "219",
    "4308",
    "6640",
    "18167",
    "35904",
    "4518",
    "18312",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.236",
    "18.740",
    "17.240",
    "17.262",
    "18.766",
    "17.266",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-hangsynth39",
    "tmp/phase-release35",
    "tmp/phase-assets43",
    "tmp/phase-status44",
    "tmp/phase-push129",
    "tmp/phase-guide46",
    "tmp/phase-health62",
    "tmp/phase-tmpimage33",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage32",
    "tmp/phase-hangsynth38",
    "tmp/phase-push128",
    "tmp/phase-outcome2",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 29(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
