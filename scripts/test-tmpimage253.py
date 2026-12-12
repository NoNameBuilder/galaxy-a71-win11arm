#!/usr/bin/env python3
"""TMPIMAGE253 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE253-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage253")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 26', 'NONZERO_TOTAL_BYTES_DEPTH2 7618044', 'NONZERO_TOTAL_BYTES_DU 1366765068', 'ALL_PHASE_DU_TOTAL 1367087899', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7618044-7617969=75', '1366765068-1366764993=75', '1367087899-1367087824=75', '31-30=1', '5-5=0', '26-25=1', '2904-2829=75', '11997+1668659+2904+117808+5816676=7618044', '430722241+929689528+2904+117808+6232587=1366765068', '1366765068+322831=1367087899', '7280447488-7294062592=-13615104', '7280439296-7293861888=-13422592', '7280447488-7293861888=-13414400', '7280439296-7294062592=-13623296', '7280447488-7280439296=8192', '7280447488', '7294062592', '7280439296', '7293861888', 'DF_FREE_LIVE 7280447488', 'DF_FREE_END 7280439296', '929689528', '430722241', '6232587', '117808', '322831', '2904', '2829', '7617969', '1366764993', '1367087824', '75', '-13615104', '-13422592', '-13414400', '-13623296', '8192', '18098', '13241', '4605', '15.337', '14.714', '14.591', '12.480', '2026-12-12T10:25:39+02:00', '2026-12-11T10:25:39+02:00', '2026-12-12T10:23:10+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.016', '11.520', '10.020', '10.057', '11.562', '10.061', '10.081', '11.585', '10.085', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS242-AUDIT.md', 'TMPIMAGE252-AUDIT.md', 'tmp/phase-status188', 'tmp/phase-release215', 'tmp/phase-hangsynth174', 'tmp/phase-health232', 'tmp/phase-assets242', 'tmp/phase-phoneready44', 'tmp/phase-push285', 'tmp/phase-tmpimage253', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-shafix92', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 26(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 26 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
