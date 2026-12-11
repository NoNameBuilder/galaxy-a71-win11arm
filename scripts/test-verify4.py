#!/usr/bin/env python3
"""VERIFY4 harness (stdlib only): post-DSDTFIX validate+verify rerun.

Asserts live stage-drivers.py sha == 7b45ef9c... (DSDTFIX),
out/driver-manifest.json sha == 6a8325ed... (MANIFEST-AUDIT) and summary
sec07150_subsys_lines == 20, subprocess validate.py rc==1 with sole
iso-present FAIL, subprocess stage-drivers.py --verify vendor/drivers
rc0 PASS 109 (read-only, no restage).
Seed: flipped manifest-sha expectation -> manifest sha assert FAILs
(--seed-only exits 1, full run reports seed PASS).
Scratch tmp/phase-verify4/test recreated per run, removed on exit.
validate.py header (lines 1-88): read-only (reads config/vendor/docs,
prints only, no writes/device/network), so run directly from ROOT
per VERIFY3 method.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-verify4" / "test"
STAGE = ROOT / "scripts" / "stage-drivers.py"
MANIFEST = ROOT / "out" / "driver-manifest.json"
VALIDATE = ROOT / "scripts" / "validate.py"
VENDOR = ROOT / "vendor" / "drivers"
STAGE_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
MANIFEST_SHA = "6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2"
FLIPPED_MANIFEST_SHA = ("0" if MANIFEST_SHA[0] != "0" else "1") + MANIFEST_SHA[1:]
SEED_ONLY = "--seed-only" in sys.argv[1:]
FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def manifest_ok(expected):
    return MANIFEST.is_file() and sha(MANIFEST) == expected


def cleanup():
    shutil.rmtree(WORK, ignore_errors=True)
    try:
        WORK.parent.rmdir()
    except OSError:
        pass


def main():
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    try:
        if SEED_ONLY:
            check("live-manifest-sha-eq-expected",
                  manifest_ok(FLIPPED_MANIFEST_SHA),
                  f"expected={FLIPPED_MANIFEST_SHA[:16]}... live={sha(MANIFEST)[:16]}...")
            print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
            return 1 if FAILS else 0

        stage_sha0 = sha(STAGE)
        manifest_sha0 = sha(MANIFEST)
        check("stage-drivers-sha-eq-expected", stage_sha0 == STAGE_SHA,
              f"{stage_sha0} expected={STAGE_SHA}")
        check("live-manifest-sha-eq-expected", manifest_sha0 == MANIFEST_SHA,
              f"{manifest_sha0} expected={MANIFEST_SHA}")

        m = json.loads(MANIFEST.read_text(encoding="utf-8"))
        sec_field = m.get("summary", {}).get("sec07150_subsys_lines")
        sec_counted = sum(1 for e in m.get("infs", [])
                          for ln in (e.get("subsys_lines") or [])
                          if "SEC07150" in ln)
        check("manifest-sec-field-20", sec_field == 20, f"field={sec_field}")
        check("manifest-sec-counted-20", sec_counted == 20, f"counted={sec_counted}")
        check("manifest-entries-109", len(m.get("infs", [])) == 109,
              f"entries={len(m.get('infs', []))}")

        # validate.py: subprocess, rc==1, sole FAIL token == iso-present.
        r = subprocess.run([sys.executable, str(VALIDATE)],
                           capture_output=True, text=True, cwd=str(ROOT))
        vout = (r.stdout or "") + (r.stderr or "")
        print(vout.rstrip())
        fail_tokens = [ln.split()[1] for ln in vout.splitlines()
                       if ln.startswith("FAIL  ")]
        check("validate-rc1-sole-iso-fail",
              r.returncode == 1 and fail_tokens == ["iso-present"]
              and "FAIL  iso-present" in vout
              and "FAILURES: iso-present" in vout,
              f"rc={r.returncode} fail_tokens={fail_tokens}")
        check("validate-drivers-present-pass-110",
              "PASS  drivers-present" in vout and "110 INFs" in vout
              and "drivers-present" not in fail_tokens,
              f"rc={r.returncode}")

        # stage-drivers --verify: read-only, never restage.
        r = subprocess.run([sys.executable, str(STAGE), "--verify", str(VENDOR)],
                           capture_output=True, text=True, cwd=str(ROOT))
        sout = (r.stdout or "") + (r.stderr or "")
        print(sout.rstrip())
        check("stage-verify-vendor-pass-109",
              r.returncode == 0 and "VERIFY PASS: 109 INFs match" in sout
              and "EXTRA-IGNORED fingertips556a/FingerTipS556A.inf" in sout,
              f"rc={r.returncode}")

        # Seed sub-check: flipped manifest sha expectation must FAIL.
        check("seed-manifest-sha-fails-when-flipped",
              not manifest_ok(FLIPPED_MANIFEST_SHA),
              f"flipped={FLIPPED_MANIFEST_SHA[:16]}... != live (seed detected)")

        check("live-untouched", sha(STAGE) == stage_sha0 == STAGE_SHA
              and sha(MANIFEST) == manifest_sha0 == MANIFEST_SHA,
              f"stage={sha(STAGE)[:16]}... manifest={sha(MANIFEST)[:16]}...")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
