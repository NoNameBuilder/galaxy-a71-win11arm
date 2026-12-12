#!/usr/bin/env python3
"""TMPIMAGE182 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE182-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage182")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 29', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7621472', 'NONZERO_TOTAL_BYTES_DU 1366768496', 'ALL_PHASE_DU_TOTAL 1367091327', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7621472-7628416=-6944', '1366768496-1366775440=-6944', '1367091327-1367098271=-6944', '29-33=-4', '6-6=0', '23-27=-4', '7621472+6944=7628416', '1366768496+6944=1366775440', '1367091327+6944=1367098271', '3088+10188=13276', '3164+3168=6332', '-13276+6332=-6944', '1668659+11997+5816676+117808+3164+3168=7621472', '929689528+430722241+6232587+117808+3164+3168=1366768496', '1366768496+322831=1367091327', '7739711488-7757783040=-18071552', '7739711488-7763193856=-23482368', '7739711488-7766089728=-26378240', '7739711488', '7757783040', '7763193856', '7766089728', '7765405696', '7772409856', '7776866304', '7779987456', '7786213376', '7791624192', '7800160256', '7805325312', '7810498560', '7817240576', '7826722816', '7827406848', '7837749248', '7844392960', '7852814336', '7866617856', '7867883520', 'DF_FREE_LIVE 7739711488', '929689528', '430722241', '6232587', '117808', '322831', '3088', '10188', '13276', '3164', '3168', '6332', '19570', '51140', '27663', '11161', '4386', '-6944', '-18071552', '12.623', '12.001', '11.877', '9.766', '2026-12-12T07:42:49+02:00', '2026-12-11T07:42:49+02:00', '2026-12-12T07:41:09+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.730', '14.234', '12.734', '12.758', '14.262', '12.762', '12.791', '14.295', '12.795', '12.825', '14.329', '12.829', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS174-AUDIT.md', 'TMPIMAGE181-AUDIT.md', 'tmp/phase-status141', 'tmp/phase-release150', 'tmp/phase-hangsynth129', 'tmp/phase-health169', 'tmp/phase-assets174', 'tmp/phase-stockready33', 'tmp/phase-push233', 'tmp/phase-tmpimage182', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-release151', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 29 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
