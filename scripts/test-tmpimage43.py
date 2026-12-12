#!/usr/bin/env python3
"""TMPIMAGE43 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE43-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage43")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7650230",
    "NONZERO_TOTAL_BYTES_DU 1366797254",
    "ALL_PHASE_DU_TOTAL 1367120085",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "7650230-7650845=-615",
    "1366797254-1366797869=-615",
    "1367120085-1367120700=-615",
    "29-30=-1",
    "7-7=0",
    "22-23=-1",
    "31174-25670=5504",
    "1668659+11997+5816676+117808+31174+1285+2631=7650230",
    "929689528+430722241+6232587+117808+31174+1285+2631=1366797254",
    "1366797254+322831=1367120085",
    "-7404+1285+5504=-615",
    "8968187904-8974204928=-6017024",
    "8968187904-8976658432=-8470528",
    "8968187904-8969986048=-1798144",
    "8968187904-8995160064=-26972160",
    "8968187904-8991375360=-23187456",
    "8968187904-8995553280=-27365376",
    "8968187904-8994402304=-26214400",
    "8968187904-8989331456=-21143552",
    "8968187904-8993738752=-25550848",
    "8968187904-8990584832=-22396928",
    "8968187904-8990281728=-22093824",
    "8968187904-8996335616=-28147712",
    "8968187904-8999919616=-31731712",
    "8968187904-9004142592=-35954688",
    "8968187904",
    "8974204928",
    "8976658432",
    "8969986048",
    "8995160064",
    "8991375360",
    "8995553280",
    "8994402304",
    "8989331456",
    "8993738752",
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
    "7404",
    "31174",
    "1285",
    "2631",
    "35672",
    "43577",
    "18887",
    "7678",
    "18832",
    "14097",
    "34344",
    "3762",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "16.826",
    "18.330",
    "16.829",
    "16.876",
    "18.380",
    "16.879",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "tmp/phase-hangsynth43",
    "tmp/phase-release40",
    "tmp/phase-assets51",
    "tmp/phase-push138",
    "tmp/phase-status49",
    "tmp/phase-phoneready5",
    "tmp/phase-health69",
    "tmp/phase-tmpimage43",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-tmpimage42",
    "tmp/phase-health68",
    "tmp/phase-photorec4",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
