#!/usr/bin/env python3
"""TMPIMAGE67 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE67-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage67")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7616611",
    "NONZERO_TOTAL_BYTES_DU 1366763635",
    "ALL_PHASE_DU_TOTAL 1367086466",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7616611-7617640=-1029",
    "1366763635-1366764664=-1029",
    "1367086466-1367087495=-1029",
    "27-26=1",
    "5-5=0",
    "22-21=1",
    "1471-2500=-1029",
    "11997+1668659+1471+117808+5816676=7616611",
    "430722241+929689528+1471+117808+6232587=1366763635",
    "1366763635+322831=1367086466",
    "8421810176-8427536384=-5726208",
    "8421810176-8423161856=-1351680",
    "8421810176-8421191680=618496",
    "8421810176-8427184128=-5373952",
    "8421810176-8442720256=-20910080",
    "8421810176-8446853120=-25042944",
    "8421810176-8456630272=-34820096",
    "8421810176-8462839808=-41029632",
    "8421810176-8465141760=-43331584",
    "8421810176-8426840064=-5029888",
    "8421810176",
    "8427536384",
    "8427184128",
    "8423161856",
    "8421191680",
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
    "8332",
    "42679",
    "32989",
    "17448",
    "15978",
    "17957",
    "1471",
    "2500",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.024",
    "17.528",
    "16.028",
    "16.056",
    "17.560",
    "16.060",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS73-AUDIT.md",
    "TMPIMAGE66-AUDIT.md",
    "tmp/phase-phoneready9",
    "tmp/phase-status66",
    "tmp/phase-release58",
    "tmp/phase-hangsynth58",
    "tmp/phase-assets73",
    "tmp/phase-health86",
    "tmp/phase-push158",
    "tmp/phase-tmpimage67",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-health85",
    "tmp/phase-tmpimage66",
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
