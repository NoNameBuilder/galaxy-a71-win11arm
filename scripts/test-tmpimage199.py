#!/usr/bin/env python3
"""TMPIMAGE199 harness: audit tokens + stockxbl/xbl.elf present assert.
Seed: flip size token 1366644356 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE199-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage199")
SIZE_TOKEN = "1366644356"
SIZE_FLIPPED = "1366644357"
TOKENS = ['PHASE_DIRS_EXCL_OWN 30', 'NONZERO_PHASE_DIRS_LIVE 6', 'ZERO_PHASE_DIRS_LIVE 24', 'NONZERO_TOTAL_BYTES_DEPTH2 7625515', 'NONZERO_TOTAL_BYTES_DU 1366772539', 'ALL_PHASE_DU_TOTAL 1367095370', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '1366644356', '929689528+430722241=1360411769', '1360411769+6232587=1366644356', '1668659+11997+5816676=7497332', '7625515-7628005=-2490', '1366772539-1366775029=-2490', '1367095370-1367097860=-2490', '30-31=-1', '6-7=-1', '24-24=0', '7628005-2490=7625515', '3687+6688=10375', '2855+4123+5887=12865', '10375-12865=-2490', '11997+1668659+117808+5816676+3687+6688=7625515', '430722241+929689528+117808+6232587+3687+6688=1366772539', '1366772539+322831=1367095370', '7632617472-7644282880=-11665408', '7632617472-7643394048=-10776576', '7632617472-7655653376=-23035904', '7632617472-7659597824=-26980352', '7632617472-7668420608=-35803136', '7632617472-7670980608=-38363136', '7632617472-7678676992=-46059520', '7632617472-7659601920=-26984448', '7632617472-7688757248=-56139776', '7632617472-7702106112=-69488640', '7632617472-7712190464=-79572992', '7632617472-7719309312=-86691840', '7632617472-7721402368=-88784896', '7632617472-7729848320=-97230848', '7632617472-7729963008=-97345536', '7632617472-7738093568=-105476096', '7632617472-7739711488=-107094016', '7632617472-7757783040=-125165568', '7632617472-7763193856=-130576384', '7632617472', '7644282880', '7643394048', '7655653376', '7659597824', '7668420608', '7670980608', '7678676992', '7659601920', '7688757248', '7702106112', '7712190464', '7719309312', '7721402368', '7729848320', '7729963008', '7738093568', '7739711488', '7757783040', '7763193856', 'DF_FREE_LIVE 7632617472', '929689528', '430722241', '6232587', '117808', '322831', '3687', '6688', '10375', '12865', '-2490', '-11665408', '30748', '22523', '12253', '4323', '13.194', '12.572', '12.448', '10.337', '2026-12-12T08:17:04+02:00', '2026-12-11T08:17:04+02:00', '2026-12-12T08:15:36+02:00', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T20:26:13+02:00', '12.159', '13.663', '12.163', '12.183', '13.688', '12.187', '12.212', '13.716', '12.216', '12.245', '13.749', '12.249', '12.282', '13.786', '12.286', '12.323', '13.827', '12.327', '12.354', '13.858', '12.358', '12.405', '13.909', '12.409', '12.441', '13.945', '12.445', '12.464', '13.969', '12.468', '12.499', '14.003', '12.502', '12.540', '14.044', '12.544', '12.565', '14.069', '12.569', '12.606', '14.110', '12.610', '12.631', '14.135', '12.635', '12.668', '14.172', '12.672', '12.696', '14.200', '12.700', 'HOLD-not-stale', 'STALE-SPEC', 'RECLAIMABLE-GUARD-SPEC', 'reclaim-after-crossings+G1..G6', 'G1', 'G6', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', 'ASSETS192-AUDIT.md', 'TMPIMAGE198-AUDIT.md', 'tmp/phase-status154', 'tmp/phase-release168', 'tmp/phase-hangsynth141', 'tmp/phase-health186', 'tmp/phase-assets192', 'tmp/phase-photorec32', 'tmp/phase-push246', 'tmp/phase-tmpimage199', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-release169', 'tmp/phase-assets191', 'tmp/phase-devsess34', 'tmp/phase-status153', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY']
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
        # ponytail: seed self-clean must not delete census scratch contents needed later; rmdir only if empty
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
