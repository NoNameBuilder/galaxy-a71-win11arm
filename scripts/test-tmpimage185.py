#!/usr/bin/env python3
"""TMPIMAGE185 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE185-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage185")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7622319', 'NONZERO_TOTAL_BYTES_DU 1366769343', 'ALL_PHASE_DU_TOTAL 1367092174', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7622319-7679611=-57292', '1366769343-1366826635=-57292', '1367092174-1367149466=-57292', '30-31=-1', '7-7=0', '23-24=-1', '7622319+57292=7679611', '3233+57890+3348=64471', '2846+1849+2484=7179', '-64471+7179=-57292', '1668659+11997+5816676+117808+2846+1849+2484=7622319', '929689528+430722241+6232587+117808+2846+1849+2484=1366769343', '1366769343+322831=1367092174', '7729848320-7729963008=-114688', '7729848320-7738093568=-8245248', '7729848320-7739711488=-9863168', '7729848320-7763193856=-33345536', '7729848320-7757783040=-27934720', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7729848320', '929689528', '430722241', '6232587', '117808', '322831', '3233', '57890', '3348', '64471', '2846', '1849', '2484', '7179', '51092', '29269', '20103', '19202', '-57292', '-114688', '12.722', '12.099', '11.976', '9.865', '2026-12-12T07:48:45+02:00', '2026-12-11T07:48:45+02:00', '2026-12-12T07:46:32+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', '12.730', '14.234', '12.734', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS177-AUDIT.md', 'TMPIMAGE184-AUDIT.md', 'tmp/phase-status143', 'tmp/phase-release154', 'tmp/phase-hangsynth131', 'tmp/phase-health172', 'tmp/phase-assets177', 'tmp/phase-devsess31', 'tmp/phase-push236', 'tmp/phase-tmpimage185', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets176', 'tmp/phase-hangsynth130', 'tmp/phase-health171', 'tmp/phase-release153', 'tmp/phase-photorec29', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 30(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
