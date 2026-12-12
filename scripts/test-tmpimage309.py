#!/usr/bin/env python3
"""TMPIMAGE309 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE309-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage309")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7623478', 'NONZERO_TOTAL_BYTES_DU 1366770502', 'ALL_PHASE_DU_TOTAL 1367093333', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7623478-7621455=2023', '1366770502-1366768479=2023', '1367093333-1367091310=2023', '30-29=1', '6-6=0', '24-23=1', '3064+5274=8338', '3064+5274-41-6274=2023', '8338-41-6274=2023', '1668659+11997+5816676+117808+3064+5274=7623478', '929689528+430722241+6232587+117808+3064+5274=1366770502', '1366770502+322831=1367093333', '7621455+2023=7623478', '1366768479+2023=1366770502', '1367091310+2023=1367093333', '24+6=30', '117808+3064+5274=126146', '7623478-7497332=126146', '1366770502-1366644356=126146', '1366644356+126146=1366770502', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6559227904-6312239104=246988800', '6545244160-6559227904=-13983744', '6545244160-6311362560=233881600', '6559227904-6311362560=247865344', '7.230-7.081=0.149', '8.734-8.585=0.149', '7.234-7.084=0.150', '6559227904', '6312239104', '6545244160', '6311362560', '246988800', '-13983744', '233881600', '247865344', 'DF_FREE_LIVE 6559227904', 'DF_FREE_END 6545244160', '929689528', '430722241', '6232587', '117808', '322831', '6274', '3064', '5274', '8338', '126146', '2023', '2024-02-29T09:57:41+02:00', '7.081', '8.585', '7.084', '7.230', '8.734', '7.234', '7.277', '8.781', '7.281', '2026-12-12T13:21:47+02:00', '2026-12-11T13:21:47+02:00', '2026-12-12T13:12:48+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS293-AUDIT.md', 'TMPIMAGE308-AUDIT.md', 'tmp/phase-status219', 'tmp/phase-release271', 'tmp/phase-hangsynth206', 'tmp/phase-health281', 'tmp/phase-assets293', 'tmp/phase-devsess56', 'tmp/phase-push318', 'tmp/phase-tmpimage309', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.273', '17.650', '17.526', '15.415', '60487', '20648', '4390', 'ASSETS293']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 24,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 6,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 30,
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
