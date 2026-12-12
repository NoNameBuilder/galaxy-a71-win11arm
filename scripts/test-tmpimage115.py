#!/usr/bin/env python3
"""TMPIMAGE115 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE115-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage115")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7626412",
    "NONZERO_TOTAL_BYTES_DU 1366773436",
    "ALL_PHASE_DU_TOTAL 1367096267",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7626412-7636875=-10463",
    "1366773436-1366783899=-10463",
    "1367096267-1367106730=-10463",
    "29-29=0",
    "7-6=1",
    "22-23=-1",
    "4315+2652+4305=11272",
    "16211+5524=21735",
    "11272-21735=-10463",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "4315+11997+1668659+117808+5816676+2652+4305=7626412",
    "4315+430722241+929689528+117808+6232587+2652+4305=1366773436",
    "1366773436+322831=1367096267",
    "8144433152-8147988480=-3555328",
    "8144433152-8161370112=-16936960",
    "8144433152-8157925376=-13492224",
    "8144433152-8160088064=-15654912",
    "8144433152-8168878080=-24444928",
    "8144433152-8172888064=-28454912",
    "8144433152-8177037312=-32604160",
    "8144433152-8185745408=-41312256",
    "8144433152-8195440640=-51007488",
    "8144433152",
    "8147988480",
    "8161370112",
    "8157925376",
    "8160088064",
    "8168878080",
    "8172888064",
    "8177037312",
    "8185745408",
    "8195440640",
    "DF_FREE_LIVE 8144433152",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "4315",
    "2652",
    "4305",
    "16211",
    "5524",
    "11272",
    "21735",
    "-10463",
    "-3555328",
    "47435",
    "44685",
    "27691",
    "27934",
    "17588",
    "24997",
    "9529",
    "4190",
    "19865",
    "16375",
    "22948",
    "10.033",
    "9.909",
    "7.798",
    "10.656",
    "0.009",
    "2026-12-12T05:44:46+02:00",
    "2026-12-11T05:44:46+02:00",
    "2026-12-12T05:44:47+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.697",
    "16.202",
    "14.701",
    "14.743",
    "16.247",
    "14.747",
    "14.775",
    "16.279",
    "14.779",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS112-AUDIT.md",
    "TMPIMAGE114-AUDIT.md",
    "tmp/phase-status97",
    "tmp/phase-release95",
    "tmp/phase-hangsynth88",
    "tmp/phase-health124",
    "tmp/phase-shafix68",
    "tmp/phase-assets112",
    "tmp/phase-phoneready18",
    "tmp/phase-push190",
    "tmp/phase-tmpimage115",
    "tmp/phase-assets113",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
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
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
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
