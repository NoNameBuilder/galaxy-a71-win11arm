#!/usr/bin/env python3
"""Self-test for scripts/check-acpi.py (validator v2, PDC-aware). Stdlib only.

Runs checker via subprocess on:
  (a) acpi/a71.dsl        — USB0 pdc-irq lines PASS (518/520/521), no FAIL pdc-irq;
                            exit 1 from pre-existing v1 FAILs (iasl 3141 gate).
  (b) seeded mutant DSL   — 0x206 (518) -> 0x207 (519) in tmp/phase-check2/;
                            must FAIL pdc-irq (expected 518 absent), exit 1.
  (c) seeded duplicate DSL — Device(GIO0) block duplicated; must FAIL duplicate
                            (v1 regression), exit 1.
Seeded files live under tmp/phase-check2/work and are removed on exit.
Exit 0 = all pass, 1 = any fail.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKER = ROOT / "scripts" / "check-acpi.py"
WORK = ROOT / "tmp" / "phase-check2" / "work"
results = []


def emit(ok, label, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


def run_checker(dsl):
    r = subprocess.run([sys.executable, str(CHECKER), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    return r.returncode, r.stdout + r.stderr


def device_block(text, name):
    """Offset span (start,end) of Device(name){...} by brace matching."""
    m = re.search(rf"\bDevice\s*\(\s*{name}\s*\)", text)
    if not m:
        return None
    i = text.find("{", m.end())
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return m.start(), j + 1
    return None


def main():
    base = ROOT / "acpi" / "a71.dsl"
    for p in (base, CHECKER):
        if not p.exists():
            emit(False, "input", f"missing {p}")
    if not all(results):
        print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
        print("RESULT FAIL")
        return 1

    try:
        # (a) real DSL: PDC numbers PASS
        rc, out = run_checker(base)
        for n in (518, 520, 521):
            emit(re.search(rf"^PASS pdc-irq .*ACPI-{n}\b", out, re.M) is not None,
                 f"a-pdc-pass-{n}", f"checker exit={rc}")
        emit(not re.search(r"^FAIL pdc-irq", out, re.M), "a-no-fail-pdc-irq",
             "no FAIL pdc-irq lines")
        emit(rc == 1, "a-exit-1",
             "exit 1 expected: pre-existing v1 iasl FAIL (3141), PDC section itself passes")

        # (b) mutant: 518 -> 519 must FAIL pdc-irq
        WORK.mkdir(parents=True, exist_ok=True)
        text = base.read_text(errors="ignore")
        emit(text.count("{ 0x206 }") == 1, "b-seed-count",
             f"'{{ 0x206 }}' occurrences={text.count('{ 0x206 }')}")
        mutant = WORK / "mutant-519.dsl"
        mutant.write_text(text.replace("{ 0x206 }", "{ 0x207 }"))
        rc, out = run_checker(mutant)
        emit(re.search(r"^FAIL pdc-irq .*expected ACPI-518\b", out, re.M) is not None,
             "b-fail-pdc-518", f"checker exit={rc}")
        emit(re.search(r"^PASS pdc-irq .*ACPI-518\b", out, re.M) is None,
             "b-no-pass-pdc-518", "518 must not PASS after mutation")
        emit(rc == 1, "b-exit-1", f"checker exit={rc}")

        # (c) duplicate Device(GIO0): v1 duplicate check must FAIL
        span = device_block(text, "GIO0")
        emit(span is not None, "c-seed-block", "Device(GIO0) block found" if span else "not found")
        if span:
            dup = WORK / "duplicate-gio0.dsl"
            dup.write_text(text[:span[1]] + "\n" + text[span[0]:span[1]] + text[span[1]:])
            rc, out = run_checker(dup)
            emit(re.search(r"^FAIL duplicate _SB\.GIO0\b", out, re.M) is not None,
                 "c-fail-duplicate-gio0", f"checker exit={rc}")
            emit(rc == 1, "c-exit-1", f"checker exit={rc}")
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        # ponytail: rmdir parent only if empty (other lanes may share tmp/)
        try:
            (ROOT / "tmp" / "phase-check2").rmdir()
        except OSError:
            pass

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = not all(results)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
