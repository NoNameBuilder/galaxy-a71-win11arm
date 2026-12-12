#!/usr/bin/env python3
"""TMPIMAGE311 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE311-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage311")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7673178', 'NONZERO_TOTAL_BYTES_DU 1366820202', 'ALL_PHASE_DU_TOTAL 1367143033', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7673178-7617705=55473', '1366820202-1366764729=55473', '1367143033-1367087560=55473', '29-30=-1', '6-5=1', '23-25=-2', '2841+55197=58038', '58038-2565=55473', '7617705+58038-2565=7673178', '1668659+11997+5816676+117808+55197+2841=7673178', '929689528+430722241+6232587+117808+55197+2841=1366820202', '1366820202+322831=1367143033', '23+6=29', '117808+55197+2841=175846', '7673178-7497332=175846', '1366820202-1366644356=175846', '1366644356+175846=1366820202', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6471856128-6485032960=-13176832', '6471520256-6471856128=-335872', '6471520256-6484570112=-13049856', '6471856128-6484570112=-12713984', '7.007-6.925=0.082', '8.512-8.430=0.082', '7.011-6.929=0.082', '2841-0=2841', '55197-0=55197', '2565-0=2565', '6471856128', '6485032960', '6471520256', '6484570112', '-13176832', '-335872', '-13049856', 'DF_FREE_LIVE 6471856128', 'DF_FREE_END 6471520256', '929689528', '430722241', '6232587', '117808', '322831', '2841', '55197', '2565', '58038', '175846', '55473', '2024-02-29T09:57:41+02:00', '6.925', '8.430', '6.929', '7.007', '8.512', '7.011', '7.081', '8.585', '7.084', '2026-12-12T13:31:05+02:00', '2026-12-11T13:31:05+02:00', '2026-12-12T13:26:10+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS294-AUDIT.md', 'TMPIMAGE310-AUDIT.md', 'tmp/phase-status219', 'tmp/phase-release273', 'tmp/phase-hangsynth208', 'tmp/phase-health282', 'tmp/phase-assets294', 'tmp/phase-stockready59', 'tmp/phase-push320', 'tmp/phase-tmpimage311', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets295', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '18.427', '17.805', '17.681', '15.570', '60391', '30877', '23420', '28142', '9606', 'ASSETS294']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 6,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 29,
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
