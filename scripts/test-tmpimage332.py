#!/usr/bin/env python3
"""TMPIMAGE332 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 70506 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE332-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage332")
SIZE_TOKEN = "70506"
SIZE_FLIPPED = "70507"
TOKENS = ['PHASE_DIRS_EXCL_OWN 5', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 1', 'NONZERO_TOTAL_BYTES_DEPTH2 70506', 'NONZERO_TOTAL_BYTES_DU 6420126', 'ALL_PHASE_DU_TOTAL 6420126', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '70506', '70506-33975=36531', '33975-70506=-36531', '6420126-6345207=74919', '6345207-6420126=-74919', '5-4=1', '4-3=1', '3-4=-1', '4-5=-1', '1-1=0', '0-1=-1', '1-0=1', '48794836992-48810819584=-15982592', '48810819584-48794836992=15982592', '48794607616-48794836992=-229376', '48794836992-48794607616=229376', '48794607616-48833155072=-38547456', '48833155072-48794607616=38547456', '6409197-59577=6349620', '59577-6409197=-6349620', '-15982592', '15982592', '-229376', '229376', '-38547456', '38547456', '6349620', '-6349620', '36531', '-36531', '74919', '-74919', 'DF_FREE_LIVE 48794836992', 'DF_FREE_END 48794607616', '48794836992', '48810819584', '48794607616', '48833155072', '2024-02-29T09:57:41+02:00', '2026-12-12T14:31:52+02:00', '2026-12-11T14:31:52+02:00', '2026-12-12T14:31:49+02:00', '2026-12-12T14:31:35+02:00', '2026-12-12T14:31:23+02:00', '2026-12-12T14:31:44+02:00', '2026-12-12T14:31:47+02:00', '2026-12-11T20:10:06+02:00', '2648', '6409197', '59577', '6506', '1775', '50610', '32361', '99634', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE331-AUDIT.md', 'tmp/phase-status231', 'tmp/phase-release291', 'tmp/phase-hangsynth218', 'tmp/phase-shafix109', 'tmp/phase-assets312', 'tmp/phase-fuzz3', 'tmp/phase-push332', 'tmp/phase-tmpimage332', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 4,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 5,
    r"70506(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 5 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 70506 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
