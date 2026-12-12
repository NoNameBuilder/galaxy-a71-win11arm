#!/usr/bin/env python3
"""TMPIMAGE106 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE106-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage106")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 7",
    "ZERO_PHASE_DIRS_LIVE 22",
    "NONZERO_TOTAL_BYTES_DEPTH2 7626248",
    "NONZERO_TOTAL_BYTES_DU 1366773272",
    "ALL_PHASE_DU_TOTAL 1367096103",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7626248-7684755=-58507",
    "1366773272-1366831779=-58507",
    "1367096103-1367154610=-58507",
    "29-28=1",
    "7-6=1",
    "22-22=0",
    "2495+2448+0+6165=11108",
    "3024+66591+0=69615",
    "11108-69615=-58507",
    "2495+2448+6165+11997+1668659+117808+5816676=7626248",
    "2495+2448+430722241+929689528+117808+6232587+6165=1366773272",
    "1366773272+322831=1367096103",
    "8195440640-8203653120=-8212480",
    "8195440640-8198754304=-3313664",
    "8195440640-8207339520=-11898880",
    "8195440640-8211337216=-15896576",
    "8195440640-8217399296=-21958656",
    "8195440640-8227926016=-32485376",
    "8195440640-8243363840=-47923200",
    "8195440640-8242954240=-47513600",
    "8195440640-8245940224=-50499584",
    "8195440640-8254791680=-59351040",
    "8195440640-8260595712=-65155072",
    "8195440640-8264593408=-69152768",
    "8195440640-8272564224=-77123584",
    "8195440640-8273416192=-77975552",
    "8195440640",
    "8203653120",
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
    "DF_FREE_LIVE 8195440640",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "41457",
    "28775",
    "15725",
    "12951",
    "4131",
    "37748",
    "29186",
    "16058",
    "21771",
    "9932",
    "20330",
    "2495",
    "2448",
    "6165",
    "3024",
    "66591",
    "11108",
    "69615",
    "-58507",
    "9.787",
    "9.663",
    "7.552",
    "2026-12-12T05:29:59+02:00",
    "2026-12-11T05:29:59+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "14.944",
    "16.448",
    "14.948",
    "14.974",
    "16.478",
    "14.978",
    "14.997",
    "16.501",
    "15.001",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS105",
    "TMPIMAGE105-AUDIT.md",
    "tmp/phase-status91",
    "tmp/phase-release87",
    "tmp/phase-hangsynth82",
    "tmp/phase-health115",
    "tmp/phase-assets105",
    "tmp/phase-stocksess16",
    "tmp/phase-push184",
    "tmp/phase-tmpimage106",
    "tmp/phase-tmpimage105",
    "tmp/phase-status90",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
    "tmp/phase-assets104",
    "tmp/phase-hangsynth81",
    "tmp/phase-health114",
    "tmp/stockxbl/xbl.elf",
    "REPORT ONLY",
]
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
