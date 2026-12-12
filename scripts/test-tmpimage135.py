#!/usr/bin/env python3
"""TMPIMAGE135 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE135-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage135")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7617905",
    "NONZERO_TOTAL_BYTES_DU 1366764929",
    "ALL_PHASE_DU_TOTAL 1367087760",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7617905-7634815=-16910",
    "1366764929-1366781839=-16910",
    "1367087760-1367104670=-16910",
    "28-27=1",
    "5-5=0",
    "23-22=1",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+2765=7617905",
    "1366762164+2765=1366764929",
    "1366764929+322831=1367087760",
    "7634815-19675=7615140",
    "1366781839-19675=1366762164",
    "1367104670-19675=1367084995",
    "2765-19675=-16910",
    "8023052288-8030666752=-7614464",
    "8023052288-8034557952=-11505664",
    "8023052288-8042741760=-19689472",
    "8023052288-8050077696=-27025408",
    "8023052288-8066498560=-43446272",
    "8023052288",
    "8030666752",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 8023052288",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "2765",
    "19675",
    "-16910",
    "-7614464",
    "-11505664",
    "-19689472",
    "-27025408",
    "-43446272",
    "10.693",
    "10.569",
    "8.459",
    "11.316",
    "2026-12-12T06:24:23+02:00",
    "2026-12-11T06:24:23+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.037",
    "15.541",
    "14.041",
    "14.061",
    "15.566",
    "14.065",
    "14.087",
    "15.591",
    "14.091",
    "14.116",
    "15.620",
    "14.120",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS132-AUDIT.md",
    "TMPIMAGE134-AUDIT.md",
    "tmp/phase-status111",
    "tmp/phase-release111",
    "tmp/phase-hangsynth104",
    "tmp/phase-health139",
    "tmp/phase-assets132",
    "tmp/phase-stocksess23",
    "tmp/phase-push203",
    "tmp/phase-tmpimage135",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets131",
    "tmp/phase-hangsynth103",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
