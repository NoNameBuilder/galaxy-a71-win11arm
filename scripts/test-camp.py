#!/usr/bin/env python3
"""CAMP IRQ-491 adjudication harness (stdlib only). See acpi/CAMP-AUDIT.md.

Verdict under test: checker mapping/input bug, ACPI correct.
  - merged7/merged6 CAMP _CRS IRQs == {491,492,493} (SPI+32, checker
    check-acpi.py:1085 `acpi = e["num"] + 32`).
  - Stock sdmmagpie-camera.dtsi primary-window nodes at CAMP bases give
    exactly that set (CPAS SPI459, CCI0 460, CCI1 461).
  - Mainline sm7150.dtsi has no CPAS node / no SPI459 (expected={492,493}
    explains the baseline FAIL extra-491).
  - Stock any-reg union additionally drags in cam_vfe0/1 {497,499} via
    their secondary 0xAC42000 entry (pins checker-fix part 2).
  - acpi/extra-campfix.dsl is NEGATIVE zero-scope (comments only).
  - iasl: compiles fragment wrapped in a scratch DefinitionBlock when
    iasl present (comment-only file cannot compile standalone);
    skip-counted when absent.
  - Seed: flip 0x1EB->0x1EC in a scratch DSL copy; verdict assert on the
    seeded copy MUST fail. Scratch tmp/phase-camp/ removed on exit.
Exit 0=PASS, 1=FAIL.
"""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL7 = ROOT / "acpi/merged7/a71-merged7.dsl"
DSL6 = ROOT / "acpi/merged6/a71-merged6.dsl"
FRAG = ROOT / "acpi/extra-campfix.dsl"
AUDIT = ROOT / "acpi/CAMP-AUDIT.md"
TMP = ROOT / "tmp/phase-camp"
MAINLINE = pathlib.Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
A71DTS = pathlib.Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
STOCKCAM = pathlib.Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-camera.dtsi")
STOCKBASE = pathlib.Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi")
EXPECT_ACPI = {491, 492, 493}
fails, skips = [], 0


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def skip(name, why):
    global skips
    skips += 1
    print(f"SKIP {name} {why}")


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    return "\n".join(re.sub(r"//.*$", "", ln) for ln in text.splitlines())


def match_brace(text, op):
    depth = 0
    for j in range(op, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return j
    return None


def camp_span(dsl_text):
    clean = blank_comments(dsl_text)
    m = re.search(r"\bDevice\s*\(\s*CAMP\s*\)", clean)
    if not m:
        return None, ""
    op = clean.index("{", m.end())
    cl = match_brace(clean, op)
    return (m.start(), cl + 1) if cl is not None else None, clean[m.start():(cl + 1 if cl is not None else len(clean))]


def parse_camp(dsl_text):
    span, body = camp_span(dsl_text)
    wins = [(int(a, 0), int(s, 0)) for a, s in
            re.findall(r"Memory32Fixed\s*\([^,]+,\s*(0[xX][0-9A-Fa-f]+|\d+)\s*,\s*(0[xX][0-9A-Fa-f]+|\d+)", body)]
    irqs = []
    for args, lst in re.findall(r"Interrupt\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*\{\s*([^}]*)\}", body):
        a = [x.strip() for x in args.split(",")]
        for tok in re.findall(r"0[xX][0-9A-Fa-f]+|\d+", lst):
            irqs.append((int(tok, 0), a[1] if len(a) > 1 else "", a[2] if len(a) > 2 else ""))
    return span, body, wins, irqs


def reg_addrs(body):
    out = []
    for entry in re.findall(r"<([^>]*)>", body):
        vals = []
        for t in entry.split():
            try:
                vals.append(int(t, 0))
            except ValueError:
                vals = None
                break
        if not vals:
            continue
        if len(vals) >= 4:
            out.append((vals[0] << 32) | vals[1])
        elif len(vals) == 3:
            out.append((vals[0] << 32) | vals[1])
        elif vals[0] == 0 and len(vals) == 2:
            out.append(vals[1])
        else:
            out.append(vals[0])
    return out


def dt_nodes(path):
    """Minimal node scan: header + direct-body reg/interrupts (child spans blanked)."""
    text = blank_comments(path.read_text(errors="ignore"))
    heads = []
    for m in re.finditer(r"((?:[A-Za-z_][\w]*\s*:\s*)*)([A-Za-z_][\w\-.,]*)(?:@([0-9a-fA-Fx]+))?\s*\{", text):
        op = m.end() - 1
        cl = match_brace(text, op)
        if cl is None:
            continue
        heads.append({"start": m.start(), "open": op, "close": cl,
                      "name": m.group(2), "unit": m.group(3)})
    for h in heads:  # direct body = span minus direct-child spans
        body = list(text[h["open"] + 1:h["close"]])
        for c in heads:
            if c is not h and h["open"] < c["open"] and c["close"] < h["close"]:
                for k in range(c["start"] - h["open"] - 1, c["close"] - h["open"]):
                    if 0 <= k < len(body) and body[k] != "\n":
                        body[k] = " "
        h["body"] = "".join(body)
        rm = re.search(r"\breg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", h["body"], re.S)
        h["regs"] = reg_addrs(rm.group(1)) if rm else ([int(h["unit"], 0)] if h["unit"] else [])
        spis = []
        for im in re.finditer(r"\binterrupts(?:-extended)?\s*=\s*((?:<[^>]*>\s*,?\s*)+);", h["body"], re.S):
            for grp in re.findall(r"<([^>]*)>", im.group(1)):
                toks = grp.split()
                if "GIC_SPI" in toks:
                    i = toks.index("GIC_SPI")
                    if i + 1 < len(toks) and toks[i + 1].isdigit():
                        spis.append(int(toks[i + 1]))
                elif len(toks) >= 3 and toks[0] == "0" and toks[1].isdigit():
                    spis.append(int(toks[1]))  # stock numeric <SPI n flags>
        h["spis"] = spis
    return heads


def acpi_set_for(nodes, bases, primary_only):
    out = set()
    for n in nodes:
        if not n["regs"]:
            continue
        hit = (n["regs"][0] in bases) if primary_only else bool(set(n["regs"]) & bases)
        if hit:
            out |= {s + 32 for s in n["spis"]}
    return out


def verdict_failures(acpi_nums, bases, mainline_nodes, stock_nodes):
    bad = []
    if set(acpi_nums) != EXPECT_ACPI:
        bad.append(f"acpi={sorted(acpi_nums)} != {sorted(EXPECT_ACPI)}")
    stock_primary = acpi_set_for(stock_nodes, bases, True)
    if stock_primary != EXPECT_ACPI:
        bad.append(f"stock-primary={sorted(stock_primary)} != {sorted(EXPECT_ACPI)}")
    if acpi_set_for(mainline_nodes, bases, True) != {492, 493}:
        bad.append(f"mainline-primary={sorted(acpi_set_for(mainline_nodes, bases, True))} != [492, 493]")
    if acpi_set_for(stock_nodes, bases, False) != {491, 492, 493, 497, 499}:
        bad.append(f"stock-anyreg={sorted(acpi_set_for(stock_nodes, bases, False))} != [491,492,493,497,499]")
    return bad


def main():
    TMP.mkdir(parents=True, exist_ok=True)
    try:
        for p in (DSL7, FRAG, AUDIT, MAINLINE, A71DTS, STOCKCAM, STOCKBASE):
            check(f"exists {p.relative_to(ROOT) if str(p).startswith(str(ROOT)) else p}", p.exists())
        dsl7 = DSL7.read_text(errors="ignore")
        span, body, wins, irqs = parse_camp(dsl7)
        check("CAMP span found", span is not None)
        check("CAMP _HID QCOM1435", bool(re.search(r'_HID\s*,\s*"QCOM1435"', body)))
        bases = [a for a, _ in wins]
        check("CAMP windows", bases == [0xAC40000, 0xAC42000, 0xAC4A000, 0xAC4B000], f"{[hex(b) for b in bases]}")
        nums = [n for n, _, _ in irqs]
        check("CAMP IRQs Edge/ActiveHigh {491,492,493}", sorted(nums) == sorted(EXPECT_ACPI) and
              all(t == "Edge" and p == "ActiveHigh" for _, t, p in irqs), f"{irqs}")
        if DSL6.exists():
            _, _, _, irqs6 = parse_camp(DSL6.read_text(errors="ignore"))
            check("merged6 CAMP IRQ set identical", sorted(n for n, _, _ in irqs6) == sorted(EXPECT_ACPI))
        else:
            skip("merged6 CAMP", "absent (skip-counted)")

        ml_text = MAINLINE.read_text(errors="ignore") + A71DTS.read_text(errors="ignore")
        check("mainline has no SPI459 / no 0xac40000 node",
              not re.search(r"\bGIC_SPI\s+459\b", ml_text) and "0xac40000" not in ml_text.lower())
        check("stock sdmmagpie.dtsi includes camera dtsi",
              'sdmmagpie-camera.dtsi' in STOCKBASE.read_text(errors="ignore"))
        ml_nodes = dt_nodes(MAINLINE)
        st_nodes = dt_nodes(STOCKCAM)
        bad = verdict_failures(nums, set(bases), ml_nodes, st_nodes)
        check("verdict condition (ACPI==stock-primary, mainline lacks 491, any-reg drags 497/499)",
              not bad, "; ".join(bad))

        # fragment: NEGATIVE zero-scope
        frag = FRAG.read_text(errors="ignore")
        code = blank_comments(frag)
        check("fragment zero-scope (no Device/Scope/Name/Method code tokens)",
              not re.search(r"\b(Device|Scope|Name|Method|ThermalZone|PowerResource|Processor)\s*\(", code))
        check("fragment states keep-491", "491" in frag and "NEGATIVE" in frag)

        # iasl compile of wrapped fragment (skip-counted if absent)
        iasl = shutil.which("iasl")
        if not iasl:
            skip("iasl fragment compile", "iasl absent (skip-counted)")
        else:
            wrap = TMP / "campfix-wrapped.dsl"
            wrap.write_text('DefinitionBlock ("TEST.aml","DSDT",1,"TEST","CAMPTEST",1) {\n' + frag + "\n}\n")
            r = subprocess.run([iasl, "-p", str(TMP / "campfix-wrapped"), str(wrap)],
                               capture_output=True, text=True, timeout=120)
            out = r.stdout + r.stderr
            m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?", out)
            errs = int(m.group(1)) if m else -1
            warns = int(m.group(2)) if m else -1
            check("iasl wrapped fragment 0 errors", errs == 0, f"errors={errs} warnings={warns} rc={r.returncode}")
            if warns:
                print("INFO iasl warnings: " + "; ".join(l.strip() for l in out.splitlines() if l.startswith("Warning")))

        # seed: flip an IRQ number in a scratch copy -> verdict must FAIL there
        seeded = dsl7.replace("0x000001EB", "0x000001EC", 1)
        check("seed flip applied", seeded != dsl7)
        seed_path = TMP / "seeded.dsl"
        seed_path.write_text(seeded)
        _, _, _, sirqs = parse_camp(seed_path.read_text(errors="ignore"))
        sbad = verdict_failures([n for n, _, _ in sirqs], set(bases), ml_nodes, st_nodes)
        check("seed detected (verdict FAILs on flipped copy)", bool(sbad), "; ".join(sbad[:2]))
    finally:
        shutil.rmtree(TMP, ignore_errors=True)
    print(f"SUMMARY fails={len(fails)} skips={skips} result={'FAIL' if fails else 'PASS'} scratch_cleaned={not TMP.exists()}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
