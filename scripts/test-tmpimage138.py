#!/usr/bin/env python3
"""TMPIMAGE138 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE138-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage138")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7628134",
    "NONZERO_TOTAL_BYTES_DU 1366775158",
    "ALL_PHASE_DU_TOTAL 1367097989",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7628134-7618520=9614",
    "1366775158-1366765544=9614",
    "1367097989-1367088375=9614",
    "28-29=-1",
    "6-5=1",
    "22-24=-2",
    "12994-3380=9614",
    "7618520-3380=7615140",
    "7615140+12994=7628134",
    "1366765544-3380=1366762164",
    "1366762164+12994=1366775158",
    "1367088375-3380=1367084995",
    "1367084995+12994=1367097989",
    "2769+10225+11997+1668659+117808+5816676=7628134",
    "2769+10225+430722241+929689528+117808+6232587=1366775158",
    "1366775158+322831=1367097989",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "8010579968-8018886656=-8306688",
    "8010579968-8017780736=-7200768",
    "8010579968-8023052288=-12472320",
    "8010579968-8030666752=-20086784",
    "8010579968-8034557952=-23977984",
    "8010579968-8042741760=-32161792",
    "8010579968-8050077696=-39497728",
    "8010579968-8066498560=-55918592",
    "8010579968",
    "8018886656",
    "8017780736",
    "8023052288",
    "8030666752",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 8010579968",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "3380",
    "12994",
    "9614",
    "-8306688",
    "-7200768",
    "-12472320",
    "-20086784",
    "-23977984",
    "-32161792",
    "-39497728",
    "-55918592",
    "10.790",
    "10.666",
    "8.555",
    "11.412",
    "2026-12-12T06:30:10+02:00",
    "2026-12-11T06:30:10+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.941",
    "15.445",
    "13.945",
    "13.976",
    "15.481",
    "13.980",
    "14.009",
    "15.513",
    "14.012",
    "14.037",
    "15.541",
    "14.041",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS135-AUDIT.md",
    "TMPIMAGE137-AUDIT.md",
    "tmp/phase-status113",
    "tmp/phase-release113",
    "tmp/phase-hangsynth105",
    "tmp/phase-shafix72",
    "tmp/phase-assets135",
    "tmp/phase-devsess23",
    "tmp/phase-push206",
    "tmp/phase-tmpimage138",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets134",
    "tmp/phase-health141",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
