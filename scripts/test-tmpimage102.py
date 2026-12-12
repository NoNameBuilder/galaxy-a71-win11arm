#!/usr/bin/env python3
"""TMPIMAGE102 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE102-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage102")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 28",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7642295",
    "NONZERO_TOTAL_BYTES_DU 1366789319",
    "ALL_PHASE_DU_TOTAL 1367112150",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7642295-7624216=18079",
    "1366789319-1366771240=18079",
    "1367112150-1367094071=18079",
    "28-28=0",
    "6-6=0",
    "22-22=0",
    "3927+5149=9076",
    "23110+4045=27155",
    "27155-9076=18079",
    "23110+4045+11997+1668659+117808+5816676=7642295",
    "23110+4045+430722241+929689528+117808+6232587=1366789319",
    "1366789319+322831=1367112150",
    "8211337216-8217399296=-6062080",
    "8211337216-8227926016=-16588800",
    "8211337216-8243363840=-32026624",
    "8211337216-8242954240=-31617024",
    "8211337216-8245940224=-34603008",
    "8211337216-8254791680=-43454464",
    "8211337216-8260595712=-49258496",
    "8211337216-8264593408=-53256192",
    "8211337216-8272564224=-61227008",
    "8211337216-8273416192=-62078976",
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
    "DF_FREE_LIVE 8211337216",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "54635",
    "29088",
    "6416",
    "23110",
    "8674",
    "52461",
    "28768",
    "6441",
    "21936",
    "8790",
    "4026",
    "19331",
    "19829",
    "4045",
    "3927",
    "5149",
    "9076",
    "27155",
    "18079",
    "9.686",
    "9.562",
    "7.451",
    "2026-12-12T05:23:55+02:00",
    "2026-12-11T05:23:55+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "15.045",
    "16.549",
    "15.049",
    "15.094",
    "16.598",
    "15.098",
    "15.132",
    "16.636",
    "15.136",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS102",
    "TMPIMAGE101-AUDIT.md",
    "tmp/phase-status88",
    "tmp/phase-release83",
    "tmp/phase-hangsynth79",
    "tmp/phase-shafix67",
    "tmp/phase-assets102",
    "tmp/phase-pitgate14",
    "tmp/phase-push182",
    "tmp/phase-tmpimage102",
    "tmp/phase-tmpimage101",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-devsess16",
    "tmp/phase-hangsynth80",
    "tmp/phase-push181",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
