#!/usr/bin/env python3
"""TMPIMAGE19 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE19-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage19")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7642486",
    "NONZERO_TOTAL_BYTES_DU 1366789510",
    "ALL_PHASE_DU_TOTAL 1367112341",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7642486-7618662=23824",
    "27346-3522=23824",
    "27-28=-1",
    "5-5=0",
    "22-23=-1",
    "1366789510-1366765686=23824",
    "1367112341-1367088517=23824",
    "-3522+27346=23824",
    "8795750400-8794882048=868352",
    "8795750400-8800714752=-4964352",
    "8795750400-8406749184=389001216",
    "8795750400-7441920000=1353830400",
    "8488845312",
    "8800714752",
    "8795750400",
    "8794882048",
    "8406749184",
    "929689528",
    "430722241",
    "6232587",
    "27346",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.718",
    "19.222",
    "17.722",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-release27",
    "tmp/phase-push114",
    "tmp/phase-status35",
    "tmp/phase-health51",
    "tmp/phase-assets30",
    "tmp/phase-hangsynth31",
    "tmp/phase-guide43",
    "tmp/phase-tmpimage19",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-muperfect",
    "tmp/phase-assets31",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
