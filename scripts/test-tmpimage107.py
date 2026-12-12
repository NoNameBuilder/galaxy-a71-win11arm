#!/usr/bin/env python3
"""TMPIMAGE107 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE107-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage107")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7634525",
    "NONZERO_TOTAL_BYTES_DU 1366781549",
    "ALL_PHASE_DU_TOTAL 1367104380",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7634525-7626248=8277",
    "1366781549-1366773272=8277",
    "1367104380-1367096103=8277",
    "30-29=1",
    "6-7=-1",
    "24-22=2",
    "3008+16377+0+0+0=19385",
    "2495+2448+0+6165=11108",
    "19385-11108=8277",
    "3008+11997+1668659+16377+117808+5816676=7634525",
    "3008+430722241+929689528+16377+117808+6232587=1366781549",
    "1366781549+322831=1367104380",
    "8185745408-8195440640=-9695232",
    "8185745408-8203653120=-17907712",
    "8185745408-8198754304=-13008896",
    "8185745408",
    "8195440640",
    "8203653120",
    "8198754304",
    "DF_FREE_LIVE 8185745408",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "41457",
    "28775",
    "16373",
    "22711",
    "15725",
    "12951",
    "4131",
    "20309",
    "26886",
    "3008",
    "16377",
    "2495",
    "2448",
    "6165",
    "19385",
    "11108",
    "8277",
    "9.818",
    "9.694",
    "7.584",
    "2026-12-12T05:31:53+02:00",
    "2026-12-11T05:31:53+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "14.912",
    "16.416",
    "14.916",
    "14.944",
    "16.448",
    "14.948",
    "14.974",
    "16.478",
    "14.978",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS105",
    "TMPIMAGE106-AUDIT.md",
    "tmp/phase-status92",
    "tmp/phase-release88",
    "tmp/phase-hangsynth82",
    "tmp/phase-health116",
    "tmp/phase-assets105",
    "tmp/phase-pitgate15",
    "tmp/phase-push185",
    "tmp/phase-tmpimage107",
    "tmp/phase-tmpimage106",
    "tmp/phase-status91",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets106",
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
