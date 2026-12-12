#!/usr/bin/env python3
"""TMPIMAGE35 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE35-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage35")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7622188",
    "NONZERO_TOTAL_BYTES_DU 1366769212",
    "ALL_PHASE_DU_TOTAL 1367092043",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7622188-7626648=-4460",
    "1366769212-1366773672=-4460",
    "1367092043-1367096503=-4460",
    "27-28=-1",
    "5-6=-1",
    "22-22=0",
    "1668659+11997+5816676+117808+7048=7622188",
    "929689528+430722241+6232587+117808+7048=1366769212",
    "1366769212+322831=1367092043",
    "9011712000-9014657024=-2945024",
    "9011712000-9015201792=-3489792",
    "9011712000-9014599680=-2887680",
    "9011712000-9017929728=-6217728",
    "9011712000-9020645376=-8933376",
    "9011712000-9029259264=-17547264",
    "9011712000-9020731392=-9019392",
    "9011712000-9020936192=-9224192",
    "9011712000-9022808064=-11096064",
    "9011712000-9022689280=-10977280",
    "9011712000-9035304960=-23592960",
    "9011712000-9041657856=-29945856",
    "9011712000-9041825792=-30113792",
    "9011712000-9059377152=-47665152",
    "9011712000-9031389184=-19677184",
    "9011712000",
    "9014657024",
    "9015201792",
    "9014599680",
    "9017929728",
    "9020645376",
    "9029259264",
    "9020731392",
    "9020936192",
    "9022808064",
    "9022689280",
    "9035304960",
    "9041657856",
    "9041825792",
    "9059377152",
    "9031389184",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "4460",
    "7048",
    "36701",
    "39467",
    "3963",
    "14237",
    "18442",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.148",
    "18.652",
    "17.151",
    "17.207",
    "18.712",
    "17.211",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-release35",
    "tmp/phase-status45",
    "tmp/phase-push130",
    "tmp/phase-assets45",
    "tmp/phase-hangsynth40",
    "tmp/phase-photorec3",
    "tmp/phase-health63",
    "tmp/phase-tmpimage35",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage34",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
