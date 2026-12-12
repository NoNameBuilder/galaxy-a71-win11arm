#!/usr/bin/env python3
"""TMPIMAGE64 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE64-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage64")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7634680",
    "NONZERO_TOTAL_BYTES_DU 1366781704",
    "ALL_PHASE_DU_TOTAL 1367104535",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7634680-7617647=17033",
    "1366781704-1366764671=17033",
    "1367104535-1367087502=17033",
    "28-26=2",
    "6-5=1",
    "22-21=1",
    "2232+17308-2507=17033",
    "2232+11997+1668659+117808+5816676+17308=7634680",
    "2232+430722241+929689528+117808+6232587+17308=1366781704",
    "1366781704+322831=1367104535",
    "8442720256-8446853120=-4132864",
    "8442720256-8456630272=-13910016",
    "8442720256-8462839808=-20119552",
    "8442720256-8465141760=-22421504",
    "8442720256-8465096704=-22376448",
    "8442720256-8461615104=-18894848",
    "8442720256-8466755584=-24035328",
    "8442720256",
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
    "42022",
    "32368",
    "18365",
    "5435",
    "4029",
    "17974",
    "2232",
    "17308",
    "2507",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.115",
    "17.619",
    "16.119",
    "16.148",
    "17.652",
    "16.151",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS71-AUDIT.md",
    "TMPIMAGE63-AUDIT.md",
    "tmp/phase-status64",
    "tmp/phase-release56",
    "tmp/phase-hangsynth55",
    "tmp/phase-assets71",
    "tmp/phase-devsess9",
    "tmp/phase-statusrc1",
    "tmp/phase-push155",
    "tmp/phase-tmpimage64",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets70",
    "tmp/phase-tmpimage63",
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
