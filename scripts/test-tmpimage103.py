#!/usr/bin/env python3
"""TMPIMAGE103 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE103-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage103")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 31",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 24",
    "NONZERO_TOTAL_BYTES_DEPTH2 7671569",
    "NONZERO_TOTAL_BYTES_DU 1366818593",
    "ALL_PHASE_DU_TOTAL 1367141424",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7671569-7642295=29274",
    "1366818593-1366789319=29274",
    "1367141424-1367112150=29274",
    "31-28=3",
    "7-6=1",
    "24-22=2",
    "23110+4045+0=27155",
    "2907+49391+4131=56429",
    "56429-27155=29274",
    "2907+49391+4131+11997+1668659+117808+5816676=7671569",
    "2907+49391+4131+430722241+929689528+117808+6232587=1366818593",
    "1366818593+322831=1367141424",
    "8207339520-8211337216=-3997696",
    "8207339520-8217399296=-10059776",
    "8207339520-8227926016=-20586496",
    "8207339520-8243363840=-36024320",
    "8207339520-8242954240=-35614720",
    "8207339520-8245940224=-38600704",
    "8207339520-8254791680=-47452160",
    "8207339520-8260595712=-53256192",
    "8207339520-8264593408=-57253888",
    "8207339520-8272564224=-65224704",
    "8207339520-8273416192=-66076672",
    "8207339520",
    "8211337216",
    "8217399296",
    "8227926016",
    "8243363840",
    "8242954240",
    "8245940224",
    "8254791680",
    "8260595712",
    "8264593408",
    "8272564224",
    "8273416192",
    "DF_FREE_LIVE 8207339520",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "39293",
    "16129",
    "54635",
    "29088",
    "6416",
    "23110",
    "8674",
    "4084",
    "19828",
    "16569",
    "13631",
    "19898",
    "2907",
    "49391",
    "4131",
    "4045",
    "56429",
    "29274",
    "9.712",
    "9.588",
    "7.478",
    "2026-12-12T05:25:31+02:00",
    "2026-12-11T05:25:31+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.018",
    "16.522",
    "15.022",
    "15.045",
    "16.549",
    "15.049",
    "15.094",
    "16.598",
    "15.098",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS103",
    "TMPIMAGE102-AUDIT.md",
    "tmp/phase-status89",
    "tmp/phase-release85",
    "tmp/phase-hangsynth80",
    "tmp/phase-health112",
    "tmp/phase-assets103",
    "tmp/phase-photorec14",
    "tmp/phase-push183",
    "tmp/phase-tmpimage103",
    "tmp/phase-tmpimage102",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets102",
    "tmp/phase-devsess16",
    "tmp/phase-hangsynth79",
    "tmp/phase-push182",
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
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        # ponytail: rmdir fails while census.py present; lane cleanup removes it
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
