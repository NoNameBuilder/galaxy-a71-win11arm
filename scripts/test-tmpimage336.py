#!/usr/bin/env python3
"""TMPIMAGE336 harness: audit tokens + stockxbl present + trio absent.
Seed: flip size token 90435 in a tmp copy -> FAIL rc1 expected."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "TMPIMAGE336-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-tmpimage336")
SIZE_TOKEN = "90435"
SIZE_FLIPPED = "90436"
TOKENS = ['PHASE_DIRS_EXCL_OWN 6', 'NONZERO_PHASE_DIRS_LIVE 4', 'ZERO_PHASE_DIRS_LIVE 2', 'NONZERO_TOTAL_BYTES_DEPTH2 90435', 'NONZERO_TOTAL_BYTES_DU 604440', 'ALL_PHASE_DU_TOTAL 604440', 'STALE_CANDIDATE_COUNT 0', 'STALE_CANDIDATE_TOTAL_BYTES 0', 'STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0', 'STALE_CANDIDATE_TOTAL_BYTES_DU 0', '90435', '90435-73772=16663', '73772-90435=-16663', '604440-73772=530668', '73772-604440=-530668', '6-6=0', '4-5=-1', '5-4=1', '2-1=1', '1-2=-1', '48679030784-48703234048=-24203264', '48703234048-48679030784=24203264', '48679030784-48678793216=237568', '48678793216-48679030784=-237568', '90435-90435=0', '16663', '-16663', '530668', '-530668', '-24203264', '24203264', '237568', '-237568', 'DF_FREE_LIVE 48679030784', 'DF_FREE_END 48678793216', '48679030784', '48703234048', '48678793216', '2024-02-29T09:57:41+02:00', '2026-12-12T14:38:37+02:00', '2026-12-11T14:38:37+02:00', '2026-12-12T14:38:36+02:00', '2026-12-12T14:37:58+02:00', '2026-12-12T14:37:59+02:00', '2026-12-12T14:38:33+02:00', '2026-12-12T14:38:31+02:00', '2026-12-12T14:38:04+02:00', '2026-12-12T14:36:56+02:00', '2026-12-11T20:10:06+02:00', '73772', '21592', '560229', '46224', '18347', '4272', '514005', '53388', '32265', '21618', '32240', 'TRIO_ABSENT True', 'tmp/phase-fd10 ABSENT', 'tmp/phase-drivers2 ABSENT', 'tmp/phase-pack10 ABSENT', 'tmp/phase-ipa ABSENT', 'tmp/phase-muperfect ABSENT', 'STOCKXBL_PRESENT True', 'STOCKXBL_XBL_ELF_PRESENT True', '4194304', '389', 'tmp/phase-flash-pit.txt', 'TMPIMAGE335-AUDIT.md', 'tmp/phase-status232', 'tmp/phase-release293', 'tmp/phase-hangsynth220', 'tmp/phase-health297', 'tmp/phase-assets315', 'tmp/phase-fuzzfix3', 'tmp/phase-push333', 'tmp/phase-tmpimage336', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'tmp/phase-ipa', 'tmp/phase-muperfect', 'tmp/stockxbl/xbl.elf', 'REPORT ONLY', 'MOOT']
REGEX_TOKENS = [
    r"ZERO_PHASE_DIRS_LIVE %d(?!\d)" % 2,
    r"STALE_CANDIDATE_COUNT %d(?!\d)" % 0,
    r"NONZERO_PHASE_DIRS_LIVE %d(?!\d)" % 4,
    r"PHASE_DIRS_EXCL_OWN %d(?!\d)" % 6,
    r"90435(?!\d)",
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
    print("PASS PHASE_DIRS_EXCL_OWN 6 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 2 STALE_CANDIDATE_COUNT 0 90435 TRIO_ABSENT True")
    return 0
if __name__ == "__main__":
    sys.exit(main())
