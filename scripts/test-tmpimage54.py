#!/usr/bin/env python3
"""TMPIMAGE54 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE54-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage54")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7617223",
    "NONZERO_TOTAL_BYTES_DU 1366764247",
    "ALL_PHASE_DU_TOTAL 1367087078",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7617223-7617807=-584",
    "1366764247-1366764831=-584",
    "1367087078-1367087662=-584",
    "28-30=-2",
    "5-5=0",
    "23-25=-2",
    "2083-2667=-584",
    "2083+11997+1668659+117808+5816676=7617223",
    "2083+430722241+929689528+117808+6232587=1366764247",
    "1366764247+322831=1367087078",
    "8503881728-8511963136=-8081408",
    "8503881728-8513777664=-9895936",
    "8503881728-8518135808=-14254080",
    "8503881728-8523534336=-19652608",
    "8503881728-8529780736=-25899008",
    "8503881728",
    "8511963136",
    "8513777664",
    "8518135808",
    "8523534336",
    "8529780736",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "36687",
    "48149",
    "10996",
    "18335",
    "2083",
    "2667",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.445",
    "17.949",
    "16.449",
    "16.474",
    "17.978",
    "16.478",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS61-AUDIT.md",
    "TMPIMAGE53-AUDIT.md",
    "tmp/phase-release48",
    "tmp/phase-hangsynth49",
    "tmp/phase-status57",
    "tmp/phase-photorec5",
    "tmp/phase-assets61",
    "tmp/phase-health77",
    "tmp/phase-push145",
    "tmp/phase-tmpimage54",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets60",
    "tmp/phase-health76",
    "tmp/phase-push144",
    "tmp/phase-outcomerc2",
    "tmp/phase-tmpimage53",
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
