#!/usr/bin/env python3
"""DSDTFIX harness: merged8 in stage-drivers DSDT_CANDIDATES + e2e rc0.

Stdlib only. Scratch tmp/phase-dsdtfix/test recreated per run, removed on exit.
Seed: tmp copy of stage-drivers.py with merged8 candidate token removed ->
candidate assert must FAIL (--seed-only exits 1, full run reports seed PASS).
Full run also subprocess-runs scripts/test-production-e2e.py asserting rc0.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-dsdtfix" / "test"
SCRIPT = ROOT / "scripts" / "stage-drivers.py"
TOKEN = "acpi/merged8/a71-merged8.dsl"
SEED_ONLY = "--seed-only" in sys.argv[1:]
FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def candidate_ok(text):
    m = re.search(r"^DSDT_CANDIDATES\s*=\s*\[(.*)\]\s*$", text, re.M)
    return bool(m) and TOKEN in m.group(1) and (ROOT / TOKEN).is_file()


def main():
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    try:
        if SEED_ONLY:
            seeded = WORK / "stage-drivers-seeded.py"
            seeded.write_text(SCRIPT.read_text().replace(f', "{TOKEN}"', ""))
            ok = candidate_ok(seeded.read_text())
            check("seed-candidate-merged8-present", ok, f"{seeded} token removed")
            print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
            return 1 if FAILS else 0

        text = SCRIPT.read_text()
        check("candidate-merged8-present", candidate_ok(text), TOKEN)
        m = re.search(r"^DSDT_CANDIDATES.*$", text, re.M)
        print(f"LINE  {m.group(0) if m else 'missing'}")

        r = subprocess.run([sys.executable, str(SCRIPT), "--verify", str(ROOT / "vendor" / "drivers")],
                           capture_output=True, text=True, cwd=str(ROOT))
        print((r.stdout or "") + (r.stderr or ""))
        check("stage-drivers-verify-vendor", r.returncode == 0 and "VERIFY PASS" in (r.stdout + r.stderr),
              f"exit={r.returncode}")

        # seed sub-check: strip merged8 token from tmp copy, assert FAILs
        seeded = WORK / "stage-drivers-seeded.py"
        seeded.write_text(text.replace(f', "{TOKEN}"', ""))
        check("seed-candidate-fails-when-token-removed", not candidate_ok(seeded.read_text()),
              "tmp copy without merged8 token (seed detected)")

        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "test-production-e2e.py")],
                           capture_output=True, text=True, cwd=str(ROOT), timeout=1800)
        out = (r.stdout or "") + (r.stderr or "")
        for ln in out.splitlines():
            if ln.startswith(("PASS", "FAIL")) or "ALL PASS" in ln or "FAILURES" in ln:
                print("  | " + ln, flush=True)
        check("test-production-e2e-rc0", r.returncode == 0 and "ALL PASS" in out, f"exit={r.returncode}")

        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            WORK.parent.rmdir()
        except OSError:
            pass


if __name__ == "__main__":
    sys.exit(main())
