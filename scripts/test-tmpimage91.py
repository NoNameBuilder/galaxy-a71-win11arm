#!/usr/bin/env python3
"""TMPIMAGE91 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE91-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage91")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7621538",
    "NONZERO_TOTAL_BYTES_DU 1366768562",
    "ALL_PHASE_DU_TOTAL 1367091393",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7621538-7615140=6398",
    "1366768562-1366762164=6398",
    "1367091393-1367084995=6398",
    "30-27=3",
    "6-4=2",
    "24-23=1",
    "4467+1931=6398",
    "11997+1668659+117808+5816676+4467+1931=7621538",
    "430722241+929689528+117808+6232587+4467+1931=1366768562",
    "1366768562+322831=1367091393",
    "8279711744-8288002048=-8290304",
    "8279711744-8288337920=-8626176",
    "8279711744-8294342656=-14630912",
    "8279711744-8302305280=-22593536",
    "8279711744-8309407744=-29696000",
    "8279711744-8316211200=-36499456",
    "8279711744-8326676480=-46964736",
    "8279711744-8327221248=-47509504",
    "8279711744-8334594048=-54882304",
    "8279711744-8302419968=-22708224",
    "8279711744-8302047232=-22335488",
    "8279711744-8293601280=-13889536",
    "8279711744-8260710400=19001344",
    "8279711744-8284782592=-5070848",
    "8279711744-8287694848=-7983104",
    "8279711744",
    "8288002048",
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
    "8284782592",
    "8287694848",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "18821",
    "28144",
    "11673",
    "18328",
    "6896",
    "4467",
    "1931",
    "6398",
    "9.387",
    "7.152",
    "2026-12-12T05:05:58+02:00",
    "2026-12-11T05:05:58+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.344",
    "16.848",
    "15.348",
    "15.374",
    "16.878",
    "15.378",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS93-AUDIT.md",
    "TMPIMAGE90-AUDIT.md",
    "tmp/phase-status82",
    "tmp/phase-release75",
    "tmp/phase-hangsynth73",
    "tmp/phase-health104",
    "tmp/phase-assets93",
    "tmp/phase-stocksess13",
    "tmp/phase-push175",
    "tmp/phase-shafix64",
    "tmp/phase-tmpimage91",
    "tmp/phase-tmpimage90",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-status81",
    "tmp/phase-pitgate12",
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
