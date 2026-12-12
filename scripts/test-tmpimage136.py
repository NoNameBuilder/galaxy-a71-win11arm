#!/usr/bin/env python3
"""TMPIMAGE136 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE136-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage136")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 30",
    "NONZERO_PHASE_DIRS_LIVE 4",
    "ZERO_PHASE_DIRS_LIVE 26",
    "NONZERO_TOTAL_BYTES_DEPTH2 7615140",
    "NONZERO_TOTAL_BYTES_DU 1366762164",
    "ALL_PHASE_DU_TOTAL 1367084995",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7615140-7617905=-2765",
    "1366762164-1366764929=-2765",
    "1367084995-1367087760=-2765",
    "30-28=2",
    "4-5=-1",
    "26-23=3",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7617905-2765=7615140",
    "1366764929-2765=1366762164",
    "1367087760-2765=1367084995",
    "0-2765=-2765",
    "8017780736-8023052288=-5271552",
    "8017780736-8030666752=-12886016",
    "8017780736-8034557952=-16777216",
    "8017780736-8042741760=-24961024",
    "8017780736-8050077696=-32296960",
    "8017780736-8066498560=-48717824",
    "8017780736",
    "8023052288",
    "8030666752",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 8017780736",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "2765",
    "-2765",
    "-5271552",
    "-12886016",
    "-16777216",
    "-24961024",
    "-32296960",
    "-48717824",
    "10.722",
    "10.598",
    "8.487",
    "11.344",
    "2026-12-12T06:26:06+02:00",
    "2026-12-11T06:26:06+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.009",
    "15.513",
    "14.012",
    "14.037",
    "15.541",
    "14.041",
    "14.061",
    "15.566",
    "14.065",
    "14.087",
    "15.591",
    "14.091",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS132-AUDIT.md",
    "TMPIMAGE135-AUDIT.md",
    "41093",
    "tmp/phase-status112",
    "tmp/phase-release112",
    "tmp/phase-hangsynth104",
    "tmp/phase-health139",
    "tmp/phase-assets132",
    "tmp/phase-stocksess23",
    "tmp/phase-push204",
    "tmp/phase-tmpimage136",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets133",
    "tmp/phase-health140",
    "tmp/phase-status111",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 26(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 4(?!\d)",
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
        # ponytail: seed self-clean must not delete census scratch still in use pre-cleanup; rmdir only if empty (fails silently if census files remain)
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 4 "
          "ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
