#!/usr/bin/env python3
"""TMPIMAGE187 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE187-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage187")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7621208', 'NONZERO_TOTAL_BYTES_DU 1366768232', 'ALL_PHASE_DU_TOTAL 1367091063', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7621208-7619986=1222', '1366768232-1366767010=1222', '1367091063-1367089841=1222', '29-31=-2', '6-6=0', '23-25=-2', '7621208-1222=7619986', '2915+1931=4846', '2107+3961=6068', '-4846+6068=1222', '1668659+11997+5816676+117808+2107+3961=7621208', '929689528+430722241+6232587+117808+2107+3961=1366768232', '1366768232+322831=1367091063', '7719309312-7721402368=-2093056', '7719309312-7729848320=-10539008', '7719309312-7729963008=-10653696', '7719309312-7738093568=-18784256', '7719309312-7739711488=-20402176', '7719309312-7763193856=-43884544', '7719309312-7757783040=-38473728', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7719309312', '929689528', '430722241', '6232587', '117808', '322831', '2915', '1931', '4846', '2107', '6068', '3961', '29261', '21511', '19017', '10336', '4273', '1222', '-2093056', '12.788', '12.165', '12.041', '9.931', '2026-12-12T07:52:42+02:00', '2026-12-11T07:52:42+02:00', '2026-12-12T07:50:15+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS179-AUDIT.md', 'TMPIMAGE186-AUDIT.md', 'tmp/phase-status145', 'tmp/phase-release156', 'tmp/phase-hangsynth132', 'tmp/phase-health173', 'tmp/phase-assets179', 'tmp/phase-phoneready31', 'tmp/phase-push237', 'tmp/phase-tmpimage187', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets178', 'tmp/phase-hangsynth133', 'tmp/phase-status144', 'tmp/phase-release155', 'tmp/phase-status143', 'tmp/phase-photorec29', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
