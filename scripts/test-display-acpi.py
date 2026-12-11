#!/usr/bin/env python3
"""Display ACPI lane harness (stdlib only). NEGATIVE verdict lane.

Checks:
  1. DT parse: sm7150.dtsi mdss/mdp/dsi0/phy reg+IRQ, a71 dts panel
     reset/regulator phandles + TLMM pins, r07 fragment@138 cells
     (+ tlmm __fixups__) all present in the parsed sets.
  2. Fragment (negative route): comment-stripped fragment defines NO
     Device/Scope/_HID/_CRS; every MMIO base / IRQ / GPIO pin it does
     contain (none) must exist in the DT parse sets.
  3. Sister proof: cloned surya/a52q DSDTs contain no MDP/DSI/DSS/DISP
     device (grep count == 0, QDSS excluded as debug), while GPU0
     (QCOM143A / QCOM083A) bundles the 0x0AE00000 MDSS window, _DOD
     and MDP_REGS. Clone auto-created under tmp/phase-display/ at
     Silicium-ACPI@d95abf4 if missing.
  4. No duplicate device names vs a71-perfect.dsl + extra-gpu.dsl.
  5. Temp merged compile vs a71-perfect.dsl: iasl 0 errors.
  6. Seed control: an invented DISP device (bogus MMIO/IRQ/GPIO)
     written to a tmp copy must FAIL checks 2 (DT-set assertion).

Usage: python3 scripts/test-display-acpi.py [--dtsi PATH] [--a71dts PATH]
       [--r07 PATH] [--base DSL] [--fragment DSL] [--surya DSL] [--a52q DSL]
Exit 0 = PASS, 1 = FAIL.
"""
import argparse
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-display" / "harness"
CLONE_DIR = ROOT / "tmp" / "phase-display" / "Silicium-ACPI"
SISTER_COMMIT = "d95abf48088db3ee186d9c218d924fdfecd0673d"
DEFAULT_DTSI = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
DEFAULT_A71DTS = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
DEFAULT_R07 = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {label} {detail}".rstrip())
    if not ok:
        fails.append(label)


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


def parse_regs(span_text):
    """All (base,size) from 4-cell reg entries in a DT span."""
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
    """Pin numbers from GpioIo/GpioInt pin lists (braced group whose
    body is only numbers/commas, within 600 chars of the descriptor)."""
    pins = []
    for m in re.finditer(r"\bGpio(?:Io|Int)\s*\(", clean_text):
        window = clean_text[m.start():m.start() + 600]
        for bm in re.finditer(r"\{([^{}]*)\}", window):
            body = bm.group(1).strip()
            if body and re.fullmatch(r"[0-9a-fA-Fx,\s]+", body):
                pins += [int(x, 0) for x in re.findall(r"0x[0-9a-fA-F]+|\d+", body)]
                break
    return pins


def eval_fragment(frag_text, dt_reg_bases, dt_irq_set, dt_gpio_set):
    """Negative-route assertion. Returns list of failure labels."""
    clean = blank_comments(frag_text)
    bad = []
    devs = re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)", clean)
    if devs:
        bad.append(f"fragment-has-devices {devs}")
    if re.search(r"\bScope\s*\(", clean):
        bad.append("fragment-has-scope")
    if re.search(r"_\s*HID\b", clean):
        bad.append("fragment-has-_HID")
    mmio = [int(x, 16) for x in re.findall(r"Memory32Fixed\s*\(\s*\w+,\s*(0x[0-9a-fA-F]+)", clean)]
    for b in mmio:
        if b not in dt_reg_bases:
            bad.append(f"mmio-not-in-dt-set 0x{b:08X}")
    for irq in interrupt_numbers(clean):
        if irq not in dt_irq_set:
            bad.append(f"irq-not-in-dt-set {irq}")
    for pin in gpio_pins(clean):
        if pin not in dt_gpio_set:
            bad.append(f"gpio-not-in-dt-set {pin}")
    return bad


SEED_FRAGMENT = r"""
Scope (\_SB)
{
    Device (DISP)
    {
        Name (_HID, "QCOM143B")
        Name (_UID, Zero)
        Method (_CRS, 0, NotSerialized)
        {
            Return (ResourceTemplate ()
            {
                Memory32Fixed (ReadWrite, 0x0BADF000, 0x00001000)
                Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 999 }
                GpioIo (Exclusive, PullDown, 0x0000, 0x0000, IoRestrictionNone,
                    "\\_SB.GIO0", 0x00, ResourceConsumer, ,) { 121 }
            })
        }
    }
}
"""


def ensure_sisters(surya_path, a52q_path):
    if surya_path.exists() and a52q_path.exists():
        return True
    print("INFO sister DSDTs missing; cloning Silicium-ACPI into tmp/phase-display/")
    if not shutil.which("git"):
        return False
    r = subprocess.run(["git", "clone", "--depth", "1",
                        "https://github.com/Project-Silicium/Silicium-ACPI",
                        str(CLONE_DIR)], capture_output=True, text=True, timeout=600)
    print(r.stdout[-500:] + r.stderr[-500:])
    subprocess.run(["git", "-C", str(CLONE_DIR), "checkout", SISTER_COMMIT],
                   capture_output=True, text=True, timeout=300)
    return surya_path.exists() and a52q_path.exists()


def run_iasl(iasl, dsl_path, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl_path)],
                       capture_output=True, text=True, timeout=300)
    return r.stdout + r.stderr, r.returncode


def iasl_counts(out):
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    if m:
        return tuple(int(x) for x in m.groups())
    return (len(re.findall(r"^Error", out, re.M)),
            len(re.findall(r"^Warning", out, re.M)),
            len(re.findall(r"^Remark", out, re.M)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dtsi", type=Path, default=DEFAULT_DTSI)
    ap.add_argument("--a71dts", type=Path, default=DEFAULT_A71DTS)
    ap.add_argument("--r07", type=Path, default=DEFAULT_R07)
    ap.add_argument("--base", type=Path, default=ROOT / "acpi/a71-perfect.dsl")
    ap.add_argument("--fragment", type=Path, default=ROOT / "acpi/extra-display.dsl")
    ap.add_argument("--extra-gpu", type=Path, default=ROOT / "acpi/extra-gpu.dsl")
    ap.add_argument("--surya", type=Path,
                    default=CLONE_DIR / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
    ap.add_argument("--a52q", type=Path,
                    default=CLONE_DIR / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl")
    args = ap.parse_args()

    for p in (args.dtsi, args.a71dts, args.r07, args.base, args.fragment, args.extra_gpu):
        if not p.exists():
            print(f"FAIL missing-input {p}")
            return 1
    if not ensure_sisters(args.surya, args.a52q):
        print("FAIL sister-dsdt-not-available (clone failed; see above)")
        return 1
    if not shutil.which("iasl"):
        print("FAIL iasl-not-found")
        return 1

    dtsi = args.dtsi.read_text(errors="replace")
    a71dts = args.a71dts.read_text(errors="replace")
    r07 = args.r07.read_text(errors="replace")
    base_text = args.base.read_text(errors="replace")
    frag_text = args.fragment.read_text(errors="replace")
    gpu_text = args.extra_gpu.read_text(errors="replace")

    # ---------- 1. DT parse: mdss subtree ----------
    span = node_span(dtsi, r"display-subsystem@ae00000\b")
    check("dt-mdss-node-found", span is not None)
    if span is None:
        print(f"RESULT FAIL fails={fails}")
        return 1
    mdss_text = span[2]
    mdss_regs = parse_regs(mdss_text)
    print(f"INFO mdss subtree regs={[(hex(b), hex(s)) for b, s in mdss_regs]}")
    expected_regs = {
        (0x0AE00000, 0x1000),    # mdss itself, dtsi:1571
        (0x0AE01000, 0x8F000),   # mdp, dtsi:1594
        (0x0AEB0000, 0x2008),    # vbif, dtsi:1595
        (0x0AE90000, 0x200),     # dp ctrl, dtsi:1671
        (0x0AE94000, 0x400),     # dsi0 ctrl, dtsi:1757
        (0x0AE94400, 0x200),     # dsi0 phy, dtsi:1821
    }
    check("dt-mdss-regs", expected_regs <= set(mdss_regs),
          f"missing={sorted(set(expected_regs) - set(mdss_regs))}")
    spi = [int(x) for x in re.findall(r"GIC_SPI\s+(\d+)", mdss_text)]
    local_irq = [int(x) for x in re.findall(r"\binterrupts\s*=\s*<\s*(\d+)\s*>", mdss_text)]
    print(f"INFO mdss GIC_SPI={spi} local(zero/one-cell)={local_irq}")
    check("dt-mdss-irq-spi83", 83 in spi, f"spi={spi}")
    check("dt-mdss-local-irqs", {0, 4, 12} <= set(local_irq),
          f"local={local_irq} (mdp0 dsi0-4 dp-12)")

    # ---------- 1b. DT parse: a71 panel + r07 ----------
    tlmm_pins = {int(x) for x in re.findall(r"&tlmm\s+(\d+)\b", a71dts)}
    tlmm_pins |= {int(x) for x in re.findall(r'"gpio(\d+)"', a71dts)}
    print(f"INFO a71dts tlmm pins parsed={len(tlmm_pins)}")
    for pin, what in ((11, "panel reset"), (10, "panel TE"), (69, "OCTA vddi"), (64, "OCTA vddr")):
        check(f"dt-tlmm-{pin}-{what.replace(' ', '-')}", pin in tlmm_pins)
    check("dt-panel-reset-tlmm11", bool(re.search(r"reset-gpios\s*=\s*<&tlmm\s+11\s+GPIO_ACTIVE_HIGH>", a71dts)))
    check("dt-panel-vddi-phandle", "<&panel_vddi>" in a71dts and "<&panel_vddr>" in a71dts)
    check("dt-panel-vddi-gpio69", bool(re.search(r"panel_vddi:.*?gpio\s*=\s*<&tlmm\s+69\b", a71dts, re.S)))
    check("dt-panel-vddr-gpio64", bool(re.search(r"panel_vddr:.*?gpio\s*=\s*<&tlmm\s+64\b", a71dts, re.S)))
    check("dt-dsi-lanes-0123", bool(re.search(r"data-lanes\s*=\s*<\s*0\s+1\s+2\s+3\s*>", a71dts)))
    check("dt-te-mdp_vsync-mux", '"gpio10"' in a71dts and '"mdp_vsync"' in a71dts)

    r07_span = node_span(r07, r"fragment@138\b")
    check("dt-r07-fragment138-found", r07_span is not None)
    if r07_span:
        cell_reset = re.search(r"qcom,platform-reset-gpio\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+)", r07_span[2])
        cell_te = re.search(r"qcom,platform-te-gpio\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+)", r07_span[2])
        check("dt-r07-reset-0xb", bool(cell_reset) and int(cell_reset.group(1), 16) == 0xB,
              cell_reset.group(0) if cell_reset else "absent")
        check("dt-r07-te-0xa", bool(cell_te) and int(cell_te.group(1), 16) == 0xA,
              cell_te.group(0) if cell_te else "absent")
        check("dt-r07-cmd-mode-1080x2400",
              '"dsi_cmd_mode"' in r07_span[2] and "<0x438>" in r07_span[2] and "<0x960>" in r07_span[2])
    check("dt-r07-tlmm-fixup-frag138",
          "/fragment@138/__overlay__/ss_dsi_panel_S6E3FA9_AMB667UM06_FHD:qcom,platform-reset-gpio:0" in r07)
    check("dt-r07-vddi-0x45", bool(re.search(r"fixed_reg_octa_vddi\s*\{[^}]*gpio\s*=\s*<\s*0xffffffff\s+0x45\b", r07, re.S)))
    check("dt-r07-vddr-0x40", bool(re.search(r"fixed_reg_octa_vddr\s*\{[^}]*gpio\s*=\s*<\s*0xffffffff\s+0x40\b", r07, re.S)))

    dt_reg_bases = all_reg_bases(dtsi) | all_reg_bases(a71dts) | {b for b, _ in mdss_regs}
    dt_irq_set = {int(x) + 32 for x in re.findall(r"GIC_SPI\s+(\d+)", dtsi)} | set(local_irq)
    dt_gpio_set = tlmm_pins | {0xB, 0xA, 0x45, 0x40, 0x42}
    print(f"INFO DT sets: reg-bases={len(dt_reg_bases)} acpi-irqs(incl SPI+32)={len(dt_irq_set)} "
          f"gpio-pins={len(dt_gpio_set)}; mdss SPI83 -> ACPI {83 + 32} (0x73)")

    # ---------- 2. fragment negative assertions ----------
    frag_bad = eval_fragment(frag_text, dt_reg_bases, dt_irq_set, dt_gpio_set)
    check("fragment-no-devices-negative", not frag_bad, f"violations={frag_bad}")
    clean = blank_comments(frag_text)
    n_dev = len(re.findall(r"\bDevice\s*\(", clean))
    n_scope = len(re.findall(r"\bScope\s*\(", clean))
    n_mmio = len(re.findall(r"Memory32Fixed", clean))
    n_int = len(re.findall(r"\bInterrupt\s*\(", clean))
    n_gpio = len(re.findall(r"\bGpio(?:Io|Int)\s*\(", clean))
    print(f"INFO fragment: Device={n_dev} Scope={n_scope} Memory32Fixed={n_mmio} "
          f"Interrupt={n_int} Gpio={n_gpio}")

    # ---------- 3. sister grep proof ----------
    for label, path, expect_hid in (("surya", args.surya, "QCOM143A"),
                                    ("a52q", args.a52q, "QCOM083A")):
        text = path.read_text(errors="replace")
        devs = re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)", text)
        disp_devs = [d for d in devs
                     if re.search(r"MDP|DSI|DISP|MDSS", d) or re.fullmatch(r"DSS\d+", d)]
        mdp_word = len(re.findall(r"\bMDP\b", text))
        dss0 = len(re.findall(r"\bDSS0\b", text))
        print(f"INFO {label}: devices={len(devs)} display-named={disp_devs} "
              f"\\bMDP\\b={mdp_word} DSS0={dss0} (QDSS debug excluded, not display)")
        check(f"sister-{label}-no-display-device", not disp_devs and mdp_word == 0 and dss0 == 0,
              f"display-devices={disp_devs} MDP={mdp_word} DSS0={dss0}")
        gpu_span = node_span(text, r"Device\s*\(\s*GPU0\s*\)")
        check(f"sister-{label}-gpu0-found", gpu_span is not None)
        if gpu_span:
            g = gpu_span[2]
            check(f"sister-{label}-gpu0-hid-{expect_hid}", f'"{expect_hid}"' in g)
            check(f"sister-{label}-gpu0-mdss-window",
                  "0x0AE00000" in g and "0x00151000" in g,
                  "MDSS 0x0AE00000/0x151000 inside GPU0._CRS")
            check(f"sister-{label}-gpu0-dod-mdp_regs",
                  "_DOD" in g and "MDP_REGS" in g,
                  "_DOD + RESI/MDP_REGS inside GPU0")

    # ---------- 4. duplicate names vs perfect + extra-gpu ----------
    frag_devs = set(re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)", blank_comments(frag_text)))
    base_devs = set(re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)", blank_comments(base_text)))
    gpu_devs = set(re.findall(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)", blank_comments(gpu_text)))
    dup = frag_devs & (base_devs | gpu_devs)
    print(f"INFO frag-devs={sorted(frag_devs)} perfect-devs={len(base_devs)} extra-gpu-devs={sorted(gpu_devs)}")
    check("duplicate-names=0", not dup, f"dup={sorted(dup)}")

    # ---------- 5. temp merged compile vs perfect snapshot ----------
    SCRATCH.mkdir(parents=True, exist_ok=True)
    lines = base_text.rstrip().splitlines()
    check("base-ends-definitionblock-close", lines[-1].strip() == "}", f"(last line {len(lines)})")
    if fails:
        print(f"RESULT FAIL fails={fails}")
        return 1
    merged = SCRATCH / "merged-display.dsl"
    merged.write_text("\n".join(lines[:-1]) + "\n" + frag_text.rstrip() + "\n}\n")
    base_copy = SCRATCH / "base-alone.dsl"
    base_copy.write_text(base_text)
    iasl = shutil.which("iasl")
    out_base, _ = run_iasl(iasl, base_copy, SCRATCH / "base-alone")
    out_merged, rc_merged = run_iasl(iasl, merged, SCRATCH / "merged-display")
    e_base, w_base, r_base = iasl_counts(out_base)
    e_merged, w_merged, r_merged = iasl_counts(out_merged)
    print(f"INFO iasl base-alone errors={e_base} warnings={w_base} remarks={r_base}")
    print(f"INFO iasl merged errors={e_merged} warnings={w_merged} remarks={r_merged} rc={rc_merged}")
    if e_merged:
        print(out_merged[-3000:])
    check("iasl-merged-0-errors", e_merged == 0 and rc_merged == 0, f"errors={e_merged}")
    check("iasl-no-new-warnings", w_merged <= w_base, f"merged={w_merged} base={w_base}")
    check("aml-produced", (SCRATCH / "merged-display.aml").exists())

    # ---------- 6. seed control: invented device must FAIL ----------
    seed_path = SCRATCH / "seeded-fragment.dsl"
    seed_path.write_text(SEED_FRAGMENT)
    seed_bad = eval_fragment(SEED_FRAGMENT, dt_reg_bases, dt_irq_set, dt_gpio_set)
    dtset_hits = [b for b in seed_bad if "-in-dt-set" in b]
    print(f"INFO seed fragment violations={seed_bad}")
    check("seed-invented-device-rejected",
          bool(seed_bad) and bool(dtset_hits),
          f"DT-set assertion hits={dtset_hits}")
    print(f"INFO seed file (tmp only, never merged into sources): {seed_path}")

    print(f"RESULT {'FAIL' if fails else 'PASS'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
