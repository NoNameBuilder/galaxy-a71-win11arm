#!/usr/bin/env python3
"""TMPIMAGE82 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE82-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage82")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7679750",
    "NONZERO_TOTAL_BYTES_DU 1366826774",
    "ALL_PHASE_DU_TOTAL 1367149605",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7679750-7622904=56846",
    "1366826774-1366769928=56846",
    "1367149605-1367092759=56846",
    "30-28=2",
    "8-6=2",
    "22-22=0",
    "2641+5123=7764",
    "36322+16721+2224+9343+0=64610",
    "64610-7764=56846",
    "11997+1668659+117808+5816676+36322+16721+2224+9343=7679750",
    "430722241+929689528+117808+6232587+36322+16721+2224+9343=1366826774",
    "1366826774+322831=1367149605",
    "8334594048-8339529728=-4935680",
    "8334594048-8348786688=-14192640",
    "8334594048-8350412800=-15818752",
    "8334594048-8367316992=-32722944",
    "8334594048-8361074688=-26480640",
    "8334594048-8359256064=-24662016",
    "8334594048-8362643456=-28049408",
    "8334594048-8364392448=-29798400",
    "8334594048-8364212224=-29618176",
    "8334594048",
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
    "43125",
    "15861",
    "6376",
    "18887",
    "2641",
    "5123",
    "36322",
    "16721",
    "2224",
    "9343",
    "56846",
    "64610",
    "7764",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.587",
    "17.092",
    "15.591",
    "15.609",
    "17.113",
    "15.613",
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
    "TMPIMAGE81-AUDIT.md",
    "tmp/phase-status76",
    "tmp/phase-release69",
    "tmp/phase-hangsynth68",
    "tmp/phase-health95",
    "tmp/phase-outcomerc7",
    "tmp/phase-photorec10",
    "tmp/phase-assets85",
    "tmp/phase-push170",
    "tmp/phase-tmpimage82",
    "tmp/phase-tmpimage81",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets84",
    "tmp/phase-release68",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
