#!/usr/bin/env python3
"""TMPIMAGE66 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE66-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage66")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 26",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7617640",
    "NONZERO_TOTAL_BYTES_DU 1366764664",
    "ALL_PHASE_DU_TOTAL 1367087495",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7617640-7637814=-20174",
    "1366764664-1366784838=-20174",
    "1367087495-1367107669=-20174",
    "26-30=-4",
    "5-6=-1",
    "21-24=-3",
    "2500-17537-5137=-20174",
    "11997+1668659+2500+117808+5816676=7617640",
    "430722241+929689528+2500+117808+6232587=1366764664",
    "1366764664+322831=1367087495",
    "8427536384-8427184128=352256",
    "8427536384-8442720256=-15183872",
    "8427536384-8446853120=-19316736",
    "8427536384-8456630272=-29093888",
    "8427536384-8462839808=-35303424",
    "8427536384-8465141760=-37605376",
    "8427536384-8426840064=696320",
    "8427536384",
    "8427184128",
    "8442720256",
    "8446853120",
    "8456630272",
    "8462839808",
    "8465141760",
    "8426840064",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "31805",
    "18874",
    "15544",
    "3616",
    "19112",
    "2500",
    "17537",
    "5137",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.056",
    "17.560",
    "16.060",
    "16.077",
    "17.581",
    "16.081",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS72-AUDIT.md",
    "TMPIMAGE65-AUDIT.md",
    "tmp/phase-release57",
    "tmp/phase-hangsynth57",
    "tmp/phase-assets72",
    "tmp/phase-health85",
    "tmp/phase-push157",
    "tmp/phase-phoneready9",
    "tmp/phase-status66",
    "tmp/phase-tmpimage66",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-health84",
    "tmp/phase-hangsynth56",
    "tmp/phase-photorec7",
    "tmp/phase-tmpimage65",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 26(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
