#!/usr/bin/env python3
"""TMPIMAGE146 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE146-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage146")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7667045",
    "NONZERO_TOTAL_BYTES_DU 1366814069",
    "ALL_PHASE_DU_TOTAL 1367136900",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7667045-7659951=7094",
    "1366814069-1366806975=7094",
    "1367136900-1367129806=7094",
    "31-30=1",
    "7-7=0",
    "24-23=1",
    "20571+18976+5264=44811",
    "3136+4031=7167",
    "7659951-44811=7615140",
    "7615140+7167=7622307",
    "7622307+44738=7667045",
    "3136+11997+1668659+44738+117808+5816676+4031=7667045",
    "3136+430722241+929689528+44738+117808+6232587+4031=1366814069",
    "1366814069+322831=1367136900",
    "7497332+117808=7615140",
    "7615140+44811=7659951",
    "1366644356+117808=1366762164",
    "7961772032-7967043584=-5271552",
    "7961772032-7968624640=-6852608",
    "7961772032-7971840000=-10067968",
    "7961772032-7979261952=-17489920",
    "7961772032-7990595584=-28823552",
    "7961772032-7992934400=-31162368",
    "7961772032",
    "7967043584",
    "7968624640",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7961772032",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "7167",
    "3136",
    "4031",
    "44811",
    "20571",
    "18976",
    "5264",
    "44738",
    "7094",
    "-5271552",
    "-6852608",
    "-10067968",
    "-17489920",
    "-28823552",
    "-31162368",
    "11.017",
    "10.893",
    "8.782",
    "11.639",
    "2026-12-12T06:43:46+02:00",
    "2026-12-11T06:43:46+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.714",
    "15.218",
    "13.718",
    "13.739",
    "15.243",
    "13.742",
    "13.761",
    "15.266",
    "13.765",
    "13.784",
    "15.289",
    "13.788",
    "13.812",
    "15.316",
    "13.816",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS143-AUDIT.md",
    "TMPIMAGE145-AUDIT.md",
    "tmp/phase-status120",
    "tmp/phase-release120",
    "tmp/phase-hangsynth110",
    "tmp/phase-shafix75",
    "tmp/phase-assets143",
    "tmp/phase-phoneready24",
    "tmp/phase-push210",
    "tmp/phase-push211",
    "tmp/phase-tmpimage146",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets142",
    "tmp/phase-health146",
    "tmp/phase-status119",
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
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
        # ponytail: seed self-clean must not remove census scratch still needed pre-cleanup; rmdir only if empty (fails silently if census.py remains)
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
