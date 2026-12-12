#!/usr/bin/env python3
"""TMPIMAGE70 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE70-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage70")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 26",
    "NONZERO_PHASE_DIRS_LIVE 4",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7615140",
    "NONZERO_TOTAL_BYTES_DU 1366762164",
    "ALL_PHASE_DU_TOTAL 1367084995",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7615140-7681827=-66687",
    "1366762164-1366828851=-66687",
    "1367084995-1367151682=-66687",
    "26-30=-4",
    "4-8=-4",
    "22-22=0",
    "2522+39244+16439+8482=66687",
    "-2522-39244-16439-8482=-66687",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "8404451328-8403927040=524288",
    "8404451328-8412061696=-7610368",
    "8404451328-8417214464=-12763136",
    "8404451328-8416505856=-12054528",
    "8404451328-8421810176=-17358848",
    "8404451328-8427536384=-23085056",
    "8404451328-8423161856=-18710528",
    "8404451328-8421191680=-16740352",
    "8404451328-8427184128=-22732800",
    "8404451328-8442720256=-38268928",
    "8404451328-8446853120=-42401792",
    "8404451328-8456630272=-52178944",
    "8404451328-8462839808=-58388480",
    "8404451328-8465141760=-60690432",
    "8404451328-8426840064=-22388736",
    "8404451328-8409247744=-4796416",
    "8404451328-8408662016=-4210688",
    "8404451328",
    "8403927040",
    "8412061696",
    "8417214464",
    "8416505856",
    "8421810176",
    "8427536384",
    "8423161856",
    "8421191680",
    "8426840064",
    "8409247744",
    "8408662016",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "28800",
    "44216",
    "21649",
    "18366",
    "19665",
    "2522",
    "39244",
    "16439",
    "8482",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.924",
    "17.428",
    "15.928",
    "15.946",
    "17.450",
    "15.950",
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
    "TMPIMAGE69-AUDIT.md",
    "tmp/phase-release60",
    "tmp/phase-status68",
    "tmp/phase-assets75",
    "tmp/phase-devsess10",
    "tmp/phase-hangsynth60",
    "tmp/phase-health88",
    "tmp/phase-push161",
    "tmp/phase-tmpimage70",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-hangsynth59",
    "tmp/phase-health87",
    "tmp/phase-push160",
    "tmp/phase-tmpimage69",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 26 NONZERO_PHASE_DIRS_LIVE 4 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
