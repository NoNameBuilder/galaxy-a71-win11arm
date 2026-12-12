#!/usr/bin/env python3
"""TMPIMAGE104 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE104-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage104")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 27",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 21",
    "NONZERO_TOTAL_BYTES_DEPTH2 7618998",
    "NONZERO_TOTAL_BYTES_DU 1366766022",
    "ALL_PHASE_DU_TOTAL 1367088853",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7618998-7671569=-52571",
    "1366766022-1366818593=-52571",
    "1367088853-1367141424=-52571",
    "27-31=-4",
    "6-7=-1",
    "21-24=-3",
    "49391+4131+0+0+0=53522",
    "53522-951=52571",
    "2907+951+11997+1668659+117808+5816676=7618998",
    "2907+951+430722241+929689528+117808+6232587=1366766022",
    "1366766022+322831=1367088853",
    "8198754304-8207339520=-8585216",
    "8198754304-8211337216=-12582912",
    "8198754304-8217399296=-18644992",
    "8198754304-8227926016=-29171712",
    "8198754304-8243363840=-44609536",
    "8198754304-8242954240=-44199936",
    "8198754304-8245940224=-47185920",
    "8198754304-8254791680=-56037376",
    "8198754304-8260595712=-61841408",
    "8198754304-8264593408=-65839104",
    "8198754304-8272564224=-73809920",
    "8198754304-8273416192=-74661888",
    "8198754304",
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
    "DF_FREE_LIVE 8198754304",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "29693",
    "20588",
    "9501",
    "39335",
    "29088",
    "16129",
    "20400",
    "13944",
    "23110",
    "951",
    "49391",
    "4131",
    "53522",
    "52571",
    "9.734",
    "9.610",
    "7.499",
    "2026-12-12T05:26:48+02:00",
    "2026-12-11T05:26:48+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "14.997",
    "16.501",
    "15.001",
    "15.018",
    "16.522",
    "15.022",
    "15.045",
    "16.549",
    "15.049",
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
    "TMPIMAGE103-AUDIT.md",
    "tmp/phase-status90",
    "tmp/phase-release85",
    "tmp/phase-hangsynth81",
    "tmp/phase-health113",
    "tmp/phase-assets103",
    "tmp/phase-phoneready16",
    "tmp/phase-push183",
    "tmp/phase-tmpimage104",
    "tmp/phase-tmpimage103",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-hangsynth80",
    "tmp/phase-health112",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 21(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 27 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 21 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
