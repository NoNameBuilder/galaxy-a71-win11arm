#!/usr/bin/env python3
"""TMPIMAGE243 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE243-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage243")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 28', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7617943', 'NONZERO_TOTAL_BYTES_DU 1366764967', 'ALL_PHASE_DU_TOTAL 1367087798', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7617943-7644598=-26655', '1366764967-1366791622=-26655', '1367087798-1367114453=-26655', '28-29=-1', '5-5=0', '23-24=-1', '2803-29458=-26655', '11997+1668659+2803+117808+5816676=7617943', '430722241+929689528+2803+117808+6232587=1366764967', '1366764967+322831=1367087798', '7337414656-7350923264=-13508608', '7337394176-7350382592=-12988416', '7337394176-7350923264=-13529088', '7337414656', '7350923264', '7337394176', '7350382592', 'DF_FREE_LIVE 7337414656', 'DF_FREE_END 7337394176', '929689528', '430722241', '6232587', '117808', '322831', '2803', '29458', '7644598', '1366791622', '1367114453', '-13508608', '-12988416', '-13529088', '-26655', '20460', '60001', '9593', '4345', '36118', '15.026', '14.404', '14.280', '12.169', '2026-12-12T10:07:01+02:00', '2026-12-11T10:07:01+02:00', '2026-12-12T10:04:49+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.327', '11.831', '10.331', '10.363', '11.867', '10.367', '10.416', '11.920', '10.420', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS233-AUDIT.md', 'TMPIMAGE242-AUDIT.md', 'tmp/phase-status182', 'tmp/phase-release207', 'tmp/phase-hangsynth167', 'tmp/phase-health223', 'tmp/phase-assets233', 'tmp/phase-stockready45', 'tmp/phase-push279', 'tmp/phase-tmpimage243', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-health222', 'tmp/phase-assets232', 'tmp/phase-release206', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 28 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
