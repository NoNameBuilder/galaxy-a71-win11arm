#!/usr/bin/env python3
"""TMPIMAGE83 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE83-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage83")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7636066",
    "NONZERO_TOTAL_BYTES_DU 1366783090",
    "ALL_PHASE_DU_TOTAL 1367105921",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7636066-7679750=-43684",
    "1366783090-1366826774=-43684",
    "1367105921-1367149605=-43684",
    "29-30=-1",
    "7-8=-1",
    "22-22=0",
    "36322+16721+2224=55267",
    "2727+7499=10226",
    "10226+1357=11583",
    "11583-55267=-43684",
    "11997+1668659+117808+5816676+2727+7499+10700=7636066",
    "430722241+929689528+117808+6232587+2727+7499+10700=1366783090",
    "1366783090+322831=1367105921",
    "8327221248-8334594048=-7372800",
    "8327221248-8333631488=-6410240",
    "8327221248-8339529728=-12308480",
    "8327221248-8348786688=-21565440",
    "8327221248-8350412800=-23191552",
    "8327221248-8367316992=-40095744",
    "8327221248-8361074688=-33853440",
    "8327221248-8359256064=-32034816",
    "8327221248-8362643456=-35422208",
    "8327221248-8364392448=-37171200",
    "8327221248-8364212224=-36990976",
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
    "30970",
    "19218",
    "15468",
    "19737",
    "43125",
    "15861",
    "12158",
    "36322",
    "16721",
    "2224",
    "2727",
    "7499",
    "10700",
    "9343",
    "1357",
    "55267",
    "10226",
    "11583",
    "43684",
    "9.165",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.566",
    "17.070",
    "15.570",
    "15.587",
    "17.092",
    "15.591",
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
    "TMPIMAGE82-AUDIT.md",
    "tmp/phase-status77",
    "tmp/phase-release69",
    "tmp/phase-assets85",
    "tmp/phase-health96",
    "tmp/phase-phoneready12",
    "tmp/phase-hangsynth69",
    "tmp/phase-push170",
    "tmp/phase-tmpimage83",
    "tmp/phase-tmpimage82",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-hangsynth68",
    "tmp/phase-health95",
    "tmp/phase-photorec10",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
