#!/usr/bin/env python3
"""TMPIMAGE129 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE129-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage129")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7682059",
    "NONZERO_TOTAL_BYTES_DU 1366829083",
    "ALL_PHASE_DU_TOTAL 1367151914",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7682059-7708426=-26367",
    "1366829083-1366855450=-26367",
    "1367151914-1367178281=-26367",
    "29-29=0",
    "8-5=3",
    "21-24=-3",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+66919=7682059",
    "1366762164+66919=1366829083",
    "1366829083+322831=1367151914",
    "33016+24111+5286+4506=66919",
    "-93286+66919=-26367",
    "66919-93286=-26367",
    "8061521920-8076046336=-14524416",
    "8061521920-8074383360=-12861440",
    "8061521920-8082350080=-20828160",
    "8061521920-8081694720=-20172800",
    "8061521920-8093765632=-32243712",
    "8061521920-8096612352=-35090432",
    "8061521920-8106909696=-45387776",
    "8061521920-8102637568=-41115648",
    "8061521920-8110161920=-48640000",
    "8061521920-8110493696=-48971776",
    "8061521920-8109654016=-48132096",
    "8061521920-8118411264=-56889344",
    "8061521920-8114003968=-52482048",
    "8061521920-8113778688=-52256768",
    "8061521920-8099696640=-38174720",
    "8061521920-8097738752=-36216832",
    "8061521920-8090972160=-29450240",
    "8061521920-8092643328=-31121408",
    "8061521920-8083636224=-22114304",
    "8061521920-8082812928=-21291008",
    "8061521920",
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
    "DF_FREE_LIVE 8061521920",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "93286",
    "66919",
    "33016",
    "24111",
    "5286",
    "4506",
    "-26367",
    "-14524416",
    "-12861440",
    "-20828160",
    "-20172800",
    "-32243712",
    "-35090432",
    "-45387776",
    "-41115648",
    "-48640000",
    "-48971776",
    "-48132096",
    "-56889344",
    "-52482048",
    "-52256768",
    "-38174720",
    "-36216832",
    "-29450240",
    "-31121408",
    "-22114304",
    "-21291008",
    "10.516",
    "10.392",
    "8.281",
    "11.138",
    "2026-12-12T06:13:44+02:00",
    "2026-12-11T06:13:44+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.215",
    "15.719",
    "14.219",
    "14.257",
    "15.762",
    "14.261",
    "14.285",
    "15.789",
    "14.289",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS126-AUDIT.md",
    "TMPIMAGE128-AUDIT.md",
    "tmp/phase-status107",
    "tmp/phase-release106",
    "tmp/phase-hangsynth99",
    "tmp/phase-health134",
    "tmp/phase-assets126",
    "tmp/phase-phoneready21",
    "tmp/phase-push199",
    "tmp/phase-tmpimage129",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-photorec19",
    "tmp/phase-push198",
    "tmp/phase-release105",
    "tmp/phase-shafix70",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
