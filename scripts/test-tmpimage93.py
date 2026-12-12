#!/usr/bin/env python3
"""TMPIMAGE93 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE93-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage93")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7674619",
    "NONZERO_TOTAL_BYTES_DU 1366821643",
    "ALL_PHASE_DU_TOTAL 1367144474",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7674619-7643325=31294",
    "1366821643-1366790349=31294",
    "1367144474-1367113180=31294",
    "30-29=1",
    "7-6=1",
    "23-23=0",
    "53071+6367=59438",
    "59438-28144=31294",
    "11997+1668659+117808+5816676+53071+41+6367=7674619",
    "430722241+929689528+117808+6232587+53071+41+6367=1366821643",
    "1366821643+322831=1367144474",
    "8272564224-8273416192=-851968",
    "8272564224-8279711744=-7147520",
    "8272564224-8288002048=-15437824",
    "8272564224-8288337920=-15773696",
    "8272564224-8294342656=-21778432",
    "8272564224-8302305280=-29741056",
    "8272564224-8309407744=-36843520",
    "8272564224-8316211200=-43646976",
    "8272564224-8326676480=-54112256",
    "8272564224-8327221248=-54657024",
    "8272564224-8334594048=-62029824",
    "8272564224-8302419968=-29855744",
    "8272564224-8302047232=-29483008",
    "8272564224-8293601280=-21037056",
    "8272564224-8260710400=11853824",
    "8272564224-8284782592=-12218368",
    "8272564224-8287694848=-15130624",
    "8272564224-8273739776=-1175552",
    "8272564224-8273690624=-1126400",
    "8272564224",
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
    "8273739776",
    "8273690624",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "16232",
    "19038",
    "19020",
    "19408",
    "19809",
    "6367",
    "53071",
    "31294",
    "59438",
    "9.432",
    "7.198",
    "2026-12-12T05:08:43+02:00",
    "2026-12-11T05:08:43+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.298",
    "16.802",
    "15.302",
    "15.322",
    "16.826",
    "15.326",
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
    "TMPIMAGE92-AUDIT.md",
    "tmp/phase-status83",
    "tmp/phase-release77",
    "tmp/phase-hangsynth74",
    "tmp/phase-health105",
    "tmp/phase-assets93",
    "tmp/phase-devsess14",
    "tmp/phase-push176",
    "tmp/phase-tmpimage93",
    "tmp/phase-tmpimage92",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-shafix65",
    "tmp/phase-assets94",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
