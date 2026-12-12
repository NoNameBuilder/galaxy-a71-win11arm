#!/usr/bin/env python3
"""TMPIMAGE56 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE56-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage56")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7699342",
    "NONZERO_TOTAL_BYTES_DU 1366846366",
    "ALL_PHASE_DU_TOTAL 1367169197",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7699342-7629523=69819",
    "1366846366-1366776547=69819",
    "1367169197-1367099378=69819",
    "30-31=-1",
    "8-7=1",
    "22-24=-2",
    "2202+35991+5505-2668-9582+38371=69819",
    "2202+40504+11997+1668659+117808+5816676+35991+5505=7699342",
    "2202+40504+430722241+929689528+117808+6232587+35991+5505=1366846366",
    "1366846366+322831=1367169197",
    "8495206400-8500531200=-5324800",
    "8495206400-8503881728=-8675328",
    "8495206400-8511963136=-16756736",
    "8495206400-8513777664=-18571264",
    "8495206400-8518135808=-22929408",
    "8495206400-8523534336=-28327936",
    "8495206400-8529780736=-34574336",
    "8495206400",
    "8500531200",
    "8503881728",
    "8511963136",
    "8513777664",
    "8518135808",
    "8523534336",
    "8529780736",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "35128",
    "3831",
    "10247",
    "18706",
    "2202",
    "2668",
    "40504",
    "2133",
    "5505",
    "9582",
    "35991",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.381",
    "17.886",
    "16.385",
    "16.416",
    "17.920",
    "16.420",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS63-AUDIT.md",
    "TMPIMAGE55-AUDIT.md",
    "tmp/phase-hangsynth50",
    "tmp/phase-release50",
    "tmp/phase-status59",
    "tmp/phase-push147",
    "tmp/phase-stocksess7",
    "tmp/phase-assets63",
    "tmp/phase-shafix56",
    "tmp/phase-tmpimage56",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets62",
    "tmp/phase-status58",
    "tmp/phase-health78",
    "tmp/phase-push146",
    "tmp/phase-release49",
    "tmp/phase-tmpimage55",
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
