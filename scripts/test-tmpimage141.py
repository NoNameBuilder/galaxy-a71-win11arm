#!/usr/bin/env python3
"""TMPIMAGE141 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE141-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage141")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7672624",
    "NONZERO_TOTAL_BYTES_DU 1366819648",
    "ALL_PHASE_DU_TOTAL 1367142479",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7672624-7618391=54233",
    "1366819648-1366765415=54233",
    "1367142479-1367088246=54233",
    "29-28=1",
    "7-5=2",
    "22-23=-1",
    "2814+49152+5518=57484",
    "57484-3251=54233",
    "7618391-3251=7615140",
    "7615140+57484=7672624",
    "1366765415-3251=1366762164",
    "1366762164+57484=1366819648",
    "1367088246-3251=1367084995",
    "1367084995+57484=1367142479",
    "2814+11997+1668659+49152+117808+5816676+5518=7672624",
    "2814+430722241+929689528+49152+117808+6232587+5518=1366819648",
    "1366819648+322831=1367142479",
    "7497332+117808=7615140",
    "7615140+3251=7618391",
    "1366644356+117808=1366762164",
    "7990595584-7992934400=-2338816",
    "7990595584-8008417280=-17821696",
    "7990595584-8010579968=-19984384",
    "7990595584-8018886656=-28291072",
    "7990595584-8017780736=-27185152",
    "7990595584-8023052288=-32456704",
    "7990595584-8030666752=-40071168",
    "7990595584-8034557952=-43962368",
    "7990595584-8042741760=-52146176",
    "7990595584-8050077696=-59482112",
    "7990595584-8066498560=-75902976",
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
    "DF_FREE_LIVE 7990595584",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "57484",
    "2814",
    "49152",
    "5518",
    "3251",
    "54233",
    "-2338816",
    "-17821696",
    "-19984384",
    "-28291072",
    "-27185152",
    "-32456704",
    "-40071168",
    "-43962368",
    "-52146176",
    "-59482112",
    "-75902976",
    "10.874",
    "10.750",
    "8.639",
    "11.496",
    "2026-12-12T06:35:12+02:00",
    "2026-12-11T06:35:12+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.857",
    "15.361",
    "13.861",
    "13.883",
    "15.387",
    "13.887",
    "13.908",
    "15.412",
    "13.912",
    "13.941",
    "15.445",
    "13.945",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS138-AUDIT.md",
    "TMPIMAGE140-AUDIT.md",
    "tmp/phase-status116",
    "tmp/phase-release117",
    "tmp/phase-hangsynth107",
    "tmp/phase-health144",
    "tmp/phase-assets138",
    "tmp/phase-stocksess24",
    "tmp/phase-push207",
    "tmp/phase-tmpimage141",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets137",
    "tmp/phase-health143",
    "tmp/phase-status115",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
