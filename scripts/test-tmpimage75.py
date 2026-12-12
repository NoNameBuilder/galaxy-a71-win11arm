#!/usr/bin/env python3
"""TMPIMAGE75 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE75-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage75")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618094",
    "NONZERO_TOTAL_BYTES_DU 1366765118",
    "ALL_PHASE_DU_TOTAL 1367087949",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7618094-7625158=-7064",
    "1366765118-1366772182=-7064",
    "1367087949-1367095013=-7064",
    "27-31=-4",
    "5-7=-2",
    "22-24=-2",
    "3898+3166=7064",
    "2954+11997+1668659+117808+5816676=7618094",
    "2954+430722241+929689528+117808+6232587=1366765118",
    "1366765118+322831=1367087949",
    "8371216384-8383438848=-12222464",
    "8371216384-8383721472=-12505088",
    "8371216384-8388829184=-17612800",
    "8371216384-8394588160=-23371776",
    "8371216384-8397242368=-26025984",
    "8371216384-8404451328=-33234944",
    "8371216384-8403927040=-32710656",
    "8371216384-8412061696=-40845312",
    "8371216384-8405172224=-33955840",
    "8371216384-8404602880=-33386496",
    "8371216384-8409247744=-38031360",
    "8371216384-8408662016=-37445632",
    "8371216384-8417214464=-45998080",
    "8371216384-8416505856=-45289472",
    "8371216384-8423161856=-51945472",
    "8371216384-8421191680=-49975296",
    "8371216384",
    "8383438848",
    "8383721472",
    "8388829184",
    "8394588160",
    "8397242368",
    "8404451328",
    "8403927040",
    "8412061696",
    "8417214464",
    "8416505856",
    "8423161856",
    "8421191680",
    "8409247744",
    "8408662016",
    "8405172224",
    "8404602880",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "44959",
    "29706",
    "19838",
    "6319",
    "16255",
    "20409",
    "2954",
    "3898",
    "3166",
    "7064",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.763",
    "17.267",
    "15.767",
    "15.798",
    "17.302",
    "15.802",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS79-AUDIT.md",
    "TMPIMAGE74-AUDIT.md",
    "tmp/phase-status72",
    "tmp/phase-release63",
    "tmp/phase-health91",
    "tmp/phase-push165",
    "tmp/phase-assets79",
    "tmp/phase-hangsynth63",
    "tmp/phase-outcomerc6",
    "tmp/phase-tmpimage75",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-devsess11",
    "tmp/phase-health90",
    "tmp/phase-push164",
    "tmp/phase-status71",
    "tmp/phase-tmpimage74",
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
