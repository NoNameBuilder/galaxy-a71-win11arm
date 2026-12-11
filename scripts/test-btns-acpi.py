#!/usr/bin/env python3
"""Proof harness for patches/a71-dsl-btns-complete.patch. Stdlib only.

Ground truth (parsed, not hardcoded pins):
  volume_up   = PM6150L GPIO2 ACTIVE_LOW (gpio-keys, wakeup-source)
  volume_down = PM6150 PON resin (SPMI irq 0x8:1, KEY_VOLUMEDOWN, NO gpios)
  power       = PM6150 PON kpdpwr (SPMI irq 0x8:0, KEY_POWER, NO gpios)

Applies the patch to a TEMP copy of acpi/a71-perfect.dsl (under
tmp/phase-btns/, removed unless --keep-tmp), compiles with iasl, and
asserts every GpioInt in patched BTNS traces to the DT gpio-keys entry
for that key (controller+pin+trigger/polarity+bias), duplicates=0,
PM01:2 vol-up preserved, no faked GpioInt for PON-only keys, _DSD
unchanged. Exit 1 on any FAIL.

--seed: bump the sole BTNS GpioInt pin 2 -> 3 in the temp patched copy
(vol-down/power have no GPIO to mutate; vol-up pin+1 is the seed) and
run the same checks; a correct harness must FAIL (exit 1).
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

counts = {"PASS": 0, "FAIL": 0, "WARN": 0}
QCOM = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
ANDROID_DTS = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung")
STOCK = Path("/home/signalss/a71-mainline/stock-a71.dts")
CTRL_MAP = {"pm6150l_gpios": "\\_SB.PM01", "pm6150_gpios": "\\_SB.PM00", "tlmm": "\\_SB.GIO0"}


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
        while i < len(line) - 1:
            if line[i] == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def read(p):
    return Path(p).read_text(errors="ignore")


def node_block(text, start_pat):
    """Text of a DTS node starting at first regex hit, brace-balanced."""
    m = re.search(start_pat, text)
    if not m:
        return None
    brace = text.find("{", m.start())
    if brace < 0:
        return None
    depth = 0
    for i in range(brace, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[m.start():i + 1]
    return None


def ground_truth():
    """Return (gt, fails): gt key -> dict(controller_label, pin, flags, bias) or PON dict."""
    gt, fails = {}, []
    a71 = blank_comments(read(QCOM / "sm7150-samsung-a71.dts"))
    pm6150 = blank_comments(read(QCOM / "pm6150.dtsi"))
    r07 = blank_comments(read(ANDROID_DTS / "sm7150-sec-a71-eur-overlay-r07.dts"))

    # volume_up: gpio-keys node in mainline A71 dts
    blk = node_block(a71, r"key-vol-up\s*\{") or ""
    m = re.search(r"gpios\s*=\s*<&(\w+)\s+(\d+)\s+(\w+)>", blk)
    lab = re.search(r'label\s*=\s*"([^"]+)"', blk)
    code = re.search(r"linux,code\s*=\s*<\s*(\w+)\s*>", blk)
    if not (m and lab and code and code.group(1) == "KEY_VOLUMEUP"):
        fails.append("mainline gpio-keys volume_up gpios/label/code not parsed")
    else:
        gt["volume_up"] = {"ctrl": m.group(1), "pin": int(m.group(2)),
                          "flags": m.group(3), "label": lab.group(1),
                          "code": code.group(1),
                          "wakeup": "wakeup-source" in blk}
    # bias from vol_up_n pinctrl state (same file)
    st = node_block(a71, r"vol_up_n:\s*vol-up-n-state\s*\{") or ""
    gt.setdefault("volume_up", {})["bias"] = (
        "PullUp" if "bias-pull-up" in st else "PullDown" if "bias-pull-down" in st else None)
    if '"gpio2"' not in st:
        fails.append("vol_up_n state does not pin gpio2")

    # r07 cross-check: vol_up gpios <placeholder 0x2 0x1>, fixup resolves to pm6150l_gpios
    rblk = node_block(r07, r"(?<![\w-])vol_up\s*\{") or ""
    rm = re.search(r"gpios\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+|\d+)\s+(0x[0-9a-fA-F]+|\d+)\s*>", rblk)
    fixup_ok = bool(re.search(r"pm6150l_gpios\s*=.*fragment@41/__overlay__/gpio_keys/vol_up:gpios:0", r07))
    if not (rm and int(rm.group(1), 0) == 2 and int(rm.group(2), 0) == 1 and fixup_ok):
        fails.append("r07 vol_up placeholder gpios/fixup cross-check failed")
    rst = node_block(r07, r"key_vol_up_default\s*\{") or ""
    if "bias-pull-up" not in rst or '"gpio2"' not in rst:
        fails.append("r07 key_vol_up_default bias-pull-up/gpio2 not parsed")

    # power / volume_down: PON children in pm6150.dtsi (+ A71 resin override)
    for key, node, wantcode in (("power", r"pm6150_pwrkey:\s*pwrkey\s*\{", "KEY_POWER"),
                                ("volume_down", r"pm6150_resin:\s*resin\s*\{", "KEY_VOLUMEDOWN")):
        blk = node_block(pm6150, node) or ""
        irq = re.search(r"interrupts\s*=\s*<\s*0x0\s+0x8\s+(\d+)\s+(\w+)\s*>", blk)
        has_gpios = bool(re.search(r"(?<![\w-])gpios\s*=", blk))
        gt[key] = {"pon_irq_cell": int(irq.group(1)) if irq else None,
                   "irq_type": irq.group(2) if irq else None, "gpios": has_gpios}
        if has_gpios:
            fails.append(f"{key} unexpectedly has gpios property (verdict would change)")
        if not irq:
            fails.append(f"{key} PON interrupt not parsed in pm6150.dtsi")
    a71resin = node_block(a71, r"&pm6150_resin\s*\{") or ""
    if "KEY_VOLUMEDOWN" not in a71resin or re.search(r"(?<![\w-])gpios\s*=", a71resin):
        fails.append("A71 &pm6150_resin override not KEY_VOLUMEDOWN-without-gpios")
    a71pwr = node_block(pm6150, r"pm6150_pwrkey:\s*pwrkey\s*\{") or ""
    if "KEY_POWER" not in a71pwr:
        fails.append("pm6150_pwrkey linux,code KEY_POWER not parsed")
    # stock PON children: pon_1 type0 code 0x74 (power), pon_2 type1 code 0x72 (vol-down)
    if STOCK.exists():
        stock = blank_comments(read(STOCK))
        for name, typ, c in (("qcom,pon_1", 0, 0x74), ("qcom,pon_2", 1, 0x72)):
            blk = node_block(stock, re.escape(name) + r"\s*\{") or ""
            tm = re.search(r"qcom,pon-type\s*=\s*<\s*0x([0-9a-fA-F]+)\s*>", blk)
            cm = re.search(r"linux,code\s*=\s*<\s*0x([0-9a-fA-F]+)\s*>", blk)
            if not (tm and cm and int(tm.group(1), 16) == typ and int(cm.group(1), 16) == c):
                fails.append(f"stock {name} pon-type/code mismatch")
    return gt, fails


def btns_block(text):
    clean = blank_comments(text)
    m = re.search(r"Device\s*\(\s*BTNS\s*\)", clean)
    if not m:
        return None
    brace = clean.find("{", m.start())
    depth = 0
    for i in range(brace, len(clean)):
        if clean[i] == "{":
            depth += 1
        elif clean[i] == "}":
            depth -= 1
            if depth == 0:
                return clean[brace:i + 1]
    return None


def parse_gpioints(block):
    """(trigger, polarity, sharing, bias, controller, [pins]) per GpioInt."""
    out = []
    for m in re.finditer(r"\bGpioInt\s*\(", block):
        depth, args, i = 0, "", block.index("(", m.start())
        start = i
        while i < len(block):
            if block[i] == "(":
                depth += 1
            elif block[i] == ")":
                depth -= 1
                if depth == 0:
                    break
            i += 1
        args = block[start + 1:i]
        parts, cur, d = [], "", 0
        for ch in args:
            if ch == "(":
                d += 1
            elif ch == ")":
                d -= 1
            if ch == "," and d == 0:
                parts.append(cur.strip())
                cur = ""
            else:
                cur += ch
        parts.append(cur.strip())
        brace = block.find("{", i)
        end = block.find("}", brace) if brace >= 0 else -1
        pins = [int(t, 0) for t in re.findall(r"0[xX][0-9a-fA-F]+|\d+", block[brace:end])] if end > 0 else []
        ctrl = parts[5].strip('"').replace("\\\\", "\\") if len(parts) > 5 else ""
        out.append((parts[0], parts[1], parts[2], parts[3], ctrl, pins))
    return out


def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    return (tuple(int(x) for x in m.groups()) if m else None), out


def check_btns(label, text, gt, base_text):
    tag = "seed" if label == "seed" else "btns"
    blk = btns_block(text)
    if blk is None:
        emit("FAIL", tag, "Device(BTNS) not found")
        return
    ints = parse_gpioints(blk)
    vu = gt.get("volume_up", {})
    want_ctrl = CTRL_MAP.get(vu.get("ctrl", ""))
    tuples = [(c, p) for (_t, _p, _s, _b, c, pins) in ints for p in pins]
    if len(tuples) != len(set(tuples)):
        emit("FAIL", "dup-gpio", f"duplicate BTNS GpioInt (controller,pin): {tuples}")
    else:
        emit("PASS", "dup-gpio", f"no duplicate BTNS GpioInt pins: {[p for _, p in tuples]}")
    if len(ints) != 1:
        emit("FAIL", tag, f"expected exactly 1 BTNS GpioInt (vol-up only; "
                          f"power/vol-down are PON-only), got {len(ints)}")
    for trig, pol, share, bias, ctrl, pins in ints:
        for pin in pins:
            ok = (ctrl == want_ctrl and pin == vu.get("pin")
                  and pol == "ActiveLow" and share == "ExclusiveAndWake" and trig == "Edge")
            emit("PASS" if ok else "FAIL", "gpio-traced",
                 f"GpioInt({trig},{pol},{share},{bias},{ctrl}){{{pin}}} "
                 f"vs DT volume_up {vu.get('ctrl')}:{vu.get('pin')} {vu.get('flags')} bias={vu.get('bias')}")
            if bias != vu.get("bias"):
                emit("FAIL", "bias", f"bias {bias} != DT pinctrl bias {vu.get('bias')}")
    if re.search(r"Name\s*\(\s*_AEI|Method\s*\(\s*_[EL]\d\d", blk):
        emit("FAIL", tag, "BTNS gained _AEI/_Exx/_Lxx (no sister BTNS pattern traces this)")
    else:
        emit("PASS", tag, "no _AEI/_Exx/_Lxx on BTNS (matches both sisters)")
    # _DSD must be untouched by the patch (no invented vol-down/power entries)
    def dsd(t):
        b = btns_block(t) or ""
        i = b.find("_DSD")
        return re.sub(r"\s+", " ", b[i:]).strip() if i >= 0 else None
    if dsd(text) is not None and dsd(text) == dsd(base_text):
        emit("PASS", "_dsd", "_DSD unchanged vs base (no invented button entries)")
    else:
        emit("FAIL", "_dsd", f"_DSD changed: patched={dsd(text)!r} base={dsd(base_text)!r}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--patch", help="patch path (default: <root>/patches/a71-dsl-btns-complete.patch)")
    ap.add_argument("--keep-tmp", action="store_true")
    ap.add_argument("--seed", action="store_true",
                    help="mutate sole BTNS GpioInt pin 2->3 before checks (must FAIL)")
    args = ap.parse_args(argv)

    root = Path(__file__).resolve().parent.parent
    dsl_path = root / "acpi" / "a71-perfect.dsl"
    patch_path = Path(args.patch) if args.patch else root / "patches" / "a71-dsl-btns-complete.patch"
    if not patch_path.is_absolute():
        patch_path = (Path.cwd() / patch_path) if not patch_path.exists() else patch_path.resolve()
    for p, what in ((dsl_path, "dsl"), (patch_path, "patch"),
                    (QCOM / "sm7150-samsung-a71.dts", "a71 dts"),
                    (QCOM / "pm6150.dtsi", "pm6150.dtsi"),
                    (ANDROID_DTS / "sm7150-sec-a71-eur-overlay-r07.dts", "r07")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL")
        return 1
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH")
        print("RESULT FAIL")
        return 1

    gt, gtfails = ground_truth()
    print(f"INFO ground-truth volume_up={gt.get('volume_up')}")
    print(f"INFO ground-truth power={gt.get('power')} volume_down={gt.get('volume_down')}")
    for f in gtfails:
        emit("FAIL", "ground-truth", f)
    if not gtfails:
        emit("PASS", "ground-truth", "DT parsed: vol_up=PM6150L GPIO2 ACTIVE_LOW bias-pull-up; "
                                      "power/vol-down PON-only (no gpios property)")
    if gt.get("volume_down", {}).get("gpios") or gt.get("power", {}).get("gpios"):
        emit("FAIL", "ground-truth", "PON key unexpectedly GPIO-reachable")

    scratch = root / "tmp" / "phase-btns"
    scratch.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch)))
    try:
        work = td / "work"
        (work / "acpi").mkdir(parents=True)
        base_text = read(dsl_path)
        shutil.copyfile(dsl_path, work / "acpi" / "a71-perfect.dsl")
        applied = False
        for cmd in (["patch", "-p1", "-d", str(work), "-i", str(patch_path)],
                    ["git", "-C", str(work), "apply", str(patch_path)]):
            if shutil.which(cmd[0]):
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
                if r.returncode == 0:
                    applied = True
                    print(f"INFO applied patch via: {' '.join(cmd[:2])} rc=0")
                    break
                print(f"INFO patch attempt failed rc={r.returncode} "
                      f"out={(r.stdout + r.stderr).strip()[:200]}")
                shutil.copyfile(dsl_path, work / "acpi" / "a71-perfect.dsl")
        if not applied:
            emit("FAIL", "patch", "patch/git-apply both failed on temp copy")
            patched = work / "acpi" / "a71-perfect.dsl"
        else:
            patched = work / "acpi" / "a71-perfect.dsl"
            ptext = read(patched)
            blk = btns_block(ptext) or ""
            base_ints = parse_gpioints(btns_block(base_text) or "")
            print(f"INFO base BTNS GpioInt: {base_ints}")
            if args.seed:
                # Vol-down/power are PON-only (no GPIO exists to bump);
                # the seed bumps the sole GPIO button pin vol-up 2 -> 3.
                mpos = ptext.find("Device (BTNS)")
                seg = ptext[mpos:mpos + 3000] if mpos >= 0 else ""
                seg2, n = re.subn(r"\{\s*2\s*\}", "{ 3 }", seg, count=1)
                ptext2 = ptext[:mpos] + seg2 + ptext[mpos + 3000:] if mpos >= 0 else ptext
                if n != 1:
                    emit("FAIL", "seed", "seed mutation did not apply (BTNS pin list not found)")
                else:
                    print("INFO SEED: BTNS GpioInt pin 2 -> 3 in temp patched copy")
                    patched.write_text(ptext2)
                    ptext = ptext2
            base_counts, _ = iasl_counts(iasl, dsl_path, td / "base")
            pat_counts, pat_out = iasl_counts(iasl, patched, td / "patched")
            if pat_counts is None:
                emit("FAIL", "iasl", "no iasl summary for patched DSL; tail: " +
                     " | ".join(pat_out.strip().splitlines()[-3:]))
            elif base_counts:
                print(f"INFO iasl base:     errors={base_counts[0]} warnings={base_counts[1]} remarks={base_counts[2]}")
                print(f"INFO iasl patched:  errors={pat_counts[0]} warnings={pat_counts[1]} remarks={pat_counts[2]}")
                emit("PASS" if pat_counts[0] == 0 else "FAIL", "iasl",
                     f"patched DSL errors={pat_counts[0]} (must be 0)")
                emit("PASS" if pat_counts[1] <= base_counts[1] else "FAIL", "iasl-warnings",
                     f"warnings base={base_counts[1]} -> patched={pat_counts[1]}")
            check_btns("seed" if args.seed else "btns", ptext, gt, base_text)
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
