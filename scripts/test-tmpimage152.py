#!/usr/bin/env python3
"""TMPIMAGE152 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE152-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage152")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7644037",
    "NONZERO_TOTAL_BYTES_DU 1366791061",
    "ALL_PHASE_DU_TOTAL 1367113892",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7644037-7615181=28856",
    "1366791061-1366762205=28856",
    "1367113892-1367085036=28856",
    "28-28=0",
    "6-5=1",
    "22-23=-1",
    "22891-41=22850",
    "6006+22850=28856",
    "7615181+6006=7621187",
    "7621187+22850=7644037",
    "6006+11997+1668659+117808+5816676+22891=7644037",
    "6006+430722241+929689528+117808+6232587+22891=1366791061",
    "1366791061+322831=1367113892",
    "7497332+117808=7615140",
    "7615140+22891=7638031",
    "7638031+6006=7644037",
    "1366644356+117808=1366762164",
    "1366762164+22891=1366785055",
    "1366785055+6006=1366791061",
    "7922634752-7930617856=-7983104",
    "7922634752-7932739584=-10104832",
    "7922634752-7938396160=-15761408",
    "7922634752-7947882496=-25247744",
    "7922634752-7954300928=-31666176",
    "7922634752-7961772032=-39137280",
    "7922634752-7967043584=-44408832",
    "7922634752-7968624640=-45989888",
    "7922634752-7971840000=-49205248",
    "7922634752-7979261952=-56627200",
    "7922634752-7990595584=-67960832",
    "7922634752-7992934400=-70299648",
    "7922634752",
    "7930617856",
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
    "DF_FREE_LIVE 7922634752",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "28856",
    "22850",
    "6006",
    "-7983104",
    "-10104832",
    "-15761408",
    "-25247744",
    "-31666176",
    "-39137280",
    "-44408832",
    "-45989888",
    "-49205248",
    "-56627200",
    "-67960832",
    "-70299648",
    "11.166",
    "11.042",
    "8.931",
    "11.788",
    "2026-12-12T06:52:43+02:00",
    "2026-12-11T06:52:43+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "2026-12-12T20:26:13+02:00",
    "13.565",
    "15.069",
    "13.569",
    "13.590",
    "15.094",
    "13.594",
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
    "ASSETS147-AUDIT.md",
    "TMPIMAGE151-AUDIT.md",
    "tmp/phase-status124",
    "tmp/phase-release125",
    "tmp/phase-hangsynth113",
    "tmp/phase-shafix76",
    "tmp/phase-assets147",
    "tmp/phase-photorec23",
    "tmp/phase-push214",
    "tmp/phase-push212",
    "tmp/phase-tmpimage152",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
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
