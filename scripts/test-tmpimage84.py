#!/usr/bin/env python3
"""TMPIMAGE84 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE84-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage84")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7630309",
    "NONZERO_TOTAL_BYTES_DU 1366777333",
    "ALL_PHASE_DU_TOTAL 1367100164",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7630309-7636066=-5757",
    "1366777333-1366783090=-5757",
    "1367100164-1367105921=-5757",
    "31-29=2",
    "7-7=0",
    "24-22=2",
    "2727+10700=13427",
    "3346+4324=7670",
    "7670-13427=-5757",
    "3346+11997+1668659+117808+5816676+4324+7499=7630309",
    "3346+430722241+929689528+117808+6232587+4324+7499=1366777333",
    "1366777333+322831=1367100164",
    "8326676480-8327221248=-544768",
    "8326676480-8334594048=-7917568",
    "8326676480-8333631488=-6955008",
    "8326676480-8339529728=-12853248",
    "8326676480-8348786688=-22110208",
    "8326676480-8350412800=-23736320",
    "8326676480-8367316992=-40640512",
    "8326676480-8361074688=-34398208",
    "8326676480-8359256064=-32579584",
    "8326676480-8362643456=-35966976",
    "8326676480-8364392448=-37715968",
    "8326676480-8364212224=-37535744",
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
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "46284",
    "19275",
    "19460",
    "31220",
    "9463",
    "4088",
    "19764",
    "15468",
    "30970",
    "2727",
    "10700",
    "3346",
    "4324",
    "7499",
    "13427",
    "7670",
    "5757",
    "9.192",
    "6.957",
    "2026-12-12T04:54:18+02:00",
    "2026-12-11T04:54:18+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.539",
    "17.043",
    "15.543",
    "15.566",
    "17.070",
    "15.570",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS85-AUDIT.md",
    "TMPIMAGE83-AUDIT.md",
    "tmp/phase-status77",
    "tmp/phase-assets85",
    "tmp/phase-health97",
    "tmp/phase-release70",
    "tmp/phase-phoneready12",
    "tmp/phase-hangsynth69",
    "tmp/phase-push170",
    "tmp/phase-tmpimage84",
    "tmp/phase-tmpimage83",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets86",
    "tmp/phase-release69",
    "tmp/phase-shafix62",
    "tmp/phase-shafix63",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
