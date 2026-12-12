#!/usr/bin/env python3
"""TMPIMAGE150 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE150-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage150")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 5",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7639773",
    "NONZERO_TOTAL_BYTES_DU 1366786797",
    "ALL_PHASE_DU_TOTAL 1367109628",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7639773-7637210=2563",
    "1366786797-1366784234=2563",
    "1367109628-1367107065=2563",
    "27-29=-2",
    "5-5=0",
    "22-24=-2",
    "24633-22070=2563",
    "7637210-22070=7615140",
    "7615140+24633=7639773",
    "24633+11997+1668659+117808+5816676=7639773",
    "24633+430722241+929689528+117808+6232587=1366786797",
    "1366786797+322831=1367109628",
    "7497332+117808=7615140",
    "7615140+24633=7639773",
    "1366644356+117808=1366762164",
    "1366762164+24633=1366786797",
    "7932739584-7938396160=-5656576",
    "7932739584-7947882496=-15142912",
    "7932739584-7954300928=-21561344",
    "7932739584-7961772032=-29032448",
    "7932739584-7967043584=-34304000",
    "7932739584-7968624640=-35885056",
    "7932739584-7971840000=-39100416",
    "7932739584-7979261952=-46522368",
    "7932739584-7990595584=-57856000",
    "7932739584-7992934400=-60194816",
    "7932739584",
    "7938396160",
    "7947882496",
    "7954300928",
    "7961772032",
    "7967043584",
    "7968624640",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7932739584",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "2563",
    "24633",
    "22070",
    "7615140",
    "-5656576",
    "-15142912",
    "-21561344",
    "-29032448",
    "-34304000",
    "-35885056",
    "-39100416",
    "-46522368",
    "-57856000",
    "-60194816",
    "11.115",
    "10.991",
    "8.880",
    "11.737",
    "2026-12-12T06:49:39+02:00",
    "2026-12-11T06:49:39+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.616",
    "15.120",
    "13.620",
    "13.636",
    "15.140",
    "13.640",
    "13.663",
    "15.167",
    "13.667",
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
    "ASSETS146-AUDIT.md",
    "TMPIMAGE149-AUDIT.md",
    "tmp/phase-status123",
    "tmp/phase-release123",
    "tmp/phase-hangsynth111",
    "tmp/phase-health149",
    "tmp/phase-assets146",
    "tmp/phase-pitgate22",
    "tmp/phase-push213",
    "tmp/phase-push212",
    "tmp/phase-tmpimage150",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-stockready27",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 27(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 5 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
