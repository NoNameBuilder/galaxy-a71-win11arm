#!/usr/bin/env python3
"""TMPIMAGE131 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE131-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage131")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7662359",
    "NONZERO_TOTAL_BYTES_DU 1366809383",
    "ALL_PHASE_DU_TOTAL 1367132214",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7662359-7669418=-7059",
    "1366809383-1366816442=-7059",
    "1367132214-1367139273=-7059",
    "29-30=-1",
    "7-8=-1",
    "22-22=0",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+47219=7662359",
    "1366762164+47219=1366809383",
    "1366809383+322831=1367132214",
    "2589+42664+3698+5327=54278",
    "19445+2538+25236=47219",
    "47219-54278=-7059",
    "-54278+47219=-7059",
    "8050077696-8066498560=-16420864",
    "8050077696-8061521920=-11444224",
    "8050077696-8076046336=-25968640",
    "8050077696-8074383360=-24305664",
    "8050077696-8082350080=-32272384",
    "8050077696-8081694720=-31617024",
    "8050077696-8093765632=-43687936",
    "8050077696-8096612352=-46534656",
    "8050077696-8106909696=-56832000",
    "8050077696-8102637568=-52559872",
    "8050077696-8110161920=-60084224",
    "8050077696-8110493696=-60416000",
    "8050077696-8109654016=-59576320",
    "8050077696-8118411264=-68333568",
    "8050077696-8114003968=-63926272",
    "8050077696-8113778688=-63700992",
    "8050077696-8099696640=-49618944",
    "8050077696-8097738752=-47661056",
    "8050077696-8090972160=-40894464",
    "8050077696-8092643328=-42565632",
    "8050077696-8083636224=-33558528",
    "8050077696-8082812928=-32735232",
    "8050077696",
    "8066498560",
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
    "DF_FREE_LIVE 8050077696",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "2589",
    "42664",
    "3698",
    "5327",
    "19445",
    "2538",
    "25236",
    "38050",
    "47219",
    "54278",
    "-7059",
    "-16420864",
    "-11444224",
    "-25968640",
    "-24305664",
    "-32272384",
    "-31617024",
    "-43687936",
    "-46534656",
    "-56832000",
    "-52559872",
    "-60084224",
    "-60416000",
    "-59576320",
    "-68333568",
    "-63926272",
    "-63700992",
    "-49618944",
    "-47661056",
    "-40894464",
    "-42565632",
    "-33558528",
    "-32735232",
    "10.568",
    "10.444",
    "8.333",
    "11.190",
    "2026-12-12T06:16:52+02:00",
    "2026-12-11T06:16:52+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.162",
    "15.667",
    "14.166",
    "14.191",
    "15.696",
    "14.195",
    "14.215",
    "15.719",
    "14.219",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS128-AUDIT.md",
    "TMPIMAGE130-AUDIT.md",
    "tmp/phase-status108",
    "tmp/phase-release108",
    "tmp/phase-hangsynth100",
    "tmp/phase-health135",
    "tmp/phase-assets128",
    "tmp/phase-stocksess21",
    "tmp/phase-push200",
    "tmp/phase-tmpimage131",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets127",
    "tmp/phase-release107",
    "tmp/phase-health136",
    "tmp/phase-stockready21",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
