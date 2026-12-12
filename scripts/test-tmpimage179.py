#!/usr/bin/env python3
"""TMPIMAGE179 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE179-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage179")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7652797', 'NONZERO_TOTAL_BYTES_DU 1366799821', 'ALL_PHASE_DU_TOTAL 1367122652', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7652797-7622013=30784', '1366799821-1366769037=30784', '1367122652-1367091868=30784', '30-30=0', '6-6=0', '24-24=0', '7622013+30784=7652797', '1366769037+30784=1366799821', '1367091868+30784=1367122652', '2601+4272=6873', '2738+34919=37657', '-6873+37657=30784', '1668659+11997+117808+5816676+2738+34919=7652797', '929689528+430722241+117808+6232587+2738+34919=1366799821', '1366799821+322831=1367122652', '7766089728-7765405696=684032', '7766089728-7772409856=-6320128', '7766089728-7776866304=-10776576', '7766089728-7779987456=-13897728', '7766089728-7786213376=-20123648', '7766089728-7791624192=-25534464', '7766089728-7800160256=-34070528', '7766089728-7805325312=-39235584', '7766089728-7810498560=-44408832', '7766089728-7817240576=-51150848', '7766089728-7826722816=-60633088', '7766089728-7827406848=-61317120', '7766089728-7837749248=-71659520', '7766089728-7844392960=-78303232', '7766089728-7852814336=-86724608', '7766089728-7866617856=-100528128', '7766089728-7867883520=-101793792', '7766089728-7790510080=-24420352', '7766089728-7790473216=-24383488', '7766089728-7784042496=-17952768', '7766089728-7783985152=-17895424', '7766089728-7778562048=-12472320', '7766089728-7778308096=-12218368', '7766089728-7774556160=-8466432', '7766089728-7778258944=-12169216', '7766089728', '7765405696', '7772409856', '7776866304', '7779987456', '7786213376', '7791624192', '7800160256', '7805325312', '7810498560', '7817240576', '7826722816', '7827406848', '7837749248', '7844392960', '7852814336', '7866617856', '7867883520', '7790510080', '7790473216', '7784042496', '7783985152', '7778562048', '7778308096', '7774556160', '7778258944', 'DF_FREE_LIVE 7766089728', '929689528', '430722241', '6232587', '117808', '322831', '6873', '37657', '2738', '34919', '2601', '4272', '30784', '684032', '12.528', '11.906', '11.782', '9.671', '2026-12-12T07:37:07+02:00', '2026-12-11T07:37:07+02:00', '2026-12-12T07:35:26+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.825', '14.329', '12.829', '12.853', '14.357', '12.857', '12.877', '14.381', '12.881', '12.907', '14.411', '12.911', '12.931', '14.435', '12.934', '12.956', '14.460', '12.960', '12.984', '14.488', '12.987', '13.021', '14.525', '13.025', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '28521', '19111', '8489', '4179', 'ASSETS171-AUDIT.md', 'TMPIMAGE178-AUDIT.md', 'tmp/phase-status140', 'tmp/phase-release148', 'tmp/phase-hangsynth128', 'tmp/phase-health167', 'tmp/phase-assets171', 'tmp/phase-pitgate27', 'tmp/phase-push231', 'tmp/phase-tmpimage179', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 6(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 "
          "ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
