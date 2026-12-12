#!/usr/bin/env python3
"""TMPIMAGE126 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE126-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage126")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7684434",
    "NONZERO_TOTAL_BYTES_DU 1366831458",
    "ALL_PHASE_DU_TOTAL 1367154289",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7684434-7683635=799",
    "1366831458-1366830659=799",
    "1367154289-1367153490=799",
    "29-30=-1",
    "6-7=-1",
    "23-23=0",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "2609+61730+4156=68495",
    "63497+5797=69294",
    "0+0+0=0",
    "5797-4156=1641",
    "63497-61730=1767",
    "-2609-61730+63497+1641=799",
    "49923-49557=366",
    "8082350080-8081694720=655360",
    "8082350080-8093765632=-11415552",
    "8082350080-8096612352=-14262272",
    "8082350080-8106909696=-24559616",
    "8082350080-8102637568=-20287488",
    "8082350080-8110161920=-27811840",
    "8082350080-8110493696=-28143616",
    "8082350080-8109654016=-27303936",
    "8082350080-8118411264=-36061184",
    "8082350080-8114003968=-31653888",
    "8082350080-8113778688=-31428608",
    "8082350080-8099696640=-17346560",
    "8082350080-8097738752=-15388672",
    "8082350080-8090972160=-8622080",
    "8082350080-8092643328=-10293248",
    "8082350080-8083636224=-1286144",
    "8082350080-8082812928=-462848",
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
    "DF_FREE_LIVE 8082350080",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "49557",
    "49923",
    "28334",
    "13762",
    "23841",
    "35177",
    "9759",
    "35888",
    "2609",
    "61730",
    "4156",
    "5797",
    "63497",
    "68495",
    "69294",
    "1641",
    "1767",
    "799",
    "366",
    "655360",
    "-11415552",
    "-14262272",
    "-24559616",
    "-20287488",
    "-27811840",
    "-28143616",
    "-27303936",
    "-36061184",
    "-31653888",
    "-31428608",
    "-17346560",
    "-15388672",
    "-8622080",
    "-10293248",
    "-1286144",
    "-462848",
    "10.420",
    "10.297",
    "8.186",
    "11.043",
    "2026-12-12T06:08:00+02:00",
    "2026-12-11T06:08:00+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.310",
    "15.814",
    "14.314",
    "14.331",
    "15.836",
    "14.335",
    "14.375",
    "15.879",
    "14.379",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS122-AUDIT.md",
    "TMPIMAGE125-AUDIT.md",
    "tmp/phase-status105",
    "tmp/phase-release103",
    "tmp/phase-hangsynth97",
    "tmp/phase-health133",
    "tmp/phase-assets122",
    "tmp/phase-stocksess20",
    "tmp/phase-push196",
    "tmp/phase-tmpimage126",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-health132",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
