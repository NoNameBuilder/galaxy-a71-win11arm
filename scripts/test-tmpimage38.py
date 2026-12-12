#!/usr/bin/env python3
"""TMPIMAGE38 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE38-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage38")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7617649",
    "NONZERO_TOTAL_BYTES_DU 1366764673",
    "ALL_PHASE_DU_TOTAL 1367087504",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7617649-7668224=-50575",
    "1366764673-1366815248=-50575",
    "1367087504-1367138079=-50575",
    "28-28=0",
    "5-7=-2",
    "23-21=2",
    "1668659+11997+5816676+117808+2509=7617649",
    "929689528+430722241+6232587+117808+2509=1366764673",
    "1366764673+322831=1367087504",
    "2509-41601-3152-8331=-50575",
    "8993738752-8996335616=-2596864",
    "8993738752-8999919616=-6180864",
    "8993738752-9004142592=-10403840",
    "8993738752-9002307584=-8568832",
    "8993738752-9001795584=-8056832",
    "8993738752-9000046592=-6307840",
    "8993738752-9011712000=-17973248",
    "8993738752-9014657024=-20918272",
    "8993738752-9012002816=-18264064",
    "8993738752",
    "8996335616",
    "8999919616",
    "9004142592",
    "9002307584",
    "9001795584",
    "9000046592",
    "9011712000",
    "9014657024",
    "9012002816",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "2509",
    "41601",
    "3152",
    "8331",
    "4020",
    "40355",
    "15474",
    "9835",
    "5355",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.040",
    "18.544",
    "17.044",
    "17.081",
    "18.586",
    "17.085",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-push133",
    "tmp/phase-status46",
    "tmp/phase-release37",
    "tmp/phase-assets47",
    "tmp/phase-hangsynth41",
    "tmp/phase-stocksess4",
    "tmp/phase-statusrc2",
    "tmp/phase-tmpimage38",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage37",
    "tmp/phase-hangsynth40",
    "tmp/phase-pitgate3",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
