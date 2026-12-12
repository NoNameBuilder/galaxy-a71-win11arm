#!/usr/bin/env python3
"""TMPIMAGE85 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE85-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage85")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7659179",
    "NONZERO_TOTAL_BYTES_DU 1366806203",
    "ALL_PHASE_DU_TOTAL 1367129034",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7659179-7630309=28870",
    "1366806203-1366777333=28870",
    "1367129034-1367100164=28870",
    "30-31=-1",
    "6-7=-1",
    "24-24=0",
    "3346+4324+7499=15169",
    "2616+41423=44039",
    "44039-15169=28870",
    "2616+11997+1668659+41423+117808+5816676=7659179",
    "2616+430722241+929689528+41423+117808+6232587=1366806203",
    "1366806203+322831=1367129034",
    "8316211200-8326676480=-10465280",
    "8316211200-8327221248=-11010048",
    "8316211200-8334594048=-18382848",
    "8316211200-8333631488=-17420288",
    "8316211200-8339529728=-23318528",
    "8316211200-8348786688=-32575488",
    "8316211200-8350412800=-34201600",
    "8316211200-8367316992=-51105792",
    "8316211200-8361074688=-44863488",
    "8316211200-8359256064=-43044864",
    "8316211200-8362643456=-46432256",
    "8316211200-8364392448=-48181248",
    "8316211200-8364212224=-48001024",
    "8316211200-8324988928=-8777728",
    "8316211200-8324661248=-8450048",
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
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "19994",
    "9330",
    "20120",
    "3346",
    "4324",
    "7499",
    "2616",
    "41423",
    "15169",
    "44039",
    "28870",
    "9.219",
    "6.985",
    "2026-12-12T04:55:56+02:00",
    "2026-12-11T04:55:56+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.511",
    "17.016",
    "15.515",
    "15.539",
    "17.043",
    "15.543",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS86-AUDIT.md",
    "ASSETS87-AUDIT.md",
    "TMPIMAGE84-AUDIT.md",
    "tmp/phase-status78",
    "tmp/phase-release71",
    "tmp/phase-hangsynth70",
    "tmp/phase-assets86",
    "tmp/phase-assets87",
    "tmp/phase-stockready11",
    "tmp/phase-push171",
    "tmp/phase-tmpimage85",
    "tmp/phase-tmpimage84",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-health98",
    "tmp/phase-status77",
    "tmp/phase-hangsynth69",
    "tmp/phase-release70",
    "tmp/phase-shafix62",
    "tmp/phase-shafix63",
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
