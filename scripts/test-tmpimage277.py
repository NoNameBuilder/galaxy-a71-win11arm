#!/usr/bin/env python3
"""TMPIMAGE277 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE277-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage277")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 31', 'NONZERO_PHASE_DIRS_LIVE 7', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7629528', 'NONZERO_TOTAL_BYTES_DU 1366776552', 'ALL_PHASE_DU_TOTAL 1367099383', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7629528-7626948=2580', '1366776552-1366773972=2580', '1367099383-1367096803=2580', '31-29=2', '7-6=1', '24-23=1', '3169+1601-2190=2580', '1668659+11997+5816676+117808+9618+3169+1601=7629528', '430722241+929689528+6232587+117808+9618+3169+1601=1366776552', '1366776552+322831=1367099383', '1366644356+117808=1366762164', '1366762164+9618=1366771782', '1366771782+3169=1366774951', '1366774951+1601=1366776552', '6476521472-6495203328=-18681856', '6443270144-6476521472=-33251328', '6476521472-6495088640=-18567168', '8.254-8.232=0.022', '9.758-9.736=0.022', '8.258-8.236=0.022', '6476521472', '6495203328', '6495088640', '6443270144', 'DF_FREE_LIVE 6476521472', 'DF_FREE_END 6443270144', '929689528', '430722241', '6232587', '117808', '322831', '3169', '1601', '2190', '9618', '2580', '-18681856', '-33251328', '-18567168', '7626948', '1366773972', '1367096803', '60023', '30060', '22495', '11029', '17.121', '16.499', '16.375', '14.264', '2026-12-12T12:12:43+02:00', '2026-12-11T12:12:43+02:00', '2026-12-12T12:11:24+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '8.232', '9.736', '8.236', '8.254', '9.758', '8.258', '8.292', '9.796', '8.296', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS263-AUDIT.md', 'TMPIMAGE276-AUDIT.md', 'tmp/phase-status201', 'tmp/phase-release238', 'tmp/phase-hangsynth187', 'tmp/phase-health254', 'tmp/phase-assets263', 'tmp/phase-phoneready49', 'tmp/phase-push300', 'tmp/phase-tmpimage277', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-push299', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE 24(?!\d)",
    r"STALE_CANDIDATE_COUNT 0(?!\d)",
    r"NONZERO_PHASE_DIRS_LIVE 7(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 31 NONZERO_PHASE_DIRS_LIVE 7 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
