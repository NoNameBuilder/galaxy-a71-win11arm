#!/usr/bin/env python3
"""TMPIMAGE268 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE268-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage268")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7616011', 'NONZERO_TOTAL_BYTES_DU 1366763035', 'ALL_PHASE_DU_TOTAL 1367085866', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7616011-7615140=871', '1366763035-1366762164=871', '1367085866-1367084995=871', '28-30=-2', '5-4=1', '23-26=-3', '0+871=871', '871-0=871', '1668659+11997+5816676+117808+871=7616011', '430722241+929689528+6232587+117808+871=1366763035', '1366763035+322831=1367085866', '7006502912-7014395904=-7892992', '7006441472-7006502912=-61440', '7006441472-7014395904=-7954432', '7006502912-7014293504=-7790592', '7006441472-7014293504=-7852032', '7006502912', '7014395904', 'DF_FREE_LIVE 7006502912', 'DF_FREE_END 7006441472', '929689528', '430722241', '6232587', '117808', '322831', '871', '7615140', '1366762164', '1367084995', '-7892992', '-61440', '-7954432', '-7790592', '-7852032', '29352', '3264', '18712', '16093', '15.847', '15.224', '15.100', '12.989', '2026-12-12T10:56:14+02:00', '2026-12-11T10:56:14+02:00', '2026-12-12T10:54:42+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.506', '11.011', '9.510', '9.532', '11.036', '9.536', '9.553', '11.057', '9.557', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS255-AUDIT.md', 'TMPIMAGE267-AUDIT.md', 'tmp/phase-status197', 'tmp/phase-release229', 'tmp/phase-hangsynth181', 'tmp/phase-shafix97', 'tmp/phase-assets255', 'tmp/phase-stocksess49', 'tmp/phase-push294', 'tmp/phase-tmpimage268', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 28(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
