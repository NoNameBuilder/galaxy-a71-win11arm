#!/usr/bin/env python3
"""TMPIMAGE57 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE57-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage57")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7617447",
    "NONZERO_TOTAL_BYTES_DU 1366764471",
    "ALL_PHASE_DU_TOTAL 1367087302",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7617447-7699342=-81895",
    "1366764471-1366846366=-81895",
    "1367087302-1367169197=-81895",
    "28-30=-2",
    "5-8=-3",
    "23-22=1",
    "2307-2202-40504-35991-5505=-81895",
    "2307+11997+1668659+117808+5816676=7617447",
    "2307+430722241+929689528+117808+6232587=1366764471",
    "1366764471+322831=1367087302",
    "8487600128-8495206400=-7606272",
    "8487600128-8500531200=-12931072",
    "8487600128-8503881728=-16281600",
    "8487600128-8511963136=-24363008",
    "8487600128-8513777664=-26177536",
    "8487600128-8518135808=-30535680",
    "8487600128-8523534336=-35934208",
    "8487600128-8529780736=-42180608",
    "8487600128",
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
    "5931",
    "18795",
    "2307",
    "2202",
    "40504",
    "5505",
    "35991",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.358",
    "17.863",
    "16.362",
    "16.381",
    "17.886",
    "16.385",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS64-AUDIT.md",
    "TMPIMAGE56-AUDIT.md",
    "tmp/phase-push148",
    "tmp/phase-hangsynth51",
    "tmp/phase-relrc1",
    "tmp/phase-release51",
    "tmp/phase-status60",
    "tmp/phase-assets64",
    "tmp/phase-pitgate6",
    "tmp/phase-tmpimage57",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets63",
    "tmp/phase-status59",
    "tmp/phase-hangsynth50",
    "tmp/phase-shafix56",
    "tmp/phase-release50",
    "tmp/phase-tmpimage56",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
