#!/usr/bin/env python3
"""TMPIMAGE300 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE300-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage300")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7617487', 'NONZERO_TOTAL_BYTES_DU 1366764511', 'ALL_PHASE_DU_TOTAL 1367087342', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7617487-7617649=-162', '1366764511-1366764673=-162', '1367087342-1367087504=-162', '30-30=0', '5-5=0', '25-25=0', '11997+1668659+117808+5816676+2347=7617487', '430722241+929689528+117808+6232587+2347=1366764511', '1366764511+322831=1367087342', '1366644356+117808+2347=1366764511', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6489432064-6514761728=-25329664', '6489395200-6489432064=-36864', '6489395200-6514745344=-25350144', '7.520-7.490=0.030', '9.024-8.995=0.029', '7.523-7.494=0.029', '2509-2347=162', '7617649-2509+2347=7617487', '1366764673-2509+2347=1366764511', '1367087504-2509+2347=1367087342', '6489432064', '6514761728', 'DF_FREE_LIVE 6489432064', 'DF_FREE_END 6489395200', '6514745344', '929689528', '430722241', '6232587', '117808', '322831', '2509', '2347', '2024-02-29T09:57:41+02:00', '7.490', '8.995', '7.494', '7.520', '9.024', '7.523', '7.545', '9.049', '7.549', '2026-12-12T12:57:11+02:00', '2026-12-11T12:57:11+02:00', '2026-12-12T12:55:26+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS284-AUDIT.md', 'TMPIMAGE299-AUDIT.md', 'tmp/phase-status214', 'tmp/phase-release261', 'tmp/phase-hangsynth201', 'tmp/phase-health273', 'tmp/phase-assets284', 'tmp/phase-photorec52', 'tmp/phase-push313', 'tmp/phase-tmpimage300', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.863', '17.240', '17.116', '15.005', '30376', '26738', '12174', 'ASSETS284']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 25,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 5,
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
