#!/usr/bin/env python3
"""Proof harness for patches/btns-pon-complete.patch (BP lane).

BP integrates acpi/extra-pon-win.dsl (Scope BTNS replacement) into
acpi/perfect3/a71-perfect3.dsl BTNS, DT-correcting pin2 bias to PullUp.
Stdlib only. Scratch under tmp/phase-btnspon/, auto-removed.

Asserts: perfect3 baseline single pin2 PullDown; fragment specs parsed
live (pin2 PullDown = deviation vs DT bias-pull-up when DT present);
BP temp-applies to perfect3 copy and iasl-compiles 0 errors; patched
BTNS GpioInt pins == [0,2,1] with exact specs (pin2 PullUp), _DSD
control indexes [0,1,2], BTNS duplicates=0, no _AEI/_Lxx, non-BTNS
text unchanged, patch scope BTNS-only; btns-complete alone on a
perfect3 shim copy succeeds (single pin2 PullUp, merged3-equivalent);
BOTH sequential orders (BP->btns and btns->BP, same logical content
via the a71-perfect.dsl shim the BN merge3 lane used, BTNS region is
byte-identical in perfect/perfect2/perfect3) FAIL -- documented
verdict: apply BP INSTEAD of btns-complete, never both.

--seed: swap BTNS pins 0<->1 in the temp patched copy; the pin/spec
asserts must FAIL -> exit 1.
"""
import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PERFECT3 = ROOT / "acpi" / "perfect3" / "a71-perfect3.dsl"
FRAG = ROOT / "acpi" / "extra-pon-win.dsl"
BP = ROOT / "patches" / "btns-pon-complete.patch"
BTN_SP = ROOT / "patches" / "a71-dsl-btns-complete.patch"
AUDIT = ROOT / "acpi" / "BTNSPON-AUDIT.md"
QCOM_A71 = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
counts = {"PASS": 0, "FAIL": 0, "WARN": 0}

# (trigger, polarity, sharing, bias, controller, pin) per _CRS index.
FRAG_SPECS = [
    ("Edge", "ActiveBoth", "ExclusiveAndWake", "PullDown", "\\_SB.PM01", 0),
    ("Edge", "ActiveLow", "ExclusiveAndWake", "PullDown", "\\_SB.PM01", 2),
    ("Edge", "ActiveBoth", "Exclusive", "PullDown", "\\_SB.PM01", 1),
]
INTEGRATED_SPECS = [
    ("Edge", "ActiveBoth", "ExclusiveAndWake", "PullDown", "\\_SB.PM01", 0),
    ("Edge", "ActiveLow", "ExclusiveAndWake", "PullUp", "\\_SB.PM01", 2),
    ("Edge", "ActiveBoth", "Exclusive", "PullDown", "\\_SB.PM01", 1),
]
DSD_EXPECTED = [[0, 1, 0, 1, 0x0D], [1, 0, 1, 1, 0x81],
                [1, 1, 1, 0x0C, 0xE9], [1, 2, 1, 0x0C, 0xEA]]


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def strip_comments(text):
    out, i, state = [], 0, None
    while i < len(text):
        c = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt:
                out.append(nxt); i += 2; continue
            if c == '"':
                state = None
            i += 1
        elif state == "line":
            if c == "\n":
                out.append(c); state = None
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/":
                state = None; i += 2
            else:
                if c == "\n":
                    out.append(c)
                i += 1
        else:
            if c == '"':
                state = "str"; out.append(c); i += 1
            elif c == "/" and nxt == "/":
                state = "line"; i += 2
            elif c == "/" and nxt == "*":
                state = "block"; i += 2
            else:
                out.append(c); i += 1
    return "".join(out)


def block_span(text, open_idx):
    depth, i = 0, open_idx
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return len(text) - 1


def btns_span(code):
    """(start,end) of Device(BTNS) body incl braces, on comment-stripped code."""
    m = re.search(r"\bDevice\s*\(\s*BTNS\s*\)", code)
    if not m:
        return None
    brace = code.find("{", m.end())
    return brace, block_span(code, brace)


def parse_gpioints(block):
    """[(trigger,polarity,sharing,bias,controller,pin)] in order."""
    out = []
    for m in re.finditer(r"\bGpioInt\s*\(", block):
        i = block.index("(", m.start())
        depth, j = 0, i
        while j < len(block):
            if block[j] == "(":
                depth += 1
            elif block[j] == ")":
                depth -= 1
                if depth == 0:
                    break
            j += 1
        args, parts, cur, d = block[i + 1:j], [], "", 0
        in_str = False
        for ch in args:
            if ch == '"':
                in_str = not in_str
            elif not in_str and ch == "(":
                d += 1
            elif not in_str and ch == ")":
                d -= 1
            if ch == "," and d == 0 and not in_str:
                parts.append(cur.strip()); cur = ""
            else:
                cur += ch
        parts.append(cur.strip())
        brace = block.find("{", j)
        end = block.find("}", brace) if brace >= 0 else -1
        toks = re.findall(r"0[xX][0-9a-fA-F]+|\d+", block[brace:end]) if end > 0 else []
        ctrl = parts[5].strip('"').replace("\\\\", "\\") if len(parts) > 5 else ""
        out.append((parts[0], parts[1], parts[2], parts[3], ctrl,
                    int(toks[0], 0) if toks else None))
    return out


def parse_dsd(block):
    seg = block[block.find("_DSD"):] if "_DSD" in block else ""
    out = []
    for m in re.finditer(r"Package\s*\(\s*0x05\s*\)\s*\{([^}]*)\}", seg):
        vals = []
        for tok in m.group(1).split(","):
            tok = tok.strip()
            vals.append({"Zero": 0, "One": 1}.get(
                tok, int(tok, 0) if re.fullmatch(r"0[xX][0-9a-fA-F]+|\d+", tok) else None))
        out.append(vals)
    return out


def apply_patch(work_root, rel_target, content, patch_path):
    """Write content at rel_target under work_root, patch -p1, return (rc,out,text,rejs)."""
    d = Path(work_root)
    f = d / rel_target
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content)
    r = subprocess.run(["patch", "-p1", "-d", str(d), "-i", str(patch_path)],
                       capture_output=True, text=True, timeout=120)
    out = (r.stdout or "") + (r.stderr or "")
    rejs = sorted(str(p.relative_to(d)) for p in d.rglob("*.rej"))
    return r.returncode, out, (f.read_text(errors="ignore") if f.exists() else ""), rejs


def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", r.stdout + r.stderr)
    return tuple(int(x) for x in m.groups()) if m else None


def remove_btns_region(text):
    """Text with BTNS preceding comment paragraph + Device block removed."""
    lines = text.splitlines(keepends=True)
    di = next((i for i, l in enumerate(lines) if re.search(r"Device\s*\(\s*BTNS\s*\)", l)), None)
    if di is None:
        return text
    start = di
    while start > 0 and lines[start - 1].strip().startswith("//"):
        start -= 1
    joined = "".join(lines[di:])
    brace = joined.find("{")
    end = block_span(joined, brace)
    # byte offset of end-of-device within lines[di:]
    upto = joined[:end + 1]
    consumed = upto.count("\n")
    keep = lines[:start] + lines[di + consumed + 1:]
    return "".join(keep)


def dt_truth():
    """(ok, detail): DT pin2 ACTIVE_LOW + bias-pull-up, or (None, reason)."""
    if not QCOM_A71.is_file():
        return None, f"DT absent {QCOM_A71}"
    txt = strip_comments(QCOM_A71.read_text(errors="ignore"))
    active = bool(re.search(r"pm6150l_gpios\s+2\s+GPIO_ACTIVE_LOW", txt))
    m = re.search(r"vol_up_n\s*:\s*vol-up-n-state\s*\{", txt)
    blk = ""
    if m:
        o = txt.find("{", m.start())
        blk = txt[o:block_span(txt, o) + 1]
    bias = "bias-pull-up" in blk and '"gpio2"' in blk
    return bool(active and bias), f"ACTIVE_LOW={active} vol_up_n gpio2+bias-pull-up={bias}"


def check_specs(label, specs, expected, what):
    ok = specs == expected
    emit("PASS" if ok else "FAIL", label,
         f"{what} specs={specs} (expected {expected})" if not ok
         else f"{what} specs exact: pins={[s[5] for s in specs]}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true",
                    help="swap BTNS pins 0<->1 in temp patched copy (must FAIL)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)

    for p, what in ((PERFECT3, "perfect3"), (FRAG, "fragment"), (BP, "bp patch"), (BTN_SP, "btns patch")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL"); return 1
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH"); print("RESULT FAIL"); return 1

    base_text = PERFECT3.read_text(errors="ignore")
    base_code = strip_comments(base_text)
    sp = btns_span(base_code)
    base_block = base_code[sp[0]:sp[1] + 1] if sp else ""
    base_specs = parse_gpioints(base_block)
    want_base = [("Edge", "ActiveLow", "ExclusiveAndWake", "PullDown", "\\_SB.PM01", 2)]
    check_specs("baseline-perfect3", base_specs, want_base, "perfect3 BTNS baseline")

    frag_code = strip_comments(FRAG.read_text(errors="ignore"))
    frag_specs = parse_gpioints(frag_code)
    check_specs("fragment-specs", frag_specs, FRAG_SPECS, "extra-pon-win fragment")

    dt_ok, dt_detail = dt_truth()
    if dt_ok is None:
        emit("WARN", "dt-pin2", dt_detail + " (fragment-vs-integrated compare still live)")
    else:
        emit("PASS" if dt_ok else "FAIL", "dt-pin2",
             f"DT truth PM6150L GPIO2 ACTIVE_LOW bias-pull-up: {dt_detail}")
        dev = frag_specs[1][3] == "PullDown" and dt_ok
        emit("PASS" if dev else "FAIL", "fragment-deviation",
             f"fragment pin2 bias={frag_specs[1][3] if len(frag_specs)>1 else '?'} vs DT "
             f"PullUp (deviation={'yes' if dev else 'NO'}; integrated patch must use PullUp)")

    bp_text_file = BP.read_text(errors="ignore")
    emit("PASS" if ("a/acpi/perfect3/a71-perfect3.dsl" in bp_text_file
                    and "Supersedes" in bp_text_file
                    and "a71-dsl-btns-complete.patch" in bp_text_file) else "FAIL",
         "bp-header", "BP patch targets perfect3 path + header supersedes btns-complete (INSTEAD)")

    scratch = ROOT / "tmp" / "phase-btnspon"
    scratch.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch)))
    try:
        # --- BP alone on perfect3 copy at its proper path ---
        rc, out, patched_text, rejs = apply_patch(
            td / "bp", "acpi/perfect3/a71-perfect3.dsl", base_text, BP)
        emit("PASS" if rc == 0 and not rejs else "FAIL", "patch-apply",
             f"BP on perfect3 copy rc={rc} rejs={rejs} out={' | '.join(out.strip().splitlines()[:2])}")
        pristine_patched = patched_text
        test_text = patched_text
        if args.seed and patched_text:
            seg_start = patched_text.find("Device (BTNS)")
            seg = patched_text[seg_start:seg_start + 4000]
            seg2 = seg.replace("{ 0x0000 }", "{ SEEDPIN }", 1).replace(
                "{ 0x0001 }", "{ 0x0000 }", 1).replace("{ SEEDPIN }", "{ 0x0001 }", 1)
            if "{ 0x0001 }" in seg2.split("{ 0x0002 }")[0] and seg2 != seg:
                print("INFO SEED: BTNS pins 0<->1 swapped in temp patched copy")
                test_text = patched_text[:seg_start] + seg2 + patched_text[seg_start + 4000:]
            else:
                emit("FAIL", "seed", "seed swap did not apply (pin braces not found)")
        pcode = strip_comments(test_text)
        sp = btns_span(pcode)
        blk = pcode[sp[0]:sp[1] + 1] if sp else ""
        specs = parse_gpioints(blk)
        pins = [s[5] for s in specs]
        emit("PASS" if pins == [0, 2, 1] else "FAIL", "pins",
             f"patched BTNS GpioInt pins={pins} (expected [0,2,1]; seed swaps 0/1 -> must FAIL)")
        check_specs("integrated-specs", specs, INTEGRATED_SPECS, "patched BTNS")
        pin2 = specs[1] if len(specs) == 3 else None
        emit("PASS" if pin2 and pin2[5] == 2 and pin2[3] == "PullUp" else "FAIL",
             "pin2-pullup", f"pin2 entry={pin2} (bias must be DT PullUp)")
        dsd = parse_dsd(blk)
        idxs = [e[1] for e in dsd[1:]] if len(dsd) == 4 else []
        emit("PASS" if dsd == DSD_EXPECTED and idxs == [0, 1, 2] else "FAIL", "dsd-indexes",
             f"_DSD entries={dsd} control indexes={idxs} (expected [0,1,2], usages 0x81/0xE9/0xEA)")
        dups = {"DeviceBTNS": len(re.findall(r"Device\s*\(\s*BTNS\s*\)", pcode)),
                "_CRS": len(re.findall(r"Method\s*\(\s*_CRS\b", blk)),
                "_DSD": len(re.findall(r"Name\s*\(\s*_DSD\b", blk)),
                "GpioInt": len(re.findall(r"\bGpioInt\s*\(", blk)),
                "_HID": len(re.findall(r"Name\s*\(\s*_HID\b", blk))}
        emit("PASS" if dups == {"DeviceBTNS": 1, "_CRS": 1, "_DSD": 1, "GpioInt": 3, "_HID": 1}
             else "FAIL", "dup-scan", f"BTNS duplicates scan={dups} (each exactly 1; GpioInt=3)")
        emit("PASS" if not re.search(r"Name\s*\(\s*_AEI\b|Method\s*\(\s*_[EL]\d\d\b", blk)
             else "FAIL", "no-aei", "no _AEI/_Exx/_Lxx on BTNS (sisters none; seed-independent)")
        # integrated == fragment except pin2 bias
        only_bias = (len(specs) == 3 and len(frag_specs) == 3
                     and all(specs[i][:3] == frag_specs[i][:3] and specs[i][4:] == frag_specs[i][4:]
                             for i in (0, 1, 2))
                     and specs[0][3] == frag_specs[0][3] and specs[2][3] == frag_specs[2][3]
                     and specs[1][3] == "PullUp" and frag_specs[1][3] == "PullDown")
        emit("PASS" if only_bias else "FAIL", "frag-vs-integrated",
             "integrated == fragment except pin2 PullDown->PullUp (DT correction)")
        # non-BTNS text unchanged (BP pristine, not seed text)
        same = remove_btns_region(pristine_patched) == remove_btns_region(base_text) if pristine_patched else False
        emit("PASS" if same else "FAIL", "non-btns-unchanged",
             "perfect3 text outside BTNS comment+Device byte-identical after BP")
        # patch scope: every +/- line is BTNS vocabulary
        changed = [l[1:].strip() for l in bp_text_file.splitlines()
                   if l[:1] in "+-" and not l.startswith(("+++", "---"))]
        allowed = all(c.startswith(("//", "GpioInt", "{", '"', "Package")) for c in changed)
        emit("PASS" if allowed and len(changed) >= 20 else "FAIL", "patch-scope",
             f"BP changed lines={len(changed)} all BTNS vocabulary={allowed}")

        # iasl base + patched (seed text if seed, else BP-patched)
        work_dsl = td / "patched.dsl"
        work_dsl.write_text(test_text)
        bc = iasl_counts(iasl, PERFECT3, td / "base")
        pc = iasl_counts(iasl, work_dsl, td / "patched")
        print(f"INFO iasl base(perfect3)={bc} patched={pc}")
        emit("PASS" if pc and pc[0] == 0 else "FAIL", "iasl-patched",
             f"patched errors={pc[0] if pc else '?'} (must be 0)")

        # --- btns-complete alone on perfect3 shim copy (BN merge3 method) ---
        rc_b, out_b, btns_text, rejs_b = apply_patch(
            td / "btns-alone", "acpi/a71-perfect.dsl", base_text, BTN_SP)
        bcode = strip_comments(btns_text) if btns_text else ""
        bsp = btns_span(bcode)
        bblk = bcode[bsp[0]:bsp[1] + 1] if bsp else ""
        bspecs = parse_gpioints(bblk)
        bdsd = parse_dsd(bblk)
        emit("PASS" if rc_b == 0 and bspecs == [("Edge", "ActiveLow", "ExclusiveAndWake",
                                                  "PullUp", "\\_SB.PM01", 2)]
             and bdsd == [[0, 0, 1, 0x0C, 0xE9]] else "FAIL", "btns-alone",
             f"btns-complete on perfect3 shim rc={rc_b} specs={bspecs} _DSD={bdsd} "
             f"(single pin2 PullUp = merged3 BTNS) out={' | '.join(out_b.strip().splitlines()[:3])}")

        # --- sequential orders (same logical content, shim paths) ---
        rc1, out1, _t1, rejs1 = apply_patch(
            td / "bp-then-btns", "acpi/a71-perfect.dsl", pristine_patched, BTN_SP)
        verdict1 = (rc1 != 0 and "2 out of 2 hunks FAILED" in out1 and bool(rejs1))
        print(f"INFO order BP->btns rc={rc1} rejs={rejs1} :: {' | '.join(out1.strip().splitlines())}")
        emit("PASS" if verdict1 else "FAIL", "order-bp-then-btns",
             f"documented verdict FAILS as expected (rc={rc1}, rejs={rejs1})")
        rc2, out2, _t2, rejs2 = apply_patch(
            td / "btns-then-bp", "acpi/perfect3/a71-perfect3.dsl", btns_text, BP)
        verdict2 = (rc2 != 0 and "2 out of 2 hunks FAILED" in out2 and bool(rejs2))
        print(f"INFO order btns->BP rc={rc2} rejs={rejs2} :: {' | '.join(out2.strip().splitlines())}")
        emit("PASS" if verdict2 else "FAIL", "order-btns-then-bp",
             f"documented verdict FAILS as expected (rc={rc2}, rejs={rejs2})")
        emit("PASS" if verdict1 and verdict2 else "FAIL", "order-verdict",
             "BOTH orders fail -> merged4 applies BP INSTEAD of btns-complete, never both")
    finally:
        if args.keep_tmp:
            print(f"INFO kept temp dir: {td}")
        else:
            shutil.rmtree(td, ignore_errors=True)

    if AUDIT.is_file():
        atxt = AUDIT.read_text(errors="ignore")
        emit("PASS" if all(s in atxt for s in ("PullUp", "[0,2,1]", "btns-then-bp",
                                                "INERT", "INSTEAD")) else "FAIL",
             "audit-table", "BTNSPON-AUDIT.md contains pin/order/caveat tokens")
    else:
        emit("WARN", "audit-table", "BTNSPON-AUDIT.md not yet written (written after first harness run)")

    total = sum(counts.values())
    print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
    result = "FAIL" if counts["FAIL"] else "PASS"
    print(f"RESULT {result}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
