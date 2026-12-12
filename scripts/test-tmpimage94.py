#!/usr/bin/env python3
"""TMPIMAGE94 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE94-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage94")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7664611",
    "NONZERO_TOTAL_BYTES_DU 1366811635",
    "ALL_PHASE_DU_TOTAL 1367134466",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7664611-7674619=-10008",
    "1366811635-1366821643=-10008",
    "1367134466-1367144474=-10008",
    "28-30=-2",
    "7-7=0",
    "21-23=-2",
    "40828+2915=43743",
    "43743+5728=49471",
    "49471-59479=-10008",
    "53071+41=53112",
    "53112+6367=59479",
    "11997+1668659+117808+5816676+2915+40828+5728=7664611",
    "430722241+929689528+117808+6232587+2915+40828+5728=1366811635",
    "1366811635+322831=1367134466",
    "8264593408-8272564224=-7970816",
    "8264593408-8273416192=-8822784",
    "8264593408-8279711744=-15118336",
    "8264593408-8288002048=-23408640",
    "8264593408-8288337920=-23744512",
    "8264593408-8294342656=-29749248",
    "8264593408-8302305280=-37711872",
    "8264593408-8309407744=-44814336",
    "8264593408-8316211200=-51617792",
    "8264593408-8326676480=-62083072",
    "8264593408-8327221248=-62627840",
    "8264593408-8334594048=-70000640",
    "8264593408-8302419968=-37826560",
    "8264593408-8302047232=-37453824",
    "8264593408-8293601280=-29007872",
    "8264593408-8260710400=3883008",
    "8264593408-8284782592=-20189184",
    "8264593408-8287694848=-23101440",
    "8264593408-8273739776=-9146368",
    "8264593408-8273690624=-9097216",
    "8264593408",
    "8272564224",
    "8273416192",
    "8279711744",
    "8288002048",
    "8288337920",
    "8294342656",
    "8302305280",
    "8309407744",
    "8316211200",
    "8326676480",
    "8327221248",
    "8334594048",
    "8302419968",
    "8302047232",
    "8293601280",
    "8260710400",
    "8284782592",
    "8287694848",
    "8273739776",
    "8273690624",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "29714",
    "15455",
    "16253",
    "19754",
    "2915",
    "40828",
    "5728",
    "49471",
    "59479",
    "10008",
    "9.459",
    "7.225",
    "2026-12-12T05:10:21+02:00",
    "2026-12-11T05:10:21+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.271",
    "16.775",
    "15.275",
    "15.298",
    "16.802",
    "15.302",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS95-AUDIT.md",
    "TMPIMAGE93-AUDIT.md",
    "tmp/phase-status84",
    "tmp/phase-release77",
    "tmp/phase-hangsynth75",
    "tmp/phase-health106",
    "tmp/phase-assets95",
    "tmp/phase-phoneready14",
    "tmp/phase-push177",
    "tmp/phase-tmpimage94",
    "tmp/phase-tmpimage93",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-hangsynth74",
    "tmp/phase-assets94",
    "tmp/phase-health105",
    "tmp/phase-push176",
    "tmp/phase-status83",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
