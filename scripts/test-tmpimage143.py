#!/usr/bin/env python3
"""TMPIMAGE143 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE143-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage143")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7656350",
    "NONZERO_TOTAL_BYTES_DU 1366803374",
    "ALL_PHASE_DU_TOTAL 1367126205",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7656350-7703052=-46702",
    "1366803374-1366850076=-46702",
    "1367126205-1367172907=-46702",
    "28-31=-3",
    "7-9=-2",
    "21-22=-1",
    "33292+7442+476=41210",
    "23131+46332+6023+9933+2493=87912",
    "41210-87912=-46702",
    "7703052-87912=7615140",
    "7615140+41210=7656350",
    "1366850076-87912=1366762164",
    "1366762164+41210=1366803374",
    "1367172907-87912=1367084995",
    "1367084995+41210=1367126205",
    "33292+11997+1668659+117808+5816676+7442+476=7656350",
    "33292+430722241+929689528+117808+6232587+7442+476=1366803374",
    "1366803374+322831=1367126205",
    "7497332+117808=7615140",
    "7615140+87912=7703052",
    "1366644356+117808=1366762164",
    "7971840000-7979261952=-7421952",
    "7971840000-7990595584=-18755584",
    "7971840000-7992934400=-21094400",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7971840000",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "41210",
    "33292",
    "7442",
    "476",
    "87912",
    "23131",
    "46332",
    "6023",
    "9933",
    "2493",
    "-46702",
    "-7421952",
    "-18755584",
    "-21094400",
    "10.946",
    "10.822",
    "8.711",
    "11.569",
    "2026-12-12T06:39:33+02:00",
    "2026-12-11T06:39:33+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.784",
    "15.289",
    "13.788",
    "13.812",
    "15.316",
    "13.816",
    "13.857",
    "15.361",
    "13.861",
    "13.883",
    "15.387",
    "13.887",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS140-AUDIT.md",
    "TMPIMAGE142-AUDIT.md",
    "tmp/phase-status117",
    "tmp/phase-release118",
    "tmp/phase-hangsynth109",
    "tmp/phase-shafix74",
    "tmp/phase-assets140",
    "tmp/phase-pitgate21",
    "tmp/phase-push209",
    "tmp/phase-tmpimage143",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets139",
    "tmp/phase-hangsynth108",
    "tmp/phase-health145",
    "tmp/phase-push208",
    "tmp/phase-stockready25",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
