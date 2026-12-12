#!/usr/bin/env python3
"""TMPIMAGE256 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE256-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage256")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 5', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7617916', 'NONZERO_TOTAL_BYTES_DU 1366764940', 'ALL_PHASE_DU_TOTAL 1367087771', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7617916-7709868=-91952', '1366764940-1366856892=-91952', '1367087771-1367179723=-91952', '30-31=-1', '5-8=-3', '25-23=2', '59561+30747+667+3753=94728', '59561+30747+667+3753-2776=91952', '2776-94728=-91952', '11997+1668659+117808+5816676+2776=7617916', '430722241+929689528+117808+6232587+2776=1366764940', '1366764940+322831=1367087771', '7262777344-7265751040=-2973696', '7262367744-7265091584=-2723840', '7262777344-7265091584=-2314240', '7262367744-7265751040=-3383296', '7262777344-7262367744=409600', '7262777344', '7265751040', '7262367744', '7265091584', 'DF_FREE_LIVE 7262777344', 'DF_FREE_END 7262367744', '929689528', '430722241', '6232587', '117808', '322831', '2776', '59561', '30747', '667', '3753', '7709868', '1366856892', '1367179723', '94728', '-91952', '-2973696', '-2723840', '-2314240', '-3383296', '409600', '29829', '14180', '39689', '15.445', '14.823', '14.699', '12.588', '2026-12-12T10:32:08+02:00', '2026-12-11T10:32:08+02:00', '2026-12-12T10:30:09+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '9.908', '11.412', '9.912', '9.941', '11.445', '9.945', '9.971', '11.475', '9.974', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS244-AUDIT.md', 'TMPIMAGE255-AUDIT.md', 'tmp/phase-status190', 'tmp/phase-release217', 'tmp/phase-hangsynth176', 'tmp/phase-health235', 'tmp/phase-assets244', 'tmp/phase-photorec43', 'tmp/phase-push288', 'tmp/phase-tmpimage256', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 5(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 5 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
