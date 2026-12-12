#!/usr/bin/env python3
"""TMPIMAGE74 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE74-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage74")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7625158",
    "NONZERO_TOTAL_BYTES_DU 1366772182",
    "ALL_PHASE_DU_TOTAL 1367095013",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7625158-7624683=475",
    "1366772182-1366771707=475",
    "1367095013-1367094538=475",
    "31-28=3",
    "7-6=1",
    "24-22=2",
    "2957+6586=9543",
    "2954+3898+3166=10018",
    "10018-9543=475",
    "2954+3898+11997+1668659+3166+117808+5816676=7625158",
    "2954+3898+430722241+929689528+3166+117808+6232587=1366772182",
    "1366772182+322831=1367095013",
    "8383438848-8388829184=-5390336",
    "8383438848-8394588160=-11149312",
    "8383438848-8397242368=-13803520",
    "8383438848-8404451328=-21012480",
    "8383438848-8403927040=-20488192",
    "8383438848-8412061696=-28622848",
    "8383438848-8405172224=-21733376",
    "8383438848-8404602880=-21164032",
    "8383438848-8409247744=-25808896",
    "8383438848-8408662016=-25223168",
    "8383438848-8417214464=-33775616",
    "8383438848-8416505856=-33067008",
    "8383438848-8423161856=-39723008",
    "8383438848-8421191680=-37752832",
    "8383438848",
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
    "44685",
    "15929",
    "4090",
    "18475",
    "2954",
    "3898",
    "3166",
    "9543",
    "10018",
    "475",
    "2957",
    "6586",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.798",
    "17.302",
    "15.802",
    "15.841",
    "17.345",
    "15.845",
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
    "TMPIMAGE73-AUDIT.md",
    "tmp/phase-status71",
    "tmp/phase-release63",
    "tmp/phase-health90",
    "tmp/phase-push163",
    "tmp/phase-assets79",
    "tmp/phase-hangsynth63",
    "tmp/phase-devsess11",
    "tmp/phase-tmpimage74",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets78",
    "tmp/phase-status70",
    "tmp/phase-pitgate9",
    "tmp/phase-push164",
    "tmp/phase-tmpimage73",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
