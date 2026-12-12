#!/usr/bin/env python3
"""TMPIMAGE145 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE145-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage145")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7659951",
    "NONZERO_TOTAL_BYTES_DU 1366806975",
    "ALL_PHASE_DU_TOTAL 1367129806",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7659951-7712945=-52994",
    "1366806975-1366859969=-52994",
    "1367129806-1367182800=-52994",
    "30-29=1",
    "7-6=1",
    "23-23=0",
    "20571+5264=25835",
    "25825+71980=97805",
    "20571+5264+18976=44811",
    "97805-44811=52994",
    "7712945-97805=7615140",
    "7615140+25835=7640975",
    "7640975+18976=7659951",
    "20571+11997+1668659+18976+117808+5816676+5264=7659951",
    "20571+430722241+929689528+18976+117808+6232587+5264=1366806975",
    "1366806975+322831=1367129806",
    "7497332+117808=7615140",
    "7615140+97805=7712945",
    "1366644356+117808=1366762164",
    "7967043584-7968624640=-1581056",
    "7967043584-7971840000=-4796416",
    "7967043584-7979261952=-12218368",
    "7967043584-7990595584=-23552000",
    "7967043584-7992934400=-25890816",
    "7967043584",
    "7968624640",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7967043584",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "25835",
    "20571",
    "5264",
    "97805",
    "25825",
    "71980",
    "44811",
    "18976",
    "52994",
    "-1581056",
    "-4796416",
    "-12218368",
    "-23552000",
    "-25890816",
    "10.992",
    "10.868",
    "8.757",
    "11.614",
    "2026-12-12T06:42:18+02:00",
    "2026-12-11T06:42:18+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.739",
    "15.243",
    "13.742",
    "13.761",
    "15.266",
    "13.765",
    "13.784",
    "15.289",
    "13.788",
    "13.812",
    "15.316",
    "13.816",
    "13.857",
    "15.361",
    "13.861",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS142-AUDIT.md",
    "TMPIMAGE144-AUDIT.md",
    "tmp/phase-status119",
    "tmp/phase-release120",
    "tmp/phase-hangsynth110",
    "tmp/phase-health146",
    "tmp/phase-assets142",
    "tmp/phase-photorec22",
    "tmp/phase-push210",
    "tmp/phase-tmpimage145",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets141",
    "tmp/phase-hangsynth109",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
        # ponytail: seed self-clean must not remove census scratch still needed pre-cleanup; rmdir only if empty (fails silently if census.py remains)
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
