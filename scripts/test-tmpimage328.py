#!/usr/bin/env python3
"""TMPIMAGE328 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 24114980 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE328-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage328")
SIZE_TOKEN = "24114980"
SIZE_FLIPPED = "24114981"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 2', 'ZERO_PHASE_DIRS_LIVE 2', 'NONZERO_TOTAL_BYTES_DEPTH2 24114980', 'NONZERO_TOTAL_BYTES_DU 24586733', 'ALL_PHASE_DU_TOTAL 24586733', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '24114980', '24114980-2756=24112224', '2756-24114980=-24112224', '24586733-2756=24583977', '2756-24586733=-24583977', '4-4=0', '2-1=1', '1-2=-1', '2-3=-1', '3-2=1', '49012817920-48691466240=321351680', '48691466240-49012817920=-321351680', '49008553984-49012817920=-4263936', '49012817920-49008553984=4263936', '49012817920-6454370304=42558447616', '49008553984-48691466240=317087744', '2756', '24112224', '-24112224', '24583977', '-24583977', '49012817920', '48691466240', '6454370304', '321351680', '-321351680', '42558447616', '317087744', '49008553984', '-4263936', '4263936', 'DF_FREE_LIVE 49012817920', 'DF_FREE_END 49008553984', '2024-02-29T09:57:41+02:00', '2026-12-12T14:22:38+02:00', '2026-12-11T14:22:38+02:00', '2026-12-12T14:22:31+02:00', '2026-12-12T14:20:01+02:00', '2026-12-12T14:22:01+02:00', '2026-12-12T14:20:07+02:00', '2026-12-11T20:10:06+02:00', '24582376', '24110623', '4357', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE327-AUDIT.md', 'tmp/phase-status229', 'tmp/phase-release288', 'tmp/phase-hangsynth216', 'tmp/phase-health294', 'tmp/phase-assets308', 'tmp/phase-fuzzfix2', 'tmp/phase-push330', 'tmp/phase-tmpimage328', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '31541', '89212', '30221', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"24114980(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 2 ZERO_PHASE_DIRS_LIVE 2 STALE_CANDIDATE_COUNT 0 24114980 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
