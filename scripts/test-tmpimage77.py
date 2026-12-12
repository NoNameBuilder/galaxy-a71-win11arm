#!/usr/bin/env python3
"""TMPIMAGE77 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE77-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage77")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7624004",
    "NONZERO_TOTAL_BYTES_DU 1366771028",
    "ALL_PHASE_DU_TOTAL 1367093859",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7624004-7647888=-23884",
    "1366771028-1366794912=-23884",
    "1367093859-1367117743=-23884",
    "28-28=0",
    "6-7=-1",
    "22-21=1",
    "2792+23927+6029=32748",
    "2645+0+6219=8864",
    "8864-32748=-23884",
    "2645+11997+1668659+117808+5816676+6219=7624004",
    "2645+430722241+929689528+117808+6232587+6219=1366771028",
    "1366771028+322831=1367093859",
    "8362643456-8373923840=-11280384",
    "8362643456-8371216384=-8572928",
    "8362643456-8383438848=-20795392",
    "8362643456-8383721472=-21078016",
    "8362643456-8388829184=-26185728",
    "8362643456-8394588160=-31944704",
    "8362643456-8397242368=-34598912",
    "8362643456-8404451328=-41807872",
    "8362643456-8403927040=-41283584",
    "8362643456-8412061696=-49418240",
    "8362643456-8405172224=-42528768",
    "8362643456-8404602880=-41959424",
    "8362643456-8409247744=-46604288",
    "8362643456-8408662016=-46018560",
    "8362643456-8417214464=-54571008",
    "8362643456-8416505856=-53862400",
    "8362643456-8423161856=-60518400",
    "8362643456-8421191680=-58548224",
    "8362643456",
    "8373923840",
    "8371216384",
    "8383438848",
    "8383721472",
    "8388829184",
    "8394588160",
    "8397242368",
    "8404451328",
    "8403927040",
    "8412061696",
    "8417214464",
    "8416505856",
    "8423161856",
    "8421191680",
    "8409247744",
    "8408662016",
    "8405172224",
    "8404602880",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "30019",
    "49606",
    "8472",
    "16901",
    "19839",
    "2645",
    "6219",
    "2792",
    "23927",
    "6029",
    "32748",
    "8864",
    "-23884",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.711",
    "17.215",
    "15.715",
    "15.740",
    "17.244",
    "15.744",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS81-AUDIT.md",
    "TMPIMAGE76-AUDIT.md",
    "tmp/phase-release64",
    "tmp/phase-status73",
    "tmp/phase-assets81",
    "tmp/phase-phoneready11",
    "tmp/phase-health92",
    "tmp/phase-hangsynth65",
    "tmp/phase-push167",
    "tmp/phase-tmpimage77",
    "tmp/phase-tmpimage76",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets80",
    "tmp/phase-hangsynth64",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
