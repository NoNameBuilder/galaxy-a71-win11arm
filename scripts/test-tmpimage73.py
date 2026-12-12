#!/usr/bin/env python3
"""TMPIMAGE73 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE73-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage73")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7624683",
    "NONZERO_TOTAL_BYTES_DU 1366771707",
    "ALL_PHASE_DU_TOTAL 1367094538",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7624683-7670785=-46102",
    "1366771707-1366817809=-46102",
    "1367094538-1367140640=-46102",
    "28-30=-2",
    "6-7=-1",
    "22-23=-1",
    "2972+46087=49059",
    "49059-2957=46102",
    "2957+11997+1668659+117808+5816676+6586=7624683",
    "2957+430722241+929689528+117808+6232587+6586=1366771707",
    "1366771707+322831=1367094538",
    "8388829184-8394588160=-5758976",
    "8388829184-8397242368=-8413184",
    "8388829184-8404451328=-15622144",
    "8388829184-8403927040=-15097856",
    "8388829184-8412061696=-23232512",
    "8388829184-8405172224=-16343040",
    "8388829184-8404602880=-15773696",
    "8388829184-8409247744=-20418560",
    "8388829184-8408662016=-19832832",
    "8388829184-8417214464=-28385280",
    "8388829184-8416505856=-27676672",
    "8388829184-8423161856=-34332672",
    "8388829184-8421191680=-32362496",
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
    "51107",
    "29037",
    "10938",
    "2687",
    "4101",
    "19641",
    "2957",
    "46087",
    "6586",
    "2972",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.841",
    "17.345",
    "15.845",
    "15.867",
    "17.371",
    "15.871",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS78-AUDIT.md",
    "TMPIMAGE72-AUDIT.md",
    "tmp/phase-status70",
    "tmp/phase-release62",
    "tmp/phase-assets78",
    "tmp/phase-stocksess10",
    "tmp/phase-hangrc1",
    "tmp/phase-hangsynth62",
    "tmp/phase-push162",
    "tmp/phase-tmpimage73",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets77",
    "tmp/phase-hangsynth61",
    "tmp/phase-shafix58",
    "tmp/phase-pitgate9",
    "tmp/phase-tmpimage72",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
