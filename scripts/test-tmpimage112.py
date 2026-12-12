#!/usr/bin/env python3
"""TMPIMAGE112 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE112-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage112")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 23",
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
    "7659179-7615140=44039",
    "1366806203-1366762164=44039",
    "1367129034-1367084995=44039",
    "29-26=3",
    "6-4=2",
    "23-22=1",
    "3731+40308=44039",
    "0+44039=44039",
    "44039-0=44039",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "3731+11997+1668659+40308+117808+5816676=7659179",
    "3731+430722241+929689528+40308+117808+6232587=1366806203",
    "1366806203+322831=1367129034",
    "8157925376-8160088064=-2162688",
    "8157925376-8168878080=-10952704",
    "8157925376-8172888064=-14962688",
    "8157925376-8177037312=-19111936",
    "8157925376-8185745408=-27820032",
    "8157925376-8195440640=-37515264",
    "8157925376",
    "8160088064",
    "8168878080",
    "8172888064",
    "8177037312",
    "8185745408",
    "8195440640",
    "DF_FREE_LIVE 8157925376",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3731",
    "40308",
    "44039",
    "43510",
    "27941",
    "27897",
    "16072",
    "21894",
    "12782",
    "4179",
    "15443",
    "20802",
    "8768",
    "19058",
    "44567",
    "-2162688",
    "9.929",
    "9.805",
    "7.695",
    "10.552",
    "2026-12-12T05:38:32+02:00",
    "2026-12-11T05:38:32+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "14.801",
    "16.306",
    "14.805",
    "14.818",
    "16.323",
    "14.822",
    "14.843",
    "16.347",
    "14.847",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS110-AUDIT.md",
    "TMPIMAGE111-AUDIT.md",
    "tmp/phase-status95",
    "tmp/phase-release92",
    "tmp/phase-hangsynth86",
    "tmp/phase-health121",
    "tmp/phase-assets110",
    "tmp/phase-stocksess17",
    "tmp/phase-push187",
    "tmp/phase-tmpimage112",
    "tmp/phase-tmpimage111",
    "tmp/phase-status94",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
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
        # only rmdir if empty (census script may remain in normal seed run)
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
