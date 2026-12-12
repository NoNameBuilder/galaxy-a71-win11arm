#!/usr/bin/env python3
"""TMPIMAGE52 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE52-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage52")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7647068",
    "NONZERO_TOTAL_BYTES_DU 1366794092",
    "ALL_PHASE_DU_TOTAL 1367116923",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7647068-7721162=-74094",
    "1366794092-1366868186=-74094",
    "1367116923-1367191017=-74094",
    "29-30=-1",
    "7-8=-1",
    "22-22=0",
    "2651+20+101746=104417",
    "2446+2023+25854=30323",
    "30323-104417=-74094",
    "27459-1605=25854",
    "2446+2023+27459+1668659+11997+5816676+117808=7647068",
    "929689528+430722241+6232587+117808+2446+27459+2023=1366794092",
    "1366794092+322831=1367116923",
    "8513777664-8518135808=-4358144",
    "8513777664-8523534336=-9756672",
    "8513777664-8529780736=-16003072",
    "8513777664-8536588288=-22810624",
    "8513777664",
    "8518135808",
    "8523534336",
    "8529780736",
    "8536588288",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "36490",
    "15864",
    "5035",
    "8025",
    "18291",
    "2446",
    "27459",
    "2023",
    "2651",
    "101746",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.506",
    "18.010",
    "16.510",
    "16.534",
    "18.038",
    "16.538",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS59-AUDIT.md",
    "TMPIMAGE51-AUDIT.md",
    "tmp/phase-push143",
    "tmp/phase-hangsynth48",
    "tmp/phase-release47",
    "tmp/phase-assets59",
    "tmp/phase-statusrc3",
    "tmp/phase-status56",
    "tmp/phase-pitgate5",
    "tmp/phase-tmpimage52",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets58",
    "tmp/phase-shafix55",
    "tmp/phase-status55",
    "tmp/phase-tmpimage51",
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
