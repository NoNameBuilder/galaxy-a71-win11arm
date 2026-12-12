#!/usr/bin/env python3
"""TMPIMAGE242 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE242-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage242")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7644598', 'NONZERO_TOTAL_BYTES_DU 1366791622', 'ALL_PHASE_DU_TOTAL 1367114453', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7644598-7706397=-61799', '1366791622-1366853421=-61799', '1367114453-1367176252=-61799', '29-29=0', '5-7=-2', '24-22=2', '29458-91257=-61799', '23437+1641+66179=91257', '11997+1668659+29458+117808+5816676=7644598', '430722241+929689528+29458+117808+6232587=1366791622', '1366791622+322831=1367114453', '7350923264-7354912768=-3989504', '7350382592-7354912768=-4530176', '7350382592-7358038016=-7655424', '7350382592-7350923264=-540672', '7350923264', '7354912768', '7350382592', '7358038016', 'DF_FREE_LIVE 7350923264', 'DF_FREE_END 7350382592', '929689528', '430722241', '6232587', '117808', '322831', '29458', '91257', '23437', '1641', '66179', '7706397', '1366853421', '1367176252', '-3989504', '-4530176', '-7655424', '-540672', '-61799', '20139', '61197', '30578', '21725', '34986', '12337', '4223', '14.990', '14.367', '14.243', '12.132', '2026-12-12T10:04:49+02:00', '2026-12-11T10:04:49+02:00', '2026-12-12T10:01:39+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.363', '11.867', '10.367', '10.416', '11.920', '10.420', '10.491', '11.995', '10.495', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS232-AUDIT.md', 'TMPIMAGE241-AUDIT.md', 'tmp/phase-status181', 'tmp/phase-release205', 'tmp/phase-hangsynth166', 'tmp/phase-health222', 'tmp/phase-assets232', 'tmp/phase-photorec40', 'tmp/phase-push278', 'tmp/phase-tmpimage242', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health221', 'tmp/phase-push279', 'tmp/phase-release206', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 29(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
