#!/usr/bin/env python3
"""TMPIMAGE86 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE86-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage86")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7621233",
    "NONZERO_TOTAL_BYTES_DU 1366768257",
    "ALL_PHASE_DU_TOTAL 1367091088",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7621233-7659179=-37946",
    "1366768257-1366806203=-37946",
    "1367091088-1367129034=-37946",
    "27-30=-3",
    "5-6=-1",
    "22-24=-2",
    "2616+41423=44039",
    "6093-44039=-37946",
    "6093+11997+1668659+117808+5816676=7621233",
    "6093+430722241+929689528+117808+6232587=1366768257",
    "1366768257+322831=1367091088",
    "8309407744-8316211200=-6803456",
    "8309407744-8326676480=-17268736",
    "8309407744-8327221248=-17813504",
    "8309407744-8334594048=-25186304",
    "8309407744-8333631488=-24223744",
    "8309407744-8339529728=-30121984",
    "8309407744-8348786688=-39378944",
    "8309407744-8350412800=-41005056",
    "8309407744-8367316992=-57909248",
    "8309407744-8361074688=-51666944",
    "8309407744-8359256064=-49848320",
    "8309407744-8362643456=-53235712",
    "8309407744-8364392448=-54984704",
    "8309407744-8364212224=-54804480",
    "8309407744-8324988928=-15581184",
    "8309407744-8324661248=-15253504",
    "8309407744-8316583936=-7176192",
    "8309407744-8316366848=-6959104",
    "8309407744-8318758912=-9351168",
    "8309407744-8316108800=-6701056",
    "8309407744",
    "8316211200",
    "8326676480",
    "8327221248",
    "8334594048",
    "8333631488",
    "8339529728",
    "8348786688",
    "8350412800",
    "8367316992",
    "8361074688",
    "8359256064",
    "8362643456",
    "8364392448",
    "8364212224",
    "8324988928",
    "8324661248",
    "8316583936",
    "8316366848",
    "8318758912",
    "8316108800",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "21319",
    "21616",
    "20609",
    "9024",
    "16405",
    "8480",
    "4423",
    "6093",
    "2616",
    "41423",
    "44039",
    "37946",
    "9.247",
    "7.012",
    "2026-12-12T04:57:36+02:00",
    "2026-12-11T04:57:36+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.484",
    "16.988",
    "15.488",
    "15.511",
    "17.016",
    "15.515",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS87-AUDIT.md",
    "ASSETS88-AUDIT.md",
    "TMPIMAGE85-AUDIT.md",
    "tmp/phase-status79",
    "tmp/phase-release72",
    "tmp/phase-assets87",
    "tmp/phase-assets88",
    "tmp/phase-health98",
    "tmp/phase-hangsynth71",
    "tmp/phase-pitgate11",
    "tmp/phase-push171",
    "tmp/phase-tmpimage86",
    "tmp/phase-tmpimage85",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-health99",
    "tmp/phase-status78",
    "tmp/phase-hangsynth70",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 27(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
