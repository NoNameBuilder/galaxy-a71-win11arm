#!/usr/bin/env python3
"""TMPIMAGE180 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE180-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage180")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 9', 'ZERO_PHASE_DIRS_LIVE 23', 'NONZERO_TOTAL_BYTES_DEPTH2 7710930', 'NONZERO_TOTAL_BYTES_DU 1366857954', 'ALL_PHASE_DU_TOTAL 1367180785', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7710930-7652797=58133', '1366857954-1366799821=58133', '1367180785-1367122652=58133', '32-30=2', '9-6=3', '23-24=-1', '7652797+58133=7710930', '1366799821+58133=1366857954', '1367122652+58133=1367180785', '3548+2929+2215+28425=37117', '58673-34919=23754', '-2738+37117+23754=58133', '1668659+11997+117808+5816676+3548+58673+2929+2215+28425=7710930', '929689528+430722241+117808+6232587+3548+58673+2929+2215+28425=1366857954', '1366857954+322831=1367180785', '7763193856-7766089728=-2895872', '7763193856-7765405696=-2211840', '7763193856-7772409856=-9216000', '7763193856', '7766089728', '7765405696', '7772409856', '7776866304', '7779987456', '7786213376', '7791624192', '7800160256', '7805325312', '7810498560', '7817240576', '7826722816', '7827406848', '7837749248', '7844392960', '7852814336', '7866617856', '7867883520', 'DF_FREE_LIVE 7763193856', '929689528', '430722241', '6232587', '117808', '322831', '3548', '2929', '2215', '28425', '58673', '37117', '23754', '58133', '-2895872', '12.562', '11.940', '11.816', '9.705', '2026-12-12T07:39:10+02:00', '2026-12-11T07:39:10+02:00', '2026-12-12T07:37:07+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.791', '14.295', '12.795', '12.825', '14.329', '12.829', '12.853', '14.357', '12.857', '12.877', '14.381', '12.881', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '43451', '28038', '19125', '4274', 'ASSETS172-AUDIT.md', 'TMPIMAGE179-AUDIT.md', 'tmp/phase-status140', 'tmp/phase-release149', 'tmp/phase-hangsynth128', 'tmp/phase-health168', 'tmp/phase-assets172', 'tmp/phase-devsess30', 'tmp/phase-push232', 'tmp/phase-tmpimage180', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push233', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 23(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 9(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 9 "
          "ZERO_PHASE_DIRS_LIVE 23 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
