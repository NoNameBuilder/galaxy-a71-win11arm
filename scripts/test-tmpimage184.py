#!/usr/bin/env python3
"""TMPIMAGE184 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE184-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage184")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7679611', 'NONZERO_TOTAL_BYTES_DU 1366826635', 'ALL_PHASE_DU_TOTAL 1367149466', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7679611-7696952=-17341', '1366826635-1366843976=-17341', '1367149466-1367166807=-17341', '31-31=0', '7-9=-2', '24-22=2', '7679611+17341=7696952', '2656+20473+5766+6065=34960', '3233+3348=6581', '57890-46852=11038', '-34960+6581+11038=-17341', '1668659+11997+5816676+117808+3233+57890+3348=7679611', '929689528+430722241+6232587+117808+3233+57890+3348=1366826635', '1366826635+322831=1367149466', '7729963008-7738093568=-8130560', '7729963008-7739711488=-9748480', '7729963008-7763193856=-33230848', '7729963008-7757783040=-27820032', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', '7766089728', '7765405696', 'DF_FREE_LIVE 7729963008', '929689528', '430722241', '6232587', '117808', '322831', '2656', '20473', '5766', '6065', '34960', '3233', '3348', '6581', '46852', '57890', '11038', '29620', '18982', '8743', '-17341', '-8130560', '12.685', '12.063', '11.939', '9.828', '2026-12-12T07:46:32+02:00', '2026-12-11T07:46:32+02:00', '2026-12-12T07:44:52+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', '12.730', '14.234', '12.734', '12.758', '14.262', '12.762', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS176-AUDIT.md', 'TMPIMAGE183-AUDIT.md', 'tmp/phase-status143', 'tmp/phase-release153', 'tmp/phase-hangsynth130', 'tmp/phase-health171', 'tmp/phase-assets176', 'tmp/phase-pitgate28', 'tmp/phase-push235', 'tmp/phase-tmpimage184', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets175', 'tmp/phase-health170', 'tmp/phase-release152', 'tmp/phase-status142', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
