#!/usr/bin/env python3
"""GPU0 _CRS/_DOD lane harness (stdlib only; uses external `patch`+`iasl`).

Proposed patch only: applies patches/a71-dsl-gpu0-crs.patch to a TEMP
copy of acpi/a71-perfect.dsl under tmp/phase-gpu0crs/harness/ (sources
never modified) and checks:
  1. DT ground truth: sm7150.dtsi mdss subtree (15 four-cell regs,
     GIC_SPI 83 IRQ_TYPE_LEVEL_HIGH, mdss-local {0,4,12}),
     sm7150-samsung-a71.dts panel TLMM 11 reset / 10 TE / 69 / 64 rails.
  2. Sister proof: surya+a52q GPU0._CRS first window
     0x0AE00000+0x151000 + IRQ 0x73 Level/ActiveHigh, one GpioIo pin
     0x21, _DEP chain without \\_SB.GIO0, _DOD Package{0x24321} =
     AVS0 camera child _ADR, no _DOS anywhere in GPU0.
     Clone auto-created under tmp/phase-gpu0crs/ at Silicium@d95abf4.
  3. Patched GPU0: exactly one Memory32Fixed (sister window) whose
     base is the DT mdss reg base and whose span covers all 15 DT
     mdss regs; exactly one Interrupt {115} (=SPI83+32, in DT IRQ set,
     MMIO base in DT reg set); no GpioIo/GpioInt/_DEP under GPU0;
     _DOD stub Package{Zero} (not 0x24321); GPU0 device once.
  4. iasl: patched-alone 0 errors, warnings <= base-alone (reported).
  5. extra-gpu merge: naive append of the full fragment is a known
     merge note (6074: _CLS redefinition + MMU1 already in perfect).
     The documented replacement form -- drop the Package(0x04) _CLS
     line, insert only the fragment's Scope(GPU0) _CLS block, MMU1
     already present in a71-perfect.dsl -- must compile together
     with the patch: 0 errors, GPU0/MMU1/_CLS each once, no 2106.
  6. Seed control: patch with MMIO base +0x1000 (0x0AE01000, itself a
     DT mdp base, so exact-window assertion is load-bearing) must be
     rejected by check 3.

Usage: python3 scripts/test-gpu0-crs.py [--dtsi PATH] [--a71dts PATH]
       [--base DSL] [--patch FILE] [--extra-gpu DSL]
       [--surya DSL] [--a52q DSL]
Exit 0 = PASS, 1 = FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-gpu0crs" / "harness"
CLONE_DIR = ROOT / "tmp" / "phase-gpu0crs" / "Silicium-ACPI"
SISTER_COMMIT = "d95abf48088db3ee186d9c218d924fdfecd0673d"
DEFAULT_DTSI = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
DEFAULT_A71DTS = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
SISTER_WINDOW = (0x0AE00000, 0x00151000)
SISTER_IRQ = 0x73  # 115

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())
    if not ok:
        fails.append(label)


def info(text):
    print(f"INFO {text}")


def blank_comments(text):
    """Blank /* */ and // comments, preserve lengths/newlines."""
    def rep(m):
        return "".join("\n" if c == "\n" else " " for c in m.group(0))
    text = re.sub(r"/\*.*?\*/", rep, text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        i = 0
        while i < len(line) - 1:
            c = line[i]
            if c == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut] + " " * (len(line) - cut))
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def brace_match(text, open_idx):
    """Index just past the '}' matching text[open_idx]=='{', skipping
    strings and comments. Returns len(text) if unbalanced."""
    depth, i, n = 0, open_idx, len(text)
    while i < n:
        c = text[i]
        if c == '"':
            i += 1
            while i < n and text[i] != '"':
                i += 2 if text[i] == "\\" else 1
        elif text[i:i + 2] == "//":
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        elif text[i:i + 2] == "/*":
            j = text.find("*/", i)
            i = n if j < 0 else j + 2
            continue
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return n


def node_span(text, pattern):
    """(start,end,slice) of the {...} block following regex match."""
    m = re.search(pattern, text)
    if not m:
        return None
    open_idx = text.find("{", m.end())
    if open_idx < 0:
        return None
    end = brace_match(text, open_idx)
    return m.start(), end, text[m.start():end]


def span_at(text, start):
    open_idx = text.find("{", start)
    if open_idx < 0:
        return None
    end = brace_match(text, open_idx)
    return start, end, text[start:end]


def parse_regs(span_text):
    """All (base,size) from 4-cell reg entries in a DT span (1-cell
    port/endpoint regs such as <0> are skipped)."""
    regs = []
    for m in re.finditer(r"\breg\s*=\s*((?:<[^;{}]*>[\s,]*)+);", span_text, re.S):
        nums = []
        for t in re.findall(r"<([^>]*)>", m.group(1)):
            nums += [int(x, 0) for x in re.findall(r"0x[0-9a-fA-F]+|\d+", t)]
        if len(nums) >= 4 and len(nums) % 4 == 0:
            for i in range(0, len(nums), 4):
                regs.append((nums[i + 1], nums[i + 3]))
    return regs


def all_reg_bases(text):
    return {b for b, _ in parse_regs(text)}


def memory_windows(clean_text):
    """(base,size) pairs from Memory32Fixed descriptors."""
    out = []
    for m in re.finditer(r"Memory32Fixed\s*\(\s*\w+\s*,\s*(0x[0-9a-fA-F]+|\d+)\s*,\s*(0x[0-9a-fA-F]+|\d+)", clean_text):
        out.append((int(m.group(1), 0), int(m.group(2), 0)))
    return out


def interrupt_numbers(clean_text):
    """Numbers inside Interrupt (...) { ... } pin/IRQ lists."""
    nums = []
    for m in re.finditer(r"\bInterrupt\s*\(", clean_text):
        open_idx = clean_text.find("{", m.end())
        if open_idx < 0:
            continue
        end = brace_match(clean_text, open_idx)
        body = clean_text[open_idx:end]
        nums += [int(x, 0) for x in re.findall(r"0x[0-9a-fA-F]+|\d+", body)]
    return nums


def gpio_pins(clean_text):
    """Pin numbers from GpioIo/GpioInt pin lists."""
    pins = []
    for m in re.finditer(r"\bGpio(?:Io|Int)\s*\(", clean_text):
        window = clean_text[m.start():m.start() + 600]
        for bm in re.finditer(r"\{([^{}]*)\}", window):
            body = bm.group(1).strip()
            if body and re.fullmatch(r"[0-9a-fA-Fx,\s]+", body):
                pins += [int(x, 0) for x in re.findall(r"0x[0-9a-fA-F]+|\d+", body)]
                break
    return pins


def ensure_sisters(surya_path, a52q_path):
    if surya_path.exists() and a52q_path.exists():
        return True
    info("sister DSDTs missing; cloning Silicium-ACPI into tmp/phase-gpu0crs/")
    if not shutil.which("git"):
        return False
    CLONE_DIR.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["git", "clone", "--depth", "1",
                        "https://github.com/Project-Silicium/Silicium-ACPI",
                        str(CLONE_DIR)], capture_output=True, text=True, timeout=600)
    print((r.stdout or "")[-500:] + (r.stderr or "")[-500:])
    subprocess.run(["git", "-C", str(CLONE_DIR), "checkout", SISTER_COMMIT],
                   capture_output=True, text=True, timeout=300)
    return surya_path.exists() and a52q_path.exists()


def run_iasl(iasl, dsl_path, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl_path)],
                       capture_output=True, text=True, timeout=300)
    return (r.stdout or "") + (r.stderr or ""), r.returncode


def iasl_counts(out):
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        return tuple(int(x) for x in m.groups())
    return (len(re.findall(r"^Error", out, re.M)),
            len(re.findall(r"^Warning", out, re.M)),
            len(re.findall(r"^Remark", out, re.M)))


def apply_patch(base_text, patch_path, root_dir):
    """Copy base to <root_dir>/acpi/a71-perfect.dsl, apply patch -p1.
    Returns patched text or None."""
    dest_dir = root_dir / "acpi"
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "a71-perfect.dsl"
    dest.write_text(base_text)
    r = subprocess.run(["patch", "-p1", "--batch", "-d", str(root_dir),
                        "-i", str(patch_path.resolve())],
                       capture_output=True, text=True, timeout=120,
                       stdin=subprocess.DEVNULL)
    if r.returncode != 0:
        info(f"patch failed rc={r.returncode}: {(r.stdout or '')[-800:]} {(r.stderr or '')[-800:]}")
        return None
    return dest.read_text(errors="replace")


def eval_gpu0(text, dt_reg_bases, dt_acpi_irqs, mdss_regs, mdss_base):
    """Failing labels for a patched perfect-DSDT text (empty = ok)."""
    bad = []
    clean = blank_comments(text)
    n_gpu0 = len(re.findall(r"\bDevice\s*\(\s*GPU0\s*\)", clean))
    if n_gpu0 != 1:
        bad.append(f"gpu0-count={n_gpu0}")
    span = node_span(clean, r"Device\s*\(\s*GPU0\s*\)")
    if span is None:
        bad.append("gpu0-span-missing")
        return bad
    g = span[2]
    # _CRS body (first _CRS under GPU0; ends at its closing brace)
    crs_span = None
    m = re.search(r"Method\s*\(\s*_CRS\b", g)
    if m:
        crs_span = span_at(g, m.start())
    if crs_span is None:
        bad.append("gpu0-crs-missing")
        crs_body = ""
    else:
        crs_body = crs_span[2]
    wins = memory_windows(crs_body)
    if wins != [SISTER_WINDOW]:
        bad.append(f"window-exact-mismatch wins={[(hex(b), hex(s)) for b, s in wins]} "
                   f"want=[{hex(SISTER_WINDOW[0])}+{hex(SISTER_WINDOW[1])}]")
    for base, size in wins:
        if base not in dt_reg_bases:
            bad.append(f"mmio-base-not-in-dt-set 0x{base:08X}")
        if base != mdss_base:
            bad.append(f"mmio-base-not-mdss-base 0x{base:08X} want 0x{mdss_base:08X}")
        end = base + size
        for rb, rs in mdss_regs:
            if not (base <= rb and rb + rs <= end):
                bad.append(f"dt-reg-outside-window 0x{rb:08X}+0x{rs:X}")
    irqs = interrupt_numbers(crs_body)
    if irqs != [83 + 32]:
        bad.append(f"irq-exact-mismatch irqs={irqs} want=[115] (SPI83+32)")
    for irq in irqs:
        if irq not in dt_acpi_irqs:
            bad.append(f"irq-not-in-dt-set {irq}")
    if crs_body and not re.search(r"Interrupt\s*\([^)]*Level[^)]*ActiveHigh", crs_body, re.S):
        bad.append("irq-not-level-activehigh")
    if re.search(r"\bGpio(?:Io|Int)\s*\(", crs_body):
        bad.append(f"gpu0-crs-has-gpio pins={gpio_pins(crs_body)} (deferred)")
    if re.search(r"\b_DEP\b", g):
        bad.append("gpu0-has-dep (not added by patch)")
    if "_DOS" in g:
        bad.append("gpu0-has-dos (sisters have none)")
    dod = re.search(r"Name\s*\(\s*_DOD\s*,\s*Package\s*\(\s*0x01\s*\)\s*\{([^}]*)\}", g)
    if not dod:
        bad.append("gpu0-dod-stub-missing")
    elif dod.group(1).strip() != "Zero":
        bad.append(f"gpu0-dod-not-zero-stub body={dod.group(1).strip()!r}")
    if re.search(r"0x0*24321\b", g):
        bad.append("gpu0-contains-sister-avs0-id-0x24321")
    if "TODO" not in text[span[0]:span[1]]:
        bad.append("gpu0-dod-todo-marker-missing")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dtsi", type=Path, default=DEFAULT_DTSI)
    ap.add_argument("--a71dts", type=Path, default=DEFAULT_A71DTS)
    ap.add_argument("--base", type=Path, default=ROOT / "acpi/a71-perfect.dsl")
    ap.add_argument("--patch", type=Path, default=ROOT / "patches/a71-dsl-gpu0-crs.patch")
    ap.add_argument("--extra-gpu", type=Path, default=ROOT / "acpi/extra-gpu.dsl")
    ap.add_argument("--surya", type=Path,
                    default=CLONE_DIR / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
    ap.add_argument("--a52q", type=Path,
                    default=CLONE_DIR / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl")
    args = ap.parse_args()

    for p in (args.dtsi, args.a71dts, args.base, args.patch, args.extra_gpu):
        if not p.exists():
            print(f"FAIL missing-input {p}")
            return 1
    if not ensure_sisters(args.surya, args.a52q):
        print("FAIL sister-dsdt-not-available (clone failed; see above)")
        return 1
    for tool in ("iasl", "patch"):
        if not shutil.which(tool):
            print(f"FAIL tool-not-found {tool}")
            return 1

    dtsi = args.dtsi.read_text(errors="replace")
    a71dts = args.a71dts.read_text(errors="replace")
    base_text = args.base.read_text(errors="replace")
    patch_text = args.patch.read_text(errors="replace")
    gpu_text = args.extra_gpu.read_text(errors="replace")

    # ---------- 1. DT ground truth: mdss subtree ----------
    span = node_span(dtsi, r"display-subsystem@ae00000\b")
    check("dt-mdss-node-found", span is not None)
    if span is None:
        print(f"RESULT FAIL fails={fails}")
        return 1
    mdss_text = span[2]
    mdss_regs = parse_regs(mdss_text)
    info(f"mdss subtree 4-cell regs={len(mdss_regs)} "
         f"{[(hex(b), hex(s)) for b, s in mdss_regs]}")
    expected_regs = {
        (0x0AE00000, 0x1000), (0x0AE01000, 0x8F000), (0x0AEB0000, 0x2008),
        (0x0AE90000, 0x200), (0x0AE90200, 0x200), (0x0AE90400, 0x600),
        (0x0AE90A00, 0x600), (0x0AE91000, 0x600),
        (0x0AE94000, 0x400),
        (0x0AE94400, 0x200), (0x0AE94600, 0x280), (0x0AE94A00, 0x1E0),
        (0x0AE96400, 0x200), (0x0AE96600, 0x280), (0x0AE96A00, 0x1E0),
    }
    check("dt-mdss-15-regs", len(mdss_regs) == 15 and expected_regs <= set(mdss_regs),
          f"n={len(mdss_regs)} missing={sorted(set(expected_regs) - set(mdss_regs))}")
    mdss_base = 0x0AE00000
    check("dt-mdss-base-reg", (mdss_base, 0x1000) in mdss_regs)
    m_irq = re.search(r"interrupts\s*=\s*<\s*GIC_SPI\s+(\d+)\s+(\w+)\s*>", mdss_text)
    check("dt-mdss-irq-spi83-level-high",
          bool(m_irq) and int(m_irq.group(1)) == 83 and m_irq.group(2) == "IRQ_TYPE_LEVEL_HIGH",
          m_irq.group(0) if m_irq else "absent")
    # IRQ encoding constants (best-effort from DT bindings headers)
    try:
        linux_root = args.dtsi.resolve().parents[5]
        irq_h = (linux_root / "include/dt-bindings/interrupt-controller/irq.h").read_text(errors="replace")
        gic_h = (linux_root / "include/dt-bindings/interrupt-controller/arm-gic.h").read_text(errors="replace")
        check("dt-irq-type-level-high-eq4",
              bool(re.search(r"#define\s+IRQ_TYPE_LEVEL_HIGH\s+4\b", irq_h)))
        check("dt-gic-spi-eq0", bool(re.search(r"#define\s+GIC_SPI\s+0\b", gic_h)))
    except Exception as exc:  # headers not found: encoding quoted in audit
        info(f"irq.h/arm-gic.h not read ({exc}); LEVEL_HIGH=4 / GIC_SPI=0 per audit quote")
    local_irq = [int(x) for x in re.findall(r"\binterrupts\s*=\s*<\s*(\d+)\s*>", mdss_text)]
    check("dt-mdss-local-irqs-0-4-12", {0, 4, 12} <= set(local_irq),
          f"local={local_irq} (mdp0 dsi0-4 dp-12; mdss-local, not GIC SPI)")

    # panel pins (a71 dts)
    check("dt-panel-reset-tlmm11",
          bool(re.search(r"reset-gpios\s*=\s*<&tlmm\s+11\s+GPIO_ACTIVE_HIGH>", a71dts)))
    check("dt-panel-te-gpio10-mdp_vsync",
          bool(re.search(r'pins\s*=\s*"gpio10"', a71dts)) and '"mdp_vsync"' in a71dts)
    check("dt-panel-vddi-gpio69",
          bool(re.search(r"panel_vddi:.*?gpio\s*=\s*<&tlmm\s+69\b", a71dts, re.S)))
    check("dt-panel-vddr-gpio64",
          bool(re.search(r"panel_vddr:.*?gpio\s*=\s*<&tlmm\s+64\b", a71dts, re.S)))

    dt_reg_bases = all_reg_bases(dtsi) | all_reg_bases(a71dts)
    dt_acpi_irqs = {int(x) + 32 for x in re.findall(r"GIC_SPI\s+(\d+)", dtsi)}
    info(f"DT sets: reg-bases={len(dt_reg_bases)} acpi-irqs(SPI+32)={len(dt_acpi_irqs)}; "
         f"SPI83 -> ACPI {83 + 32} (0x73)")

    # ---------- 2. sister GPU0 proof ----------
    for label, path, expect_hid in (("surya", args.surya, "QCOM143A"),
                                    ("a52q", args.a52q, "QCOM083A")):
        text = path.read_text(errors="replace")
        gspan = node_span(text, r"Device\s*\(\s*GPU0\s*\)")
        check(f"sister-{label}-gpu0-found", gspan is not None)
        if gspan is None:
            continue
        g = blank_comments(gspan[2])
        check(f"sister-{label}-gpu0-hid-{expect_hid}", f'"{expect_hid}"' in g)
        wins = memory_windows(g)
        check(f"sister-{label}-gpu0-first-window",
              bool(wins) and wins[0] == SISTER_WINDOW,
              f"first={wins[0] if wins else None} all={[(hex(b), hex(s)) for b, s in wins]}")
        irqs = interrupt_numbers(g)
        check(f"sister-{label}-gpu0-irq-0x73-level-activehigh",
          bool(irqs) and irqs[0] == SISTER_IRQ
          and bool(re.search(r"Interrupt\s*\([^)]*Level[^)]*ActiveHigh", g, re.S)),
          f"irqs={[hex(x) for x in irqs]}")
        check(f"sister-{label}-gpu0-gpioio-pin-0x21",
              gpio_pins(g) == [0x21] and "\\_SB.GIO0" in gspan[2].replace("\\\\", "\\"),
              f"pins={gpio_pins(g)}")
        dep_m = re.search(r"Name\s*\(\s*_DEP\s*,\s*Package.*?\{([^}]*)\}", g, re.S)
        dep_body = dep_m.group(1) if dep_m else ""
        check(f"sister-{label}-gpu0-dep-no-gio0",
              bool(dep_m) and "GIO0" not in dep_body and "IMM0" in dep_body,
              f"_DEP body={dep_body.strip()[:160]!r}")
        dod_m = re.search(r"Name\s*\(\s*_DOD\s*,\s*Package\s*\(\s*0x01\s*\)\s*\{([^}]*)\}", g)
        check(f"sister-{label}-gpu0-dod-0x24321-avs0",
              bool(dod_m) and bool(re.search(r"0x0*24321\b", dod_m.group(1)))
              and bool(re.search(r"Device\s*\(\s*AVS0\s*\)", g))
              and bool(re.search(r"_ADR\s*,\s*0x00024321\b", g)),
              dod_m.group(1).strip() if dod_m else "absent")
        check(f"sister-{label}-gpu0-avstream-camera-child",
              "AVStream" in gspan[2] and "Camera" in gspan[2])
        check(f"sister-{label}-gpu0-no-dos", "_DOS" not in g)

    # ---------- 3. apply patch to temp copy; patched GPU0 assertions ----------
    SCRATCH.mkdir(parents=True, exist_ok=True)
    patched_text = apply_patch(base_text, args.patch, SCRATCH / "apply-root")
    check("patch-applies-cleanly", patched_text is not None)
    if patched_text is None:
        print(f"RESULT FAIL fails={fails}")
        return 1
    patched_path = SCRATCH / "patched.dsl"
    patched_path.write_text(patched_text)
    bad = eval_gpu0(patched_text, dt_reg_bases, dt_acpi_irqs, mdss_regs, mdss_base)
    check("patched-gpu0-crs-dod-traced", not bad, f"violations={bad}")
    # patch must not touch _CLS (extra-gpu owns that replacement)
    check("patch-leaves-cls-package04",
          bool(re.search(r"Name\s*\(\s*_CLS\s*,\s*Package\s*\(0x04\)", blank_comments(patched_text))))

    # ---------- 4. iasl: base vs patched ----------
    iasl = shutil.which("iasl")
    base_copy = SCRATCH / "base-alone.dsl"
    base_copy.write_text(base_text)
    out_base, _ = run_iasl(iasl, base_copy, SCRATCH / "base-alone")
    out_patched, rc_patched = run_iasl(iasl, patched_path, SCRATCH / "patched-alone")
    e_base, w_base, r_base = iasl_counts(out_base)
    e_pat, w_pat, r_pat = iasl_counts(out_patched)
    info(f"iasl base-alone    errors={e_base} warnings={w_base} remarks={r_base}")
    info(f"iasl patched-alone errors={e_pat} warnings={w_pat} remarks={r_pat} rc={rc_patched}")
    if e_pat:
        print(out_patched[-3000:])
    check("iasl-patched-0-errors", e_pat == 0 and rc_patched == 0, f"errors={e_pat}")
    check("iasl-no-new-warnings-vs-base", w_pat <= w_base, f"patched={w_pat} base={w_base}")
    check("aml-produced-patched", (SCRATCH / "patched-alone.aml").exists())

    # ---------- 5. extra-gpu merge (replacement form; naive = known note) ----------
    lines = patched_text.rstrip().splitlines()
    check("patched-ends-definitionblock-close", lines[-1].strip() == "}")
    body = "\n".join(lines[:-1]) + "\n"

    naive_path = SCRATCH / "merged-naive.dsl"
    naive_path.write_text(body + gpu_text.rstrip() + "\n}\n")
    out_naive, _ = run_iasl(iasl, naive_path, SCRATCH / "merged-naive")
    e_naive, w_naive, r_naive = iasl_counts(out_naive)
    info(f"MERGE-NOTE naive full extra-gpu append: errors={e_naive} warnings={w_naive} "
         f"remarks={r_naive} (6074 expected: _CLS redefinition + MMU1 already in "
         f"a71-perfect.dsl; not a FAIL -- see replacement form below)")

    body2, removed = re.subn(r"^[^\n]*Name\s*\(\s*_CLS\s*,\s*Package\s*\(0x04\)[^\n]*\n",
                             "", body, count=1, flags=re.M)
    # blank comments first: the fragment header comment itself quotes
    # "Scope(\_SB.GPU0) Name(_CLS,...)" and must not match.
    scope_span = node_span(blank_comments(gpu_text), r"Scope\s*\(\s*\\_SB\.GPU0\s*\)")
    check("extra-gpu-scope-gpu0-found", scope_span is not None and removed == 1,
          f"_CLS lines removed from temp copy={removed}")
    if scope_span is not None:
        repl_path = SCRATCH / "merged-repl.dsl"
        repl_path.write_text(body2 + scope_span[2].rstrip() + "\n}\n")
        out_repl, rc_repl = run_iasl(iasl, repl_path, SCRATCH / "merged-repl")
        e_repl, w_repl, r_repl = iasl_counts(out_repl)
        info(f"iasl merged-repl   errors={e_repl} warnings={w_repl} remarks={r_repl} rc={rc_repl}")
        if e_repl:
            print(out_repl[-3000:])
        check("iasl-merged-repl-0-errors", e_repl == 0 and rc_repl == 0, f"errors={e_repl}")
        check("iasl-merged-repl-no-new-warnings", w_repl <= w_base,
              f"merged={w_repl} base={w_base}")
        check("aml-produced-merged-repl", (SCRATCH / "merged-repl.aml").exists())
        check("merged-repl-no-2106-remark", "2106" not in out_repl)
        repl_text = repl_path.read_text(errors="replace")
        repl_clean = blank_comments(repl_text)
        for dev in ("GPU0", "MMU1"):
            n = len(re.findall(rf"\bDevice\s*\(\s*{dev}\s*\)", repl_clean))
            check(f"merged-repl-{dev}-once", n == 1, f"count={n}")
        # Scope(GPU0) _CLS sits outside the GPU0 device slice (inserted
        # at \_SB level before the DefinitionBlock close), so count
        # _CLS over the whole merged file: exactly one, Package03.
        n_cls = len(re.findall(r"\b_CLS\b", repl_clean))
        check("merged-repl-gpu0-cls-once-package03",
              n_cls == 1
              and bool(re.search(r"Scope\s*\(\s*\\_SB\.GPU0\s*\)\s*\{[^}]*_CLS\s*,\s*Package\s*\(0x03\)", repl_clean, re.S)),
              f"_CLS count={n_cls}")
        bad_repl = eval_gpu0(repl_text, dt_reg_bases, dt_acpi_irqs, mdss_regs, mdss_base)
        check("merged-repl-gpu0-crs-dod-still-traced", not bad_repl,
              f"violations={bad_repl}")

    # ---------- 6. seed control: MMIO base +0x1000 must FAIL ----------
    seed_patch_text = patch_text.replace("0x0AE00000", "0x0AE01000")
    check("seed-patch-differs", seed_patch_text != patch_text
          and "Memory32Fixed (ReadWrite, 0x0AE01000, 0x00151000)" in seed_patch_text)
    seed_patch = SCRATCH / "seed.patch"
    seed_patch.write_text(seed_patch_text)
    seed_root = SCRATCH / "seed-root"
    seeded_text = apply_patch(base_text, seed_patch, seed_root)
    check("seed-patch-applies", seeded_text is not None)
    if seeded_text is not None:
        seed_bad = eval_gpu0(seeded_text, dt_reg_bases, dt_acpi_irqs, mdss_regs, mdss_base)
        info(f"seed (+0x1000 base) violations={seed_bad}")
        check("seed-base-plus-0x1000-rejected",
              bool(seed_bad) and any("window-exact-mismatch" in b or "not-mdss-base" in b
                                     or "outside-window" in b for b in seed_bad),
              f"hits={[b for b in seed_bad if 'window' in b or 'mdss' in b]}")
        # note: 0x0AE01000 IS a DT reg base (mdp), so DT-set membership
        # alone would pass the seed; the exact-window/mdss-base and
        # DT-regs-covered assertions above are what reject it.

    print(f"RESULT {'FAIL' if fails else 'PASS'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
