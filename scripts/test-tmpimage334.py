#!/usr/bin/env python3
"""TMPIMAGE334 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 80019 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE334-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage334")
SIZE_TOKEN = "80019"
SIZE_FLIPPED = "80020"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 3', 'ZERO_PHASE_DIRS_LIVE 1', 'NONZERO_TOTAL_BYTES_DEPTH2 80019', 'NONZERO_TOTAL_BYTES_DU 6419364', 'ALL_PHASE_DU_TOTAL 6419364', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '80019', '80019-54097=25922', '54097-80019=-25922', '6419364-6403210=16154', '6403210-6419364=-16154', '4-3=1', '3-4=-1', '3-1=2', '1-3=-2', '1-2=-1', '2-1=1', '48703946752-48715964416=-12017664', '48715964416-48703946752=12017664', '48692748288-48703946752=-11198464', '48703946752-48692748288=11198464', '48692748288-48715964416=-23216128', '48715964416-48692748288=23216128', '48692748288-48731131904=-38383616', '48731131904-48692748288=38383616', '6419364-80019=6339345', '80019-6419364=-6339345', '-12017664', '12017664', '-11198464', '16154', '-16154', '25922', '-25922', '6339345', '-6339345', 'DF_FREE_LIVE 48703946752', 'DF_FREE_END 48692748288', '48703946752', '48715964416', '48692748288', '48731131904', '2024-02-29T09:57:41+02:00', '2026-12-12T14:36:04+02:00', '2026-12-11T14:36:04+02:00', '2026-12-12T14:36:01+02:00', '2026-12-12T14:34:58+02:00', '2026-12-12T14:35:07+02:00', '2026-12-12T14:35:56+02:00', '2026-12-11T20:10:06+02:00', '6419364', '26841', '48569', '4609', '6387914', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE333-AUDIT.md', 'tmp/phase-status231', 'tmp/phase-release292', 'tmp/phase-hangsynth219', 'tmp/phase-health296', 'tmp/phase-assets313', 'tmp/phase-fuzz3', 'tmp/phase-push332', 'tmp/phase-tmpimage334', 'tmp/phase-shafix110', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 1,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 3,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"80019(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 3 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 80019 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
