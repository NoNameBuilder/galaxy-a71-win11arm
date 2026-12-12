#!/usr/bin/env python3
"""TMPIMAGE31 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE31-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage31")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7666006",
    "NONZERO_TOTAL_BYTES_DU 1366813030",
    "ALL_PHASE_DU_TOTAL 1367135861",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7666006-7615140=50866",
    "1366813030-1366762164=50866",
    "1367135861-1367084995=50866",
    "28-26=2",
    "6-4=2",
    "22-22=0",
    "1668659+11997+5816676+117808+48695+2171=7666006",
    "929689528+430722241+6232587+117808+48695+2171=1366813030",
    "1366813030+322831=1367135861",
    "9029259264-9035304960=-6045696",
    "9029259264-9031012352=-1753088",
    "9029259264-9033625600=-4366336",
    "9029259264-9041657856=-12398592",
    "9029259264-9041825792=-12566528",
    "9029259264-9059377152=-30117888",
    "9029259264-9040007168=-10747904",
    "9029259264-9038876672=-9617408",
    "9029259264",
    "9035304960",
    "9031012352",
    "9033625600",
    "9041657856",
    "9041825792",
    "9059377152",
    "9040007168",
    "9038876672",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "48695",
    "2171",
    "16254",
    "18891",
    "3686",
    "17948",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.309",
    "18.813",
    "17.313",
    "17.357",
    "18.861",
    "17.361",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-hangsynth38",
    "tmp/phase-release34",
    "tmp/phase-assets41",
    "tmp/phase-push126",
    "tmp/phase-status43",
    "tmp/phase-devsess4",
    "tmp/phase-tmpimage31",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage30",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
