#!/usr/bin/env python3
"""SUITEFIX1 harness: rerun the 5 fixed real-candidate harnesses + guide12 live.

Stdlib only. Each fixed harness must rc0 live (subprocess, cwd=repo root);
guide12 gets a 120s guard and a verdict token (FAST-PASS / LEGIT-SLOW /
HANG / FAIL). Others get 60s guards. Wall can reach ~3min worst case
(uke-port2/dwc3-hunt clone on cold scratch).
--seed: flip the b644 pin token in a scratch copy of SUITEFIX1-AUDIT.md
under tmp/phase-suitefix1/, validate the copy -> must FAIL rc1 (expected).
Scratch self-cleans every exit. Exit 0=PASS 1=FAIL.
"""
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPTS = ROOT / "scripts"
AUDIT = ROOT / "SUITEFIX1-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-suitefix1"

PIN_B644 = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
PIN_STAGE = "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5"
AUDIT_TOKENS = [PIN_B644, "fd-build-windows11.sh", "fv-trim-fix", PIN_STAGE,
                "FETCH_HEAD", "GUIDE12_VERDICT"]
# harness file -> (live-pin token that must be present, token that must be absent)
PIN_CHECKS = {
    "test-muperfect.py": ("fd-build-windows11.sh", "fd-build-windows8.sh"),
    "test-chksum2.py": (PIN_B644, "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1"),
    "test-dwc3-hunt.py": ("a71pkg-fv-trim-fix.patch", '"a71pkg-fv-trim.patch"'),
    "test-hostguide.py": (PIN_STAGE, "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"),
    "test-uke-port2.py": ("FETCH_HEAD", None),
    "test-guide12.py": ("CAND_ROW", None),
}
RUNS = [("test-muperfect.py", 60), ("test-chksum2.py", 60),
        ("test-dwc3-hunt.py", 60), ("test-hostguide.py", 60),
        ("test-uke-port2.py", 60), ("test-guide12.py", 120)]

fails = 0


def check(name, ok, detail=""):
    global fails
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        fails += 1
    return ok


def validate_audit(text):
    return [t for t in AUDIT_TOKENS if t not in text]


def run_harness(name, timeout):
    t0 = time.time()
    try:
        r = subprocess.run([sys.executable, str(SCRIPTS / name)], cwd=ROOT,
                           capture_output=True, text=True, timeout=timeout)
        wall = time.time() - t0
        out = (r.stdout + r.stderr).strip().splitlines()
        tail = out[-1][-100:] if out else ""
        return r.returncode, wall, tail
    except subprocess.TimeoutExpired:
        return None, time.time() - t0, ""


def main(argv):
    if "--seed" in argv:
        try:
            text = AUDIT.read_text(encoding="utf-8")
        except OSError as e:
            print(f"FAIL seed setup: {e}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        try:
            flipped = ("0" if PIN_B644[0] != "0" else "1") + PIN_B644[1:]
            copy = SCRATCH / "SUITEFIX1-AUDIT.seed.md"
            copy.write_text(text.replace(PIN_B644, flipped), encoding="utf-8")
            missing = validate_audit(copy.read_text(encoding="utf-8"))
            untouched = PIN_B644 in AUDIT.read_text(encoding="utf-8")
            print(f"{'PASS' if missing else 'FAIL'} seed: flipped b644 pin token rejected in tmp copy missing={missing}")
            print(f"{'PASS' if untouched else 'FAIL'} seed: production audit untouched")
            detected = bool(missing) and untouched
        finally:
            shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")
        print(f"SEED_EXPECTED_FAIL detected={detected} (rc1 by design)")
        return 1

    for name, (_present, absent) in PIN_CHECKS.items():
        text = (SCRIPTS / name).read_text(encoding="utf-8", errors="ignore")
        present = PIN_CHECKS[name][0]
        check(f"live pin in {name}: {present[:40]}", present in text)
        if absent:
            check(f"stale pin absent in {name}: {absent[:40]}", absent not in text)
    missing = validate_audit(AUDIT.read_text(encoding="utf-8")) if AUDIT.is_file() else ["audit missing"]
    check("SUITEFIX1-AUDIT.md tokens present", not missing, f"missing={missing}")

    for name, timeout in RUNS:
        rc, wall, tail = run_harness(name, timeout)
        if name == "test-guide12.py":
            verdict = ("HANG" if rc is None else "FAIL" if rc != 0
                       else "LEGIT-SLOW" if wall > 30 else "FAST-PASS")
            print(f"GUIDE12_VERDICT={verdict} wall={wall:.1f}s rc={rc}")
            check(f"guide12 live rc0 (verdict {verdict})", rc == 0, tail)
        else:
            check(f"{name} live rc0 wall={wall:.1f}s", rc == 0, f"rc={rc} tail={tail}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={fails}")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
