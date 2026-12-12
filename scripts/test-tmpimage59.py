#!/usr/bin/env python3
"""TMPIMAGE59 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE59-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage59")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7641744",
    "NONZERO_TOTAL_BYTES_DU 1366788768",
    "ALL_PHASE_DU_TOTAL 1367111599",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7641744-7622225=19519",
    "1366788768-1366769249=19519",
    "1367111599-1367092080=19519",
    "29-28=1",
    "6-6=0",
    "23-22=1",
    "2435+24169-2421-4664=19519",
    "2435+11997+24169+1668659+117808+5816676=7641744",
    "2435+430722241+24169+929689528+117808+6232587=1366788768",
    "1366788768+322831=1367111599",
    "8466755584-8473686016=-6930432",
    "8466755584-8487600128=-20844544",
    "8466755584-8495206400=-28450816",
    "8466755584-8500531200=-33775616",
    "8466755584-8503881728=-37126144",
    "8466755584-8511963136=-45207552",
    "8466755584-8513777664=-47022080",
    "8466755584-8518135808=-51380224",
    "8466755584-8523534336=-56778752",
    "8466755584-8529780736=-63025152",
    "8466755584",
    "8473686016",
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
    "30840",
    "5953",
    "4005",
    "18601",
    "2421",
    "2435",
    "24169",
    "4664",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.294",
    "17.799",
    "16.298",
    "16.321",
    "17.825",
    "16.325",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS66-AUDIT.md",
    "TMPIMAGE58-AUDIT.md",
    "tmp/phase-hangsynth52",
    "tmp/phase-release52",
    "tmp/phase-outcomerc3",
    "tmp/phase-health80",
    "tmp/phase-assets66",
    "tmp/phase-status61",
    "tmp/phase-push150",
    "tmp/phase-tmpimage59",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets65",
    "tmp/phase-devsess8",
    "tmp/phase-status60",
    "tmp/phase-tmpimage58",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
