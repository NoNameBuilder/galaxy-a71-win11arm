#!/usr/bin/env python3
"""Self-test for scripts/check-acpi.py validator v3. Stdlib only.

Runs checker via subprocess on:
  (a) acpi/a71-perfect.dsl — irq-trigger: PASS per mapped device, SKIP/WARN
      for unmapped/no-DT-interrupts devices, zero FAIL irq-trigger.
      cls-format: FAIL expected (known defect #5: GPU0 _CLS is
      Package(0x04) of 4 ints at a71-perfect.dsl:714, iasl remark 2106) —
      so checker exit is 1, solely from that new-section FAIL. Task brief
      assumed perfect _CLS might be absent/len-3; measured file says len-4.
  (b) mutant: UFS0 Interrupt Level->Edge in copied _CRS -> FAIL irq-trigger.
  (c) mutant: GPU0 _CLS Package(4 ints, values altered) -> FAIL cls-format.
  (d) v2 regression: {0x206}->0x207 (518->519) -> FAIL pdc-irq expected 518.
  (e) mutant: _CLS integer form -> FAIL cls-format (Error 6105 form).
Seeded files live under tmp/phase-check3/work and are removed on exit.
Exit 0 = all pass, 1 = any fail.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKER = ROOT / "scripts" / "check-acpi.py"
WORK = ROOT / "tmp" / "phase-check3" / "work"
results = []


def emit(ok, label, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


def run_checker(dsl):
    r = subprocess.run([sys.executable, str(CHECKER), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    return r.returncode, r.stdout + r.stderr


def device_block(text, name):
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
    base = ROOT / "acpi" / "a71-perfect.dsl"
    for p in (base, CHECKER):
        if not p.exists():
            emit(False, "input", f"missing {p}")
    if not all(results) or results:
        if not base.exists() or not CHECKER.exists():
            print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
            print("RESULT FAIL")
            return 1

    try:
        # (a) perfect: irq-trigger clean, cls-format known FAIL
        rc, out = run_checker(base)
        emit(not re.search(r"^FAIL irq-trigger", out, re.M), "a-no-fail-irq-trigger",
             f"checker exit={rc}")
        for dev in ("_SB.MMU0", "_SB.UFS0", "_SB.URS0.USB0", "_SB.SDC2"):
            emit(re.search(rf"^PASS irq-trigger {re.escape(dev)}\b", out, re.M) is not None,
                 f"a-pass-irq-{dev}", dev)
        emit(re.search(r"^WARN irq-trigger SKIP _SB\.PEP0\b", out, re.M) is not None,
             "a-skip-irq-pep0-no-mmio", "PEP0 has no MMIO base")
        emit(re.search(r"^PASS pdc-irq .*ACPI-518\b", out, re.M) is not None,
             "a-pass-pdc-518", "v2 section intact")
        emit(re.search(r"^FAIL cls-format _SB\.GPU0 .*elements=4", out, re.M) is not None,
             "a-cls-known-fail", "GPU0 _CLS len-4 defect #5 detected (new FAIL, exit 1)")
        emit(rc == 1, "a-exit-1", "exit 1 solely from cls-format FAIL (was 0 at v2)")

        text = base.read_text(errors="ignore")
        WORK.mkdir(parents=True, exist_ok=True)

        # (b) mutant: UFS0 Level -> Edge
        span = device_block(text, "UFS0")
        emit(span is not None, "b-seed-block", "Device(UFS0) block found" if span else "not found")
        if span:
            blk = text[span[0]:span[1]]
            emit(blk.count("Level") >= 1, "b-seed-level", f"Level occurrences={blk.count('Level')}")
            mutant = WORK / "mutant-ufs-edge.dsl"
            mutant.write_text(text[:span[0]] + blk.replace("Level", "Edge", 1) + text[span[1]:])
            rc, out = run_checker(mutant)
            emit(re.search(r"^FAIL irq-trigger _SB\.UFS0 .*ACPI-297 .*DSL=Edge/ActiveHigh .*GIC_SPI 265", out, re.M) is not None,
                 "b-fail-irq-ufs0", f"checker exit={rc}")
            emit(re.search(r"^FAIL irq-trigger _SB\.UFS0 trigger mismatches=1", out, re.M) is not None,
                 "b-fail-summary", "per-device FAIL summary")
            emit(rc == 1, "b-exit-1", f"checker exit={rc}")

        # (c) mutant: _CLS Package(4 ints), values altered from base
        emit(text.count("{ 0x01, 0x03, 0x00, 0x00 }") == 1, "c-seed-count",
             f"seed occurrences={text.count('{ 0x01, 0x03, 0x00, 0x00 }')}")
        mutant = WORK / "mutant-cls4.dsl"
        mutant.write_text(text.replace("{ 0x01, 0x03, 0x00, 0x00 }", "{ 0x01, 0x03, 0x00, 0x01 }"))
        rc, out = run_checker(mutant)
        emit(re.search(r"^FAIL cls-format _SB\.GPU0 .*elements=4 .*ints=True", out, re.M) is not None,
             "c-fail-cls-format", f"checker exit={rc}")
        emit(rc == 1, "c-exit-1", f"checker exit={rc}")

        # (d) v2 regression: 518 -> 519
        emit(text.count("{ 0x206 }") == 1, "d-seed-count",
             f"'{{ 0x206 }}' occurrences={text.count('{ 0x206 }')}")
        mutant = WORK / "mutant-519.dsl"
        mutant.write_text(text.replace("{ 0x206 }", "{ 0x207 }"))
        rc, out = run_checker(mutant)
        emit(re.search(r"^FAIL pdc-irq .*expected ACPI-518\b", out, re.M) is not None,
             "d-fail-pdc-518", f"checker exit={rc}")
        emit(rc == 1, "d-exit-1", f"checker exit={rc}")

        # (e) mutant: _CLS integer form -> FAIL cls-format
        old = "Package (0x04) { 0x01, 0x03, 0x00, 0x00 }"
        emit(text.count(old) == 1, "e-seed-count", f"occurrences={text.count(old)}")
        mutant = WORK / "mutant-cls-int.dsl"
        mutant.write_text(text.replace(old, "0x0003000000000000"))
        rc, out = run_checker(mutant)
        emit(re.search(r"^FAIL cls-format _SB\.GPU0 .*integer form", out, re.M) is not None,
             "e-fail-cls-integer", f"checker exit={rc}")
        emit(rc == 1, "e-exit-1", f"checker exit={rc}")
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            (ROOT / "tmp" / "phase-check3").rmdir()
        except OSError:
            pass

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = not all(results)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
