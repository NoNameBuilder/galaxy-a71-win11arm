#!/usr/bin/env python3
"""TMPIMAGE142 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE142-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage142")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 9",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7703052",
    "NONZERO_TOTAL_BYTES_DU 1366850076",
    "ALL_PHASE_DU_TOTAL 1367172907",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7703052-7672624=30428",
    "1366850076-1366819648=30428",
    "1367172907-1367142479=30428",
    "31-29=2",
    "9-7=2",
    "22-22=0",
    "23131+46332+9933+2493+6023=87912",
    "2814+49152+5518=57484",
    "87912-57484=30428",
    "7672624-57484=7615140",
    "7615140+87912=7703052",
    "1366819648-57484=1366762164",
    "1366762164+87912=1366850076",
    "1367142479-57484=1367084995",
    "1367084995+87912=1367172907",
    "23131+11997+1668659+46332+117808+5816676+6023+9933+2493=7703052",
    "23131+430722241+929689528+46332+117808+6232587+6023+9933+2493=1366850076",
    "1366850076+322831=1367172907",
    "7497332+117808=7615140",
    "7615140+57484=7672624",
    "1366644356+117808=1366762164",
    "7979261952-7990595584=-11333632",
    "7979261952-7992934400=-13672448",
    "7979261952-8008417280=-29155328",
    "7979261952-8010579968=-31318016",
    "7979261952-8018886656=-39624704",
    "7979261952-8017780736=-38518784",
    "7979261952-8023052288=-43790336",
    "7979261952-8030666752=-51404800",
    "7979261952-8034557952=-55296000",
    "7979261952-8042741760=-63479808",
    "7979261952-8050077696=-70815744",
    "7979261952-8066498560=-87236608",
    "7979261952",
    "7990595584",
    "7992934400",
    "8008417280",
    "8010579968",
    "8018886656",
    "8017780736",
    "8023052288",
    "8030666752",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 7979261952",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "87912",
    "23131",
    "46332",
    "9933",
    "2493",
    "6023",
    "57484",
    "2814",
    "49152",
    "5518",
    "30428",
    "-11333632",
    "-13672448",
    "-29155328",
    "-31318016",
    "-39624704",
    "-38518784",
    "-43790336",
    "-51404800",
    "-55296000",
    "-63479808",
    "-70815744",
    "-87236608",
    "10.919",
    "10.795",
    "8.684",
    "11.541",
    "2026-12-12T06:37:53+02:00",
    "2026-12-11T06:37:53+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.812",
    "15.316",
    "13.816",
    "13.857",
    "15.361",
    "13.861",
    "13.883",
    "15.387",
    "13.887",
    "13.908",
    "15.412",
    "13.912",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS139-AUDIT.md",
    "TMPIMAGE141-AUDIT.md",
    "tmp/phase-status117",
    "tmp/phase-release118",
    "tmp/phase-hangsynth108",
    "tmp/phase-shafix73",
    "tmp/phase-assets139",
    "tmp/phase-stockready25",
    "tmp/phase-push208",
    "tmp/phase-tmpimage142",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets138",
    "tmp/phase-hangsynth107",
    "tmp/phase-health144",
    "tmp/phase-push207",
    "tmp/phase-health145",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 9(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
