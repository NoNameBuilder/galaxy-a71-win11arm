#!/usr/bin/env python3
"""TMPIMAGE288 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE288-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage288")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7669879', 'NONZERO_TOTAL_BYTES_DU 1366816903', 'ALL_PHASE_DU_TOTAL 1367139734', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '1360411769+6232587=1366644356', '929689528+430722241=1360411769', '1668659+11997+5816676=7497332', '7669879-7619369=50510', '1366816903-1366766393=50510', '1367139734-1367089224=50510', '30-30=0', '6-6=0', '24-24=0', '51469+3270-3517-712=50510', '1668659+11997+5816676+117808+51469+3270=7669879', '929689528+430722241+6232587+117808+51469+3270=1366816903', '1366644356+117808=1366762164', '1366762164+51469=1366813633', '1366813633+3270=1366816903', '1366816903+322831=1367139734', '6454214656-6478135296=-23920640', '6454214656-6454214656=0', '6454214656-6476963840=-22749184', '7.876-7.836=0.040', '9.381-9.340=0.041', '7.880-7.840=0.040', '6454214656', '6478135296', '6476963840', 'DF_FREE_LIVE 6454214656', 'DF_FREE_END 6454214656', '929689528', '430722241', '6232587', '117808', '322831', '51469', '3270', '3517', '712', '57075', '30103', '12692', '-23920640', '-22749184', '50510', '7669879', '1366816903', '1367139734', '7619369', '17.517', '16.894', '16.771', '14.660', '2026-12-12T12:36:27+02:00', '2026-12-11T12:36:27+02:00', '2026-12-12T12:34:02+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '7.836', '9.340', '7.840', '7.876', '9.381', '7.880', '7.900', '9.404', '7.904', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS275-AUDIT.md', 'TMPIMAGE287-AUDIT.md', 'tmp/phase-status208', 'tmp/phase-release250', 'tmp/phase-hangsynth195', 'tmp/phase-health266', 'tmp/phase-assets275', 'tmp/phase-photorec50', 'tmp/phase-push307', 'tmp/phase-tmpimage288', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-hangsynth195', 'tmp/phase-health266', 'tmp/phase-push307', 'tmp/phase-status208', 'tmp/phase-devsess52', 'tmp/phase-health265', 'tmp/phase-push306', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
    print("PASS PHASE_DIRS_EXCL_OWN 30 NONZERO_PHASE_DIRS_LIVE 6 ZERO_PHASE_DIRS_LIVE 24 STALE_CANDIDATE_COUNT 0 1366644356")
    return 0
if __name__ == "__main__":
    sys.exit(main())
