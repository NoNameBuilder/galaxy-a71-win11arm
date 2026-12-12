#!/usr/bin/env python3
"""TMPIMAGE87 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE87-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage87")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7657504",
    "NONZERO_TOTAL_BYTES_DU 1366804528",
    "ALL_PHASE_DU_TOTAL 1367127359",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7657504-7621233=36271",
    "1366804528-1366768257=36271",
    "1367127359-1367091088=36271",
    "27-27=0",
    "6-5=1",
    "21-22=-1",
    "3692+38672=42364",
    "42364-6093=36271",
    "3692+11997+1668659+38672+117808+5816676=7657504",
    "3692+430722241+929689528+38672+117808+6232587=1366804528",
    "1366804528+322831=1367127359",
    "8302305280-8309407744=-7102464",
    "8302305280-8316211200=-13905920",
    "8302305280-8326676480=-24371200",
    "8302305280-8327221248=-24915968",
    "8302305280-8334594048=-32288768",
    "8302305280-8333631488=-31326208",
    "8302305280-8339529728=-37224448",
    "8302305280-8348786688=-46481408",
    "8302305280-8350412800=-48107520",
    "8302305280-8367316992=-65011712",
    "8302305280-8361074688=-58769408",
    "8302305280-8359256064=-56950784",
    "8302305280-8362643456=-60338176",
    "8302305280-8364392448=-62087168",
    "8302305280-8364212224=-61906944",
    "8302305280-8324988928=-22683648",
    "8302305280-8324661248=-22355968",
    "8302305280-8316583936=-14278656",
    "8302305280-8316366848=-14061568",
    "8302305280-8318758912=-16453632",
    "8302305280-8316108800=-13803520",
    "8302305280",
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
    "47997",
    "27845",
    "16171",
    "19317",
    "3845",
    "20348",
    "3692",
    "38672",
    "42364",
    "36271",
    "9.268",
    "7.033",
    "2026-12-12T04:58:50+02:00",
    "2026-12-11T04:58:50+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.463",
    "16.967",
    "15.467",
    "15.484",
    "16.988",
    "15.488",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS90-AUDIT.md",
    "TMPIMAGE86-AUDIT.md",
    "tmp/phase-status79",
    "tmp/phase-release72",
    "tmp/phase-hangsynth71",
    "tmp/phase-health99",
    "tmp/phase-assets90",
    "tmp/phase-devsess13",
    "tmp/phase-push172",
    "tmp/phase-tmpimage87",
    "tmp/phase-tmpimage86",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
