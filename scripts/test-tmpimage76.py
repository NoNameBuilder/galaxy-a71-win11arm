#!/usr/bin/env python3
"""TMPIMAGE76 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE76-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage76")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7647888",
    "NONZERO_TOTAL_BYTES_DU 1366794912",
    "ALL_PHASE_DU_TOTAL 1367117743",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7647888-7618094=29794",
    "1366794912-1366765118=29794",
    "1367117743-1367087949=29794",
    "28-27=1",
    "7-5=2",
    "21-22=-1",
    "2792+23927+6029=32748",
    "32748-2954=29794",
    "2792+23927+6029+11997+1668659+117808+5816676=7647888",
    "2792+23927+6029+430722241+929689528+117808+6232587=1366794912",
    "1366794912+322831=1367117743",
    "8373923840-8371216384=2707456",
    "8373923840-8383438848=-9515008",
    "8373923840-8383721472=-9797632",
    "8373923840-8388829184=-14905344",
    "8373923840-8394588160=-20664320",
    "8373923840-8397242368=-23318528",
    "8373923840-8404451328=-30527488",
    "8373923840-8403927040=-30003200",
    "8373923840-8412061696=-38137856",
    "8373923840-8405172224=-31248384",
    "8373923840-8404602880=-30679040",
    "8373923840-8409247744=-35323904",
    "8373923840-8408662016=-34738176",
    "8373923840-8417214464=-43290624",
    "8373923840-8416505856=-42582016",
    "8373923840-8423161856=-49238016",
    "8373923840-8421191680=-47267840",
    "8373923840",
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
    "29706",
    "6236",
    "6673",
    "12025",
    "3886",
    "18169",
    "19291",
    "2792",
    "23927",
    "6029",
    "2954",
    "32748",
    "29794",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.740",
    "17.244",
    "15.744",
    "15.763",
    "17.267",
    "15.767",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS80-AUDIT.md",
    "TMPIMAGE75-AUDIT.md",
    "tmp/phase-release63",
    "tmp/phase-shafix59",
    "tmp/phase-shafix60",
    "tmp/phase-hangsynth64",
    "tmp/phase-photorec9",
    "tmp/phase-push165",
    "tmp/phase-status73",
    "tmp/phase-assets80",
    "tmp/phase-tmpimage76",
    "tmp/phase-tmpimage75",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets79",
    "tmp/phase-status72",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
