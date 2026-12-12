#!/usr/bin/env python3
"""TMPIMAGE283 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE283-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage283")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7734873', 'NONZERO_TOTAL_BYTES_DU 1366881897', 'ALL_PHASE_DU_TOTAL 1367204728', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7734873-7621831=113042', '1366881897-1366768855=113042', '1367204728-1367091686=113042', '32-27=5', '8-5=3', '24-22=2', '3038+104472+4195=111705', '8028-6691=1337', '111705+1337=113042', '1668659+11997+5816676+117808+8028+104472+4195+3038=7734873', '929689528+430722241+6232587+117808+8028+104472+4195+3038=1366881897', '1366881897+322831=1367204728', '6597664768-6642286592=-44621824', '6597435392-6597664768=-229376', '6597435392-6620573696=-23138304', '8.057-8.016=0.041', '9.561-9.520=0.041', '8.061-8.020=0.041', '6597664768', '6642286592', '6620573696', '6597435392', 'DF_FREE_LIVE 6597664768', 'DF_FREE_END 6597435392', '929689528', '430722241', '6232587', '117808', '322831', '3038', '8028', '104472', '4195', '1337', '111705', '113042', '-44621824', '-229376', '-23138304', '7734873', '1366881897', '1367204728', '7621831', '25443', '57889', '30247', '17746', '21298', '17.337', '16.715', '16.591', '14.480', '2026-12-12T12:25:39+02:00', '2026-12-11T12:25:39+02:00', '2026-12-12T12:23:12+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.016', '9.520', '8.020', '8.057', '9.561', '8.061', '8.088', '9.592', '8.091', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS269-AUDIT.md', 'TMPIMAGE282-AUDIT.md', 'tmp/phase-status205', 'tmp/phase-release245', 'tmp/phase-hangsynth192', 'tmp/phase-health260', 'tmp/phase-assets269', 'tmp/phase-devsess51', 'tmp/phase-push304', 'tmp/phase-tmpimage283', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets270', 'tmp/phase-photorec49', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 8(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 32(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
