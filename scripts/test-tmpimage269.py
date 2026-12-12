#!/usr/bin/env python3
"""TMPIMAGE269 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE269-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage269")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7617854', 'NONZERO_TOTAL_BYTES_DU 1366764878', 'ALL_PHASE_DU_TOTAL 1367087709', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7617854-7616011=1843', '1366764878-1366763035=1843', '1367087709-1367085866=1843', '29-28=1', '5-5=0', '24-23=1', '0+1843=1843', '2714-871=1843', '1668659+11997+5816676+117808+2714=7617854', '430722241+929689528+6232587+117808+2714=1366764878', '1366764878+322831=1367087709', '6999175168-7006502912=-7327744', '6999162880-6999175168=-12288', '6999162880-7006502912=-7340032', '6999175168-7006441472=-7266304', '6999162880-7006441472=-7278592', '6999175168', '7006502912', 'DF_FREE_LIVE 6999175168', 'DF_FREE_END 6999162880', '929689528', '430722241', '6232587', '117808', '322831', '2714', '1843', '7616011', '1366763035', '1367085866', '-7327744', '-12288', '-7340032', '-7266304', '-7278592', '60298', '29305', '16970', '19660', '15.876', '15.253', '15.129', '13.019', '2026-12-12T10:57:59+02:00', '2026-12-11T10:57:59+02:00', '2026-12-12T10:56:14+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.477', '10.981', '9.481', '9.506', '11.011', '9.510', '9.532', '11.036', '9.536', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS256-AUDIT.md', 'TMPIMAGE268-AUDIT.md', 'tmp/phase-status197', 'tmp/phase-release230', 'tmp/phase-hangsynth182', 'tmp/phase-health246', 'tmp/phase-assets256', 'tmp/phase-devsess48', 'tmp/phase-push295', 'tmp/phase-tmpimage269', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
