#!/usr/bin/env python3
"""TMPIMAGE133 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE133-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage133")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7701575",
    "NONZERO_TOTAL_BYTES_DU 1366848599",
    "ALL_PHASE_DU_TOTAL 1367171430",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7701575-7653447=48128",
    "1366848599-1366800471=48128",
    "1367171430-1367123302=48128",
    "28-30=-2",
    "6-6=0",
    "22-24=-2",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "7497332+117808=7615140",
    "1366644356+117808=1366762164",
    "7615140+86435=7701575",
    "1366762164+86435=1366848599",
    "1366848599+322831=1367171430",
    "7653447-38307=7615140",
    "1366800471-38307=1366762164",
    "19445+2538+25236=47219",
    "34181+4126=38307",
    "34648+51787=86435",
    "86435-38307=48128",
    "38307-47219=-8912",
    "8034557952-8042741760=-8183808",
    "8034557952-8050077696=-15519744",
    "8034557952-8066498560=-31940608",
    "8034557952",
    "8042741760",
    "8050077696",
    "8066498560",
    "DF_FREE_LIVE 8034557952",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "34181",
    "4126",
    "34648",
    "51787",
    "38307",
    "86435",
    "48128",
    "-8183808",
    "-15519744",
    "-31940608",
    "10.644",
    "10.520",
    "8.409",
    "11.266",
    "2026-12-12T06:21:23+02:00",
    "2026-12-11T06:21:23+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "14.087",
    "15.591",
    "14.091",
    "14.116",
    "15.620",
    "14.120",
    "14.162",
    "15.667",
    "14.166",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS130-AUDIT.md",
    "TMPIMAGE132-AUDIT.md",
    "tmp/phase-status110",
    "tmp/phase-release110",
    "tmp/phase-hangsynth102",
    "tmp/phase-health137",
    "tmp/phase-assets130",
    "tmp/phase-photorec20",
    "tmp/phase-push202",
    "tmp/phase-tmpimage133",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets129",
    "tmp/phase-devsess22",
    "tmp/phase-push201",
    "tmp/phase-release109",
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
