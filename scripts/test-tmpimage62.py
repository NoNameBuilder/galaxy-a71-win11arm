#!/usr/bin/env python3
"""TMPIMAGE62 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE62-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage62")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7624476",
    "NONZERO_TOTAL_BYTES_DU 1366771500",
    "ALL_PHASE_DU_TOTAL 1367094331",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7624476-7644693=-20217",
    "1366771500-1366791717=-20217",
    "1367094331-1367114548=-20217",
    "30-29=1",
    "6-5=1",
    "24-24=0",
    "2335+7001-29553=-20217",
    "11997+2335+1668659+117808+5816676+7001=7624476",
    "430722241+2335+929689528+117808+6232587+7001=1366771500",
    "1366771500+322831=1367094331",
    "8456630272-8462839808=-6209536",
    "8456630272-8465141760=-8511488",
    "8456630272-8465096704=-8466432",
    "8456630272-8461615104=-4984832",
    "8456630272-8466755584=-10125312",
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
    "40567",
    "32795",
    "14387",
    "7851",
    "18753",
    "2335",
    "7001",
    "29553",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.180",
    "17.684",
    "16.184",
    "16.211",
    "17.715",
    "16.215",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS68-AUDIT.md",
    "TMPIMAGE61-AUDIT.md",
    "tmp/phase-status63",
    "tmp/phase-release54",
    "tmp/phase-hangsynth54",
    "tmp/phase-assets68",
    "tmp/phase-stockready7",
    "tmp/phase-health83",
    "tmp/phase-push154",
    "tmp/phase-tmpimage62",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets69",
    "tmp/phase-release55",
    "tmp/phase-hangsynth53",
    "tmp/phase-health82",
    "tmp/phase-push153",
    "tmp/phase-tmpimage61",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
