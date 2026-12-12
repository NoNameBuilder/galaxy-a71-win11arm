#!/usr/bin/env python3
"""TMPIMAGE139 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE139-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage139")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7730545",
    "NONZERO_TOTAL_BYTES_DU 1366877569",
    "ALL_PHASE_DU_TOTAL 1367200400",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7730545-7628134=102411",
    "1366877569-1366775158=102411",
    "1367200400-1367097989=102411",
    "29-28=1",
    "7-6=1",
    "22-22=0",
    "58762-10225=48537",
    "2747+53896=56643",
    "56643-2769=53874",
    "53874+48537=102411",
    "7628134-2769=7625365",
    "7625365+56643=7682008",
    "7682008+48537=7730545",
    "1366775158-2769=1366772389",
    "1366772389+56643=1366829032",
    "1366829032+48537=1366877569",
    "1367097989-2769=1367095220",
    "1367095220+56643=1367151863",
    "1367151863+48537=1367200400",
    "2747+53896+11997+1668659+117808+5816676+58762=7730545",
    "2747+53896+430722241+929689528+117808+6232587+58762=1366877569",
    "1366877569+322831=1367200400",
    "7497332+117808=7615140",
    "7615140+10225=7625365",
    "1366644356+117808=1366762164",
    "1366762164+10225=1366772389",
    "8008417280-8010579968=-2162688",
    "8008417280-8018886656=-10469376",
    "8008417280-8017780736=-9363456",
    "8008417280-8023052288=-14635008",
    "8008417280-8030666752=-22249472",
    "8008417280-8034557952=-26140672",
    "8008417280-8042741760=-34324480",
    "8008417280-8050077696=-41660416",
    "8008417280-8066498560=-58081280",
    "8008417280",
    "8010579968",
    "8018886656",
    "8017780736",
    "8023052288",
    "8030666752",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 8008417280",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "2769",
    "56643",
    "53874",
    "48537",
    "102411",
    "-2162688",
    "-10469376",
    "-9363456",
    "-14635008",
    "-22249472",
    "-26140672",
    "-34324480",
    "-41660416",
    "-58081280",
    "10.822",
    "10.699",
    "8.588",
    "11.445",
    "2026-12-12T06:32:07+02:00",
    "2026-12-11T06:32:07+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.908",
    "15.412",
    "13.912",
    "13.941",
    "15.445",
    "13.945",
    "13.976",
    "15.481",
    "13.980",
    "14.009",
    "15.513",
    "14.012",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS136-AUDIT.md",
    "TMPIMAGE138-AUDIT.md",
    "tmp/phase-status114",
    "tmp/phase-release115",
    "tmp/phase-hangsynth106",
    "tmp/phase-health142",
    "tmp/phase-assets136",
    "tmp/phase-photorec21",
    "tmp/phase-push206",
    "tmp/phase-tmpimage139",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets135",
    "tmp/phase-shafix72",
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
        # ponytail: seed self-clean must not remove census scratch still needed pre-cleanup; rmdir only if empty (fails silently if census.py remains)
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
