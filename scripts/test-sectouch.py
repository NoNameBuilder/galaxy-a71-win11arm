#!/usr/bin/env python3
"""Proof harness for acpi/extra-sectouch.dsl (SEC Y771 touch emit adjudication).

Stdlib only. Verdict under test (acpi/SECTOUCH-AUDIT.md): SEC Y771 driver
FOUND (S6SY761Touch.inf -> ACPI\\SCSY0761, HIDClass/KMDF, ntdevlabs/
exynos9810-woa@6e2cacf) but device NO-EMIT, zero-scope fragment. The CY
lane's "pin 9 double-claim untraced" blocker is resolved as a REAL
double-claim in a single ACPI config: r07 frag35+88+147 are cumulative
fragments of ONE dtbo (all target qupv3_se7_i2c), final merged DT enables
ST+Synaptics+SEC together, and `touch=` is a kernel-cmdline probe gate
(ST/Syn check_assigned_tp; SEC ungated), not a per-population .dtbo
selection. TSC1 (ST) already claims GpioInt pin 9 Exclusive in merged7;
a TSC2 (SEC) would double-claim it with no traced arbitration precedent
and no _STA population signal (\\_SB.SOID/PLST unassigned).

Method (stated): LIVE mode when lane clones exist in tmp/phase-sectouch/
(kernel-a71@1ba7a90 LineageOS a71 kernel, exynos9810-woa@6e2cacf):
r07 frag35/88/147 + touch-gate sources + SEC INF/TSP0 recomputed from
clone bytes. Fallbacks (WARN, stated): local checkouts under
/home/signalss/a71-mainline/ for DT; RECORDED constants from
TOUCH-AUDIT.md/TOUCHWIN-AUDIT.md post-cleanup. Base DSDT snapshot:
acpi/merged7/a71-merged7.dsl preferred (landed mid-lane by DQ merge7
lane, already contains CY TSC1 transplant), else acpi/merged6/...
(then extra-touchwin TSC1 transplanted in temp merge). Snapshot copy +
sha256 recorded at run start under tmp/phase-sectouch/.

Asserts: DT truth from r07+mainline parse (sec 0x48/9/no-reset, st
0x49/9/8, synaptics 0x20/9/8; frag147 disables only Imagis/Melfas);
single-dtbo cumulative proof (symbols qupv3_se7_i2c=frag35+88+147);
touch= gate presence (input.h __setup, ST/Syn calls, SEC 0 gate hits);
every touch-context TLMM9 claim enumerated; SEC INF bind + TSP0 Exynos
form (LIVE/RECORDED); fragment zero devices in code; ST TSC1 (extra-
touchwin and base) unchanged 0x49/I2C8/pin9/pin8 Exclusive; base pin-9
GpioInt claims == TSC1 only; no SOID/PLST assignment in base; temp
merged (snapshot + sectouch, + touchwin if base lacks TSC1) iasl 0
errors, TSC1 x1 / TSC2 x0 / SCSY0761 x0 dup0; audit tokens.

--seed: appends Device(TSC2) _HID SCSY0761 addr 0x0049 (FTS addr
collision) GpioInt Exclusive pin 9 to a temp fragment copy; frag-
negative + frag-sec-addr + pin9-double-claim must FAIL -> exit 1.
Pristine files never modified.

Usage: python3 scripts/test-sectouch.py [--seed] [--keep-tmp]
Exit 1 on any FAIL (seed mode is expected to FAIL).
"""
import argparse
import hashlib
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRAGMENT = ROOT / "acpi" / "extra-sectouch.dsl"
TOUCHWIN = ROOT / "acpi" / "extra-touchwin.dsl"
AUDIT = ROOT / "acpi" / "SECTOUCH-AUDIT.md"
SCRATCH = ROOT / "tmp" / "phase-sectouch"
KERNEL_CLONE = SCRATCH / "kernel-a71"
EXYNOS_CLONE = SCRATCH / "exynos9810-woa"
LOCAL_R07 = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
LOCAL_MAINLINE = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
BASE_CANDIDATES = [ROOT / "acpi" / "merged7" / "a71-merged7.dsl",
                   ROOT / "acpi" / "merged6" / "a71-merged6.dsl"]

DT_TRUTH = {"sec": (0x48, 9, None), "st": (0x49, 9, 8), "synaptics": (0x20, 9, 8)}
# RECORDED fallbacks (TOUCH-AUDIT.md / TOUCHWIN-AUDIT.md), used only when
# lane clones / local DT checkouts are absent. Stated in WARN lines.
RECORDED = {
    "r07": {"sec": (0x48, 9, None), "st": (0x49, 9, 8), "synaptics": (0x20, 9, 8)},
    "mainline": {"sec": (0x48, 9, None), "st": (0x49, 9, 8)},
    "gate": {"input_h_lines": "546-614", "st_call": "fts.c:4448", "syn_call": "synaptics_dsx_i2c.c:483", "sec_hits": 0},
    "inf": ("ntdevlabs/exynos9810-woa@6e2cacf15f6", "drivers/S6SY761Touch/S6SY761Touch.inf",
            "ACPI\\SCSY0761", "HIDClass", "KmdfService=S6SY761Touch", "AddService=S6SY761Touch"),
    "tsp0": ("Star2Lte DSDT TSP0", '"SCSY0761"', "0x0048", "\\\\_SB.I2C0", "76"),
}
counts = {"PASS": 0, "FAIL": 0, "WARN": 0}


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        for i, ch in enumerate(line):
            if ch == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
        out.append(line[:cut])
    return "\n".join(out)


def block_at(text, open_idx):
    i = text.index("{", open_idx)
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    return text[i:]


def device_blocks(code, name):
    return [block_at(code, m.start()) for m in
            re.finditer(r"Device\s*\(\s*" + re.escape(name) + r"\s*\)", code)]


def all_device_blocks(code):
    return [(m.group(1), block_at(code, m.start())) for m in
            re.finditer(r"Device\s*\(\s*([A-Z0-9_]+)\s*\)", code)]


def serial_and_pins(blk):
    sb = re.search(r"(I2c|Spi)SerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+|\d+)[^)]*?\"(\\\\_[^\"]+)\"", blk, re.S)
    res = {}
    for kind in ("GpioInt", "GpioIo"):
        pins = []
        for m in re.finditer(kind + r"\s*\(", blk):
            brace = blk.find("{", m.start())
            if brace >= 0:
                pins += [int(t, 0) for t in re.findall(r"0x[0-9A-Fa-f]+|\d+", blk[brace:blk.find("}", brace)])]
        res[kind] = pins
    hid = re.search(r'_HID,\s*"([^"]+)"', blk)
    excl = bool(re.search(r"GpioInt\s*\([^)]*Exclusive", blk, re.S))
    return {"hid": hid.group(1) if hid else None,
            "bus": sb.group(1) if sb else None,
            "addr": int(sb.group(2), 0) if sb else None,
            "ctrl": sb.group(3) if sb else None,
            "gpioint": res["GpioInt"], "gpioio": res["GpioIo"], "exclusive": excl}


def decode_inf(p):
    b = Path(p).read_bytes()
    for enc in ("utf-16", "utf-8"):
        try:
            t = b.decode(enc)
            if "Provider" in t or "Class" in t:
                return t
        except Exception:
            pass
    return b.decode("latin1", errors="ignore")


def node_block(code, name):
    m = re.search(re.escape(name) + r"\s*\{", code)
    return block_at(code, m.start()) if m else ""


def frag_block(code, frag):
    """First fragment@N definition block (the __overlay__ one in r07 body)."""
    for m in re.finditer(re.escape(frag) + r"\s*\{", code):
        blk = block_at(code, m.start())
        if "__overlay__" in blk:
            return blk
    return ""


def r07_touch_parse(code):
    """(fam -> (addr, irq, reset)) from r07 frag35/frag88 touch nodes."""
    out = {}
    specs = [("fragment@35", "st_fts@49", "st", "st,irq-gpio", "st,reset-gpio"),
             ("fragment@35", "synaptics_dsx@20", "synaptics", "synaptics,irq-gpio", "synaptics,reset-gpio"),
             ("fragment@88", "touchscreen@48", "sec", "sec,irq_gpio", "reset-gpio")]
    for frag, node, fam, irqprop, rstprop in specs:
        fb = frag_block(code, frag)
        blk = node_block(fb, node) if fb else ""
        if not blk:
            continue
        reg = re.search(r"reg\s*=\s*<\s*(0x[0-9a-fA-F]+)", blk)
        irq = re.search(re.escape(irqprop) + r"\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+|\d+)", blk)
        rst = re.search(re.escape(rstprop) + r"\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+|\d+)", blk)
        out[fam] = (int(reg.group(1), 0) if reg else None,
                    int(irq.group(1), 0) if irq else None,
                    int(rst.group(1), 0) if rst else None)
    return out


def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)], capture_output=True, text=True, timeout=300)
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", r.stdout + r.stderr)
    return tuple(int(x) for x in m.groups()) if m else None


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true",
                    help="append TSC2/SCSY0761 addr 0x49 (FTS collision) to temp fragment; must FAIL (exit 1)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)

    for p, what in ((FRAGMENT, "fragment"), (TOUCHWIN, "touchwin fragment"), (AUDIT, "audit")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    base_path = next((c for c in BASE_CANDIDATES if c.exists()), None)
    if base_path is None:
        emit("FAIL", "input", f"no base DSDT (merged7/merged6) found: {BASE_CANDIDATES}")
    if counts["FAIL"]:
        print("RESULT FAIL")
        return 1

    live_kernel = (KERNEL_CLONE / "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts").exists()
    live_exynos = (EXYNOS_CLONE / "drivers/S6SY761Touch/S6SY761Touch.inf").exists()
    print(f"INFO mode kernel-clone={'LIVE' if live_kernel else 'fallback'} exynos-clone={'LIVE' if live_exynos else 'RECORDED'}")
    if args.seed:
        print("INFO SEED MODE: TSC2 SCSY0761 addr 0x49 (FTS collision) + Exclusive pin9 must FAIL")

    # Snapshot base (sha recorded; protects run vs parallel-lane edits).
    SCRATCH.mkdir(parents=True, exist_ok=True)
    snap = SCRATCH / "snapshot-base.dsl"
    snap.write_bytes(base_path.read_bytes())
    snap_sha = hashlib.sha256(snap.read_bytes()).hexdigest()
    base_raw = snap.read_text(errors="ignore")
    base_code = blank_comments(base_raw)
    base_has_tsc1 = len(device_blocks(base_code, "TSC1")) == 1
    print(f"INFO base snapshot={base_path.relative_to(ROOT)} sha256={snap_sha[:16]} bytes={snap.stat().st_size} "
          f"has_TSC1={base_has_tsc1} (merged7 preferred; merged6 fallback transplants touchwin)")

    # --- 1. DT truth: r07 frag35/frag88 (+ frag147 final states) ---
    r07_path = KERNEL_CLONE / "arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"
    r07_src = "clone" if live_kernel else ("local checkout" if LOCAL_R07.exists() else None)
    if r07_src:
        rp = r07_path if live_kernel else LOCAL_R07
        r07_code = blank_comments(rp.read_text(errors="ignore"))
        parsed = r07_touch_parse(r07_code)
        for fam in ("sec", "st", "synaptics"):
            got, exp = parsed.get(fam), RECORDED["r07"][fam]
            emit("PASS" if got == exp else "FAIL", "dt-r07",
                 f"r07-{fam}: addr/irq/reset={got} (expect {exp}; src={r07_src})")
        f147 = frag_block(r07_code, "fragment@147")
        states = {}
        for node in ("touchscreen@50", "mms_ts@48", "touchscreen@48"):
            blk = node_block(f147, node)
            st = re.search(r'status\s*=\s*"([^"]+)"', blk)
            states[node] = st.group(1) if st else None
        exp_states = {"touchscreen@50": "disabled", "mms_ts@48": "disabled", "touchscreen@48": "ok"}
        emit("PASS" if states == exp_states else "FAIL", "dt-r07-frag147",
             f"frag147 final states={states} (expect {exp_states}: only Imagis/Melfas disabled)")
        # SEC node: explicit status ok in frag88 AND frag147; no reset prop at all.
        f88_sec = node_block(frag_block(r07_code, "fragment@88"), "touchscreen@48")
        emit("PASS" if '"ok"' in f88_sec and "reset" not in f88_sec else "FAIL", "dt-r07-sec-noreset",
             "frag88 touchscreen@48: status ok, no reset-gpio prop (SEC no-reset form)")
        # Single-dtbo cumulative proof: __symbols__ se7 target lists frag35+88+147.
        sym = re.search(r'qupv3_se7_i2c\s*=\s*([^;]+);', r07_code)
        exp_sym = "/fragment@35:target:0\", \"/fragment@88:target:0\", \"/fragment@147:target:0"
        emit("PASS" if sym and exp_sym in sym.group(1) else "FAIL", "dt-r07-single-dtbo",
             f"__symbols__ qupv3_se7_i2c frag35+88+147 same target (cumulative ONE dtbo, not exclusive dtbos): {sym.group(1).strip() if sym else None}")
        # Every touch-context TLMM9 claim in r07 (frag35 st/syn, frag88 imagis/melfas/sec).
        claims = []
        for frag, node in (("fragment@35", "st_fts@49"), ("fragment@35", "synaptics_dsx@20"),
                           ("fragment@88", "touchscreen@50"), ("fragment@88", "mms_ts@48"),
                           ("fragment@88", "touchscreen@48")):
            blk = node_block(frag_block(r07_code, frag), node)
            for m in re.finditer(r"(?:irq-gpio|irq_gpio|interrupts)\s*=\s*<\s*(?:0xffffffff\s+)?(0x9|\d+)\s", blk):
                claims.append((node, int(m.group(1), 0)))
        emit("PASS" if claims and all(p == 9 for _, p in claims) and len(claims) >= 5 else "FAIL",
             "dt-r07-pin9-claims", f"r07 touch-context pin9 claims={claims} (all populations IRQ TLMM9)")
    else:
        emit("WARN", "dt-r07", f"no r07 DTS (clone/local absent); RECORDED sec={RECORDED['r07']['sec']} "
             f"st={RECORDED['r07']['st']} synaptics={RECORDED['r07']['synaptics']} (TOUCH-AUDIT.md)")

    # --- 2. DT truth: mainline a715f/a71 nodes co-enabled ---
    if LOCAL_MAINLINE.exists():
        mc = blank_comments(LOCAL_MAINLINE.read_text(errors="ignore"))
        mout = {}
        for m in re.finditer(r"touchscreen@(48|49)\s*\{", mc):
            blk = block_at(mc, m.start())
            comp = re.search(r'compatible\s*=\s*"([^"]+)"', blk)
            irq = re.search(r"interrupts\s*=\s*<\s*(\d+)", blk)
            rst = re.search(r"reset-gpios\s*=\s*<\s*&\w+\s+(\d+)", blk)
            fam = "sec" if comp and "s6sy761" in comp.group(1) else "st"
            mout[fam] = (int(m.group(1), 16), int(irq.group(1)) if irq else None,
                         int(rst.group(1)) if rst else None)
        for fam, exp in RECORDED["mainline"].items():
            emit("PASS" if mout.get(fam) == exp else "FAIL", "dt-mainline",
                 f"mainline-{fam}: {mout.get(fam)} (expect {exp}; both nodes under one &i2c7 = co-enabled)")
    else:
        emit("WARN", "dt-mainline", f"mainline DTS absent; RECORDED {RECORDED['mainline']} (TOUCH-AUDIT.md)")

    # --- 3. touch= gate: cmdline probe gate, SEC ungated ---
    input_h = KERNEL_CLONE / "include/linux/input.h"
    fts_c = KERNEL_CLONE / "drivers/input/touchscreen/st/fts.c"
    syn_c = KERNEL_CLONE / "drivers/input/touchscreen/synaptics_dsx/synaptics_dsx_i2c.c"
    sec_dir = KERNEL_CLONE / "drivers/input/touchscreen/sec_ts"
    if live_kernel and input_h.exists() and fts_c.exists() and syn_c.exists():
        ih = input_h.read_text(errors="ignore")
        ok_gate = '__setup("touch"' in ih and "check_assigned_tp" in ih
        ok_st = "st_check_assigned_tp" in fts_c.read_text(errors="ignore") and "qcom,i2c-touch-active" in fts_c.read_text(errors="ignore")
        ok_syn = "synaptics_check_assigned_tp" in syn_c.read_text(errors="ignore")
        sec_hits = 0
        if sec_dir.is_dir():
            for p in sec_dir.rglob("*"):
                if p.is_file():
                    sec_hits += p.read_text(errors="ignore").count("check_assigned")
        emit("PASS" if ok_gate and ok_st and ok_syn else "FAIL", "touch-gate",
             f"input.h __setup touch + check_assigned_tp: {ok_gate}; ST gate call: {ok_st}; Syn gate call: {ok_syn}; "
             f"SEC gate hits={sec_hits} (expect 0: SEC probes ungated, fails I2C reads on non-SEC units)")
        emit("PASS" if sec_hits == 0 else "FAIL", "touch-gate-sec-ungated",
             "touch= is a probe-time driver gate in ONE merged DT, NOT a .dtbo selection")
    else:
        emit("WARN", "touch-gate", f"kernel clone absent; RECORDED {RECORDED['gate']} (PHASE3B.md:111-127)")

    # --- 4. SEC driver INF + TSP0 construct (LIVE/RECORDED) ---
    if live_exynos:
        inf = EXYNOS_CLONE / "drivers/S6SY761Touch/S6SY761Touch.inf"
        t = decode_inf(inf)
        ok = all(s in t for s in ("ACPI\\SCSY0761", "Class=HIDClass", "KmdfService=S6SY761Touch",
                                  "AddService=S6SY761Touch", "mshidkmdf"))
        emit("PASS" if ok else "FAIL", "sec-inf",
             "S6SY761Touch.inf binds ACPI\\SCSY0761 HIDClass/KMDF service S6SY761Touch (LIVE clone @6e2cacf)")
        readme = (EXYNOS_CLONE / "drivers/S6SY761Touch/README.md").read_text(errors="ignore")
        emit("PASS" if "Not deployed or hardware-qualified" in readme else "FAIL", "sec-inf-unqualified",
             "README: 'Not deployed or hardware-qualified' (unblock artifact: signed on-device proof missing)")
        dsdt = EXYNOS_CLONE / "firmware/Platform/Star2LtePkg/AcpiTables/Dsdt.asl"
        if dsdt.exists():
            dc = blank_comments(dsdt.read_text(errors="ignore"))
            tsp = device_blocks(dc, "TSP0")
            s = serial_and_pins(tsp[0]) if tsp else {}
            ok = s.get("hid") == "SCSY0761" and s.get("addr") == 0x48 and "I2C0" in (s.get("ctrl") or "") \
                and bool(re.search(r"Interrupt\s*\([^)]*Level,\s*ActiveLow,\s*Exclusive[^)]*\)\s*\{\s*76\s*\}", tsp[0], re.S)) \
                and "Memory32Fixed" in tsp[0]
            emit("PASS" if ok else "FAIL", "sec-tsp0-form",
                 f"Star2Lte TSP0: HID={s.get('hid')} addr={s.get('addr')} ctrl={s.get('ctrl')} GIC IRQ76 Exclusive + MMIO "
                 f"(Exynos9810 form, no GpioInt/sister form): {ok}")
        else:
            emit("WARN", "sec-tsp0-form", f"TSP0 Dsdt.asl absent in sparse clone; RECORDED {RECORDED['tsp0']}")
    else:
        emit("WARN", "sec-inf", f"exynos clone absent; RECORDED {RECORDED['inf']} + {RECORDED['tsp0']} (TOUCHWIN-AUDIT.md)")

    # --- 5. fragment shape + ST TSC1 unchanged ---
    frag_raw = FRAGMENT.read_text(errors="ignore")
    if args.seed:
        frag_raw += (
            '\nScope (\\_SB)\n{\n        Device (TSC2)\n        {\n'
            '            Name (_HID, "SCSY0761")\n'
            '            Name (_DEP, Package (0x03) { \\_SB.GIO0, \\_SB.I2C8, \\_SB.PEP0 })\n'
            '            Method (_CRS, 0, NotSerialized)\n            {\n'
            '                Name (RBUF, ResourceTemplate ()\n                {\n'
            '                    I2cSerialBusV2 (0x0049, ControllerInitiated, 0x00061A80,\n'
            '                        AddressingMode7Bit, "\\\\_SB.I2C8",\n'
            '                        0x00, ResourceConsumer, , Exclusive,\n                        )\n'
            '                    GpioInt (Level, ActiveLow, Exclusive, PullUp, 0x0000,\n'
            '                        "\\\\_SB.GIO0", 0x00, ResourceConsumer, ,\n                        )\n'
            '                        { 0x0009 }\n                })\n'
            '                Return (RBUF)\n            }\n        }\n}\n')
        print("INFO SEED: appended Device(TSC2) _HID SCSY0761 addr 0x49 Exclusive pin9 to temp fragment copy")
    frag_code = blank_comments(frag_raw)
    frag_devs = [(m.group(1), serial_and_pins(block_at(frag_code, m.start())))
                 for m in re.finditer(r"Device\s*\(\s*(TSC\d+)\s*\)", frag_code)]
    emit("PASS" if not frag_devs else "FAIL", "frag-negative",
         f"sectouch fragment TSC devices={len(frag_devs)} (expect 0: zero-scope NEGATIVE, double-claim proof in audit)")
    for name, s in frag_devs:
        emit("PASS" if s["addr"] == DT_TRUTH["sec"][0] else "FAIL", "frag-sec-addr",
             f"seeded {name} addr={s['addr']:#x} (SEC DT truth 0x48; 0x49 = FTS addr collision)")
        emit("PASS" if name != "TSC2" else "FAIL", "frag-sec-hid",
             f"seeded {name} HID={s['hid']} (SCSY0761 device must not be emitted: pin9 double-claim)")

    tw_code = blank_comments(TOUCHWIN.read_text(errors="ignore"))
    tw = device_blocks(tw_code, "TSC1")
    tws = serial_and_pins(tw[0]) if tw else {}
    ok_st = (len(tw) == 1 and tws.get("hid") == "STFT556A" and tws.get("addr") == 0x49
             and "I2C8" in (tws.get("ctrl") or "") and tws.get("gpioint") == [9]
             and tws.get("gpioio") == [8] and tws.get("exclusive"))
    emit("PASS" if ok_st else "FAIL", "touchwin-unchanged",
         f"extra-touchwin TSC1 unchanged: HID={tws.get('hid')} addr={tws.get('addr')} irq={tws.get('gpioint')} "
         f"reset={tws.get('gpioio')} Exclusive={tws.get('exclusive')} (CY positive fragment untouched)")

    # --- 6. base pin-9 claims + no _STA gating signal ---
    pin9_claims = []
    for dev, blk in all_device_blocks(base_code):
        s = serial_and_pins(blk)
        if 9 in s["gpioint"]:
            pin9_claims.append((dev, s["gpioint"], s["exclusive"]))
    expect_pin9 = [("TSC1", [9], True)] if base_has_tsc1 else []
    emit("PASS" if pin9_claims == expect_pin9 else "FAIL", "base-pin9-claims",
         f"base GpioInt pin9 claims={pin9_claims} (expect {expect_pin9}: TSC1 sole claimant; "
         + ("SEC TSC2 would be second Exclusive claimant)" if base_has_tsc1 else "touchwin TSC1 transplant adds sole claimant)"))
    has_soid = re.search(r"Name\s*\(\s*SOID\s*,", base_code) is not None
    has_plst = re.search(r"Name\s*\(\s*PLST\s*,", base_code) is not None
    emit("PASS" if not has_soid and not has_plst else "FAIL", "base-no-sta-signal",
         f"base assigns \\_SB.SOID={has_soid} \\_SB.PLST={has_plst} (expect False/False: no _STA population gating without invention)")

    # --- 7. audit tokens ---
    audit_text = AUDIT.read_text(errors="ignore")
    tokens = ["SCSY0761", "S6SY761Touch.inf", "TLMM9", "fragment@88", "fragment@147",
              "check_assigned_tp", "qupv3_se7_i2c", "TSC2", "STFT556A", "merged7",
              "Exclusive", "no-reset", "0x48"]
    missing = [t for t in tokens if t not in audit_text]
    emit("PASS" if not missing else "FAIL", "audit-tokens", f"audit missing tokens: {missing}")

    # --- 8. temp merge: snapshot (+ touchwin if needed) + sectouch, iasl ---
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH")
        print("RESULT FAIL")
        return 1
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(SCRATCH)))
    try:
        merged = base_raw
        if not base_has_tsc1:
            blocks = []
            for m in re.finditer(r"Device\s*\(\s*(TSC\d+)\s*\)", tw_code):
                blocks.append(f"Device ({m.group(1)})\n" + block_at(tw_code, m.start()))
            anchor = re.search(r"(?m)^[ \t]*Device\s*\(\s*IC10\s*\)", merged)
            if not anchor:
                emit("FAIL", "merge-anchor", "base(m6 fallback): Device (IC10) anchor not found")
                blocks = []
            else:
                indent = re.match(r"[ \t]*", merged[anchor.start():anchor.end()]).group(0)
                ins = "".join(indent + b.strip() + "\n" for b in blocks)
                merged = merged[:anchor.start()] + ins + merged[anchor.start():]
        # Fragment is Scope(\_SB){...} at DefinitionBlock top level: insert
        # before the final '}' closing DefinitionBlock (appending after it
        # is an iasl syntax error, verified).
        tail = merged.rfind("\n}")
        if tail < 0:
            emit("FAIL", "merge-anchor", "base: DefinitionBlock closing brace not found")
        else:
            merged = merged[:tail] + "\n" + frag_code + merged[tail:]
        mpath = td / "merged.dsl"
        mpath.write_text(merged)
        for tag, p in (("base", snap), ("merged", mpath)):
            c = iasl_counts(iasl, p, td / tag)
            if c is None:
                emit("FAIL", "iasl", f"{tag}: no iasl summary line")
            else:
                emit("PASS" if c[0] == 0 else "FAIL", "iasl",
                     f"{tag}: iasl errors={c[0]} warnings={c[1]} remarks={c[2]}")
        mcode = blank_comments(merged)
        n_tsc1 = len(device_blocks(mcode, "TSC1"))
        n_tsc2 = len(device_blocks(mcode, "TSC2"))
        n_hid = mcode.count('_HID, "SCSY0761"')
        emit("PASS" if n_tsc1 == 1 and n_tsc2 == 0 and n_hid == 0 else "FAIL", "merge-dup0",
             f"merged: TSC1={n_tsc1} TSC2={n_tsc2} _HID SCSY0761={n_hid} (dup0; ST device unchanged, SEC zero-scope)")
        # Pin-9 double-claim proof on merged output: count Exclusive GpioInt pin9 claimants.
        excl9 = []
        for dev, blk in all_device_blocks(mcode):
            s = serial_and_pins(blk)
            if 9 in s["gpioint"] and s["exclusive"]:
                excl9.append(dev)
        emit("PASS" if excl9 == ["TSC1"] else "FAIL", "pin9-double-claim",
             f"merged Exclusive GpioInt pin9 claimants={excl9} (expect ['TSC1'] only; seeded TSC2 would make 2)")
    finally:
        if args.keep_tmp:
            print(f"INFO kept temp dir: {td}")
        else:
            shutil.rmtree(td, ignore_errors=True)

    total = sum(counts.values())
    print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
    result = "FAIL" if counts["FAIL"] else "PASS"
    print(f"RESULT {result}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
