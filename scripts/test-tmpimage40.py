#!/usr/bin/env python3
"""TMPIMAGE40 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE40-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage40")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7629088",
    "NONZERO_TOTAL_BYTES_DU 1366776112",
    "ALL_PHASE_DU_TOTAL 1367098943",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7629088-7641169=-12081",
    "1366776112-1366788193=-12081",
    "1367098943-1367111024=-12081",
    "29-29=0",
    "7-7=0",
    "22-22=0",
    "1668659+11997+5816676+117808+2863+2292+8793=7629088",
    "929689528+430722241+6232587+117808+2863+2292+8793=1366776112",
    "1366776112+322831=1367098943",
    "2863+2292-2190-15046=-12081",
    "8994402304-8989331456=5070848",
    "8994402304-8993738752=663552",
    "8994402304-8990584832=3817472",
    "8994402304-8990281728=4120576",
    "8994402304-8996335616=-1933312",
    "8994402304-8999919616=-5517312",
    "8994402304-9004142592=-9740288",
    "8994402304",
    "8989331456",
    "8993738752",
    "8990584832",
    "8990281728",
    "8996335616",
    "8999919616",
    "9004142592",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "2190",
    "15046",
    "2863",
    "2292",
    "8793",
    "44673",
    "19707",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.978",
    "18.482",
    "16.982",
    "17.006",
    "18.511",
    "17.010",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-status47",
    "tmp/phase-release38",
    "tmp/phase-hangsynth42",
    "tmp/phase-assets49",
    "tmp/phase-devsess5",
    "tmp/phase-push136",
    "tmp/phase-health66",
    "tmp/phase-tmpimage40",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage39",
    "tmp/phase-assets48",
    "tmp/phase-health65",
    "tmp/phase-push135",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
