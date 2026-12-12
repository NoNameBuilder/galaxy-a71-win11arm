#!/usr/bin/env python3
"""TMPIMAGE186 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE186-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage186")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7619986', 'NONZERO_TOTAL_BYTES_DU 1366767010', 'ALL_PHASE_DU_TOTAL 1367089841', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7619986-7622319=-2333', '1366767010-1366769343=-2333', '1367089841-1367092174=-2333', '31-30=1', '6-7=-1', '25-23=2', '7619986+2333=7622319', '2846+1849+2484=7179', '2915+1931=4846', '-7179+4846=-2333', '1668659+11997+5816676+117808+2915+1931=7619986', '929689528+430722241+6232587+117808+2915+1931=1366767010', '1366767010+322831=1367089841', '7721402368-7729848320=-8445952', '7721402368-7729963008=-8560640', '7721402368-7738093568=-16691200', '7721402368-7739711488=-18309120', '7721402368-7763193856=-41791488', '7721402368-7757783040=-36380672', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7721402368', '929689528', '430722241', '6232587', '117808', '322831', '2846', '1849', '2484', '7179', '2915', '1931', '4846', '29002', '19340', '10336', '-2333', '-8445952', '12.747', '12.125', '12.001', '9.890', '2026-12-12T07:50:15+02:00', '2026-12-11T07:50:15+02:00', '2026-12-12T07:48:45+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS178-AUDIT.md', 'TMPIMAGE185-AUDIT.md', 'tmp/phase-status144', 'tmp/phase-release155', 'tmp/phase-hangsynth132', 'tmp/phase-health173', 'tmp/phase-assets178', 'tmp/phase-phoneready31', 'tmp/phase-push237', 'tmp/phase-tmpimage186', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets177', 'tmp/phase-hangsynth131', 'tmp/phase-health172', 'tmp/phase-release153', 'tmp/phase-status143', 'tmp/phase-photorec29', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
        try:
            os.remove(seed)
        except FileNotFoundError:
            pass
        try:
            os.rmdir(SCRATCH)
        except OSError:
            pass
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
