#!/usr/bin/env python3
"""TMPIMAGE51 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE51-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage51")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7721162",
    "NONZERO_TOTAL_BYTES_DU 1366868186",
    "ALL_PHASE_DU_TOTAL 1367191017",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7721162-7630865=90297",
    "1366868186-1366777889=90297",
    "1367191017-1367100720=90297",
    "30-29=1",
    "8-6=2",
    "22-23=-1",
    "2651+1605+20+101746=106022",
    "13596+2129=15725",
    "106022-15725=90297",
    "1668659+11997+5816676+117808+2651+1605+20+101746=7721162",
    "929689528+430722241+6232587+117808+2651+1605+20+101746=1366868186",
    "1366868186+322831=1367191017",
    "8518135808-8523534336=-5398528",
    "8518135808-8529780736=-11644928",
    "8518135808-8536588288=-18452480",
    "8518135808",
    "8523534336",
    "8529780736",
    "8536588288",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "36815",
    "19315",
    "46622",
    "7862",
    "19309",
    "2651",
    "1605",
    "101746",
    "13596",
    "2129",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.534",
    "18.038",
    "16.538",
    "16.570",
    "18.074",
    "16.574",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS58-AUDIT.md",
    "TMPIMAGE50-AUDIT.md",
    "tmp/phase-release46",
    "tmp/phase-assets58",
    "tmp/phase-status55",
    "tmp/phase-pitgate5",
    "tmp/phase-shafix55",
    "tmp/phase-push143",
    "tmp/phase-hangsynth48",
    "tmp/phase-tmpimage51",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets57",
    "tmp/phase-hangsynth47",
    "tmp/phase-health75",
    "tmp/phase-push142",
    "tmp/phase-tmpimage50",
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
