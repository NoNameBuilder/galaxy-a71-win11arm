#!/usr/bin/env python3
"""TMPIMAGE60 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE60-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage60")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7625558",
    "NONZERO_TOTAL_BYTES_DU 1366772582",
    "ALL_PHASE_DU_TOTAL 1367095413",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7625558-7641744=-16186",
    "1366772582-1366788768=-16186",
    "1367095413-1367111599=-16186",
    "29-29=0",
    "7-6=1",
    "22-23=-1",
    "2336+4455+3627-2435-24169=-16186",
    "2336+11997+4455+3627+1668659+117808+5816676=7625558",
    "2336+430722241+4455+3627+929689528+117808+6232587=1366772582",
    "1366772582+322831=1367095413",
    "8465141760-8466755584=-1613824",
    "8465141760-8473686016=-8544256",
    "8465141760-8487600128=-22458368",
    "8465141760-8495206400=-30064640",
    "8465141760-8500531200=-35389440",
    "8465141760-8503881728=-38739968",
    "8465141760-8511963136=-46821376",
    "8465141760-8513777664=-48635904",
    "8465141760-8518135808=-52994048",
    "8465141760-8523534336=-58392576",
    "8465141760-8529780736=-64638976",
    "8465141760",
    "8466755584",
    "8473686016",
    "8487600128",
    "8495206400",
    "8500531200",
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
    "133725",
    "31467",
    "39103",
    "16700",
    "3639",
    "19113",
    "2435",
    "2336",
    "4455",
    "3627",
    "24169",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.230",
    "17.734",
    "16.234",
    "16.294",
    "17.799",
    "16.298",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS67-AUDIT.md",
    "TMPIMAGE59-AUDIT.md",
    "tmp/phase-hangsynth52",
    "tmp/phase-release53",
    "tmp/phase-status62",
    "tmp/phase-phoneready8",
    "tmp/phase-assets67",
    "tmp/phase-health81",
    "tmp/phase-push152",
    "tmp/phase-tmpimage60",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets66",
    "tmp/phase-health80",
    "tmp/phase-status61",
    "tmp/phase-tmpimage59",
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
