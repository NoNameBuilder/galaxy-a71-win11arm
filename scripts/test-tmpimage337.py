#!/usr/bin/env python3
"""TMPIMAGE337 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 215488 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE337-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage337")
SIZE_TOKEN = "215488"
SIZE_FLIPPED = "215489"
TOKENS = ['PHASE_DIRS_EXCL_OWN 5', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 0', 'NONZERO_TOTAL_BYTES_DEPTH2 215488', 'NONZERO_TOTAL_BYTES_DU 988574', 'ALL_PHASE_DU_TOTAL 988574', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '215488', '215488-90435=125053', '90435-215488=-125053', '988574-604440=384134', '604440-988574=-384134', '5-6=-1', '6-5=1', '5-4=1', '4-5=-1', '0-2=-2', '2-0=2', '48617582592-48679030784=-61448192', '48679030784-48617582592=61448192', '48617582592-48622956544=-5373952', '48622956544-48617582592=5373952', '215488-215488=0', '125053', '-125053', '384134', '-384134', '-61448192', '61448192', '-5373952', '5373952', 'DF_FREE_LIVE 48617582592', 'DF_FREE_END 48622956544', '48617582592', '48679030784', '48622956544', '2024-02-29T09:57:41+02:00', '2026-12-12T14:39:53+02:00', '2026-12-11T14:39:53+02:00', '2026-12-12T14:39:10+02:00', '2026-12-12T14:39:09+02:00', '2026-12-12T14:39:36+02:00', '2026-12-12T14:39:28+02:00', '2026-12-12T14:39:38+02:00', '2026-12-12T14:39:26+02:00', '2026-12-11T20:10:06+02:00', '90435', '2833', '908220', '135134', '55747', '3022', '18752', '773086', '53336', '132562', '23932', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE336-AUDIT.md', 'tmp/phase-status232', 'tmp/phase-release294', 'tmp/phase-hangsynth220', 'tmp/phase-health298', 'tmp/phase-assets316', 'tmp/phase-fuzzfix3', 'tmp/phase-push333', 'tmp/phase-tmpimage337', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 0,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 5,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 5,
    r"215488(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 5 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 215488 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
