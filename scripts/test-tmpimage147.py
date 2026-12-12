#!/usr/bin/env python3
"""TMPIMAGE147 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE147-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage147")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 8",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7711954",
    "NONZERO_TOTAL_BYTES_DU 1366858978",
    "ALL_PHASE_DU_TOTAL 1367181809",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7711954-7667045=44909",
    "1366858978-1366814069=44909",
    "1367181809-1367136900=44909",
    "31-31=0",
    "8-7=1",
    "23-24=-1",
    "26186-3136=23050",
    "20978-4031=16947",
    "23050+16947=39997",
    "39997+4912=44909",
    "7667045+39997=7707042",
    "7707042+4912=7711954",
    "26186+11997+1668659+44738+117808+5816676+4912+20978=7711954",
    "26186+430722241+929689528+44738+117808+6232587+4912+20978=1366858978",
    "1366858978+322831=1367181809",
    "7497332+117808=7615140",
    "7615140+0=7615140",
    "1366644356+117808=1366762164",
    "7954300928-7961772032=-7471104",
    "7954300928-7967043584=-12742656",
    "7954300928-7968624640=-14323712",
    "7954300928-7971840000=-17539072",
    "7954300928-7979261952=-24961024",
    "7954300928-7990595584=-36294656",
    "7954300928-7992934400=-38633472",
    "7954300928",
    "7961772032",
    "7967043584",
    "7968624640",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7954300928",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "44909",
    "39997",
    "23050",
    "16947",
    "4912",
    "26186",
    "20978",
    "7707042",
    "-7471104",
    "-12742656",
    "-14323712",
    "-17539072",
    "-24961024",
    "-36294656",
    "-38633472",
    "11.039",
    "10.915",
    "8.804",
    "11.661",
    "2026-12-12T06:45:08+02:00",
    "2026-12-11T06:45:08+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.691",
    "15.196",
    "13.695",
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
    "TMPIMAGE146-AUDIT.md",
    "tmp/phase-status120",
    "tmp/phase-release120",
    "tmp/phase-hangsynth110",
    "tmp/phase-shafix75",
    "tmp/phase-assets143",
    "tmp/phase-phoneready24",
    "tmp/phase-push211",
    "tmp/phase-push210",
    "tmp/phase-tmpimage147",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-release121",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
