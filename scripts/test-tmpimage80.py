#!/usr/bin/env python3
"""TMPIMAGE80 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE80-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage80")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7628250",
    "NONZERO_TOTAL_BYTES_DU 1366775274",
    "ALL_PHASE_DU_TOTAL 1367098105",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7628250-7659923=-31673",
    "1366775274-1366806947=-31673",
    "1367098105-1367129778=-31673",
    "27-31=-4",
    "6-7=-1",
    "21-24=-3",
    "2868+28892=31760",
    "31760-87=31673",
    "87-31760=-31673",
    "11997+1668659+117808+5816676+87+13023=7628250",
    "430722241+929689528+117808+6232587+87+13023=1366775274",
    "1366775274+322831=1367098105",
    "8348786688-8350412800=-1626112",
    "8348786688-8367316992=-18530304",
    "8348786688-8361074688=-12288000",
    "8348786688-8359256064=-10469376",
    "8348786688-8362643456=-13856768",
    "8348786688-8364392448=-15605760",
    "8348786688-8364212224=-15425536",
    "8348786688",
    "8350412800",
    "8367316992",
    "8361074688",
    "8359256064",
    "8362643456",
    "8364392448",
    "8364212224",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "49695",
    "30199",
    "17543",
    "8626",
    "19193",
    "2868",
    "28892",
    "13023",
    "31673",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.646",
    "17.150",
    "15.650",
    "15.668",
    "17.172",
    "15.671",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS83-AUDIT.md",
    "TMPIMAGE79-AUDIT.md",
    "tmp/phase-status75",
    "tmp/phase-release66",
    "tmp/phase-assets83",
    "tmp/phase-health93",
    "tmp/phase-hangsynth66",
    "tmp/phase-pitgate10",
    "tmp/phase-push169",
    "tmp/phase-tmpimage80",
    "tmp/phase-tmpimage79",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets82",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 27(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
