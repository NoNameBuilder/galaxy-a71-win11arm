#!/usr/bin/env python3
"""DISKGROWTH1 tokens: ASSETS10 DF 8556138496 drop -377024512 vs ASSETS9
8933163008 (transient, rebounded +358154240 to probe 8914292736), gate
7441920000 margin 1114218496, tmp/logs/out/vendor unchanged census,
reclaim paths. Stdlib only; no du/walk. Live DF printed snapshot-only.
--seed: flip df token in tmp audit copy under tmp/phase-diskgrowth1/ -> FAIL rc1.
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "DISKGROWTH1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-diskgrowth1"
GATE = 7441920000
DF_TOKEN = "DF_FREE 8556138496"
DF_FLIPPED = "DF_FREE 8556138497"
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
    check("df token as found in audit", DF_TOKEN in audit_text, f"missing {DF_TOKEN!r}")
    check("drop 377024512 token in audit", "377024512" in audit_text)
    check("arithmetic drop token in audit", "8933163008-8556138496=377024512" in audit_text)
    check("ASSETS9 baseline 8933163008 token in audit", "8933163008" in audit_text)
    check("ASSETS8 baseline 8948649984 token in audit", "8948649984" in audit_text)
    check("delta 8to9 -15486976 token in audit", "-15486976" in audit_text)
    check("gate 7441920000 token in audit", "7441920000" in audit_text)
    check("gate margin 1114218496 token in audit", "1114218496" in audit_text)
    check("arithmetic gate token in audit", "8556138496-7441920000=1114218496" in audit_text)
    check("STATUS16 8564023296 token in audit", "8564023296" in audit_text)
    check("probe DF 8914292736 token in audit", "8914292736" in audit_text)
    check("rebound 358154240 token in audit", "358154240" in audit_text)
    check("arithmetic rebound token in audit", "8914292736-8556138496=358154240" in audit_text)
    check("residual 18870272 token in audit", "18870272" in audit_text)
    check("probe margin 1472372736 token in audit", "1472372736" in audit_text)
    check("TMPIMAGE7 tmp du 1366803134 token in audit", "1366803134" in audit_text)
    check("TMPIMAGE7 stale-0 token in audit", "STALE_CANDIDATE_COUNT 0" in audit_text)
    check("tmp now du 1371323827 token in audit", "1371323827" in audit_text)
    check("tmp delta 4520693 token in audit", "4520693" in audit_text)
    check("arithmetic tmp delta token in audit", "1371323827-1366803134=4520693" in audit_text)
    check("logs du 34384318 token in audit", "34384318" in audit_text)
    check("logs count 4549 token in audit", "4549" in audit_text)
    check("logs window 334856 token in audit", "334856" in audit_text)
    check("out du 2537876209 token in audit", "2537876209" in audit_text)
    check("vendor du 308843209 token in audit", "308843209" in audit_text)
    check("fd10 929689528 token in audit", "929689528" in audit_text)
    check("drivers2 430722241 token in audit", "430722241" in audit_text)
    check("pack10 6232587 token in audit", "6232587" in audit_text)
    check("winpe 1677721600 token in audit", "1677721600" in audit_text)
    check("winpe path token in audit", "/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img" in audit_text)
    check("fd10 path token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-fd10" in audit_text)
    check("drivers2 path token in audit", "/home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2" in audit_text)
    check("projection 2-repeat 7801089472 token in audit", "7801089472" in audit_text)
    check("projection 3-repeat breach 7425064960 token in audit", "7425064960" in audit_text)
    check("projection breach -16855040 token in audit", "-16855040" in audit_text)
    check("projection now 3-repeat 7783219200 token in audit", "7783219200" in audit_text)
    check("projection now 4-repeat 7406194688 token in audit", "7406194688" in audit_text)
    check("stockxbl keeper exclusion token in audit", "stockxbl" in audit_text and "4194304" in audit_text)
    check("transient verdict token in audit", "TRANSIENT" in audit_text)
    # live: keeper present; DF printed snapshot-only (volatile, not asserted)
    keeper = ROOT / "tmp" / "stockxbl" / "xbl.elf"
    check("stockxbl keeper present live", keeper.is_file())
    st = os.statvfs(ROOT)
    free = st.f_bavail * st.f_frsize
    print(f"DF_FREE_LIVE {free} gate={GATE} gate_live={'PASS' if free >= GATE else 'FAIL_BELOW_GATE'} (volatile, printed not asserted)")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    audit_text = AUDIT.read_text(errors="replace") if AUDIT.is_file() else ""
    check("DISKGROWTH1-AUDIT.md present", AUDIT.is_file())
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-audit.md"
        seed_path.write_text(audit_text.replace(DF_TOKEN, DF_FLIPPED))
        print(f"SEED audit copy={seed_path} flipped df token {DF_TOKEN}->{DF_FLIPPED} (all occurrences in copy)")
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
