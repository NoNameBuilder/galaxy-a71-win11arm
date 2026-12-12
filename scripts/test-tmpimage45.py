#!/usr/bin/env python3
"""TMPIMAGE45 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE45-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage45")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7676223",
    "NONZERO_TOTAL_BYTES_DU 1366823247",
    "ALL_PHASE_DU_TOTAL 1367146078",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7676223-7620564=55659",
    "1366823247-1366767588=55659",
    "1367146078-1367090419=55659",
    "30-26=4",
    "8-5=3",
    "22-21=1",
    "-5424+2721+35651+16590+6121=55659",
    "1668659+11997+5816676+117808+2721+35651+16590+6121=7676223",
    "929689528+430722241+6232587+117808+2721+35651+16590+6121=1366823247",
    "1366823247+322831=1367146078",
    "8956813312-8962940928=-6127616",
    "8956813312-8961400832=-4587520",
    "8956813312-8960757760=-3944448",
    "8956813312-8968187904=-11374592",
    "8956813312-8974204928=-17391616",
    "8956813312",
    "8962940928",
    "8961400832",
    "8960757760",
    "8968187904",
    "8974204928",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "5424",
    "35711",
    "17155",
    "6962",
    "14429",
    "17300",
    "2721",
    "35651",
    "16590",
    "6121",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.726",
    "18.230",
    "16.730",
    "16.781",
    "18.285",
    "16.785",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-release41",
    "tmp/phase-hangsynth44",
    "tmp/phase-assets52",
    "tmp/phase-push139",
    "tmp/phase-stockready3",
    "tmp/phase-health71",
    "tmp/phase-status51",
    "tmp/phase-tmpimage45",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets53",
    "tmp/phase-tmpimage44",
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
        os.remove(seed)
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
