#!/usr/bin/env python3
"""Self-test for scripts/check-acpi.py validator v7 (stock-aware v5). Stdlib only.

Runs checker via subprocess on:
  (a) acpi/perfect2/a71-perfect2.dsl -- irq-complete exact-set verdicts.
      v7 amendment (audit note): with stock DT (--stock-dts fixtures copied
      into WORK/stock from the local linux-android tree) the USB FAIL set is
      now empty -- USB0 exact gic-n=2 source-set=stock:sdmmagpie-usb.dtsi
      (glue {130} + dwc3 {133} direct, PDC wake SPIs subtracted), checker
      exit 0. With --stock-dts off the pre-v7 mainline artifact FAIL
      (missing ACPI=[163] SPI=[131], source-set=mainline) returns verbatim:
      asserted in (a2), proving no numeral is hardcode-dropped.
  (b) acpi/merged/a71-merged.dsl -- stock set: no irq-complete FAIL; QWLN
      exact PASS tagged stock:sdmmagpie.dtsi; exit 0.
  (c) seeded mutants of perfect2 (temp copies, stock set):
      remove SDC2 { 254 } descriptor -> FAIL irq-complete missing-_SB.SDC2;
      add UFS0 ACPI 298 (SPI 266 = existing 297's SPI+1)
      -> FAIL irq-complete extra-_SB.UFS0.
  (d) v4/v2 regression spot-checks: first Memory32Fixed re-based into
      DISPLAY_RESERVE -> FAIL overlap-reserved; {0x206}->{0x207} (518->519)
      -> FAIL pdc-irq expected ACPI-518.
Seeded files live under tmp/phase-check5/work, removed on exit.
Exit 0 = all pass, 1 = any fail.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKER = ROOT / "scripts" / "check-acpi.py"
WORK = ROOT / "tmp" / "phase-check5" / "work"
STOCK_SRC = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom")
results = []

USB_FAIL_RE = r"^FAIL irq-complete missing-_SB\.URS0\.USB0 ACPI=\[163\] SPI=\[131\] .*source-set=mainline:sm7150\.dtsi"
USB_STOCK_PASS_RE = r"^PASS irq-complete _SB\.URS0\.USB0 exact gic-n=2 .*source-set=stock:sdmmagpie-usb\.dtsi"


def emit(ok, label, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


stock_fixture_args = []  # filled in main(): --stock-dts <fixture> pairs


def run_checker(dsl, stock=True):
    cmd = [sys.executable, str(CHECKER), str(dsl)]
    cmd += stock_fixture_args if stock else ["--stock-dts", "off"]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
    return r.returncode, r.stdout + r.stderr


def complete_fails(out):
    return [l for l in out.splitlines() if l.startswith("FAIL irq-complete")]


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


def seed_first_mem32(text, base, size):
    m = re.search(r"Memory32Fixed\s*\(\s*([^,]+,\s*)(0[xX][0-9A-Fa-f]+|\d+)(\s*,\s*)(0[xX][0-9A-Fa-f]+|\d+)", text)
    if not m:
        return None
    old = m.group(0)
    new = f"Memory32Fixed({m.group(1)}{base:#x}{m.group(3)}{size:#x}"
    return text[:m.start()] + new + text[m.end():], old


def main():
    perfect2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
    merged = ROOT / "acpi" / "merged" / "a71-merged.dsl"
    stock_srcs = [STOCK_SRC / "sdmmagpie.dtsi", STOCK_SRC / "sdmmagpie-usb.dtsi"]
    for p in (perfect2, merged, CHECKER, *stock_srcs):
        if not p.exists():
            emit(False, "input", f"missing {p}")
    if any(not p.exists() for p in (perfect2, merged, CHECKER, *stock_srcs)):
        print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
        print("RESULT FAIL")
        return 1

    try:
        # stock fixtures: copy local linux-android files into WORK, pass explicitly
        WORK.mkdir(parents=True, exist_ok=True)
        for s in stock_srcs:
            dst = WORK / "stock" / s.name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(s, dst)
            stock_fixture_args.extend(["--stock-dts", str(dst)])
        emit(all((WORK / "stock" / s.name).exists() for s in stock_srcs),
             "stock-fixtures", f"fixtures={[str(WORK / 'stock' / s.name) for s in stock_srcs]}")

        # (a) perfect2 with stock set: USB PASS exact, FAIL set empty, exit 0
        rc, out = run_checker(perfect2)
        emit(re.search(USB_STOCK_PASS_RE, out, re.M) is not None,
             "a-pass-usb-stock", f"checker exit={rc}")
        emit(not re.search(USB_FAIL_RE, out, re.M), "a-no-mainline-usb-fail", "no mainline 163 FAIL under stock")
        fails = complete_fails(out)
        emit(fails == [], "a-fail-set-empty", f"irq-complete FAILs={fails}")
        for dev in ("_SB.MMU0", "_SB.UFS0", "_SB.SDC2", "_SB.UARD"):
            emit(re.search(rf"^PASS irq-complete {re.escape(dev)} exact\b", out, re.M) is not None,
                 f"a-pass-{dev}", dev)
        emit(re.search(r"^WARN irq-complete SKIP _SB\.PEP0\b.*source-set=none", out, re.M) is not None,
             "a-skip-pep0-unmapped", "PEP0 no MMIO -> SKIP, not FAIL")
        emit(not re.search(r"^FAIL irq-trigger", out, re.M), "a-no-fail-irq-trigger", f"checker exit={rc}")
        emit(rc == 0, "a-exit-0", f"checker exit={rc}")

        # (a2) perfect2 with --stock-dts off: pre-v7 mainline artifact returns verbatim
        rc, out = run_checker(perfect2, stock=False)
        emit(re.search(USB_FAIL_RE, out, re.M) is not None,
             "a2-off-usb-missing-163", f"checker exit={rc} (no stock: mainline FAIL returns)")
        fails = complete_fails(out)
        emit(len(fails) == 1 and re.match(USB_FAIL_RE, fails[0]) is not None,
             "a2-fail-set-exact", f"irq-complete FAILs={fails}")
        emit(rc == 1, "a2-exit-1", f"checker exit={rc}")

        # (b) merged v1 with stock set: USB/QWLN PASS exact, FAIL set empty, exit 0
        rc, out = run_checker(merged)
        emit(re.search(USB_STOCK_PASS_RE, out, re.M) is not None,
             "b-pass-usb-stock", f"checker exit={rc}")
        fails = complete_fails(out)
        emit(fails == [], "b-fail-set-empty", f"irq-complete FAILs={fails}")
        emit(re.search(r"^PASS irq-complete _SB\.AMSS\.QWLN exact gic-n=12 .*source-set=stock:sdmmagpie\.dtsi", out, re.M) is not None,
             "b-pass-qwln", "QWLN gic-n=12 exact, stock-tagged")
        emit(rc == 0, "b-exit-0", f"checker exit={rc}")

        text = perfect2.read_text(errors="ignore")
        WORK.mkdir(parents=True, exist_ok=True)

        # (c1) remove SDC2 { 254 } descriptor -> FAIL missing
        emit(text.count("{ 254 }") == 1, "c1-seed-count", f"'{{ 254 }}' occurrences={text.count('{ 254 }')}")
        mut, n = re.subn(r"Interrupt\s*\([^)]*\)\s*\n\s*\{ 254 \}\n", "", text, count=1)
        emit(n == 1, "c1-seed-removed", f"replacements={n}")
        mutant = WORK / "mutant-missing-sdc2.dsl"
        mutant.write_text(mut)
        rc, out = run_checker(mutant)
        emit(re.search(r"^FAIL irq-complete missing-_SB\.SDC2 ACPI=\[254\] SPI=\[222\]", out, re.M) is not None,
             "c1-fail-missing-sdc2", f"checker exit={rc}")
        emit(rc == 1, "c1-exit-1", f"checker exit={rc}")

        # (c2) add UFS0 ACPI 298 (SPI 266) -> FAIL extra
        span = device_block(text, "UFS0")
        emit(span is not None, "c2-seed-block", "Device(UFS0) block found" if span else "not found")
        if span:
            blk = text[span[0]:span[1]]
            emit(blk.count("{ 297 }") == 1, "c2-seed-297", f"'{{ 297 }}' in block={blk.count('{ 297 }')}")
            add = ("{ 297 }\n                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )\n"
                   "                    { 298 }")
            mutant = WORK / "mutant-extra-ufs0.dsl"
            mutant.write_text(text[:span[0]] + blk.replace("{ 297 }", add, 1) + text[span[1]:])
            rc, out = run_checker(mutant)
            emit(re.search(r"^FAIL irq-complete extra-_SB\.UFS0 ACPI=\[298\] SPI=\[266\]", out, re.M) is not None,
                 "c2-fail-extra-ufs0", f"checker exit={rc}")
            emit(rc == 1, "c2-exit-1", f"checker exit={rc}")

        # (d1) v4 regression: display-reserve seed still FAIL
        seeded = seed_first_mem32(text, 0x9C001000, 0x1000)
        emit(seeded is not None, "d1-seed", seeded[1] if seeded else "no Memory32Fixed found")
        if seeded:
            mutant = WORK / "mutant-display.dsl"
            mutant.write_text(seeded[0])
            rc, out = run_checker(mutant)
            emit(re.search(r"^FAIL overlap-reserved .*\[0x9c001000\+0x1000\) hits DISPLAY_RESERVE .*hard-reserved", out, re.M) is not None,
                 "d1-fail-display", f"checker exit={rc}")
            emit(rc == 1, "d1-exit-1", f"checker exit={rc}")

        # (d2) v2 regression: 518 -> 519 still FAIL pdc-irq
        emit(text.count("{ 0x206 }") == 1, "d2-seed-count", f"'{{ 0x206 }}' occurrences={text.count('{ 0x206 }')}")
        mutant = WORK / "mutant-519.dsl"
        mutant.write_text(text.replace("{ 0x206 }", "{ 0x207 }"))
        rc, out = run_checker(mutant)
        emit(re.search(r"^FAIL pdc-irq .*expected ACPI-518\b", out, re.M) is not None,
             "d2-fail-pdc-518", f"checker exit={rc}")
        emit(rc == 1, "d2-exit-1", f"checker exit={rc}")
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            (ROOT / "tmp" / "phase-check5").rmdir()
        except OSError:
            pass

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = not all(results)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
