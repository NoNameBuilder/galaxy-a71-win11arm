#!/usr/bin/env python3
"""TMPIMAGE331 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 33975 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE331-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage331")
SIZE_TOKEN = "33975"
SIZE_FLIPPED = "33976"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 3', 'ZERO_PHASE_DIRS_LIVE 1', 'NONZERO_TOTAL_BYTES_DEPTH2 33975', 'NONZERO_TOTAL_BYTES_DU 6345207', 'ALL_PHASE_DU_TOTAL 6345207', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '33975', '33975-24180057=-24146082', '24180057-33975=24146082', '6345207-24651810=-18306603', '24651810-6345207=18306603', '4-4=0', '3-4=-1', '4-3=1', '1-0=1', '0-1=-1', '48810819584-48885100544=-74280960', '48885100544-48810819584=74280960', '48833155072-48810819584=22335488', '48810819584-48833155072=-22335488', '48833155072-48885100544=-51945472', '48810819584-48885067776=-74248192', '48885067776-48810819584=74248192', '6338367-27135=6311232', '27135-6338367=-6311232', '-24146082', '24146082', '-18306603', '18306603', '48810819584', '48885100544', '48833155072', '-74280960', '74280960', '22335488', '-22335488', '-51945472', '-74248192', '74248192', '6311232', '-6311232', 'DF_FREE_LIVE 48810819584', 'DF_FREE_END 48833155072', '2024-02-29T09:57:41+02:00', '2026-12-12T14:30:01+02:00', '2026-12-11T14:30:01+02:00', '2026-12-12T14:29:47+02:00', '2026-12-12T14:29:13+02:00', '2026-12-12T14:30:02+02:00', '2026-12-12T14:29:55+02:00', '2026-12-12T14:29:45+02:00', '2026-12-11T20:10:06+02:00', '2724', '6338367', '27135', '4116', '31447', '99634', '20144', '4568', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE330-AUDIT.md', 'tmp/phase-status231', 'tmp/phase-release289', 'tmp/phase-hangsynth217', 'tmp/phase-health295', 'tmp/phase-assets311', 'tmp/phase-fuzz3', 'tmp/phase-push331', 'tmp/phase-tmpimage331', 'tmp/phase-release290', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 3,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"33975(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 3 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 33975 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
