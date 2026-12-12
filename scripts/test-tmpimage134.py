#!/usr/bin/env python3
"""TMPIMAGE134 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE134-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage134")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7634815",
    "NONZERO_TOTAL_BYTES_DU 1366781839",
    "ALL_PHASE_DU_TOTAL 1367104670",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7634815-7701575=-66760",
    "1366781839-1366848599=-66760",
    "1367104670-1367171430=-66760",
    "27-28=-1",
    "5-6=-1",
    "22-22=0",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+19675=7634815",
    "1366762164+19675=1366781839",
    "1366848599+322831=1367171430",
    "7701575-86435=7615140",
    "1366848599-86435=1366762164",
    "1367171430-86435=1367084995",
    "34648+51787=86435",
    "19675-86435=-66760",
    "8030666752-8034557952=-3891200",
    "8030666752-8042741760=-12075008",
    "8030666752-8050077696=-19410944",
    "8030666752-8066498560=-35831808",
    "8030666752",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 8030666752",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "34648",
    "51787",
    "19675",
    "86435",
    "-66760",
    "-3891200",
    "-12075008",
    "-19410944",
    "-35831808",
    "10.669",
    "10.545",
    "8.434",
    "11.292",
    "2026-12-12T06:22:56+02:00",
    "2026-12-11T06:22:56+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.061",
    "15.566",
    "14.065",
    "14.087",
    "15.591",
    "14.091",
    "14.116",
    "15.620",
    "14.120",
    "14.162",
    "15.667",
    "14.166",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS131-AUDIT.md",
    "TMPIMAGE133-AUDIT.md",
    "tmp/phase-status111",
    "tmp/phase-release111",
    "tmp/phase-hangsynth103",
    "tmp/phase-health138",
    "tmp/phase-assets131",
    "tmp/phase-phoneready22",
    "tmp/phase-push203",
    "tmp/phase-tmpimage134",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets130",
    "tmp/phase-hangsynth102",
    "tmp/phase-push202",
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
