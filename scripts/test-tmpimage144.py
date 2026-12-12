#!/usr/bin/env python3
"""TMPIMAGE144 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE144-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage144")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7712945",
    "NONZERO_TOTAL_BYTES_DU 1366859969",
    "ALL_PHASE_DU_TOTAL 1367182800",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7712945-7656350=56595",
    "1366859969-1366803374=56595",
    "1367182800-1367126205=56595",
    "29-28=1",
    "6-7=-1",
    "23-21=2",
    "25825+71980=97805",
    "33292+7442+476=41210",
    "97805-41210=56595",
    "7656350-41210=7615140",
    "7615140+97805=7712945",
    "1366803374-41210=1366762164",
    "1366762164+97805=1366859969",
    "1367126205-41210=1367084995",
    "1367084995+97805=1367182800",
    "25825+11997+1668659+71980+117808+5816676=7712945",
    "25825+430722241+929689528+71980+117808+6232587=1366859969",
    "1366859969+322831=1367182800",
    "7497332+117808=7615140",
    "7615140+41210=7656350",
    "1366644356+117808=1366762164",
    "7968624640-7971840000=-3215360",
    "7968624640-7979261952=-10637312",
    "7968624640-7990595584=-21970944",
    "7968624640-7992934400=-24309760",
    "7968624640",
    "7971840000",
    "7979261952",
    "7990595584",
    "7992934400",
    "DF_FREE_LIVE 7968624640",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "97805",
    "25825",
    "71980",
    "41210",
    "33292",
    "7442",
    "476",
    "56595",
    "-3215360",
    "-10637312",
    "-21970944",
    "-24309760",
    "10.969",
    "10.845",
    "8.734",
    "11.592",
    "2026-12-12T06:40:56+02:00",
    "2026-12-11T06:40:56+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.761",
    "15.266",
    "13.765",
    "13.784",
    "15.289",
    "13.788",
    "13.812",
    "15.316",
    "13.816",
    "13.857",
    "15.361",
    "13.861",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS141-AUDIT.md",
    "TMPIMAGE143-AUDIT.md",
    "tmp/phase-status118",
    "tmp/phase-release119",
    "tmp/phase-hangsynth109",
    "tmp/phase-health146",
    "tmp/phase-assets141",
    "tmp/phase-devsess24",
    "tmp/phase-push209",
    "tmp/phase-tmpimage144",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets140",
    "tmp/phase-shafix74",
    "tmp/phase-push210",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
