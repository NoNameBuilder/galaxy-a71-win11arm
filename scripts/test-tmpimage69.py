#!/usr/bin/env python3
"""TMPIMAGE69 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE69-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage69")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7681827",
    "NONZERO_TOTAL_BYTES_DU 1366828851",
    "ALL_PHASE_DU_TOTAL 1367151682",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7681827-7618332=63495",
    "1366828851-1366765356=63495",
    "1367151682-1367088187=63495",
    "30-27=3",
    "8-6=2",
    "22-21=1",
    "2522+39244+8482+16083-2836=63495",
    "11997+2522+39244+16439+117808+8482+1668659+5816676=7681827",
    "430722241+2522+39244+16439+117808+8482+929689528+6232587=1366828851",
    "1366828851+322831=1367151682",
    "8403927040-8412061696=-8134656",
    "8403927040-8417214464=-13287424",
    "8403927040-8416505856=-12578816",
    "8403927040-8421810176=-17883136",
    "8403927040-8427536384=-23609344",
    "8403927040-8423161856=-19234816",
    "8403927040-8421191680=-17264640",
    "8403927040-8427184128=-23257088",
    "8403927040-8442720256=-38793216",
    "8403927040-8446853120=-42926080",
    "8403927040-8456630272=-52703232",
    "8403927040-8462839808=-58912768",
    "8403927040-8465141760=-61214720",
    "8403927040-8426840064=-22913024",
    "8403927040",
    "8412061696",
    "8417214464",
    "8416505856",
    "8421810176",
    "8427536384",
    "8423161856",
    "8421191680",
    "8426840064",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "16526",
    "3790",
    "8034",
    "18576",
    "2522",
    "39244",
    "8482",
    "16439",
    "16083",
    "2836",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.946",
    "17.450",
    "15.950",
    "15.990",
    "17.495",
    "15.994",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS75-AUDIT.md",
    "TMPIMAGE68-AUDIT.md",
    "tmp/phase-hangsynth59",
    "tmp/phase-health87",
    "tmp/phase-push160",
    "tmp/phase-pitgate8",
    "tmp/phase-assets75",
    "tmp/phase-release60",
    "tmp/phase-status68",
    "tmp/phase-tmpimage69",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets74",
    "tmp/phase-hangsynth59",
    "tmp/phase-status68",
    "tmp/phase-tmpimage68",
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
