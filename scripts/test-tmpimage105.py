#!/usr/bin/env python3
"""TMPIMAGE105 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE105-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage105")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7684755",
    "NONZERO_TOTAL_BYTES_DU 1366831779",
    "ALL_PHASE_DU_TOTAL 1367154610",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7684755-7618998=65757",
    "1366831779-1366766022=65757",
    "1367154610-1367088853=65757",
    "28-27=1",
    "6-6=0",
    "22-21=1",
    "3024+66591+0=69615",
    "2907+951=3858",
    "69615-3858=65757",
    "3024+66591+11997+1668659+117808+5816676=7684755",
    "3024+66591+430722241+929689528+117808+6232587=1366831779",
    "1366831779+322831=1367154610",
    "8203653120-8198754304=4898816",
    "8203653120-8207339520=-3686400",
    "8203653120-8211337216=-7684096",
    "8203653120-8217399296=-13746176",
    "8203653120-8227926016=-24272896",
    "8203653120-8243363840=-39710720",
    "8203653120-8242954240=-39301120",
    "8203653120-8245940224=-42287104",
    "8203653120-8254791680=-51138560",
    "8203653120-8260595712=-56942592",
    "8203653120-8264593408=-60940288",
    "8203653120-8272564224=-68911104",
    "8203653120-8273416192=-69763072",
    "8203653120",
    "8198754304",
    "8207339520",
    "8211337216",
    "8217399296",
    "8227926016",
    "8243363840",
    "8242954240",
    "8245940224",
    "8254791680",
    "8260595712",
    "8264593408",
    "8272564224",
    "8273416192",
    "DF_FREE_LIVE 8203653120",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "37748",
    "29186",
    "9932",
    "21771",
    "39335",
    "29693",
    "15987",
    "20588",
    "9501",
    "4130",
    "19700",
    "20400",
    "16129",
    "13944",
    "4084",
    "29088",
    "23110",
    "3024",
    "66591",
    "2907",
    "951",
    "69615",
    "3858",
    "65757",
    "9.757",
    "9.633",
    "7.522",
    "2026-12-12T05:28:11+02:00",
    "2026-12-11T05:28:11+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "14.974",
    "16.478",
    "14.978",
    "14.997",
    "16.501",
    "15.001",
    "15.018",
    "16.522",
    "15.022",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS104",
    "TMPIMAGE104-AUDIT.md",
    "tmp/phase-status90",
    "tmp/phase-release86",
    "tmp/phase-hangsynth81",
    "tmp/phase-health114",
    "tmp/phase-assets104",
    "tmp/phase-stockready15",
    "tmp/phase-push184",
    "tmp/phase-tmpimage105",
    "tmp/phase-tmpimage104",
    "tmp/phase-status91",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets103",
    "tmp/phase-health113",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
