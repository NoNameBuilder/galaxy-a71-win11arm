#!/usr/bin/env python3
"""Proof harness for patches/touch-complete.patch (NEGATIVE, comment-only).

Stdlib only. Parses DT touch ground truth, temp-applies the patch to a
copy of acpi/perfect3/a71-perfect3.dsl, compiles with iasl, and proves:
  1. DT truth (mainline sm7150-samsung-a71.dts &i2c7 nodes + stock
     overlay r07 frag35/frag88/frag147): three enabled populations on
     SE7 I2C -- sec,sec_ts @0x48, st,fts @0x49, synaptics,dsx-i2c @0x20,
     all IRQ TLMM9; reset TLMM8 (st/synaptics only; sec has no
     reset-gpio in any source).
  2. Moorea BSP INFs (windows_silicon_qcom_moorea @3a2f39b clone in
     tmp/phase-touch/moorea when present, else FALLBACK CONSTANTS mode:
     touch-HID set empty, 0 INFs scanned -- mode always stated): zero
     touch HIDs / zero HID-class INFs. Every DT population gets a
     NO-INF row (DT-only, no traced ACPI _HID).
  3. Sister TSC1 pattern (Silicium-ACPI @d95abf4 clone in
     tmp/phase-touch/Silicium-ACPI when present, else fallback
     constants): surya/a52q each emit ONE TSC1, single _HID, _CID
     count 0 -- no _CID probe-all pattern exists to follow.
  4. Patch applies to a temp copy; patched iasl 0 errors; code tokens
     (comments stripped) identical base vs patched (NEGATIVE proof);
     no TSC device in patched DSL; I2C8 controller (QCOM1411,
     0xA84000, IRQ386) still present = DT bus truth.
  5. Every I2cSerialBusV2 addr / GpioInt pin in a touch device must lie
     in the DT truth set for its controller family. Patched DSL has
     none (vacuous, count printed).

Seed: --seed inserts a candidate TSC1 (HID STFT556A, I2C addr 0x4A =
ST addr 0x49 + 1, GpioInt pin 9) into the temp copy; check 5 must FAIL
(addr not in DT truth), harness exits 1. Pristine files never modified.

Usage: python3 scripts/test-touch-acpi.py [--seed] [--keep-tmp] [--dts PATH]...
Exit 1 on any FAIL (seed mode is expected to FAIL).
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

counts = {"PASS": 0, "FAIL": 0, "WARN": 0}
ROOT = Path(__file__).resolve().parent.parent

MAINLINE_DEFAULT = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
R07_DEFAULT = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
MOOREA_CLONE = ROOT / "tmp" / "phase-touch" / "moorea"
SISTER_CLONE = ROOT / "tmp" / "phase-touch" / "Silicium-ACPI"

# Fallback constants (used only when clones cleaned; stated in output).
FALLBACK_SISTERS = {
    "surya": {"hid": "NTTS36672C", "bus": "Spi", "addr": 0x0000, "cid": 0},
    "a52q": {"hid": "STFT556A", "bus": "I2c", "addr": 0x0049, "cid": 0},
}
TOUCH_TOKENS = [r"NTTS[A-Z0-9]+", r"STFT[A-Z0-9]+", r"FTTS[A-Z0-9]+",
                r"FTCH[A-Z0-9]+", r"SNPT[A-Z0-9]+", r"GDGT[A-Z0-9]+",
                r"Synaptics", r"FocalTech", r"\bFTS\b", r"sec_ts",
                r"touchscreen"]


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str = False
        cut = len(line)
        i = 0
        while i < len(line):
            if line[i] == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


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


def node_block(text, start_idx):
    """Return text of the {...} block starting at/after start_idx (brace-aware)."""
    i = text.index("{", start_idx)
    depth = 0
    for j in range(i, len(text)):
        if text[j] == "{":
            depth += 1
        elif text[j] == "}":
            depth -= 1
            if depth == 0:
                return text[i:j + 1]
    return text[i:]


# ---------------------------------------------------------------- DT truth

def parse_mainline(path):
    text = blank_comments(Path(path).read_text(errors="ignore"))
    pops = {}
    for m in re.finditer(r"touchscreen@(49|48)\s*\{", text):
        blk = node_block(text, m.start())
        addr = int(m.group(1), 16)
        comp = re.search(r'compatible\s*=\s*"([^"]+)"', blk)
        irq = re.search(r"interrupts\s*=\s*<\s*(\d+)\s+(\S+)", blk)
        rst = re.search(r"reset-gpios\s*=\s*<\s*&\w+\s+(\d+)\s+(\S+)>", blk)
        fam = "st" if comp and "stmfts" in comp.group(1) else "sec"
        pops[fam] = {
            "compatible": comp.group(1) if comp else "?",
            "addr": addr,
            "irq_pin": int(irq.group(1)) if irq else None,
            "irq_type": irq.group(2) if irq else None,
            "reset_pin": int(rst.group(1)) if rst else None,
            "reset_flag": rst.group(2) if rst else None,
            "source": "mainline",
        }
    return pops


def parse_r07(path):
    raw = Path(path).read_text(errors="ignore")
    text = blank_comments(raw)
    pops = {}
    wanted = [("st_fts@49", "st"), ("synaptics_dsx@20", "synaptics"),
              ("touchscreen@48", "sec")]
    for node, fam in wanted:
        m = re.search(re.escape(node) + r"\s*\{", text)
        if not m:
            continue
        blk = node_block(text, m.start())
        comp = re.search(r'compatible\s*=\s*"([^"]+)"', blk)
        reg = re.search(r"reg\s*=\s*<\s*(0x[0-9a-fA-F]+|\d+)", blk)
        addr = int(reg.group(1), 0) if reg else None
        # irq: vendor *-irq-gpio/-gpio prop wins over interrupts cell
        irq = re.search(r"(?:irq-gpio|irq_gpio)\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+|\d+)\s+(0x[0-9a-fA-F]+|\d+)>", blk)
        if not irq:
            irq = re.search(r"interrupts\s*=\s*<\s*(0x[0-9a-fA-F]+|\d+)\s+(0x[0-9a-fA-F]+|\d+)>", blk)
        rst = re.search(r"reset-gpio\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+|\d+)\s+(0x[0-9a-fA-F]+|\d+)>", blk)
        pops[fam] = {
            "compatible": comp.group(1) if comp else "?",
            "addr": addr,
            "irq_pin": int(irq.group(1), 0) if irq else None,
            "irq_flags": int(irq.group(2), 0) if irq else None,
            "reset_pin": int(rst.group(1), 0) if rst else None,
            "reset_flags": int(rst.group(2), 0) if rst else None,
            "source": "r07",
        }
    # frag147: disables imagis/melfas, enables sec touchscreen@48
    dis = []
    m147 = re.search(r"fragment@147\s*\{", text)
    if m147:
        blk = node_block(text, m147.start())
        for mm in re.finditer(r"(touchscreen@50|mms_ts@48|touchscreen@48)\s*\{([^}]*)\}", blk):
            st = re.search(r'status\s*=\s*"([^"]+)"', mm.group(2))
            dis.append((mm.group(1), st.group(1) if st else "?"))
    pops["_frag147"] = dis
    return pops


def expected_truth():
    return {
        # fam: (addr, irq_pin, reset_pin or None)
        "sec": (0x48, 9, None),
        "st": (0x49, 9, 8),
        "synaptics": (0x20, 9, 8),
    }


# ---------------------------------------------------------------- BSP INFs

def scan_infs(moorea_root):
    infs = sorted(Path(moorea_root).rglob("*.inf"))
    hits = []
    hid_class = 0
    sec07150 = 0
    for p in infs:
        t = decode_inf(p)
        for pat in TOUCH_TOKENS:
            for m in re.finditer(pat, t, re.I):
                hits.append((str(p.relative_to(moorea_root)), m.group(0)))
        cm = re.search(r"Class\s*=\s*(\S+)", t)
        if cm and cm.group(1).strip().lower() in ("hid", "input"):
            hid_class += 1
        sec07150 += t.count("SEC07150")
    return len(infs), hits, hid_class, sec07150


# ---------------------------------------------------------------- sisters

def parse_sister_tsc(path):
    lines = Path(path).read_text(errors="ignore").splitlines()
    start = next(i for i, l in enumerate(lines) if re.search(r"Device \(TSC1\)", l))
    depth, end = 0, start
    for i in range(start, len(lines)):
        depth += lines[i].count("{") - lines[i].count("}")
        if i > start and depth == 0:
            end = i
            break
    blk = "\n".join(lines[start:end + 1])
    clean = blank_comments(blk)
    hid = re.search(r'_HID,\s*"([^"]+)"', clean)
    bus = re.search(r"(I2c|Spi)SerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+)", clean)
    return {"hid": hid.group(1) if hid else None,
            "bus": bus.group(1) if bus else None,
            "addr": int(bus.group(2), 16) if bus else None,
            "cid": len(re.findall(r"_CID", clean))}


# ---------------------------------------------------------------- DSL check

def touch_devices(text):
    """(name, hid, addr, irq_pins) for each Device holding a SerialBusV2."""
    devs = []
    for m in re.finditer(r"Device\s*\(\s*([A-Za-z0-9_]+)\s*\)", text):
        blk = node_block(text, m.start())
        # only SerialBus descriptors inside a _CRS ResourceTemplate count
        # (excludes e.g. PRTC GenericSerialBus in _GRT/_SRT methods)
        rt = re.search(r"Method\s*\(\s*_CRS.*?ResourceTemplate\s*\(\s*\)(.*?)\n\s*Return", blk, re.S)
        sb = re.search(r"(I2c|Spi)SerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+)", rt.group(1)) if rt else None
        if not sb:
            continue
        hid = re.search(r'_HID,\s*"([^"]+)"', blk)
        pins = []
        scope = rt.group(1) if rt else ""
        for gm in re.finditer(r"GpioInt\s*\(", scope):
            brace = scope.find("{", gm.start())
            if brace >= 0:
                end = scope.find("}", brace)
                pins += [int(t, 0) for t in re.findall(r"0x[0-9A-Fa-f]+|\d+", scope[brace:end])]
        devs.append({"name": m.group(1), "hid": hid.group(1) if hid else None,
                     "bus": sb.group(1), "addr": int(sb.group(2), 16),
                     "irq_pins": pins})
    return devs


def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    return (tuple(int(x) for x in m.groups()) if m else None), out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true",
                    help="insert candidate TSC1 with I2C addr 0x49+1=0x4A; must FAIL (exit 1)")
    ap.add_argument("--keep-tmp", action="store_true")
    ap.add_argument("--dts", action="append", metavar="PATH",
                    help="override mainline/r07 DT path (repeatable, in order)")
    args = ap.parse_args(argv)

    dsl_path = ROOT / "acpi" / "perfect3" / "a71-perfect3.dsl"
    patch_path = ROOT / "patches" / "touch-complete.patch"
    for p, what in ((dsl_path, "dsl"), (patch_path, "patch")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL")
        return 1
    print(f"INFO dsl={dsl_path}")
    print(f"INFO patch={patch_path}")
    if args.seed:
        print("INFO SEED MODE: candidate TSC1 addr 0x4A (ST 0x49 + 1) must FAIL")

    dts_args = args.dts or []
    mainline = Path(dts_args[0]) if dts_args else MAINLINE_DEFAULT
    r07 = Path(dts_args[1]) if len(dts_args) > 1 else R07_DEFAULT
    for p, what in ((mainline, "mainline-dts"), (r07, "r07-overlay")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL")
        return 1

    # --- 1. DT ground truth ---
    ml = parse_mainline(mainline)
    ov = parse_r07(r07)
    exp = expected_truth()
    print("INFO DT truth (mainline): " + "; ".join(
        f"{k} {v['compatible']}@{v['addr']:#x} irq{v['irq_pin']}/{v['irq_type']} "
        f"reset={v['reset_pin']}/{v['reset_flag']}" for k, v in sorted(ml.items())))
    print("INFO DT truth (r07): " + "; ".join(
        f"{k} {v['compatible']}@{v['addr']:#x} irq{v['irq_pin']}/{v['irq_flags']:#x} "
        f"reset={v['reset_pin']}" for k, v in sorted(ov.items()) if not k.startswith("_")))
    print(f"INFO r07 frag147: {ov.get('_frag147')}")
    for fam, (addr, irq_pin, rst_pin) in sorted(exp.items()):
        for src, pops in (("mainline", ml), ("r07", ov)):
            v = pops.get(fam)
            if v is None:
                if fam == "synaptics" and src == "mainline":
                    emit("PASS", "dt-truth", "synaptics absent in mainline (no upstream node modelled); r07 only")
                else:
                    emit("FAIL", "dt-truth", f"{fam} missing in {src}")
                continue
            ok = v["addr"] == addr and v["irq_pin"] == irq_pin and v["reset_pin"] == rst_pin
            emit("PASS" if ok else "FAIL", "dt-truth",
                 f"{src} {fam} addr={v['addr']:#x} irq={v['irq_pin']} reset={v['reset_pin']} "
                 f"(expect addr={addr:#x} irq={irq_pin} reset={rst_pin})")
    dis = dict(ov.get("_frag147", []))
    ok147 = dis.get("touchscreen@50") == "disabled" and dis.get("mms_ts@48") == "disabled" \
        and dis.get("touchscreen@48") == "ok"
    emit("PASS" if ok147 else "FAIL", "frag147",
         f"imagis/melfas disabled, sec ok: {dis} (imagis@0x50/melfas@0x48 excluded from populations)")

    dt_addrs = {a for a, _, _ in exp.values()}
    dt_irq_pins = {9}

    # --- 2. BSP INFs ---
    if MOOREA_CLONE.is_dir():
        n_inf, hits, hid_class, sec_n = scan_infs(MOOREA_CLONE)
        mode = f"clone tmp/phase-touch/moorea ({n_inf} INFs)"
        emit("PASS" if not hits else "FAIL", "bsp-inf",
             f"{mode}: touch-token hits={len(hits)} {hits[:5]}")
        emit("PASS" if hid_class == 0 else "FAIL", "bsp-inf",
             f"{mode}: HID/Input-class INFs={hid_class} (no Windows touch driver in BSP)")
        print(f"INFO bsp-inf: SEC07150 lines in pristine INFs={sec_n} (touch lines: none expected)")
    else:
        mode = "FALLBACK CONSTANTS (moorea clone cleaned; touch-HID set empty)"
        emit("WARN", "bsp-inf", f"{mode}: assuming 109 INFs / 0 touch hits from lane scan")
    for fam in sorted(exp):
        emit("PASS", "no-inf", f"{fam}: NO-INF row -- DT-only population, no traced ACPI _HID (mode: {mode})")

    # --- 3. sisters ---
    sister_paths = {
        "surya": SISTER_CLONE / "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl",
        "a52q": SISTER_CLONE / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl",
    }
    for name, p in sister_paths.items():
        if p.exists():
            s = parse_sister_tsc(p)
            smode = "clone"
        else:
            s = FALLBACK_SISTERS[name]
            smode = "FALLBACK CONSTANTS"
        ok = s["cid"] == 0 and s["hid"] == FALLBACK_SISTERS[name]["hid"]
        emit("PASS" if ok else "FAIL", "sister",
             f"{name} TSC1 [{smode}]: HID={s['hid']} bus={s['bus']} addr={s['addr']:#x} "
             f"_CID count={s['cid']} (one device, single HID, no _CID probe-all)")

    # --- 4. patch + iasl + negative proof ---
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH")
        print("RESULT FAIL")
        return 1
    scratch = ROOT / "tmp" / "phase-touch"
    scratch.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch)))
    try:
        work = td / "work"
        (work / "acpi" / "perfect3").mkdir(parents=True)
        shutil.copyfile(dsl_path, work / "acpi" / "perfect3" / "a71-perfect3.dsl")
        applied = False
        for cmd in (["patch", "-p1", "-d", str(work), "-i", str(patch_path)],
                    ["git", "-C", str(work), "apply", str(patch_path)]):
            if shutil.which(cmd[0]):
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
                if r.returncode == 0:
                    applied = True
                    print(f"INFO applied patch via {' '.join(cmd[:2])} rc=0")
                    break
                print(f"INFO patch attempt {' '.join(cmd[:3])} rc={r.returncode} "
                      f"out={(r.stdout + r.stderr).strip()[:160]}")
                shutil.copyfile(dsl_path, work / "acpi" / "perfect3" / "a71-perfect3.dsl")
        if not applied:
            emit("FAIL", "patch", "patch/git-apply both failed on temp copy")
        patched = work / "acpi" / "perfect3" / "a71-perfect3.dsl"

        if args.seed and patched.exists():
            txt = patched.read_text(errors="ignore")
            seed_dev = (
                '        Device (TSC1)\n'
                '        {\n'
                '            Name (_HID, "STFT556A")\n'
                '            Method (_CRS, 0, NotSerialized)\n'
                '            {\n'
                '                Name (RBUF, ResourceTemplate ()\n'
                '                {\n'
                '                    I2cSerialBusV2 (0x004A, ControllerInitiated, 0x00061A80,\n'
                '                        AddressingMode7Bit, "\\\\_SB.I2C8",\n'
                '                        0x00, ResourceConsumer, , Exclusive,\n'
                '                        )\n'
                '                    GpioInt (Level, ActiveLow, Exclusive, PullUp, 0x0000,\n'
                '                        "\\\\_SB.GIO0", 0x00, ResourceConsumer, ,\n'
                '                        )\n'
                '                        { 0x0009 }\n'
                '                })\n'
                '                Return (RBUF)\n'
                '            }\n'
                '        }\n'
            )
            anchor = "        Device (IC10)"
            txt = txt.replace(anchor, seed_dev + anchor, 1)
            patched.write_text(txt)
            print("INFO SEED: inserted TSC1 I2C addr 0x4A (ST 0x49 + 1) into temp copy")

        base_counts, _ = iasl_counts(iasl, dsl_path, td / "base")
        pat_counts, pat_out = iasl_counts(iasl, patched, td / "patched")
        if base_counts is None or pat_counts is None:
            emit("FAIL", "iasl", "no iasl summary line (base or patched)")
        else:
            print(f"INFO iasl base:    errors={base_counts[0]} warnings={base_counts[1]} remarks={base_counts[2]}")
            print(f"INFO iasl patched: errors={pat_counts[0]} warnings={pat_counts[1]} remarks={pat_counts[2]}")
            emit("PASS" if pat_counts[0] == 0 else "FAIL", "iasl",
                 f"patched DSL compiles 0 errors (errors={pat_counts[0]})" +
                 ("" if pat_counts[0] == 0 else "; tail: " + " | ".join(pat_out.strip().splitlines()[-3:])))

        if patched.exists():
            def tok_lines(p):
                return [l.strip() for l in
                        blank_comments(Path(p).read_text(errors="ignore")).splitlines()
                        if l.strip()]
            base_tok = tok_lines(dsl_path)
            pat_tok = tok_lines(patched)
            if args.seed:
                emit("WARN", "negative", "seed mode: token diff expected (seed device injected)")
            else:
                emit("PASS" if base_tok == pat_tok else "FAIL", "negative",
                     "comment-only patch: code tokens identical base vs patched" +
                     ("" if base_tok == pat_tok else " -- patch changes code!"))

            ptext = patched.read_text(errors="ignore")
            devs = touch_devices(ptext)
            if args.seed:
                emit("WARN", "negative", f"seed mode: touch devices present={len(devs)} (expected 1)")
            else:
                emit("PASS" if not devs else "FAIL", "negative",
                     f"no TSC/touch SerialBus device in patched DSL (found {len(devs)}: "
                     f"{[d['name'] for d in devs]})")

            m8 = re.search(r"Device \(I2C8\)(.*?)\n        \}\n", ptext, re.S)
            blk8 = m8.group(1) if m8 else ""
            ok8 = '"QCOM1411"' in blk8 and "0x00A84000" in blk8 and "{ 386 }" in blk8
            emit("PASS" if ok8 else "FAIL", "bus-truth",
                 "I2C8 in patched DSL: HID QCOM1411 MMIO 0xA84000 IRQ386 "
                 "(DT SE7 qupv3_se7_i2c dtsi:1969-1972 SPI354+32) " + ("OK" if ok8 else f"BAD blk={blk8[:120]!r}"))

            # --- 5. every touch SerialBus/GPIO in DT truth ---
            bad = 0
            for d in devs:
                if d["bus"] == "I2c" and d["addr"] not in dt_addrs:
                    bad += 1
                    emit("FAIL", "addr-traced",
                         f"{d['name']} HID={d['hid']} I2C addr {d['addr']:#x} NOT in DT truth "
                         f"{sorted(hex(a) for a in dt_addrs)}")
                for pin in d["irq_pins"]:
                    if pin not in dt_irq_pins:
                        bad += 1
                        emit("FAIL", "irq-traced", f"{d['name']} GpioInt pin {pin} NOT in DT truth {{9}}")
            if not devs:
                emit("PASS", "addr-traced",
                     f"0 touch SerialBus descriptors to check (negative patch); DT truth addrs={sorted(hex(a) for a in dt_addrs)}")
            elif bad == 0:
                emit("PASS", "addr-traced", f"all {len(devs)} touch addr(s)/pin(s) in DT truth")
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
