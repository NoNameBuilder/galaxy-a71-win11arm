#!/usr/bin/env python3
"""TMPIMAGE63 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE63-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage63")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 26",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7617647",
    "NONZERO_TOTAL_BYTES_DU 1366764671",
    "ALL_PHASE_DU_TOTAL 1367087502",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7617647-7624476=-6829",
    "1366764671-1366771500=-6829",
    "1367087502-1367094331=-6829",
    "26-30=-4",
    "5-6=-1",
    "21-24=-3",
    "2507-2335-7001=-6829",
    "2507+11997+1668659+117808+5816676=7617647",
    "2507+430722241+929689528+117808+6232587=1366764671",
    "1366764671+322831=1367087502",
    "8446853120-8456630272=-9777152",
    "8446853120-8462839808=-15986688",
    "8446853120-8465141760=-18288640",
    "8446853120-8465096704=-18243584",
    "8446853120-8461615104=-14761984",
    "8446853120-8466755584=-19902464",
    "8446853120",
    "8456630272",
    "8462839808",
    "8465141760",
    "8465096704",
    "8461615104",
    "8466755584",
    "8473686016",
    "8487600128",
    "8495206400",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "8034",
    "32187",
    "3734",
    "18909",
    "2507",
    "2335",
    "7001",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.148",
    "17.652",
    "16.151",
    "16.180",
    "17.684",
    "16.184",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS70-AUDIT.md",
    "TMPIMAGE62-AUDIT.md",
    "tmp/phase-pitgate7",
    "tmp/phase-release55",
    "tmp/phase-status64",
    "tmp/phase-hangsynth55",
    "tmp/phase-assets70",
    "tmp/phase-shafix57",
    "tmp/phase-push154",
    "tmp/phase-tmpimage63",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets69",
    "tmp/phase-status63",
    "tmp/phase-hangsynth54",
    "tmp/phase-health83",
    "tmp/phase-tmpimage62",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 26(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
