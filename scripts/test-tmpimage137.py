#!/usr/bin/env python3
"""TMPIMAGE137 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE137-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage137")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618520",
    "NONZERO_TOTAL_BYTES_DU 1366765544",
    "ALL_PHASE_DU_TOTAL 1367088375",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7618520-7615140=3380",
    "1366765544-1366762164=3380",
    "1367088375-1367084995=3380",
    "29-30=-1",
    "5-4=1",
    "24-26=-2",
    "3380+11997+1668659+117808+5816676=7618520",
    "3380+430722241+929689528+117808+6232587=1366765544",
    "1366765544+322831=1367088375",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+3380=7618520",
    "1366762164+3380=1366765544",
    "1367084995+3380=1367088375",
    "0+3380=3380",
    "8018886656-8017780736=1105920",
    "8018886656-8023052288=-4165632",
    "8018886656-8030666752=-11780096",
    "8018886656-8034557952=-15671296",
    "8018886656-8042741760=-23855104",
    "8018886656-8050077696=-31191040",
    "8018886656-8066498560=-47611904",
    "8018886656",
    "8017780736",
    "8023052288",
    "8030666752",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 8018886656",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3380",
    "1105920",
    "-4165632",
    "-11780096",
    "-15671296",
    "-23855104",
    "-31191040",
    "-47611904",
    "10.754",
    "10.630",
    "8.519",
    "11.377",
    "2026-12-12T06:28:02+02:00",
    "2026-12-11T06:28:02+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.976",
    "15.481",
    "13.980",
    "14.009",
    "15.513",
    "14.012",
    "14.037",
    "15.541",
    "14.041",
    "14.061",
    "15.566",
    "14.065",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS133-AUDIT.md",
    "TMPIMAGE136-AUDIT.md",
    "41479",
    "tmp/phase-status112",
    "tmp/phase-release113",
    "tmp/phase-hangsynth105",
    "tmp/phase-health140",
    "tmp/phase-assets133",
    "tmp/phase-stocksess23",
    "tmp/phase-push205",
    "tmp/phase-tmpimage137",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets134",
    "tmp/phase-health141",
    "tmp/phase-push204",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
