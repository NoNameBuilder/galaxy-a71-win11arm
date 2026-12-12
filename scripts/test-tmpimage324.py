#!/usr/bin/env python3
"""TMPIMAGE324 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 16807377 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE324-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage324")
SIZE_TOKEN = "16807377"
SIZE_FLIPPED = "16807378"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 2', 'ZERO_PHASE_DIRS_LIVE 2', 'NONZERO_TOTAL_BYTES_DEPTH2 16807377', 'NONZERO_TOTAL_BYTES_DU 16835312', 'ALL_PHASE_DU_TOTAL 16835312', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '16807377', '16835312', '16807377-22718=16784659', '22718-16807377=-16784659', '16835312-22718=16812594', '22718-16835312=-16812594', '4-3=1', '3-4=-1', '48433418240-48756670464=-323252224', '48433418240-6454370304=41979047936', '48433438720-48433418240=20480', '22718', '16784659', '-16784659', '16812594', '-16812594', '48433418240', '48756670464', '48433438720', '6454370304', '-323252224', '41979047936', '20480', 'DF_FREE_LIVE 48433418240', 'DF_FREE_END 48433438720', '2024-02-29T09:57:41+02:00', '2026-12-12T14:11:01+02:00', '2026-12-11T14:11:01+02:00', '2026-12-12T14:08:59+02:00', '2026-12-12T14:09:48+02:00', '2026-12-12T14:09:52+02:00', '2026-12-12T14:10:19+02:00', '16829116', '16801181', '6196', '27935', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE323-AUDIT.md', 'tmp/phase-status227', 'tmp/phase-release284', 'tmp/phase-hangsynth215', 'tmp/phase-health291', 'tmp/phase-assets305', 'tmp/phase-fuzz2', 'tmp/phase-push326', 'tmp/phase-tmpimage324', 'tmp/phase-fuzzfix1', 'tmp/phase-push327', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '31704', '79175', '17466', '29067', '4706', '5378', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"16807377(?!\d)",
    r"16835312(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 2 ZERO_PHASE_DIRS_LIVE 2 STALE_CANDIDATE_COUNT 0 16807377 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
