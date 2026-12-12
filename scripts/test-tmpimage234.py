#!/usr/bin/env python3
"""TMPIMAGE234 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE234-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage234")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 32', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 25', 'NONZERO_TOTAL_BYTES_DEPTH2 7627270', 'NONZERO_TOTAL_BYTES_DU 1366774294', 'ALL_PHASE_DU_TOTAL 1367097125', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7627270-7650033=-22763', '1366774294-1366797057=-22763', '1367097125-1367119888=-22763', '32-31=1', '7-6=1', '25-25=0', '29181+5712=34893', '2887+3622+5621=12130', '34893-12130=22763', '12130-34893=-22763', '11997+1668659+117808+5816676+2887+3622+5621=7627270', '430722241+929689528+117808+6232587+2887+3622+5621=1366774294', '1366774294+322831=1367097125', '7401811968-7402692608=-880640', '7401615360-7401811968=-196608', '7401963520-7401811968=151552', '7397318656-7401615360=-4296704', '7401811968-7413473280=-11651312', '7401811968', '7402692608', '7401615360', '7397318656', 'DF_FREE_LIVE 7401811968', 'DF_FREE_END 7401615360', '929689528', '430722241', '6232587', '117808', '322831', '2887', '3622', '5621', '34893', '12130', '22763', '21385', '31046', '29241', '11598', '22617', '-880640', '-196608', '151552', '-4296704', '-11651312', '14.679', '14.056', '13.932', '11.821', '2026-12-12T09:46:09+02:00', '2026-12-11T09:46:09+02:00', '2026-12-12T09:44:36+02:00', '2026-12-12T09:46:23+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '10.674', '12.180', '10.678', '10.700', '12.204', '10.704', '10.670', '12.175', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS221-AUDIT.md', 'TMPIMAGE233-AUDIT.md', 'tmp/phase-status178', 'tmp/phase-release198', 'tmp/phase-hangsynth161', 'tmp/phase-health213', 'tmp/phase-assets221', 'tmp/phase-stockready43', 'tmp/phase-push273', 'tmp/phase-tmpimage234', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 25(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 32 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 25 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
