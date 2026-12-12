#!/usr/bin/env python3
"""TMPRECLAIM1 tokens: fd10 929689528 / drivers2 430722241 / pack10 6232587
all HOLD now (<24h ACTIVE-UNKNOWN), RECLAIMABLE-GUARD-SPEC after 24h crossing;
total 1366644356, DF_FREE_NOW 8911900672 vs gate 7441920000;
stockxbl-keeper tmp/stockxbl/xbl.elf 4194304 untouched. Stdlib only; no du/walk.
Live DF printed snapshot-only. --seed: flip size token in tmp audit copy
under tmp/phase-tmpreclaim1/ -> FAIL rc1."""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "TMPRECLAIM1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-tmpreclaim1"
GATE = 7441920000
SIZE_TOKEN = "929689528"
SIZE_FLIPPED = "929689529"
CHECKS = 0
FAILS = []

def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok

def verify(audit_text):
    check("fd10 size 929689528 guard token in audit", SIZE_TOKEN in audit_text, f"missing {SIZE_TOKEN!r}")
    check("drivers2 430722241 token in audit", "430722241" in audit_text)
    check("pack10 6232587 token in audit", "6232587" in audit_text)
    check("fd10 path token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-fd10" in audit_text)
    check("drivers2 path token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2" in audit_text)
    check("pack10 path token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-pack10" in audit_text)
    check("total reclaimable 1366644356 token in audit", "1366644356" in audit_text)
    check("arithmetic sum1 token in audit", "929689528+430722241=1360411769" in audit_text)
    check("arithmetic sum2 token in audit", "1360411769+6232587=1366644356" in audit_text)
    check("DF_FREE_NOW 8911900672 token in audit", "DF_FREE_NOW 8911900672" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("margin 1469980672 token in audit", "1469980672" in audit_text)
    check("arithmetic margin token in audit", "8911900672-7441920000=1469980672" in audit_text)
    check("projected DF 10278545028 token in audit", "10278545028" in audit_text)
    check("projected margin 2836625028 token in audit", "2836625028" in audit_text)
    check("arithmetic projected token in audit", "8911900672+1366644356=10278545028" in audit_text)
    check("arithmetic projected margin token in audit", "10278545028-7441920000=2836625028" in audit_text)
    check("age fd10 5.517 token in audit", "5.517" in audit_text)
    check("age drivers2 4.013 token in audit", "4.013" in audit_text)
    check("age pack10 5.513 token in audit", "5.513" in audit_text)
    check("crossing fd10 token in audit", "2026-12-12T20:26:37+02:00" in audit_text)
    check("crossing drivers2 token in audit", "2026-12-12T21:56:52+02:00" in audit_text)
    check("crossing pack10 token in audit", "2026-12-12T20:26:51+02:00" in audit_text)
    check("HOLD verdict token in audit", "HOLD" in audit_text)
    check("RECLAIMABLE-GUARD-SPEC token in audit", "RECLAIMABLE-GUARD-SPEC" in audit_text)
    check("ACTIVE-UNKNOWN token in audit", "ACTIVE-UNKNOWN" in audit_text)
    check("STALE_CANDIDATE_COUNT 0 reconcile token in audit", "STALE_CANDIDATE_COUNT 0" in audit_text)
    check("lane match false token in audit", "match_any=False" in audit_text)
    check("stockxbl-keeper token in audit", "stockxbl-keeper" in audit_text and "tmp/stockxbl/xbl.elf" in audit_text and "4194304" in audit_text and "KEEPER" in audit_text)
    keeper = ROOT / "tmp" / "stockxbl" / "xbl.elf"
    check("stockxbl keeper present live", keeper.is_file())
    check("stockxbl keeper size live 4194304", keeper.is_file() and keeper.stat().st_size == 4194304)
    st = os.statvfs(ROOT)
    free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE} gate_live={'PASS' if free >= GATE else 'FAIL_BELOW_GATE'} (volatile, printed not asserted)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("TMPRECLAIM1-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(SIZE_TOKEN, SIZE_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped size token {SIZE_TOKEN}->{SIZE_FLIPPED} (all occurrences in copy)")
        try:
            verify(seed_path.read_text(errors="replace"))
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
        print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS} seed rc1 expected={bool(FAILS)}")
        return 1 if FAILS else 0
    verify(audit_text)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'} {CHECKS - len(FAILS)}/{CHECKS}")
    return 0 if not FAILS else 1

if __name__ == "__main__":
    sys.exit(main())
