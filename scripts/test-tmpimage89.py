#!/usr/bin/env python3
"""TMPIMAGE89 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE89-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage89")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7621434",
    "NONZERO_TOTAL_BYTES_DU 1366768458",
    "ALL_PHASE_DU_TOTAL 1367091289",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7621434-7615140=6294",
    "1366768458-1366762164=6294",
    "1367091289-1367084995=6294",
    "29-29=0",
    "6-4=2",
    "23-25=-2",
    "2709+3585=6294",
    "2709+11997+1668659+117808+5816676+3585=7621434",
    "2709+430722241+929689528+117808+6232587+3585=1366768458",
    "1366768458+322831=1367091289",
    "8288337920-8294342656=-6004736",
    "8288337920-8302305280=-13967360",
    "8288337920-8309407744=-21069824",
    "8288337920-8316211200=-27873280",
    "8288337920-8326676480=-38338560",
    "8288337920-8327221248=-38883328",
    "8288337920-8334594048=-46256128",
    "8288337920-8302419968=-14082048",
    "8288337920-8302047232=-13709312",
    "8288337920-8293601280=-5263360",
    "8288337920-8260710400=27627520",
    "8288337920",
    "8294342656",
    "8302305280",
    "8309407744",
    "8316211200",
    "8326676480",
    "8327221248",
    "8334594048",
    "8302419968",
    "8302047232",
    "8293601280",
    "8260710400",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "17277",
    "8274",
    "4040",
    "18467",
    "2709",
    "3585",
    "6294",
    "9.337",
    "7.102",
    "2026-12-12T05:03:00+02:00",
    "2026-12-11T05:03:00+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.394",
    "16.898",
    "15.398",
    "15.431",
    "16.935",
    "15.435",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS91-AUDIT.md",
    "TMPIMAGE88-AUDIT.md",
    "tmp/phase-status81",
    "tmp/phase-release74",
    "tmp/phase-hangsynth72",
    "tmp/phase-health102",
    "tmp/phase-assets91",
    "tmp/phase-stockready12",
    "tmp/phase-push174",
    "tmp/phase-tmpimage89",
    "tmp/phase-tmpimage88",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets92",
    "tmp/phase-status80",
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
