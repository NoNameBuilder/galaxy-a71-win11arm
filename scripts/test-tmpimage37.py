#!/usr/bin/env python3
"""TMPIMAGE37 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE37-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage37")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7668224",
    "NONZERO_TOTAL_BYTES_DU 1366815248",
    "ALL_PHASE_DU_TOTAL 1367138079",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7668224-7620328=47896",
    "1366815248-1366767352=47896",
    "1367138079-1367090183=47896",
    "28-28=0",
    "7-5=2",
    "21-23=-2",
    "1668659+11997+5816676+117808+41601+3152+8331=7668224",
    "929689528+430722241+6232587+117808+41601+3152+8331=1366815248",
    "1366815248+322831=1367138079",
    "41601+3152+8331-5188=47896",
    "8996335616-9004142592=-7806976",
    "8996335616-9002307584=-5971968",
    "8996335616-9001795584=-5459968",
    "8996335616-9011712000=-15376384",
    "8996335616-9014657024=-18321408",
    "8996335616-9012002816=-15667200",
    "8996335616-9015201792=-18866176",
    "8996335616-9014599680=-18264064",
    "8996335616-9004843008=-8507392",
    "8996335616-9005064192=-8728576",
    "8996335616",
    "9004142592",
    "9002307584",
    "9001795584",
    "9011712000",
    "9014657024",
    "9012002816",
    "9015201792",
    "9014599680",
    "9004843008",
    "9005064192",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "41601",
    "3152",
    "8331",
    "5188",
    "35236",
    "16418",
    "3724",
    "5881",
    "4785",
    "17553",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.081",
    "18.586",
    "17.085",
    "17.115",
    "18.619",
    "17.119",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-hangsynth40",
    "tmp/phase-release36",
    "tmp/phase-assets46",
    "tmp/phase-push132",
    "tmp/phase-status46",
    "tmp/phase-stockready2",
    "tmp/phase-shafix54",
    "tmp/phase-tmpimage37",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage36",
    "tmp/phase-health64",
    "tmp/phase-push133",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
