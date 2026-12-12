#!/usr/bin/env python3
"""TMPIMAGE329 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 24226881 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE329-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage329")
SIZE_TOKEN = "24226881"
SIZE_FLIPPED = "24226882"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 0', 'NONZERO_TOTAL_BYTES_DEPTH2 24226881', 'NONZERO_TOTAL_BYTES_DU 24728063', 'ALL_PHASE_DU_TOTAL 24728063', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '24226881', '24226881-24114980=111901', '24114980-24226881=-111901', '24728063-24586733=141330', '24586733-24728063=-141330', '4-4=0', '4-2=2', '2-4=-2', '0-2=-2', '2-0=2', '48947052544-49012817920=-65765376', '49012817920-48947052544=65765376', '48946921472-48947052544=-131072', '48947052544-48946921472=131072', '48946921472-49012817920=-65896448', '48947052544-49008553984=-61501440', '49008553984-48947052544=61501440', '48947052544-6454370304=42492682240', '24646510-24145328=501182', '24114980', '111901', '-111901', '141330', '-141330', '501182', '48947052544', '49012817920', '6454370304', '-65765376', '65765376', '42492682240', '48946921472', '-131072', '131072', 'DF_FREE_LIVE 48947052544', 'DF_FREE_END 48946921472', '2024-02-29T09:57:41+02:00', '2026-12-12T14:25:40+02:00', '2026-12-11T14:25:40+02:00', '2026-12-12T14:25:01+02:00', '2026-12-12T14:25:24+02:00', '2026-12-12T14:25:06+02:00', '2026-12-11T20:10:06+02:00', '24843', '24646510', '24145328', '53465', '3245', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE328-AUDIT.md', 'tmp/phase-status230', 'tmp/phase-release289', 'tmp/phase-hangsynth217', 'tmp/phase-health294', 'tmp/phase-assets309', 'tmp/phase-fuzzfix2', 'tmp/phase-push330', 'tmp/phase-tmpimage329', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '19421', '31383', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 0,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 4,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"24226881(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 24226881 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
