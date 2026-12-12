#!/usr/bin/env python3
"""test-fuzzfix36.py — live harness for scripts/validate-photo-intake.py.

Spots: synthetic complete rc0; single-field EOL-deleted rc1 named;
real intake rc1 verdict token (28 MISSING, INTAKE-INCOMPLETE);
audit-token match vs FUZZ36/FUZZFIX36 audits. Normal mode creates
then removes tmp/phase-fuzzfix36/, verifies absent, prints RESULT
PASS. --seed flips INTAKE-INCOMPLETE in a tmp copy of FUZZ36-AUDIT.md;
seeded check must FAIL rc1, tmp left in place, production untouched.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = ROOT / "scripts" / "validate-photo-intake.py"
FUZZ_AUDIT = ROOT / "FUZZ36-AUDIT.md"
FIX_AUDIT = ROOT / "FUZZFIX36-AUDIT.md"
TMP = ROOT / "tmp" / "phase-fuzzfix36"


def run_validator(*args):
    p = subprocess.run([sys.executable, str(VALIDATOR), *args],
                       capture_output=True, text=True, timeout=30, cwd=ROOT)
    return p.returncode, p.stdout + p.stderr


def make_complete(text):
    t = text.replace("yes/no/not-checked", "yes").replace("yes/no", "yes")
    t = t.replace("____", "SAMPLE-VALUE")
    t = t.replace("- [ ] (A)", "- [x] (A)", 1)
    t += "\n- DXE Heap line seen: no\n- Photo file ref: IMG_0001.jpg\n"
    return t


def check_audit(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    req("INTAKE-INCOMPLETE" in text, f"{label}: audit quotes INTAKE-INCOMPLETE")
    req("INTAKE-COMPLETE" in text, f"{label}: audit quotes INTAKE-COMPLETE")
    req("rc1" in text, f"{label}: audit quotes rc1")
    req("MISSING: Date/time" in text, f"{label}: audit quotes MISSING: Date/time")
    req("20261248" in text, f"{label}: audit quotes seed 20261248")
    return fails


def main():
    seed_mode = "--seed" in sys.argv
    fuzz_text = FUZZ_AUDIT.read_text(encoding="utf-8")
    if seed_mode:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-FUZZ36-AUDIT.md"
        seed.write_text(fuzz_text.replace("INTAKE-INCOMPLETE", "INTAKE-FLIPPED"),
                        encoding="utf-8")
        print(f"seed: flipped INTAKE-INCOMPLETE in {seed}")
        fails = check_audit(seed.read_text(encoding="utf-8"), "seed")
        if fails:
            print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
            return 1
        print("RESULT PASS (seed UNEXPECTED)")
        return 0

    TMP.mkdir(parents=True, exist_ok=True)
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    try:
        real = Path(ROOT / "PHOTO-INTAKE.md").read_text(encoding="utf-8")
        complete = make_complete(real)
        (TMP / "complete.md").write_text(complete, encoding="utf-8")
        deleted = complete.replace("- Date/time: SAMPLE-VALUE",
                                   "- Date/time:", 1)
        (TMP / "deleted.md").write_text(deleted, encoding="utf-8")

        rc, out = run_validator(str(TMP / "complete.md"))
        req(rc == 0, f"synthetic complete rc={rc} == 0")
        req("INTAKE-COMPLETE" in out, "synthetic complete token INTAKE-COMPLETE")
        req("Traceback" not in out, "synthetic complete no Traceback")

        rc, out = run_validator(str(TMP / "deleted.md"))
        req(rc == 1, f"single-field-deleted rc={rc} == 1")
        req("MISSING: Date/time" in out, "deleted names Date/time missing")
        req("Traceback" not in out, "deleted no Traceback")

        rc, out = run_validator(str(ROOT / "PHOTO-INTAKE.md"))
        req(rc == 1, f"real intake rc={rc} == 1")
        req("INTAKE-INCOMPLETE" in out, "real verdict token INTAKE-INCOMPLETE")
        req(out.count("MISSING:") == 28, "real verdict 28 MISSING lines")
        req("Traceback" not in out, "real no Traceback")

        fails += check_audit(fuzz_text, "FUZZ36 audit")
        fix_text = FIX_AUDIT.read_text(encoding="utf-8")
        req("20261248" in fix_text, "FUZZFIX36 audit quotes seed 20261248")
        req("INTAKE-ERROR" in fix_text, "FUZZFIX36 audit quotes INTAKE-ERROR")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    req(not TMP.exists(), "cleanup: tmp/phase-fuzzfix36 absent")
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
