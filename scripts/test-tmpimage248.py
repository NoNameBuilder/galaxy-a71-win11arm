#!/usr/bin/env python3
"""TMPIMAGE248 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE248-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage248")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7658283', 'NONZERO_TOTAL_BYTES_DU 1366805307', 'ALL_PHASE_DU_TOTAL 1367128138', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7658283-7657313=970', '1366805307-1366804337=970', '1367128138-1367127168=970', '30-29=1', '7-7=0', '23-22=1', '-31620-3286-7267+28119+12701+2323=970', '11997+1668659+28119+117808+5816676+12701+2323=7658283', '430722241+929689528+28119+117808+6232587+12701+2323=1366805307', '1366805307+322831=1367128138', '28119+12701+2323=43143', '31620+3286+7267=42173', '43143-42173=970', '7311863808-7317950464=-6086656', '7311769600-7317786624=-6017024', '7311863808-7317786624=-5922816', '7311769600-7317950464=-6180864', '7311863808', '7317950464', '7311769600', '7317786624', 'DF_FREE_LIVE 7311863808', 'DF_FREE_END 7311769600', '929689528', '430722241', '6232587', '117808', '322831', '28119', '12701', '2323', '31620', '3286', '7267', '43143', '42173', '7657313', '1366804337', '1367127168', '-6086656', '-6017024', '-5922816', '-6180864', '970', '64058', '30323', '9594', '20203', '15.182', '14.559', '14.436', '12.325', '2026-12-12T10:16:21+02:00', '2026-12-11T10:16:21+02:00', '2026-12-12T10:14:08+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.171', '11.675', '10.175', '10.208', '11.712', '10.212', '10.231', '11.735', '10.235', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS238-AUDIT.md', 'TMPIMAGE247-AUDIT.md', 'tmp/phase-status185', 'tmp/phase-release210', 'tmp/phase-hangsynth170', 'tmp/phase-health228', 'tmp/phase-assets238', 'tmp/phase-stockready46', 'tmp/phase-push283', 'tmp/phase-tmpimage248', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
