#!/usr/bin/env python3
"""TMPIMAGE130 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE130-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage130")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7669418",
    "NONZERO_TOTAL_BYTES_DU 1366816442",
    "ALL_PHASE_DU_TOTAL 1367139273",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7669418-7682059=-12641",
    "1366816442-1366829083=-12641",
    "1367139273-1367151914=-12641",
    "30-29=1",
    "8-8=0",
    "22-21=1",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+54278=7669418",
    "1366762164+54278=1366816442",
    "1366816442+322831=1367139273",
    "33016+24111+5286+4506=66919",
    "2589+42664+3698+5327=54278",
    "54278-66919=-12641",
    "-66919+54278=-12641",
    "8066498560-8061521920=4976640",
    "8066498560-8076046336=-9547776",
    "8066498560-8074383360=-7884800",
    "8066498560-8082350080=-15851520",
    "8066498560-8081694720=-15196160",
    "8066498560-8093765632=-27267072",
    "8066498560-8096612352=-30113792",
    "8066498560-8106909696=-40411136",
    "8066498560-8102637568=-36139008",
    "8066498560-8110161920=-43663360",
    "8066498560-8110493696=-43995136",
    "8066498560-8109654016=-43155456",
    "8066498560-8118411264=-51912704",
    "8066498560-8114003968=-47505408",
    "8066498560-8113778688=-47280128",
    "8066498560-8099696640=-33198080",
    "8066498560-8097738752=-31240192",
    "8066498560-8090972160=-24473600",
    "8066498560-8092643328=-26144768",
    "8066498560-8083636224=-17137664",
    "8066498560-8082812928=-16314368",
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
    "DF_FREE_LIVE 8066498560",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "33016",
    "24111",
    "5286",
    "4506",
    "2589",
    "42664",
    "3698",
    "5327",
    "54278",
    "66919",
    "-12641",
    "4976640",
    "-9547776",
    "-7884800",
    "-15851520",
    "-15196160",
    "-27267072",
    "-30113792",
    "-40411136",
    "-36139008",
    "-43663360",
    "-43995136",
    "-43155456",
    "-51912704",
    "-47505408",
    "-47280128",
    "-33198080",
    "-31240192",
    "-24473600",
    "-26144768",
    "-17137664",
    "-16314368",
    "10.539",
    "10.415",
    "8.304",
    "11.162",
    "2026-12-12T06:15:08+02:00",
    "2026-12-11T06:15:08+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.191",
    "15.696",
    "14.195",
    "14.215",
    "15.719",
    "14.219",
    "14.257",
    "15.762",
    "14.261",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS127-AUDIT.md",
    "TMPIMAGE129-AUDIT.md",
    "tmp/phase-status108",
    "tmp/phase-release107",
    "tmp/phase-hangsynth100",
    "tmp/phase-health135",
    "tmp/phase-assets127",
    "tmp/phase-stockready20",
    "tmp/phase-push199",
    "tmp/phase-tmpimage130",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets126",
    "tmp/phase-health134",
    "tmp/phase-release106",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 30(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
