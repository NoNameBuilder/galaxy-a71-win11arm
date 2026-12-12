#!/usr/bin/env python3
"""TMPIMAGE71 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE71-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage71")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7615853",
    "NONZERO_TOTAL_BYTES_DU 1366762877",
    "ALL_PHASE_DU_TOTAL 1367085708",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7615853-7615140=713",
    "1366762877-1366762164=713",
    "1367085708-1367084995=713",
    "27-26=1",
    "5-4=1",
    "22-22=0",
    "11997+1668659+117808+5816676+713=7615853",
    "430722241+929689528+117808+6232587+713=1366762877",
    "1366762877+322831=1367085708",
    "8397242368-8404451328=-7208960",
    "8397242368-8403927040=-6684672",
    "8397242368-8412061696=-14819328",
    "8397242368-8417214464=-19972096",
    "8397242368-8416505856=-19263488",
    "8397242368-8421810176=-24567808",
    "8397242368-8427536384=-30294016",
    "8397242368-8423161856=-25919488",
    "8397242368-8421191680=-23949312",
    "8397242368-8427184128=-29941760",
    "8397242368-8442720256=-45477888",
    "8397242368-8446853120=-49610752",
    "8397242368-8456630272=-59387904",
    "8397242368-8462839808=-65597440",
    "8397242368-8465141760=-67899392",
    "8397242368-8426840064=-29597696",
    "8397242368-8409247744=-12005376",
    "8397242368-8408662016=-11419648",
    "8397242368-8405172224=-7929856",
    "8397242368-8404602880=-7360512",
    "8397242368",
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
    "8405172224",
    "8404602880",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "50576",
    "19434",
    "14809",
    "28734",
    "11659",
    "19149",
    "713",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.883",
    "17.387",
    "15.887",
    "15.924",
    "17.428",
    "15.928",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS76-AUDIT.md",
    "TMPIMAGE70-AUDIT.md",
    "tmp/phase-hangsynth60",
    "tmp/phase-status69",
    "tmp/phase-assets76",
    "tmp/phase-health89",
    "tmp/phase-release61",
    "tmp/phase-photorec8",
    "tmp/phase-push161",
    "tmp/phase-tmpimage71",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-health88",
    "tmp/phase-tmpimage70",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 27(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
