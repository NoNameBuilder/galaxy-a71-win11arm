#!/usr/bin/env python3
"""TMPIMAGE132 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE132-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage132")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7653447",
    "NONZERO_TOTAL_BYTES_DU 1366800471",
    "ALL_PHASE_DU_TOTAL 1367123302",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7653447-7662359=-8912",
    "1366800471-1366809383=-8912",
    "1367123302-1367132214=-8912",
    "30-29=1",
    "6-7=-1",
    "24-22=2",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+38307=7653447",
    "1366762164+38307=1366800471",
    "1366800471+322831=1367123302",
    "19445+2538+25236=47219",
    "34181+4126=38307",
    "38307-47219=-8912",
    "-47219+38307=-8912",
    "8042741760-8050077696=-7335936",
    "8042741760-8066498560=-23756800",
    "8042741760-8061521920=-18780160",
    "8042741760-8076046336=-33304576",
    "8042741760-8074383360=-31641600",
    "8042741760-8082350080=-39608320",
    "8042741760-8081694720=-38952960",
    "8042741760-8093765632=-51023872",
    "8042741760-8096612352=-53870592",
    "8042741760-8106909696=-64167936",
    "8042741760-8102637568=-59895808",
    "8042741760-8110161920=-67420160",
    "8042741760-8110493696=-67751936",
    "8042741760-8109654016=-66912256",
    "8042741760-8118411264=-75669504",
    "8042741760-8114003968=-71262208",
    "8042741760-8113778688=-71036928",
    "8042741760-8099696640=-56954880",
    "8042741760-8097738752=-54996992",
    "8042741760-8090972160=-48230400",
    "8042741760-8092643328=-49901568",
    "8042741760-8083636224=-40894464",
    "8042741760-8082812928=-40071168",
    "8042741760",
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
    "DF_FREE_LIVE 8042741760",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "19445",
    "2538",
    "25236",
    "34181",
    "4126",
    "38396",
    "38307",
    "47219",
    "-8912",
    "-7335936",
    "-23756800",
    "-18780160",
    "-33304576",
    "-31641600",
    "-39608320",
    "-38952960",
    "-51023872",
    "-53870592",
    "-64167936",
    "-59895808",
    "-67420160",
    "-67751936",
    "-66912256",
    "-75669504",
    "-71262208",
    "-71036928",
    "-56954880",
    "-54996992",
    "-48230400",
    "-49901568",
    "-40894464",
    "-40071168",
    "10.615",
    "10.491",
    "8.380",
    "11.237",
    "2026-12-12T06:19:39+02:00",
    "2026-12-11T06:19:39+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.116",
    "15.620",
    "14.120",
    "14.162",
    "15.667",
    "14.166",
    "14.191",
    "15.696",
    "14.195",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS129-AUDIT.md",
    "TMPIMAGE131-AUDIT.md",
    "tmp/phase-status109",
    "tmp/phase-release109",
    "tmp/phase-hangsynth101",
    "tmp/phase-health137",
    "tmp/phase-assets129",
    "tmp/phase-stocksess22",
    "tmp/phase-push201",
    "tmp/phase-tmpimage132",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets128",
    "tmp/phase-health136",
    "tmp/phase-push200",
    "tmp/phase-stockready21",
    "tmp/phase-devsess22",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
