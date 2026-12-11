#!/usr/bin/env python3
"""USB wake IRQ + SDC2 validator-fix harness. Stdlib only.

Builds a TEMP merged copy (acpi/a71.dsl + patches/
a71-dsl-usb-sdc-fix.patch + acpi/extra-usb-sdc-fix.dsl inserted
inside \\_SB) in tmp/phase-usb-sdc/work/ (source never modified),
then asserts:
  1. iasl: 0 errors, 0 warnings on merged (SDC2 3141 gone);
     baseline unpatched a71.dsl still shows 3141 (control).
  2. Every Interrupt() number in merged \\_SB.SDC2 and
     \\_SB.URS0.USB0 maps (ACPI = GIC_SPI+32) to a DTS GIC_SPI
     or a PDC-translated SPI via qcom,pdc-ranges; exact sets.
  3. No duplicate namespace paths (Device/Name/Method/Alias).
Exit 0 = PASS, 1 = FAIL. Evidence table: acpi/USB-SDC-AUDIT.md.
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-usb-sdc" / "work"
EXPECTED = {"USB0": {0xA5, 0xA2, 0x206, 0x208, 0x209}, "SDC2": {236, 254}}
results = []


def emit(ok, label, detail=""):
    results.append(ok)
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())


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


def apply_patch(text, patch_text):
    """Minimal single-file unified-diff applier (context-verified)."""
    lines = text.splitlines()
    hunks, cur = [], None
    for ln in patch_text.splitlines():
        m = re.match(r"@@ -(\d+)(?:,\d+)? \+(\d+)(?:,\d+)? @@", ln)
        if m:
            cur = (int(m.group(1)), [])
            hunks.append(cur)
        elif cur is not None and ln[:1] in " +-\\":
            cur[1].append(ln)
        elif ln.startswith(("---", "+++")):
            cur = None
    if not hunks:
        raise ValueError("no hunks in patch")
    for old_start, body in reversed(hunks):  # bottom-up: offsets stay valid
        old_block = [l[1:] for l in body if l[:1] in " -"]
        new_block = [l[1:] for l in body if l[:1] in " +"]
        idx = old_start - 1
        if lines[idx:idx + len(old_block)] != old_block:
            raise ValueError(f"patch context mismatch at old line {old_start}")
        lines[idx:idx + len(old_block)] = new_block
    return "\n".join(lines) + ("\n" if text.endswith("\n") else "")


def insert_fragment(text, frag):
    """Insert fragment inside \\_SB: before final _SB '}', keep both closes."""
    lines = text.splitlines()
    if not (lines[-1].strip() == "}" and lines[-2].strip() == "}"):
        raise ValueError("unexpected a71.dsl ending (want _SB '}' then DefinitionBlock '}')")
    merged = lines[:-2] + frag.strip("\n").splitlines() + lines[-2:]
    return "\n".join(merged) + "\n"


def iasl_run(iasl, src, tag):
    r = subprocess.run([iasl, "-p", str(WORK / tag), str(src)],
                       capture_output=True, text=True, timeout=300)
    return r.stdout + r.stderr


def warn_count(out):
    m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?", out)
    lines = len(re.findall(r"^Warning\s+\d+", out, re.M))
    errs = len(re.findall(r"^Error\s+\d+", out, re.M))
    if m:
        return int(m.group(1)), int(m.group(2)), lines, errs
    return errs, lines, lines, errs


def device_block(clean, name):
    m = re.search(rf"\bDevice\s*\(\s*{name}\s*\)", clean)
    if not m:
        return None
    i = clean.find("{", m.end())
    depth = 0
    for j in range(i, len(clean)):
        if clean[j] == "{":
            depth += 1
        elif clean[j] == "}":
            depth -= 1
            if depth == 0:
                return clean[m.start():j + 1]
    return None


def block_irqs(block):
    nums = []
    for grp in re.findall(r"Interrupt\s*\((?:[^()]|\([^()]*\))*\)\s*\{\s*([^}]*)\}", block):
        nums += [int(t, 0) for t in re.findall(r"0[xX][0-9A-Fa-f]+|\d+", grp)]
    return nums


def parse_dts(files):
    spi, pdc_refs, ranges, raw = set(), set(), [], {}
    for path in files:
        text = Path(path).read_text(errors="ignore")
        raw[path] = text.splitlines()
        clean = blank_comments(text)
        spi |= {int(n) for n in re.findall(r"\bGIC_SPI\s+(\d+)", clean)}
        pdc_refs |= {int(n) for n in re.findall(r"<&pdc\s+(\d+)", clean)}
        for m in re.finditer(r"qcom,pdc-ranges\s*=\s*((?:<[^>]*>\s*,?\s*)+);", clean):
            vals = [int(t, 0) for e in re.findall(r"<([^>]*)>", m.group(1)) for t in e.split()
                    if re.fullmatch(r"0[xX][0-9A-Fa-f]+|\d+", t)]
            ranges += [tuple(vals[i:i + 3]) for i in range(0, len(vals) - 2, 3)]
    hw2spi = {}
    for hw in pdc_refs:
        for hs, ss, cnt in ranges:
            if hs <= hw < hs + cnt:
                hw2spi[hw] = ss + (hw - hs)
    return spi, hw2spi, raw


def dts_line(raw, needle_re):
    for path, lines in raw.items():
        for i, ln in enumerate(lines, 1):
            if re.search(needle_re, ln):
                return f"{Path(path).name}:{i}"
    return "?"


TOKEN_RE = re.compile(
    r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
    r"|\b(Device|Name|Method|Scope)\s*\(\s*([^,\)]+)"
    r"|([{}])")


def scan_paths(text):
    clean = blank_comments(text)
    registry, dups, stack, pending = {}, [], [], None

    def cur():
        parts = [p for p in stack if p]
        return parts[-1] if parts else ""

    def reg(path):
        if path in registry:
            dups.append(path)
        registry[path] = 1

    for m in TOKEN_RE.finditer(clean):
        tok = m.group(0)
        if tok in "{}":
            if tok == "{":
                stack.append(pending)
                pending = None
            elif stack:
                stack.pop()
            continue
        if m.group(1):
            base = cur()
            reg(f"{base}.{m.group(1)}" if base else m.group(1))
            continue
        kind, arg = m.group(2), m.group(3).strip()
        if kind == "Scope":
            a = arg.lstrip("\\")
            pending = a if (a.startswith("_") or not cur()) else f"{cur()}.{a}"
        elif kind == "Device":
            base = cur()
            path = f"{base}.{arg}" if base else arg
            reg(path)
            pending = path
        elif kind == "Method":
            base = cur()
            path = f"{base}.{arg}" if base else arg
            reg(path)
            pending = path
        else:  # Name
            base = cur()
            reg(f"{base}.{arg}" if base else arg)
    return set(registry), dups


def default_dts():
    qcom = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
    cands = [qcom / "sm7150.dtsi", qcom / "sm7150-samsung-a71.dts",
             qcom / "sm7150-samsung-a715f.dts"]
    return [str(p) for p in cands if p.exists()]


def main(argv=None):
    argv = argv or []
    dts_files = list(argv) or default_dts()
    dsl = ROOT / "acpi" / "a71.dsl"
    frag_path = ROOT / "acpi" / "extra-usb-sdc-fix.dsl"
    patch_path = ROOT / "patches" / "a71-dsl-usb-sdc-fix.patch"
    iasl = shutil.which("iasl")
    for p in [dsl, frag_path, patch_path] + [Path(f) for f in dts_files]:
        if not p.exists():
            emit(False, "input", f"missing {p}")
    if not iasl:
        emit(False, "iasl", "iasl not found on PATH")
    if not all(results) or not iasl:
        print(f"RESULT {'FAIL' if not all(results) else 'PASS'}")
        return 1

    WORK.mkdir(parents=True, exist_ok=True)
    base_text = dsl.read_text(errors="ignore")
    try:
        patched = apply_patch(base_text, patch_path.read_text(errors="ignore"))
        emit(True, "patch", f"applied {patch_path.name} (context-verified)")
    except ValueError as e:
        emit(False, "patch", str(e))
        print("RESULT FAIL")
        return 1
    merged = insert_fragment(patched, frag_path.read_text(errors="ignore"))
    (WORK / "merged.dsl").write_text(merged)
    (WORK / "base.dsl").write_text(base_text)
    print(f"INFO merged={WORK}/merged.dsl ({len(merged.splitlines())} lines)")

    # 1. iasl: baseline control + merged gate
    b_out = iasl_run(iasl, WORK / "base.dsl", "BASE")
    b_err, b_warn = warn_count(b_out)[:2]
    emit(b_warn >= 1 and "3141" in b_out, "control-baseline",
         f"unpatched a71.dsl warnings={b_warn} (3141 present: {'3141' in b_out})")
    m_out = iasl_run(iasl, WORK / "merged.dsl", "MERGED")
    m_err, m_warn, m_wlines, m_elines = warn_count(m_out)
    emit(m_err == 0 and m_elines == 0, "iasl-errors", f"errors={m_err}")
    emit(m_warn == 0 and m_wlines == 0, "iasl-warnings",
         f"merged warnings={m_warn} (SDC2 3141 gone: {'3141' not in m_out})")
    summ = next((l.strip() for l in m_out.splitlines() if "Compilation successful" in l), "?")
    print(f"INFO iasl: {summ}")

    # 2. IRQ trace vs DTS GIC_SPI + PDC ranges
    spi_set, hw2spi, raw = parse_dts(dts_files)
    valid = spi_set | set(hw2spi.values())
    print(f"INFO dts files={dts_files} gic_spi={len(spi_set)} pdc_hw2spi={hw2spi}")
    clean = blank_comments(merged)
    for dev in ("SDC2", "USB0"):
        block = device_block(clean, dev)
        if block is None:
            emit(False, f"irq-{dev}", "device block not found")
            continue
        irqs = block_irqs(block)
        emit(set(irqs) == EXPECTED[dev] and len(irqs) == len(set(irqs)),
             f"irq-set-{dev}", f"ACPI IRQs={sorted(irqs, key=lambda n: n)} expected={sorted(EXPECTED[dev])}")
        for n in irqs:
            s = n - 32
            if s in spi_set:
                via = f"GIC_SPI {s} direct ({dts_line(raw, rf'GIC_SPI{s}\b'.replace('SPI', r'SPI\s+'))})"
                emit(True, f"irq-{dev}-{n}", f"ACPI-{n} SPI{s} {via}")
            elif s in hw2spi.values():
                hw = next(h for h, v in hw2spi.items() if v == s)
                emit(True, f"irq-{dev}-{n}",
                     f"ACPI-{n} SPI{s} via PDC hw{hw} ({dts_line(raw, rf'<&pdc\s+{hw}\b')}; ranges {dts_line(raw, r'qcom,pdc-ranges\s*=')})")
            else:
                emit(False, f"irq-{dev}-{n}", f"ACPI-{n} SPI{s} NOT in DTS GIC_SPI/PDC refs")
    # 3. namespace paths (Scope-added methods live outside the Device text)
    paths, dups = scan_paths(merged)
    emit("_SB.SDC2._DIS" not in paths and "_SB.SDC2._PRS" in paths
         and "_SB.SDC2._SRS" in paths,
         "sdc2-methods", "_DIS dropped by patch; _PRS/_SRS from fragment")
    emit(not dups, "duplicates", f"0 duplicate paths" if not dups else f"dups={sorted(set(dups))}")

    print(f"SUMMARY pass={results.count(True)} fail={results.count(False)}")
    bad = fails = results.count(False) > 0
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
