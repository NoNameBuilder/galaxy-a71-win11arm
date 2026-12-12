#!/usr/bin/env python3
"""TMPIMAGE128 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE128-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage128")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7708426",
    "NONZERO_TOTAL_BYTES_DU 1366855450",
    "ALL_PHASE_DU_TOTAL 1367178281",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7708426-7655578=52848",
    "1366855450-1366802602=52848",
    "1367178281-1367125433=52848",
    "29-31=-2",
    "5-7=-2",
    "24-24=0",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+93286=7708426",
    "1366762164+93286=1366855450",
    "31075+2890+6473=40438",
    "0+93286=93286",
    "-40438+93286=52848",
    "93286-40438=52848",
    "8076046336-8074383360=1662976",
    "8076046336-8082350080=-6303744",
    "8076046336-8081694720=-5648384",
    "8076046336-8093765632=-17719296",
    "8076046336-8096612352=-20566016",
    "8076046336-8106909696=-30863360",
    "8076046336-8102637568=-26591232",
    "8076046336-8110161920=-34115584",
    "8076046336-8110493696=-34447360",
    "8076046336-8109654016=-33607680",
    "8076046336-8118411264=-42364928",
    "8076046336-8114003968=-37957632",
    "8076046336-8113778688=-37732352",
    "8076046336-8099696640=-23650304",
    "8076046336-8097738752=-21692416",
    "8076046336-8090972160=-14925824",
    "8076046336-8092643328=-16596992",
    "8076046336-8083636224=-7589888",
    "8076046336-8082812928=-6766592",
    "8076046336",
    "8074383360",
    "8082350080",
    "8081694720",
    "8093765632",
    "8096612352",
    "8106909696",
    "8102637568",
    "8110161920",
    "8110493696",
    "8109654016",
    "8118411264",
    "8114003968",
    "8113778688",
    "8099696640",
    "8097738752",
    "8090972160",
    "8092643328",
    "8083636224",
    "8082812928",
    "DF_FREE_LIVE 8076046336",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "93286",
    "31075",
    "2890",
    "6473",
    "40438",
    "52848",
    "1662976",
    "-6303744",
    "-5648384",
    "-17719296",
    "-20566016",
    "-30863360",
    "-26591232",
    "-34115584",
    "-34447360",
    "-33607680",
    "-42364928",
    "-37957632",
    "-37732352",
    "-23650304",
    "-21692416",
    "-14925824",
    "-16596992",
    "-7589888",
    "-6766592",
    "10.473",
    "10.349",
    "8.238",
    "11.096",
    "2026-12-12T06:11:10+02:00",
    "2026-12-11T06:11:10+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.257",
    "15.762",
    "14.261",
    "14.285",
    "15.789",
    "14.289",
    "14.310",
    "15.814",
    "14.314",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS124-AUDIT.md",
    "TMPIMAGE127-AUDIT.md",
    "tmp/phase-status106",
    "tmp/phase-release105",
    "tmp/phase-hangsynth98",
    "tmp/phase-shafix70",
    "tmp/phase-assets124",
    "tmp/phase-photorec19",
    "tmp/phase-push197",
    "tmp/phase-tmpimage128",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-push198",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
