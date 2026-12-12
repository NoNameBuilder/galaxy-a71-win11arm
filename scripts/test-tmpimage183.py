#!/usr/bin/env python3
"""TMPIMAGE183 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE183-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage183")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 9', 'ZERO_PHASE_DIRS_LIVE 22', 'NONZERO_TOTAL_BYTES_DEPTH2 7696952', 'NONZERO_TOTAL_BYTES_DU 1366843976', 'ALL_PHASE_DU_TOTAL 1367166807', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7696952-7621472=75480', '1366843976-1366768496=75480', '1367166807-1367091327=75480', '31-29=2', '9-6=3', '22-23=-1', '7696952-75480=7621472', '1366843976-75480=1366768496', '1367166807-75480=1367091327', '3164+3168=6332', '2656+46852+20473+5766+6065=81812', '-6332+81812=75480', '1668659+11997+5816676+117808+2656+46852+20473+5766+6065=7696952', '929689528+430722241+6232587+117808+2656+46852+20473+5766+6065=1366843976', '1366843976+322831=1367166807', '7738093568-7739711488=-1617920', '7738093568-7763193856=-25100288', '7738093568-7766089728=-27996160', '7738093568', '7739711488', '7757783040', '7763193856', '7766089728', '7765405696', '7772409856', '7776866304', '7779987456', '7786213376', '7791624192', '7800160256', '7805325312', '7810498560', '7817240576', '7826722816', '7827406848', '7837749248', '7844392960', '7852814336', '7866617856', '7867883520', 'DF_FREE_LIVE 7738093568', '929689528', '430722241', '6232587', '117808', '322831', '3164', '3168', '6332', '2656', '46852', '20473', '5766', '6065', '81812', '30151', '15150', '75480', '-1617920', '12.657', '12.035', '11.911', '9.800', '2026-12-12T07:44:52+02:00', '2026-12-11T07:44:52+02:00', '2026-12-12T07:42:49+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.696', '14.200', '12.700', '12.730', '14.234', '12.734', '12.758', '14.262', '12.762', '12.791', '14.295', '12.795', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS175-AUDIT.md', 'TMPIMAGE182-AUDIT.md', 'tmp/phase-status142', 'tmp/phase-release152', 'tmp/phase-hangsynth130', 'tmp/phase-health170', 'tmp/phase-assets175', 'tmp/phase-stocksess31', 'tmp/phase-push235', 'tmp/phase-tmpimage183', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-assets174', 'tmp/phase-health169', 'tmp/phase-release151', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 22(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 9(?!\d)",
    r"PHASE_DIRS_EXCL_OWN 31(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 9 "
          "ZERO_PHASE_DIRS_LIVE 22 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0

if __name__ == "__main__":
    sys.exit(main())
