#!/usr/bin/env python3
"""TMPIMAGE330 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 24180057 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE330-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage330")
SIZE_TOKEN = "24180057"
SIZE_FLIPPED = "24180058"
TOKENS = ['PHASE_DIRS_EXCL_OWN 4', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 0', 'NONZERO_TOTAL_BYTES_DEPTH2 24180057', 'NONZERO_TOTAL_BYTES_DU 24651810', 'ALL_PHASE_DU_TOTAL 24651810', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '24180057', '24180057-24226881=-46824', '24226881-24180057=46824', '24651810-24728063=-76253', '24728063-24651810=76253', '4-4=0', '0-0=0', '48885100544-48947052544=-61952000', '48947052544-48885100544=61952000', '48885067776-48885100544=-32768', '48885100544-48885067776=32768', '48885067776-48947052544=-61984768', '48885100544-48946921472=-61820928', '48946921472-48885100544=61820928', '48885100544-6454370304=42430730240', '24619298-24147545=471753', '24619298-24646510=-27212', '24147545-24145328=2217', '24226881', '-46824', '46824', '-76253', '76253', '471753', '-27212', '2217', '48885100544', '48947052544', '6454370304', '-61952000', '61952000', '42430730240', '48885067776', '48946921472', '-32768', '32768', '-61984768', '-61820928', 'DF_FREE_LIVE 48885100544', 'DF_FREE_END 48885067776', '2024-02-29T09:57:41+02:00', '2026-12-12T14:27:40+02:00', '2026-12-11T14:27:40+02:00', '2026-12-12T14:27:09+02:00', '2026-12-12T14:27:19+02:00', '2026-12-12T14:27:41+02:00', '2026-12-12T14:26:54+02:00', '2026-12-12T14:26:55+02:00', '2026-12-12T14:25:06+02:00', '2026-12-11T20:10:06+02:00', '28528', '24619298', '24147545', '739', '3245', '55609', '31447', '97787', '8200', '5085', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE329-AUDIT.md', 'tmp/phase-status230', 'tmp/phase-release289', 'tmp/phase-hangsynth217', 'tmp/phase-health295', 'tmp/phase-assets310', 'tmp/phase-fuzzfix2', 'tmp/phase-push330', 'tmp/phase-tmpimage330', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 0,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 4,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 4,
    r"24180057(?!\d)",
    r"TRIO_ABSENT True(?!\d)",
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
    for n in ["phase-fd10", "phase-drivers2", "phase-pack10"]:
        if os.path.exists(os.path.join(ROOT, "tmp", n)):
            fails.append(f"tmp/{n} unexpectedly present (TRIO_ABSENT)")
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
    print("PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 24180057 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
