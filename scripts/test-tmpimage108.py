#!/usr/bin/env python3
"""TMPIMAGE108 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE108-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage108")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7620759",
    "NONZERO_TOTAL_BYTES_DU 1366767783",
    "ALL_PHASE_DU_TOTAL 1367090614",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7620759-7634525=-13766",
    "1366767783-1366781549=-13766",
    "1367090614-1367104380=-13766",
    "28-30=-2",
    "6-6=0",
    "22-24=-2",
    "3142+0+2477=5619",
    "3008+16377+0+0+0=19385",
    "5619-19385=-13766",
    "3142+11997+1668659+117808+5816676+2477=7620759",
    "3142+430722241+929689528+117808+6232587+2477=1366767783",
    "1366767783+322831=1367090614",
    "8177037312-8185745408=-8708096",
    "8177037312-8195440640=-18403328",
    "8177037312-8203653120=-26615808",
    "8177037312",
    "8185745408",
    "8195440640",
    "8203653120",
    "DF_FREE_LIVE 8177037312",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "45064",
    "28834",
    "15971",
    "16921",
    "41457",
    "26886",
    "16387",
    "19514",
    "19898",
    "4280",
    "19726",
    "3142",
    "2477",
    "3008",
    "16377",
    "5619",
    "19385",
    "-13766",
    "9.849",
    "9.725",
    "7.614",
    "2026-12-12T05:33:43+02:00",
    "2026-12-11T05:33:43+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "14.882",
    "16.386",
    "14.885",
    "14.912",
    "16.416",
    "14.916",
    "14.944",
    "16.448",
    "14.948",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS107",
    "TMPIMAGE107-AUDIT.md",
    "tmp/phase-status92",
    "tmp/phase-release89",
    "tmp/phase-hangsynth83",
    "tmp/phase-health117",
    "tmp/phase-assets107",
    "tmp/phase-devsess17",
    "tmp/phase-push186",
    "tmp/phase-tmpimage108",
    "tmp/phase-tmpimage107",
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
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 28(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
