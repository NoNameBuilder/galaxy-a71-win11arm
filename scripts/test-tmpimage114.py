#!/usr/bin/env python3
"""TMPIMAGE114 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE114-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage114")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = [
    "PHASE_DIRS_EXCL_OWN 29",
    "NONZERO_PHASE_DIRS_LIVE 6",
    "ZERO_PHASE_DIRS_LIVE 23",
    "NONZERO_TOTAL_BYTES_DEPTH2 7636875",
    "NONZERO_TOTAL_BYTES_DU 1366783899",
    "ALL_PHASE_DU_TOTAL 1367106730",
    "STALE_CANDIDATE_COUNT 0",
    "STALE_CANDIDATE_TOTAL_BYTES 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0",
    "STALE_CANDIDATE_TOTAL_BYTES_DU 0",
    "1366644356",
    "929689528+430722241=1360411769",
    "1360411769+6232587=1366644356",
    "1668659+11997+5816676=7497332",
    "7636875-7625678=11197",
    "1366783899-1366772702=11197",
    "1367106730-1367095533=11197",
    "29-29=0",
    "6-6=0",
    "23-23=0",
    "5524+16211=21735",
    "6326+4212=10538",
    "21735-10538=11197",
    "11997+1668659+117808+5816676=7615140",
    "430722241+929689528+117808+6232587=1366762164",
    "1366762164+322831=1367084995",
    "16211+5524+11997+1668659+117808+5816676=7636875",
    "16211+5524+430722241+929689528+117808+6232587=1366783899",
    "1366783899+322831=1367106730",
    "8147988480-8161370112=-13381632",
    "8147988480-8157925376=-9936896",
    "8147988480-8160088064=-12099584",
    "8147988480-8168878080=-20889600",
    "8147988480-8172888064=-24899584",
    "8147988480-8177037312=-29048832",
    "8147988480-8185745408=-37756928",
    "8147988480-8195440640=-47452160",
    "8147988480",
    "8161370112",
    "8157925376",
    "8160088064",
    "8168878080",
    "8172888064",
    "8177037312",
    "8185745408",
    "8195440640",
    "DF_FREE_LIVE 8147988480",
    "929689528",
    "430722241",
    "6232587",
    "117808",
    "322831",
    "16211",
    "5524",
    "6326",
    "4212",
    "21735",
    "10538",
    "11197",
    "-13381632",
    "44685",
    "27626",
    "16375",
    "27667",
    "16358",
    "22948",
    "13211",
    "12183",
    "4179",
    "19977",
    "21894",
    "9.988",
    "9.864",
    "7.753",
    "10.610",
    "2026-12-12T05:42:02+02:00",
    "2026-12-11T05:42:02+02:00",
    "2026-12-12T05:42:03+02:00",
    "2026-12-12T20:26:37+02:00",
    "2026-12-12T21:56:52+02:00",
    "2026-12-12T20:26:51+02:00",
    "14.743",
    "16.247",
    "14.747",
    "14.775",
    "16.279",
    "14.779",
    "14.801",
    "16.306",
    "14.805",
    "HOLD-not-stale",
    "STALE-SPEC",
    "RECLAIMABLE-GUARD-SPEC",
    "reclaim-after-crossings+G1..G6",
    "G1",
    "G6",
    "STOCKXBL_PRESENT True",
    "STOCKXBL_XBL_ELF_PRESENT True",
    "4194304",
    "ASSETS111-AUDIT.md",
    "TMPIMAGE113-AUDIT.md",
    "tmp/phase-status97",
    "tmp/phase-release94",
    "tmp/phase-hangsynth87",
    "tmp/phase-health123",
    "tmp/phase-assets111",
    "tmp/phase-photorec16",
    "tmp/phase-push189",
    "tmp/phase-tmpimage114",
    "tmp/phase-tmpimage113",
    "tmp/phase-status96",
    "tmp/phase-fd10",
    "tmp/phase-drivers2",
    "tmp/phase-pack10",
    "tmp/phase-ipa",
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
