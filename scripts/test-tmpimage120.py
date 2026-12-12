#!/usr/bin/env python3
"""TMPIMAGE120 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE120-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage120")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7663192",
    "NONZERO_TOTAL_BYTES_DU 1366810216",
    "ALL_PHASE_DU_TOTAL 1367133047",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7663192-7615140=48052",
    "1366810216-1366762164=48052",
    "1367133047-1367084995=48052",
    "29-26=3",
    "5-4=1",
    "24-22=2",
    "11997+1668659+117808+5816676+48052=7663192",
    "430722241+929689528+117808+6232587+48052=1366810216",
    "1366810216+322831=1367133047",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "8110161920-8118411264=-8249344",
    "8110161920-8114003968=-3842048",
    "8110161920-8113778688=-3616768",
    "8110161920-8120250368=-10088448",
    "8110161920-8120197120=-10035200",
    "8110161920-8135680000=-25518080",
    "8110161920",
    "8118411264",
    "8114003968",
    "8113778688",
    "8120250368",
    "8120197120",
    "8135680000",
    "DF_FREE_LIVE 8110161920",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "48052",
    "21714",
    "21772",
    "29795",
    "-8249344",
    "-3842048",
    "-3616768",
    "-10088448",
    "-10035200",
    "-25518080",
    "10.256",
    "10.132",
    "8.021",
    "10.878",
    "2026-12-12T05:58:08+02:00",
    "2026-12-11T05:58:08+02:00",
    "2026-12-12T05:58:09+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.475",
    "15.979",
    "14.479",
    "14.507",
    "16.011",
    "14.511",
    "14.543",
    "16.048",
    "14.547",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS117-AUDIT.md",
    "TMPIMAGE119-AUDIT.md",
    "tmp/phase-status102",
    "tmp/phase-release100",
    "tmp/phase-hangsynth93",
    "tmp/phase-health129",
    "tmp/phase-assets117",
    "tmp/phase-pitgate18",
    "tmp/phase-push193",
    "tmp/phase-tmpimage120",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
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
        # ponytail: census.py lives in SCRATCH; rmdir fails while present (by design, cleanup verified separately)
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
