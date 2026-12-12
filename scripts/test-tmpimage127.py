#!/usr/bin/env python3
"""TMPIMAGE127 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE127-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage127")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7655578",
    "NONZERO_TOTAL_BYTES_DU 1366802602",
    "ALL_PHASE_DU_TOTAL 1367125433",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7655578-7684434=-28856",
    "1366802602-1366831458=-28856",
    "1367125433-1367154289=-28856",
    "31-29=2",
    "7-6=1",
    "24-23=1",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "63497+5797=69294",
    "31075+2890+6473=40438",
    "0+0+0=0",
    "-69294+40438=-28856",
    "40438-69294=-28856",
    "117808+31075+2890+6473=158246",
    "1366644356+158246=1366802602",
    "7655578-7497332=158246",
    "8074383360-8082350080=-7966720",
    "8074383360-8081694720=-7311360",
    "8074383360-8093765632=-19382272",
    "8074383360-8096612352=-22228992",
    "8074383360-8106909696=-32526336",
    "8074383360-8102637568=-28254208",
    "8074383360-8110161920=-35778560",
    "8074383360-8110493696=-36110336",
    "8074383360-8109654016=-35270656",
    "8074383360-8118411264=-44027904",
    "8074383360-8114003968=-39620608",
    "8074383360-8113778688=-39395328",
    "8074383360-8099696640=-25313280",
    "8074383360-8097738752=-23355392",
    "8074383360-8090972160=-16588800",
    "8074383360-8092643328=-18259968",
    "8074383360-8083636224=-9252864",
    "8074383360-8082812928=-8429568",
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
    "DF_FREE_LIVE 8074383360",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "31075",
    "2890",
    "6473",
    "40438",
    "69294",
    "63497",
    "5797",
    "158246",
    "-28856",
    "-7966720",
    "-7311360",
    "-19382272",
    "-22228992",
    "-32526336",
    "-28254208",
    "-35778560",
    "-36110336",
    "-35270656",
    "-44027904",
    "-39620608",
    "-39395328",
    "-25313280",
    "-23355392",
    "-16588800",
    "-18259968",
    "-9252864",
    "-8429568",
    "10.446",
    "10.322",
    "8.211",
    "11.068",
    "2026-12-12T06:09:32+02:00",
    "2026-12-11T06:09:32+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.285",
    "15.789",
    "14.289",
    "14.310",
    "15.814",
    "14.314",
    "14.331",
    "15.836",
    "14.335",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS123-AUDIT.md",
    "TMPIMAGE126-AUDIT.md",
    "tmp/phase-status106",
    "tmp/phase-release104",
    "tmp/phase-hangsynth98",
    "tmp/phase-health133",
    "tmp/phase-assets123",
    "tmp/phase-devsess21",
    "tmp/phase-push197",
    "tmp/phase-tmpimage127",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-shafix70",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
