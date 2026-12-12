#!/usr/bin/env python3
"""TMPIMAGE278 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE278-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage278")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7671742', 'NONZERO_TOTAL_BYTES_DU 1366818766', 'ALL_PHASE_DU_TOTAL 1367141597', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7671742-7629528=42214', '1366818766-1366776552=42214', '1367141597-1367099383=42214', '29-31=-2', '7-7=0', '22-24=-2', '49811+40+6751-3169-1601-9618=42214', '1668659+11997+5816676+117808+6751+49811+40=7671742', '929689528+430722241+6232587+117808+6751+49811+40=1366818766', '1366818766+322831=1367141597', '1366644356+117808=1366762164', '1366762164+6751=1366768915', '1366768915+49811=1366818726', '1366818726+40=1366818766', '6793539584-6476521472=317018112', '6793519104-6793539584=-20480', '6793539584-6443270144=350269440', '8.232-8.199=0.033', '9.736-9.703=0.033', '8.236-8.202=0.034', '6793539584', '6476521472', '6443270144', '6793519104', 'DF_FREE_LIVE 6793539584', 'DF_FREE_END 6793519104', '929689528', '430722241', '6232587', '117808', '322831', '49811', '3169', '1601', '9618', '6751', '42214', '317018112', '-20480', '350269440', '7629528', '1366776552', '1367099383', '30175', '15427', '23447', '16710', '4710', '17.154', '16.532', '16.408', '14.297', '2026-12-12T12:14:42+02:00', '2026-12-11T12:14:42+02:00', '2026-12-12T12:12:43+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.199', '9.703', '8.202', '8.232', '9.736', '8.236', '8.254', '9.758', '8.258', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS264-AUDIT.md', 'TMPIMAGE277-AUDIT.md', 'tmp/phase-status202', 'tmp/phase-release239', 'tmp/phase-hangsynth187', 'tmp/phase-health255', 'tmp/phase-assets264', 'tmp/phase-stocksess51', 'tmp/phase-push300', 'tmp/phase-tmpimage278', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth188', 'tmp/phase-pitgate47', 'tmp/phase-assets263', 'tmp/phase-status201', 'tmp/phase-health254', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
        if fails:
            print(f"SEED_EXPECTED_FAIL fails={fails}")
            return 1
        print("SEED_UNEXPECTED_PASS")
        return 0
    fails = check(AUDIT) + live_fails()
    if fails:
        print(f"FAIL fails={fails}")
        return 1
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
