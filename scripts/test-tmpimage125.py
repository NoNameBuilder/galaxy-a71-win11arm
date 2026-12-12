#!/usr/bin/env python3
"""TMPIMAGE125 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE125-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage125")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7683635",
    "NONZERO_TOTAL_BYTES_DU 1366830659",
    "ALL_PHASE_DU_TOTAL 1367153490",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7683635-7615140=68495",
    "1366830659-1366762164=68495",
    "1367153490-1367084995=68495",
    "30-28=2",
    "7-4=3",
    "23-24=-1",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "2609+61730+4156=68495",
    "0+0+0=0",
    "23841-22379=1462",
    "8081694720-8093765632=-12070912",
    "8081694720-8096612352=-14917632",
    "8081694720-8106909696=-25214976",
    "8081694720-8102637568=-20942848",
    "8081694720-8110161920=-28467200",
    "8081694720-8110493696=-28798976",
    "8081694720-8109654016=-27959296",
    "8081694720-8118411264=-36716544",
    "8081694720-8114003968=-32309248",
    "8081694720-8113778688=-32083968",
    "8081694720-8099696640=-18001920",
    "8081694720-8097738752=-16044032",
    "8081694720-8090972160=-9277440",
    "8081694720-8092643328=-10948608",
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
    "DF_FREE_LIVE 8081694720",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "49557",
    "23841",
    "35177",
    "9759",
    "2609",
    "61730",
    "4156",
    "68495",
    "1462",
    "-12070912",
    "-14917632",
    "-25214976",
    "-20942848",
    "-28467200",
    "-28798976",
    "-27959296",
    "-36716544",
    "-32309248",
    "-32083968",
    "-18001920",
    "-16044032",
    "-9277440",
    "-10948608",
    "10.399",
    "10.275",
    "8.164",
    "11.022",
    "2026-12-12T06:06:44+02:00",
    "2026-12-11T06:06:44+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.331",
    "15.836",
    "14.335",
    "14.375",
    "15.879",
    "14.379",
    "14.405",
    "15.909",
    "14.409",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS121-AUDIT.md",
    "TMPIMAGE124-AUDIT.md",
    "tmp/phase-status105",
    "tmp/phase-release103",
    "tmp/phase-hangsynth96",
    "tmp/phase-health132",
    "tmp/phase-assets121",
    "tmp/phase-stockready19",
    "tmp/phase-push196",
    "tmp/phase-tmpimage125",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets122",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
