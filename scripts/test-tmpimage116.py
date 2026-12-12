#!/usr/bin/env python3
"""TMPIMAGE116 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE116-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage116")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7645683",
    "NONZERO_TOTAL_BYTES_DU 1366792707",
    "ALL_PHASE_DU_TOTAL 1367115538",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7645683-7626412=19271",
    "1366792707-1366773436=19271",
    "1367115538-1367096267=19271",
    "28-29=-1",
    "7-7=0",
    "21-22=-1",
    "16080+5451+9012=30543",
    "4315+2652+4305=11272",
    "30543-11272=19271",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "11997+1668659+117808+5816676+16080+5451+9012=7645683",
    "430722241+929689528+117808+6232587+16080+5451+9012=1366792707",
    "1366792707+322831=1367115538",
    "8139096064-8144433152=-5337088",
    "8139096064-8147988480=-8892416",
    "8139096064-8161370112=-22274048",
    "8139096064-8157925376=-18829312",
    "8139096064-8160088064=-20992000",
    "8139096064-8168878080=-29782016",
    "8139096064-8172888064=-33792000",
    "8139096064-8177037312=-37941248",
    "8139096064-8185745408=-46649344",
    "8139096064-8195440640=-56344576",
    "8139096064",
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
    "DF_FREE_LIVE 8139096064",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "16080",
    "5451",
    "9012",
    "4315",
    "2652",
    "4305",
    "30543",
    "11272",
    "19271",
    "-5337088",
    "44303",
    "27935",
    "19081",
    "25932",
    "13010",
    "47435",
    "27691",
    "17588",
    "24997",
    "4349",
    "20364",
    "10.071",
    "9.947",
    "7.836",
    "10.693",
    "0.002",
    "0.003",
    "2026-12-12T05:47:01+02:00",
    "2026-12-11T05:47:01+02:00",
    "2026-12-12T05:47:02+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.660",
    "16.164",
    "14.664",
    "14.697",
    "16.202",
    "14.701",
    "14.743",
    "16.247",
    "14.747",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS113-AUDIT.md",
    "TMPIMAGE115-AUDIT.md",
    "tmp/phase-status98",
    "tmp/phase-release95",
    "tmp/phase-hangsynth89",
    "tmp/phase-health125",
    "tmp/phase-assets113",
    "tmp/phase-stocksess18",
    "tmp/phase-push191",
    "tmp/phase-tmpimage116",
    "tmp/phase-status99",
    "tmp/phase-release96",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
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
