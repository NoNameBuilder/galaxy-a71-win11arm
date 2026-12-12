#!/usr/bin/env python3
"""TMPIMAGE315 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 58504 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE315-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage315")
SIZE_TOKEN = "58504"
SIZE_FLIPPED = "58505"
TOKENS = ['PHASE_DIRS_EXCL_OWN 7', 'NONZERO_PHASE_DIRS_LIVE 3', 'ZERO_PHASE_DIRS_LIVE 4', 'NONZERO_TOTAL_BYTES_DEPTH2 58504', 'NONZERO_TOTAL_BYTES_DU 58504', 'ALL_PHASE_DU_TOTAL 58504', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '58504', '7615140-58504=7556636', '1366762164-58504=1366703660', '1367084995-58504=1367026491', '28-7=21', '7-28=-21', '4-3=1', '24-4=20', '50991+2275+5238=58504', '50991+2275=53266', '1366644356-0=1366644356', '17368248320-6454370304=10913878016', '17368248320-6454329344=10913918976', '7615140', '1366762164', '1367084995', '1366644356', '7556636', '1366703660', '1367026491', '17368248320', '6454370304', '6454329344', '10913878016', '10913918976', 'DF_FREE_LIVE 17368248320', 'DF_FREE_END 17368248320', '50991', '2275', '5238', '2024-02-29T09:57:41+02:00', '2026-12-12T13:44:28+02:00', '2026-12-11T13:44:28+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE314-AUDIT.md', 'tmp/phase-status222', 'tmp/phase-release276', 'tmp/phase-hangsynth210', 'tmp/phase-shafix108', 'tmp/phase-assets298', 'tmp/phase-photorec55', 'tmp/phase-push322', 'tmp/phase-tmpimage315', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '31121', '26774', '12478', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 4,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 3,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 7,
    r"58504(?!\d)",
    r"TRIO_ABSENT True(?!\d)",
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
    for n in ["phase-fd10", "phase-drivers2", "phase-pack10"]:
        if os.path.exists(os.path.join(ROOT, "tmp", n)):
            fails.append(f"tmp/{n} unexpectedly present (TRIO_ABSENT)")
    return fails
def main():
    if "--seed" in sys.argv:
        os.makedirs(SCRATCH, exist_ok=True)
        seed = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read().replace(SIZE_TOKEN, SIZE_FLIPPED)
        open(seed, "w", encoding="utf-8").write(text)
        fails = check(seed)
        try: os.remove(seed)
        except FileNotFoundError: pass
        try: os.rmdir(SCRATCH)
        except OSError: pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 7 NONZERO_PHASE_DIRS_LIVE 3 ZERO_PHASE_DIRS_LIVE 4 STALE_CANDIDATE_COUNT 0 58504 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
