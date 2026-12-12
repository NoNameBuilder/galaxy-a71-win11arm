#!/usr/bin/env python3
"""test-photoval1.py — live harness for scripts/validate-photo-intake.py.

Runs validator on: (a) real PHOTO-INTAKE.md (default path), (b) synthetic
complete copy in tmp/, (c) complete copy with ASSERT slot blanked,
(d) nonexistent path, (e) complete copy with SAMPLE-VALUE -> TBD;
plus audit-token match vs real-file verdict. Normal mode cleans tmp/.
--seed flips INTAKE-INCOMPLETE in a tmp audit copy; seeded check must
FAIL rc1, tmp left in place, production audit untouched.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = ROOT / "scripts" / "validate-photo-intake.py"
AUDIT = ROOT / "PHOTOVAL1-AUDIT.md"
TMP = ROOT / "tmp" / "phase-photoval1"


def run_validator(*args):
    p = subprocess.run([sys.executable, str(VALIDATOR), *args],
                       capture_output=True, text=True, timeout=60, cwd=ROOT)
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
    req("rc1" in text, f"{label}: audit quotes rc1")
    req("MISSING: Date/time" in text, f"{label}: audit quotes real missing list")
    return fails


def main():
    seed_mode = "--seed" in sys.argv
    audit_text = AUDIT.read_text(encoding="utf-8")
    if seed_mode:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-PHOTOVAL1-AUDIT.md"
        seed.write_text(audit_text.replace("INTAKE-INCOMPLETE", "INTAKE-FLIPPED"),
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
        blank_assert = complete.replace(
            "Any line with ASSERT: none / verbatim: SAMPLE-VALUE",
            "Any line with ASSERT: none / verbatim: ____")
        (TMP / "blank-assert.md").write_text(blank_assert, encoding="utf-8")
        (TMP / "tbd.md").write_text(complete.replace("SAMPLE-VALUE", "TBD"),
                                     encoding="utf-8")

        rc, out = run_validator()  # (a) real file, default path
        req(rc == 1, f"(a) real PHOTO-INTAKE.md rc={rc} == 1")
        req("INTAKE-INCOMPLETE" in out, "(a) real verdict token INTAKE-INCOMPLETE")
        req(out.count("MISSING:") == 28, f"(a) real missing count {out.count('MISSING:')} == 28")
        req("Traceback" not in out, "(a) no Traceback")

        rc, out = run_validator(str(TMP / "complete.md"))  # (b)
        req(rc == 0, f"(b) synthetic complete rc={rc} == 0")
        req("INTAKE-COMPLETE" in out, "(b) token INTAKE-COMPLETE")
        req("MISSING:" not in out, "(b) no MISSING lines")

        rc, out = run_validator(str(TMP / "blank-assert.md"))  # (c)
        req(rc == 1, f"(c) blank-assert rc={rc} == 1")
        req("MISSING: Any line with ASSERT" in out, "(c) names Any line with ASSERT")
        req(out.count("MISSING:") == 1, f"(c) missing count {out.count('MISSING:')} == 1")

        rc, out = run_validator(str(TMP / "does-not-exist.md"))  # (d)
        req(rc == 2, f"(d) nonexistent rc={rc} == 2")
        req("INTAKE-ERROR" in out, "(d) token INTAKE-ERROR")
        req("Traceback" not in out, "(d) no Traceback")

        rc, out = run_validator(str(TMP / "tbd.md"))  # (e)
        req(rc == 1, f"(e) TBD-values rc={rc} == 1")
        req("MISSING: Date/time" in out, "(e) TBD counts missing (Date/time)")
        req("MISSING: Any line with ASSERT" in out, "(e) TBD counts missing (ASSERT)")

        fails += check_audit(audit_text, "audit")
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    req(not TMP.exists(), "cleanup: tmp/phase-photoval1 absent")
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
