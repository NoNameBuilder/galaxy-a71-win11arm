#!/usr/bin/env python3
"""TMPIMAGE92 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE92-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage92")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7643325",
    "NONZERO_TOTAL_BYTES_DU 1366790349",
    "ALL_PHASE_DU_TOTAL 1367113180",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7643325-7621538=21787",
    "1366790349-1366768562=21787",
    "1367113180-1367091393=21787",
    "29-30=-1",
    "6-6=0",
    "23-24=-1",
    "41+28144=28185",
    "4467+1931=6398",
    "28185-6398=21787",
    "11997+1668659+117808+5816676+41+28144=7643325",
    "430722241+929689528+117808+6232587+41+28144=1366790349",
    "1366790349+322831=1367113180",
    "8273416192-8279711744=-6295552",
    "8273416192-8288002048=-14585856",
    "8273416192-8288337920=-14921728",
    "8273416192-8294342656=-20926464",
    "8273416192-8302305280=-28889088",
    "8273416192-8309407744=-35991552",
    "8273416192-8316211200=-42795008",
    "8273416192-8326676480=-53260288",
    "8273416192-8327221248=-53805056",
    "8273416192-8334594048=-61177856",
    "8273416192-8302419968=-29003776",
    "8273416192-8302047232=-28631040",
    "8273416192-8293601280=-20185088",
    "8273416192-8260710400=12705792",
    "8273416192-8284782592=-11366400",
    "8273416192-8287694848=-14278656",
    "8273416192",
    "8279711744",
    "8288002048",
    "8288337920",
    "8294342656",
    "8302305280",
    "8309407744",
    "8316211200",
    "8326676480",
    "8327221248",
    "8334594048",
    "8302419968",
    "8302047232",
    "8293601280",
    "8260710400",
    "8284782592",
    "8287694848",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "43752",
    "27926",
    "19020",
    "8580",
    "19521",
    "11673",
    "41",
    "28144",
    "21787",
    "6398",
    "28185",
    "9.409",
    "7.174",
    "2026-12-12T05:07:18+02:00",
    "2026-12-11T05:07:18+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.322",
    "16.826",
    "15.326",
    "15.344",
    "16.848",
    "15.348",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS93-AUDIT.md",
    "TMPIMAGE91-AUDIT.md",
    "tmp/phase-status82",
    "tmp/phase-release76",
    "tmp/phase-hangsynth74",
    "tmp/phase-assets93",
    "tmp/phase-pitgate12",
    "tmp/phase-push176",
    "tmp/phase-shafix65",
    "tmp/phase-tmpimage92",
    "tmp/phase-tmpimage91",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-push175",
    "tmp/phase-health104",
    "tmp/phase-devsess14",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
