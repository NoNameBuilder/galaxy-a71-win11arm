#!/usr/bin/env python3
"""TMPIMAGE72 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE72-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage72")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7670785",
    "NONZERO_TOTAL_BYTES_DU 1366817809",
    "ALL_PHASE_DU_TOTAL 1367140640",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7670785-7615853=54932",
    "1366817809-1366762877=54932",
    "1367140640-1367085708=54932",
    "30-27=3",
    "7-5=2",
    "23-22=1",
    "2972+46087+6586=55645",
    "55645-713=54932",
    "11997+1668659+117808+5816676+2972+46087+6586=7670785",
    "430722241+929689528+117808+6232587+2972+46087+6586=1366817809",
    "1366817809+322831=1367140640",
    "8394588160-8397242368=-2654208",
    "8394588160-8404451328=-9863168",
    "8394588160-8403927040=-9338880",
    "8394588160-8412061696=-17473536",
    "8394588160-8405172224=-10584064",
    "8394588160-8404602880=-10014720",
    "8394588160-8409247744=-14659584",
    "8394588160-8408662016=-14073856",
    "8394588160-8417214464=-22626304",
    "8394588160-8416505856=-21917696",
    "8394588160-8423161856=-28573696",
    "8394588160-8421191680=-26603520",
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
    "28887",
    "18898",
    "2972",
    "46087",
    "6586",
    "713",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.867",
    "17.371",
    "15.871",
    "15.883",
    "17.387",
    "15.887",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS77-AUDIT.md",
    "TMPIMAGE71-AUDIT.md",
    "tmp/phase-release61",
    "tmp/phase-status70",
    "tmp/phase-assets77",
    "tmp/phase-stockready9",
    "tmp/phase-hangsynth61",
    "tmp/phase-shafix58",
    "tmp/phase-push162",
    "tmp/phase-tmpimage72",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-health89",
    "tmp/phase-push161",
    "tmp/phase-tmpimage71",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 30(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
