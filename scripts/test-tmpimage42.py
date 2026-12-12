#!/usr/bin/env python3
"""TMPIMAGE42 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE42-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage42")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7650845",
    "NONZERO_TOTAL_BYTES_DU 1366797869",
    "ALL_PHASE_DU_TOTAL 1367120700",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7650845-7625228=25617",
    "1366797869-1366772252=25617",
    "1367120700-1367095083=25617",
    "30-29=1",
    "7-7=0",
    "23-22=1",
    "1668659+11997+5816676+117808+25670+7404+2631=7650845",
    "929689528+430722241+6232587+117808+25670+7404+2631=1366797869",
    "1366797869+322831=1367120700",
    "25670+7404+2631-1982-445-7661=25617",
    "8974204928-8995553280=-21348352",
    "8974204928-8994402304=-20197376",
    "8974204928-8989331456=-15126528",
    "8974204928-8993738752=-19533824",
    "8974204928-8995160064=-20955136",
    "8974204928-8991375360=-17170432",
    "8974204928-8990584832=-16379904",
    "8974204928-8990281728=-16076800",
    "8974204928-8996335616=-22130688",
    "8974204928-9004142592=-29937664",
    "8974204928-8999919616=-25714688",
    "8974204928",
    "8995553280",
    "8994402304",
    "8989331456",
    "8993738752",
    "8995160064",
    "8991375360",
    "8990584832",
    "8990281728",
    "8996335616",
    "8999919616",
    "9004142592",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "1982",
    "445",
    "7661",
    "25670",
    "7404",
    "2631",
    "19813",
    "34344",
    "43518",
    "3762",
    "5931",
    "14212",
    "18238",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.876",
    "18.380",
    "16.879",
    "16.940",
    "18.445",
    "16.944",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-push137",
    "tmp/phase-assets50",
    "tmp/phase-hangsynth43",
    "tmp/phase-release39",
    "tmp/phase-status49",
    "tmp/phase-outcomerc1",
    "tmp/phase-health67",
    "tmp/phase-tmpimage42",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage41",
    "tmp/phase-health68",
    "tmp/phase-assets51",
    "tmp/phase-photorec4",
    "tmp/phase-status48",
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
