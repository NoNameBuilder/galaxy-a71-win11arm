#!/usr/bin/env python3
"""TMPIMAGE297 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE297-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage297")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 8', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7653580', 'NONZERO_TOTAL_BYTES_DU 1366800604', 'ALL_PHASE_DU_TOTAL 1367123435', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '7653580-7621887=31693', '1366800604-1366768911=31693', '1367123435-1367091742=31693', '31-32=-1', '8-7=1', '23-25=-2', '2778+11997+1668659+26960+117808+5816676+1031+7671=7653580', '2778+430722241+929689528+26960+117808+6232587+1031+7671=1366800604', '1366800604+322831=1367123435', '1366644356+2778+26960+117808+1031+7671=1366800604', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '6560817152-6587600896=-26783744', '6560813056-6560817152=-4096', '6560813056-6587600896=-26787840', '7.609-7.578=0.031', '9.113-9.083=0.030', '7.613-7.582=0.031', '2778+1031+7671=11480', '2930+1780=4710', '11480-4710=6770', '26960-2037=24923', '6770+24923=31693', '7621887-4710+11480+24923=7653580', '1366768911-4710+11480+24923=1366800604', '1367091742-4710+11480+24923=1367123435', '6560817152', '6587600896', 'DF_FREE_LIVE 6560817152', 'DF_FREE_END 6560813056', '6560813056', '929689528', '430722241', '6232587', '117808', '322831', '2778', '26960', '1031', '7671', '11480', '4710', '24923', '2037', '2930', '1780', '2024-02-29T09:57:41+02:00', '7.578', '9.083', '7.582', '7.609', '9.113', '7.613', '7.636', '9.140', '7.640', '2026-12-12T12:51:54+02:00', '2026-12-11T12:51:54+02:00', '2026-12-12T12:50:04+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS282-AUDIT.md', 'TMPIMAGE296-AUDIT.md', 'tmp/phase-status213', 'tmp/phase-release258', 'tmp/phase-hangsynth199', 'tmp/phase-health271', 'tmp/phase-assets282', 'tmp/phase-stocksess55', 'tmp/phase-push311', 'tmp/phase-tmpimage297', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push312', 'tmp/phase-pitgate51', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', '17.774', '17.152', '17.028', '14.917', '30155', '17762', '4669']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 23,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 8,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 31,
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 8 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
