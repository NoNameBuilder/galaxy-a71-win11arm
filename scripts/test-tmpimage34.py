#!/usr/bin/env python3
"""TMPIMAGE34 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE34-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage34")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7626648",
    "NONZERO_TOTAL_BYTES_DU 1366773672",
    "ALL_PHASE_DU_TOTAL 1367096503",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7626648-7658536=-31888",
    "1366773672-1366805560=-31888",
    "1367096503-1367128391=-31888",
    "28-29=-1",
    "6-7=-1",
    "22-22=0",
    "4460+7048=11508",
    "32448+4308+6640=43396",
    "11508-43396=-31888",
    "1668659+11997+5816676+117808+4460+7048=7626648",
    "929689528+430722241+6232587+117808+4460+7048=1366773672",
    "1366773672+322831=1367096503",
    "9014657024-9017929728=-3272704",
    "9014657024-9015201792=-544768",
    "9014657024-9014599680=57344",
    "9014657024-9020645376=-5988352",
    "9014657024-9029259264=-14602240",
    "9014657024-9020731392=-6074368",
    "9014657024-9020936192=-6279168",
    "9014657024-9022808064=-8151040",
    "9014657024-9022689280=-8032256",
    "9014657024-9035304960=-20647936",
    "9014657024-9041657856=-27000832",
    "9014657024-9041825792=-27168768",
    "9014657024-9059377152=-44720128",
    "9014657024-9031389184=-16732160",
    "9014657024",
    "9017929728",
    "9015201792",
    "9014599680",
    "9020645376",
    "9029259264",
    "9020731392",
    "9020936192",
    "9022808064",
    "9022689280",
    "9035304960",
    "9041657856",
    "9041825792",
    "9059377152",
    "9031389184",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "32448",
    "4308",
    "6640",
    "4460",
    "7048",
    "18931",
    "36701",
    "3917",
    "6277",
    "14546",
    "18686",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "17.207",
    "18.712",
    "17.211",
    "17.236",
    "18.740",
    "17.240",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-hangsynth39",
    "tmp/phase-release35",
    "tmp/phase-assets44",
    "tmp/phase-push129",
    "tmp/phase-status45",
    "tmp/phase-outcome3",
    "tmp/phase-health62",
    "tmp/phase-health63",
    "tmp/phase-tmpimage34",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage33",
    "tmp/phase-status44",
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
