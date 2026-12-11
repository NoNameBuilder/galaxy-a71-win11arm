#!/usr/bin/env python3
"""Self-test for scripts/check-acpi.py validator v4 (reserved map). Stdlib only.

Recipe: acpi/QWLN-AUDIT.md -- remove DRAM-open tuple, do NOT add kernel
reserve 0x80000000+0x22B00000 (dropped XBL coarse container), keep
FD 0x9FC00000+0x300000 + DISPLAY 0x9C000000+0x1800000 hard-reserved,
DT reserved-memory set (exact node) = PASS reserved-ok.

Runs checker via subprocess on:
  (a) acpi/merged/a71-merged.dsl -- QWLN 0x9A700000+0x180000 was FAIL
      overlap-reserved (DRAM) at v3; now PASS reserved-ok exact
      wlan_msa_mem, exit 0.
  (b) acpi/perfect2/a71-perfect2.dsl -- no reserved regression, exit 0;
      acpi/a71-perfect.dsl -- no FAIL overlap-reserved (exit 1 is the
      pre-existing v3 cls-format FAIL, unrelated).
  (c) seeded mutants of perfect2 (first Memory32Fixed window re-based):
      display-reserve addr -> FAIL overlap-reserved DISPLAY_RESERVE
      (hard-reserved); exact wlan_msa_mem addr -> PASS reserved-ok;
      kernel-reserve-but-not-DT-reserved addr (verified by independent
      DT parse in this harness) -> no reserved FAIL (free), exit 0.
  (d) v3/v2 regression: {0x206}->0x207 (518->519) -> FAIL pdc-irq.
Seeded files live under tmp/phase-check4/work, removed on exit.
Exit 0 = all pass, 1 = any fail.

tzapply amendment (audit note): the v4 "exit 0" asserts below predate v5
section 5e, whose sole documented FAIL (irq-complete USB0 SPI131/ACPI163,
mainline-only source-set artifact, see ACPI-CHECK.md v5) makes merged/
perfect2 exit 1. Those four asserts then required rc==1 AND every FAIL
line to be exactly that documented line (stricter than exit-0: any
reserved-map or other new FAIL still fails the harness).

v7 amendment (audit note): section 5e now prefers the stock DT set
(checker auto-default sdmmagpie*.dtsi, see ACPI-CHECK.md Validator v7),
under which USB0 is exact and the documented line disappears. Those four
asserts now require rc==0 AND zero FAIL lines (any reserved-map or other
new FAIL still fails the harness; with --stock-dts off the pre-v7 line
returns, covered by test-check-acpi-v5.py a2). No reserved-map assert
changed.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKER = ROOT / "scripts" / "check-acpi.py"
WORK = ROOT / "tmp" / "phase-check4" / "work"
DT_MAINLINE = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
DT_OVERLAY = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
KERNEL_RESERVE = (0x80000000, 0x80000000 + 0x22B00000)  # must NOT be a fail input
results = []


def emit(ok, label, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


def run_checker(dsl):
    r = subprocess.run([sys.executable, str(CHECKER), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    return r.returncode, r.stdout + r.stderr


def no_fail_lines(out):
    """True iff zero FAIL lines (v7 stock set: documented USB line gone)."""
    return not [ln for ln in out.splitlines() if ln.startswith("FAIL ")]


# ---- independent DT reserved parse (ground truth, lane-S approach) ----

def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        i = 0
        while i < len(line) - 1:
            if line[i] == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def brace_block(text, open_idx):
    depth, i = 0, open_idx
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:i], open_idx
        i += 1
    raise ValueError("unbalanced braces")


def parse_first_reg(block):
    m = re.search(r"\breg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", block, re.S)
    if not m:
        return None
    grp = re.findall(r"<([^>]*)>", m.group(1))[0]
    vals = [int(t, 0) for t in grp.split()]
    if len(vals) == 4:
        return ((vals[0] << 32) | vals[1], (vals[2] << 32) | vals[3])
    if len(vals) == 2:
        return vals
    return None


HEADER_RE = re.compile(r"((?:[A-Za-z_][\w\-]*\s*:\s*)*[A-Za-z_][\w\-]*(?:@[A-Za-z0-9_.\-]+)?)\s*\{")


def child_regs(block):
    """[(name, addr, size)] for top-level child nodes of block with a reg."""
    out, pos = [], 0
    while True:
        m = HEADER_RE.search(block, pos)
        if not m:
            break
        brace_idx = block.index("{", m.start())
        try:
            inner, _ = brace_block(block[brace_idx:], 0)
        except ValueError:
            break
        # end offset relative to block
        depth, j = 0, brace_idx
        while j < len(block):
            if block[j] == "{":
                depth += 1
            elif block[j] == "}":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        reg = parse_first_reg(inner)
        if reg:
            name = m.group(1).strip().split(":")[-1].strip()
            out.append((name, reg[0], reg[1]))
        pos = j + 1
    return out


def dt_reserved_ranges():
    """Mainline reserved-memory children + overlay reserved_memory
    fragment __overlay__ children (r07 fragment@50/@97 via __symbols__)."""
    ranges = []
    text = blank_comments(DT_MAINLINE.read_text(errors="ignore"))
    m = re.search(r"\breserved-memory\s*\{", text)
    assert m, "reserved-memory block not found in sm7150.dtsi"
    inner, base_off = brace_block(text, text.index("{", m.start()))
    ranges += [(a, s, f"sm7150.dtsi:{n}") for n, a, s in child_regs(inner)]
    otext = blank_comments(DT_OVERLAY.read_text(errors="ignore"))
    frags = set()
    sm = re.search(r"\breserved_memory\s*=\s*((?:\"[^\"]*\"\s*,?\s*)+)", otext)
    assert sm, "reserved_memory symbol not found in overlay r07"
    frags = re.findall(r"/fragment@(\d+):target:0", sm.group(1))
    assert frags, "no fragment targets in reserved_memory symbol"
    for frag in frags:
        fm = re.search(re.escape(f"fragment@{frag}") + r"\s*\{", otext)
        assert fm, f"fragment@{frag} not found"
        finner, _ = brace_block(otext, otext.index("{", fm.start()))
        om = re.search(r"\b__overlay__\s*\{", finner)
        assert om, f"fragment@{frag} has no __overlay__"
        oinner, _ = brace_block(finner, finner.index("{", om.start()))
        ranges += [(a, s, f"r07-frag@{frag}:{n}") for n, a, s in child_regs(oinner)]
    return ranges


def in_dt_reserved(addr, ranges):
    return any(a <= addr < a + s for a, s, _ in ranges)


def seed_first_mem32(text, base, size):
    m = re.search(r"Memory32Fixed\s*\(\s*([^,]+,\s*)(0[xX][0-9A-Fa-f]+|\d+)(\s*,\s*)(0[xX][0-9A-Fa-f]+|\d+)", text)
    if not m:
        return None
    old = m.group(0)
    new = f"Memory32Fixed({m.group(1)}{base:#x}{m.group(3)}{size:#x}"
    return text[:m.start()] + new + text[m.end():], old


def main():
    merged = ROOT / "acpi" / "merged" / "a71-merged.dsl"
    perfect2 = ROOT / "acpi" / "perfect2" / "a71-perfect2.dsl"
    perfect = ROOT / "acpi" / "a71-perfect.dsl"
    for p in (merged, perfect2, perfect, CHECKER, DT_MAINLINE, DT_OVERLAY):
        if not p.exists():
            emit(False, "input", f"missing {p}")
    if not all(results) or results:
        if any(not p.exists() for p in (merged, perfect2, perfect, CHECKER)):
            print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
            print("RESULT FAIL")
            return 1

    try:
        # ground-truth DT parse first (kernel-reserve candidate proof)
        ranges = dt_reserved_ranges()
        emit(len(ranges) >= 20, "dt-parse-count", f"parsed={len(ranges)} ranges")
        emit(any(a == 0x9A700000 and s == 0x180000 for a, s, _ in ranges),
             "dt-wlan-msa-node", "wlan_msa_mem 0x9a700000+0x180000 present in DT parse")
        kaddr = next((a for a in (0x81000000, 0x82000000, 0x83000000)
                      if KERNEL_RESERVE[0] <= a < KERNEL_RESERVE[1]
                      and not in_dt_reserved(a, ranges)
                      and not (0x9FC00000 <= a < 0x9FC00000 + 0x300000)
                      and not (0x9C000000 <= a < 0x9C000000 + 0x1800000)), None)
        emit(kaddr is not None, "dt-kernel-cand", f"kernel-reserve-not-DT addr={kaddr:#x}" if kaddr else "none found")

        # (a) merged: QWLN reserved FAIL -> PASS reserved-ok exact
        rc, out = run_checker(merged)
        emit(re.search(r"^PASS reserved-ok QWLN line\d+ \[0x9a700000\+0x180000\) exact DT reserved node \S+ \[0x9a700000\+0x180000\) \(wlan_msa_mem:", out, re.M) is not None,
             "a-merged-qwln-pass", f"checker exit={rc}")
        emit(not re.search(r"^FAIL overlap-reserved .*0x9a700000", out, re.M),
             "a-merged-no-qwln-fail", "no FAIL overlap-reserved on QWLN window")
        emit(rc == 0 and no_fail_lines(out), "a-merged-exit0-nofail", f"checker exit={rc} (v7 stock USB exact; exit-0 as at v4)")

        # (b) perfect2 / perfect: no reserved regression
        rc, out = run_checker(perfect2)
        emit(not re.search(r"^FAIL overlap-reserved", out, re.M), "b-perfect2-no-fail", f"checker exit={rc}")
        emit(re.search(r"^PASS overlap 0 overlaps", out, re.M) is not None, "b-perfect2-pass-overlap", "summary PASS")
        emit(rc == 0 and no_fail_lines(out), "b-perfect2-exit0-nofail", f"checker exit={rc}")
        rc, out = run_checker(perfect)
        emit(not re.search(r"^FAIL overlap-reserved", out, re.M), "b-perfect-no-fail", f"checker exit={rc}")
        emit(re.search(r"^PASS overlap 0 overlaps", out, re.M) is not None, "b-perfect-pass-overlap", "summary PASS")

        text = perfect2.read_text(errors="ignore")
        WORK.mkdir(parents=True, exist_ok=True)

        # (c1) display-reserve seed -> FAIL hard-reserved
        seeded = seed_first_mem32(text, 0x9C001000, 0x1000)
        emit(seeded is not None, "c1-seed", seeded[1] if seeded else "no Memory32Fixed found")
        if seeded:
            mutant = WORK / "mutant-display.dsl"
            mutant.write_text(seeded[0])
            rc, out = run_checker(mutant)
            emit(re.search(r"^FAIL overlap-reserved .*\[0x9c001000\+0x1000\) hits DISPLAY_RESERVE .*hard-reserved", out, re.M) is not None,
                 "c1-fail-display", f"checker exit={rc}")
            emit(rc == 1, "c1-exit-1", f"checker exit={rc}")

        # (c2) exact wlan_msa_mem seed -> PASS reserved-ok
        seeded = seed_first_mem32(text, 0x9A700000, 0x180000)
        emit(seeded is not None, "c2-seed", seeded[1] if seeded else "no Memory32Fixed found")
        if seeded:
            mutant = WORK / "mutant-wlanmsa.dsl"
            mutant.write_text(seeded[0])
            rc, out = run_checker(mutant)
            emit(re.search(r"^PASS reserved-ok .*\[0x9a700000\+0x180000\) exact DT reserved node", out, re.M) is not None,
                 "c2-pass-wlanmsa", f"checker exit={rc}")
            emit(not re.search(r"^FAIL overlap-reserved .*0x9a700000", out, re.M),
                 "c2-no-fail", "no FAIL overlap-reserved on MSA window")
            emit(rc == 0 and no_fail_lines(out), "c2-exit0-nofail", f"checker exit={rc}")

        # (c3) kernel-reserve-but-not-DT seed -> recipe proof PASS (free)
        if kaddr is not None:
            seeded = seed_first_mem32(text, kaddr, 0x1000)
            emit(seeded is not None, "c3-seed", seeded[1] if seeded else "no Memory32Fixed found")
            if seeded:
                mutant = WORK / "mutant-kernelreserve.dsl"
                mutant.write_text(seeded[0])
                rc, out = run_checker(mutant)
                emit(not re.search(r"^FAIL overlap-reserved .*\[0x81000000\+0x1000\)", out, re.M),
                     "c3-no-fail", f"addr={kaddr:#x} inside kernel reserve {KERNEL_RESERVE[0]:#x}..{KERNEL_RESERVE[1]:#x}, not DT-reserved (harness parse)")
                emit(not re.search(r"^PASS reserved-ok .*\[0x81000000\+0x1000\)", out, re.M),
                     "c3-free-not-dt", "classified free, not reserved-ok")
                emit(re.search(r"^PASS overlap 0 overlaps", out, re.M) is not None,
                     "c3-pass-overlap", "summary PASS")
                emit(rc == 0 and no_fail_lines(out), "c3-exit0-nofail", f"checker exit={rc}")

        # (d) v2 regression on perfect: 518 -> 519 still FAIL pdc-irq
        ptext = perfect.read_text(errors="ignore")
        emit(ptext.count("{ 0x206 }") == 1, "d-seed-count", f"'{{ 0x206 }}' occurrences={ptext.count('{ 0x206 }')}")
        mutant = WORK / "mutant-519.dsl"
        mutant.write_text(ptext.replace("{ 0x206 }", "{ 0x207 }"))
        rc, out = run_checker(mutant)
        emit(re.search(r"^FAIL pdc-irq .*expected ACPI-518\b", out, re.M) is not None,
             "d-fail-pdc-518", f"checker exit={rc}")
        emit(rc == 1, "d-exit-1", f"checker exit={rc}")
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            (ROOT / "tmp" / "phase-check4").rmdir()
        except OSError:
            pass

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = not all(results)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
