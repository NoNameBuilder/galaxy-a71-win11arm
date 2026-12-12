#!/usr/bin/env python3
"""test-shafix108.py — stdlib harness for SHAFIX108-AUDIT.md.
default validate SHAFIX108-AUDIT.md (SUPERSEDED-BY-CLEANUP-STOP-no-edit verdict,
assets297 repro rc=1 as found in logs/phase-shafix108-repro-assets297.log,
trio currently absent; does NOT rerun/assert PASS for test-assets297.py).
<path> validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERDICT = "SUPERSEDED-BY-CLEANUP-STOP-no-edit"
NEEDLES = [
    VERDICT,
    "Verdict: SUPERSEDED-BY-CLEANUP-STOP-no-edit",
    "GENUINE-FIX: none",
    "scripts/test-assets297.py",
    "ASSETS297-AUDIT.md",
    "HEALTH284-AUDIT.md",
    "2093a462536e7c0b38b2ed21b71738c9fe4962f7",
    "6c13e0a8b84fbf0df949b245a05cc0a40f798135",
    "PASS7 FAIL1 ABSENT4",
    "PASS7/FAIL1/ABSENT4-push322,hangsynth210,release276,tmpimage314",
    "logs/phase-health284-test-assets297.py.log",
    "DF_FREE_LIVE 7901208576",
    "DF_FREE_LIVE 17371922432",
    "DF_FREE 6399148032",
    "IMG_COUNT_LIVE 15",
    "Mu-a71-boot-r09rev.img LIVE_SIZE 1564672",
    "FEEDS_LIVE ['mu_basecore-89034cbb', 'mu_basecore-8f10084c']",
    "tmp/phase-fd10 LIVE isdir=False",
    "tmp/phase-drivers2 LIVE isdir=False",
    "tmp/phase-pack10 LIVE isdir=False",
    "assets297 repro rc=1",
    "rc=1",
    "RESULT FAIL live",
    "ok   seed: flipped token SUPERSEDED-BY-CLEANUP-STOP-no-edit->SUPERSEDED-BY-CLEANUP-STOP-no-ediX rejected",
    "successor/status recheck",
    "logs/phase-shafix108-repro-assets297.log",
    "logs/phase-shafix108-stat.log",
    "logs/phase-shafix108-seed.log",
    "logs/phase-shafix108-test-shafix108.log",
    "logs/phase-shafix108-postcleanup.log",
    "logs/phase-shafix108-cleanup.log",
    "tmp/phase-shafix108/",
    "SHAFIX108-AUDIT.md",
    "scripts/test-shafix108.py",
    "1367084995B",
    "RESULT PASS",
]

REPRO_NEEDLES = [
    "RESULT FAIL live",
    "rc=1",
    "DF_FREE_LIVE 17371922432",
    "IMG_COUNT_LIVE 15",
    "tmp/phase-fd10 LIVE isdir=False",
    "tmp/phase-drivers2 LIVE isdir=False",
    "tmp/phase-pack10 LIVE isdir=False",
]

def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]

def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "SHAFIX108-AUDIT.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    if validate(text.replace(VERDICT, "SUPERSEDED-BY-CLEANUP-STOP-no-ediX")):
        print("ok   seed: flipped token SUPERSEDED-BY-CLEANUP-STOP-no-edit->SUPERSEDED-BY-CLEANUP-STOP-no-ediX rejected")
    else:
        print("FAIL seed: flipped token accepted")
        fails.append("seed")
    # repro rc as found (recorded log, no rerun, no PASS assert for assets297)
    repro = ROOT / "logs/phase-shafix108-repro-assets297.log"
    try:
        rtext = repro.read_text(errors="replace")
        ok = all(n in rtext for n in REPRO_NEEDLES)
    except Exception as e:
        ok = False; rtext = f"unreadable: {e}"
    print(f"{'ok  ' if ok else 'FAIL'} repro assets297 rc=1-as-found RESULT_FAIL_live={ok}")
    if not ok:
        fails.append("repro")
        print(rtext[-1000:])
    absent = all(not (ROOT / d).is_dir() for d in ("tmp/phase-fd10", "tmp/phase-drivers2", "tmp/phase-pack10"))
    print(f"{'ok  ' if absent else 'FAIL'} live trio absent={absent}")
    if not absent:
        fails.append("trio-live")
    print("PASS" if not fails else "FAIL")
    print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
