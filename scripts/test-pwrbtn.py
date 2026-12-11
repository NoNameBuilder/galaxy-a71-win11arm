#!/usr/bin/env python3
"""Proof harness for patches/pwrbtn-complete.patch (phase-pwrbtn, NEGATIVE).

merged5 already carries BTNSPON (merged4+) BTNS pins [0,2,1] + 4-entry
_DSD and PM01 _DSM1 {0,1}; this lane proves per key (power/vol+/vol-)
that the path is traced end-to-end (DT -> PM01 _DSM -> BTNS GpioInt),
that FACP fixed power/sleep buttons are zero-block hw-reduced vestige
(not a second path), and that PNP0C0C/D/E are absent in surya/a52q
and unneeded on phone A71. Stdlib only. Scratch tmp/phase-pwrbtn/,
auto-removed.

Ground truth sources (live parse, recorded fallback stated per check):
- DT mainline /home/signalss/a71-mainline/.../sm7150-samsung-a71.dts
  + pm6150.dtsi; stock r07 overlay same tree. Absent -> WARN + recorded
  constants from acpi/BTNS-AUDIT.md / BTNSPON-AUDIT.md.
- Sister Silicium-ACPI @d95abf4: tmp/phase-df first, then existing
  tmp/phase-audio clone (read-only reuse). Absent -> RECORDED constants.
- BSP Moorea INFs: tmp/phase-df/moorea, tmp/phase-audio/moorea,
  tmp/phase-drivers2/moorea-pristine, else RECORDED + driver-manifest.

--seed: power pin 0->1 in temp patched copy (must FAIL -> exit 1).
"""
import argparse
import json
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MERGED5 = ROOT / "acpi" / "merged5" / "a71-merged5.dsl"
PATCH = ROOT / "patches" / "pwrbtn-complete.patch"
AUDIT = ROOT / "acpi" / "PWRBTN-AUDIT.md"
FACP_AML = ROOT / "acpi" / "moorea-fixed" / "FACP.aml"
FACP_ASL = ROOT / "acpi" / "moorea-fixed" / "FACP.asl"
MANIFEST = ROOT / "out" / "driver-manifest.json"
QCOM = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
A71_DTS = QCOM / "sm7150-samsung-a71.dts"
PM6150_DTSI = QCOM / "pm6150.dtsi"
R07 = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/"
           "sm7150-sec-a71-eur-overlay-r07.dts")
counts = {"PASS": 0, "FAIL": 0, "WARN": 0}

EXPECTED_SPECS = [
    ("Edge", "ActiveBoth", "ExclusiveAndWake", "PullDown", "\\_SB.PM01", 0),
    ("Edge", "ActiveLow", "ExclusiveAndWake", "PullUp", "\\_SB.PM01", 2),
    ("Edge", "ActiveBoth", "Exclusive", "PullDown", "\\_SB.PM01", 1),
]
EXPECTED_DSD = [[0, 1, 0, 1, 0x0D], [1, 0, 1, 1, 0x81],
                [1, 1, 1, 0x0C, 0xE9], [1, 2, 1, 0x0C, 0xEA]]
# Recorded sister/BSP constants (Silicium-ACPI @d95abf4, Moorea
# @3a2f39b; acpi/PON-WIN-AUDIT.md S1/S2, BTNS-AUDIT.md). Used only when
# no live clone is present; harness prints RECORDED mode.
REC_SISTER = {"surya_pins": [0, 0x0209, 1], "a52q_pins": [0, 0x020F, 1],
              "corpus_dsdt": 27, "pnp0c0c": 0, "pnp0c0d_nabu_only": 1,
              "pnp0c0e": 0}
REC_INF = {"infs": 109, "qcom1430_inf": "qcpmicgpio7150.inf",
           "acpi0011": 0, "pnp0c0": 0}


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


def device_block(code, name):
    m = re.search(r"\bDevice\s*\(\s*" + re.escape(name) + r"\s*\)", code)
    if not m:
        return ""
    brace = code.find("{", m.end())
    return code[brace:block_span(code, brace) + 1]


def parse_gpioints(block):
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


def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)],
                       capture_output=True, text=True, timeout=300)
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", r.stdout + r.stderr)
    return tuple(int(x) for x in m.groups()) if m else None


def find_silicium():
    for cand in (ROOT / "tmp" / "phase-df" / "Silicium-ACPI",
                 ROOT / "tmp" / "phase-audio" / "Silicium-ACPI",
                 ROOT / "tmp" / "phase-dep" / "Silicium-ACPI"):
        if (cand / "Platforms" / "Xiaomi" / "surya" / "Decompiled" / "DSDT.dsl").is_file():
            return cand
    return None


def find_moorea():
    for cand in (ROOT / "tmp" / "phase-df" / "moorea",
                 ROOT / "tmp" / "phase-audio" / "moorea",
                 ROOT / "tmp" / "phase-drivers2" / "moorea-pristine",
                 ROOT / "tmp" / "phase-touchwin" / "corpus" / "moorea"):
        if list(cand.rglob("qcpmicgpio7150.inf")):
            return cand
    return None


def dec_inf(p):
    b = p.read_bytes()
    for enc in ("utf-16", "utf-8"):
        try:
            return b.decode(enc)
        except UnicodeDecodeError:
            continue
    return b.decode("utf-8", errors="ignore")


def dt_checks():
    """DT ground truth; WARN+recorded fallback when tree absent."""
    if not (A71_DTS.is_file() and PM6150_DTSI.is_file()):
        emit("WARN", "dt-mainline",
             f"DT tree absent ({A71_DTS}); RECORDED fallback: volup pm6150l gpio2 "
             "ACTIVE_LOW bias-pull-up wakeup (BTNS-AUDIT), PON pwrkey 0x8:0/"
             "resin 0x8:1 EDGE_BOTH no gpios")
        return
    a71 = strip_comments(A71_DTS.read_text(errors="ignore"))
    volup = bool(re.search(r"pm6150l_gpios\s+2\s+GPIO_ACTIVE_LOW", a71)
                 and "KEY_VOLUMEUP" in a71 and "wakeup-source" in a71)
    m = re.search(r"vol_up_n\s*:\s*vol-up-n-state\s*\{", a71)
    blk = a71[a71.find("{", m.start()):block_span(a71, a71.find("{", m.start())) + 1] if m else ""
    bias = "bias-pull-up" in blk and '"gpio2"' in blk
    emit("PASS" if volup and bias else "FAIL", "dt-mainline-volup",
         f"mainline a71 volup pm6150l:2 ACTIVE_LOW+KEY_VOLUMEUP+wakeup={volup} "
         f"vol_up_n gpio2+bias-pull-up={bias}")
    dtsi = strip_comments(PM6150_DTSI.read_text(errors="ignore"))

    def pon_node(label):
        mm = re.search(label + r"\s*:\s*" + label + r"\s*\{", dtsi)
        if not mm:
            return ""
        o = dtsi.find("{", mm.start())
        return dtsi[o:block_span(dtsi, o) + 1]
    pk, rs = pon_node("pwrkey"), pon_node("resin")
    pk_ok = "0x8 0 IRQ_TYPE_EDGE_BOTH" in pk and "KEY_POWER" in pk and "gpios" not in pk
    rs_ok = "0x8 1 IRQ_TYPE_EDGE_BOTH" in rs and "gpios" not in rs
    emit("PASS" if pk_ok and rs_ok else "FAIL", "dt-mainline-pon",
         f"pm6150 pwrkey <0 0x8 0 EDGE_BOTH> KEY_POWER no-gpios={pk_ok}; "
         f"resin <0 0x8 1 EDGE_BOTH> no-gpios={rs_ok} (PON, not GPIO)")
    resin_ov = bool(re.search(r"&pm6150_resin\s*\{[^}]*KEY_VOLUMEDOWN", a71, re.S)
                    and re.search(r"&pm6150_resin\s*\{[^}]*wakeup-source", a71, re.S))
    emit("PASS" if resin_ov else "FAIL", "dt-mainline-resin",
         f"a71 &pm6150_resin KEY_VOLUMEDOWN+wakeup-source override={resin_ov}")
    if R07.is_file():
        r07 = R07.read_text(errors="ignore")
        g = bool(re.search(r"vol_up\s*\{[^}]*gpios\s*=\s*<0xffffffff\s+0x2\s+0x1>", r07, re.S)
                 and "linux,code = <0x73>" in r07 and "gpio-key,wakeup" in r07)
        st = bool(re.search(r"key_vol_up_default\s*\{[^}]*pins\s*=\s*\"gpio2\"[^}]*bias-pull-up", r07, re.S))
        fix = "/fragment@90/__overlay__/gpio_keys/vol_up:gpios:0" in r07
        emit("PASS" if g and st and fix else "FAIL", "dt-stock-r07",
             f"r07 vol_up gpios<ph 0x2 0x1> code0x73 wakeup={g} key_vol_up_default "
             f"gpio2 bias-pull-up={st} pm6150l fixup={fix}")
    else:
        emit("WARN", "dt-stock-r07",
             f"r07 absent ({R07}); RECORDED fallback vol_up <0xffffffff 0x2 0x1> "
             "0x73 wakeup, key_vol_up_default bias-pull-up (BTNS-AUDIT r07:3077/4835)")


def facp_checks():
    if not FACP_AML.is_file():
        emit("FAIL", "facp", f"FACP.aml missing {FACP_AML}")
        return
    b = FACP_AML.read_bytes()
    flags, = struct.unpack_from("<I", b, 0x70)
    pm1a_addr, = struct.unpack_from("<I", b, 0x38)
    sci, = struct.unpack_from("<H", b, 46)
    gas_addr, = struct.unpack_from("<Q", b, 0x98)  # PM1A_EVT GAS (rev5)
    ok = (b[:4] == b"FACP" and flags == 0x00300000
          and (flags >> 20) & 1 == 1 and (flags >> 21) & 1 == 1
          and (flags >> 4) & 1 == 0 and (flags >> 5) & 1 == 0
          and pm1a_addr == 0 and b[88] == 0 and sci == 0 and gas_addr == 0)
    emit("PASS" if ok else "FAIL", "facp-aml",
         f"FACP flags=0x{flags:08X} HWRED(bit20)={(flags>>20)&1} LPS0(bit21)={(flags>>21)&1} "
         f"PWR_BUTTON_CM(bit4)={(flags>>4)&1} SLP_BUTTON_CM(bit5)={(flags>>5)&1} "
         f"PM1A_EVT addr={pm1a_addr} len={b[88]} SCI={sci} GASaddr={gas_addr} "
         "(fixed button vestige: zero blocks under hw-reduced)")
    if FACP_ASL.is_file():
        a = FACP_ASL.read_text(errors="ignore")
        need = ["Control Method Power Button (V1) : 0", "Control Method Sleep Button (V1) : 0",
                "Hardware Reduced (V5) : 1", "Low Power S0 Idle (V5) : 1"]
        missing = [s for s in need if s not in a]
        emit("PASS" if not missing else "FAIL", "facp-asl",
             f"FACP.asl decode lines present={not missing} missing={missing}")
    else:
        emit("WARN", "facp-asl", f"FACP.asl absent {FACP_ASL} (AML parse above still live)")


def sister_checks():
    sil = find_silicium()
    if sil is None:
        emit("WARN", "sister-mode",
             f"no Silicium clone (tmp/phase-df, tmp/phase-audio); RECORDED @d95abf4: "
             f"surya pins {REC_SISTER['surya_pins']} a52q pins {REC_SISTER['a52q_pins']} "
             f"corpus {REC_SISTER['corpus_dsdt']} PNP0C0C={REC_SISTER['pnp0c0c']} "
             f"PNP0C0D={REC_SISTER['pnp0c0d_nabu_only']}(nabu) PNP0C0E={REC_SISTER['pnp0c0e']}")
        return
    print(f"INFO sister-mode LIVE clone={sil}")
    for name, rel, want in (("surya", "Xiaomi/surya/Decompiled/DSDT.dsl", [0, 0x0209, 1]),
                            ("a52q", "Samsung/a52q/Decompiled/DSDT.dsl", [0, 0x020F, 1])):
        code = strip_comments((sil / "Platforms" / rel).read_text(errors="ignore"))
        blk = device_block(code, "BTNS")
        pins = [s[5] for s in parse_gpioints(blk)]
        dsd = parse_dsd(blk)
        emit("PASS" if pins == want and dsd == EXPECTED_DSD else "FAIL",
             f"sister-{name}", f"{name} BTNS pins={pins} _DSDok={dsd == EXPECTED_DSD} "
                               f"(want pins {want}; PNP0C0C/D/E in file: "
                               f"{[code.count(h) for h in ('PNP0C0C', 'PNP0C0D', 'PNP0C0E')]})")
    ds = sorted((sil / "Platforms").rglob("Decompiled/DSDT.dsl"))
    c = d = e = 0
    d_files = []
    for p in ds:
        t = strip_comments(p.read_text(errors="ignore"))
        c += t.count("PNP0C0C"); d += t.count("PNP0C0D"); e += t.count("PNP0C0E")
        if "PNP0C0D" in t:
            d_files.append(str(p.relative_to(sil / "Platforms")))
    emit("PASS" if c == 0 and e == 0 and d == 1 and "nabu" in str(d_files) else "FAIL",
         "sister-corpus-pnp0c0",
         f"27-DSDT corpus n={len(ds)} PNP0C0C={c} PNP0C0D={d}{d_files} PNP0C0E={e} "
         "(only nabu tablet lid; surya/a52q phones 0)")


def inf_checks():
    moorea = find_moorea()
    if moorea is None:
        man = ""
        if MANIFEST.is_file():
            man = MANIFEST.read_text(errors="ignore")
        ok = ("QCOM1430" in man and "ACPI0011" not in man and "PNP0C0" not in man)
        emit("WARN" if ok else "FAIL", "inf-mode",
             f"no Moorea clone; RECORDED 109 INFs qcpmicgpio7150->QCOM1430 "
             f"ACPI0011=0 PNP0C0=0 (manifest corroborates QCOM1430/!ACPI0011={ok})")
        return
    print(f"INFO inf-mode LIVE moorea={moorea}")
    infs = list(moorea.rglob("*.inf"))
    hits = {"ACPI0011": [], "QCOM1430": [], "PNP0C0": []}
    for p in infs:
        t = dec_inf(p)
        for h in hits:
            if h in t:
                hits[h].append(p.name)
    ok = (hits["QCOM1430"] == ["qcpmicgpio7150.inf"] and not hits["ACPI0011"]
          and not hits["PNP0C0"])
    emit("PASS" if ok else "FAIL", "inf-hid-set",
         f"Moorea INFs n={len(infs)} QCOM1430={hits['QCOM1430']} "
         f"ACPI0011={hits['ACPI0011']} PNP0C0={hits['PNP0C0']} "
         "(ACPI0011 = in-box HidInterrupt.sys, no BSP INF)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true",
                    help="power pin 0->1 in temp patched copy (must FAIL)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)

    for p, what in ((MERGED5, "merged5"), (PATCH, "patch"), (FACP_AML, "FACP.aml")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL"); return 1
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH"); print("RESULT FAIL"); return 1

    base_text = MERGED5.read_text(errors="ignore")
    base_code = strip_comments(base_text)
    blk = device_block(base_code, "BTNS")
    specs = parse_gpioints(blk)
    emit("PASS" if specs == EXPECTED_SPECS else "FAIL", "merged5-btns-specs",
         f"merged5 BTNS specs pins={[s[5] for s in specs]} exact={specs == EXPECTED_SPECS}")
    dsd = parse_dsd(blk)
    emit("PASS" if dsd == EXPECTED_DSD else "FAIL", "merged5-btns-dsd",
         f"_DSD={dsd} (power 0x81 idx0, vol+ 0xE9 idx1, vol- 0xEA idx2)")
    pm01 = device_block(base_code, "PM01")
    dsm = bool(re.search(r"Arg2 == One\)\)\s*\{\s*Return \(Package \(0x02\) \{ Zero, One \}\)", pm01))
    emit("PASS" if dsm and '"QCOM1430"' in pm01 else "FAIL", "pm01-dsm1",
         f"PM01 QCOM1430 _DSM1={{0,1}} (emulated PON power/vol-)={dsm}")
    pep0 = device_block(base_code, "PEP0")
    emit("PASS" if '"QCOM1419"' in pep0 and "_DSM" not in pep0 else "FAIL", "pep0-no-dsm",
         "PEP0 QCOM1419 present, no _DSM/power-event method on button path")
    pnp = {h: base_code.count(h) for h in ("PNP0C0C", "PNP0C0D", "PNP0C0E")}
    emit("PASS" if all(v == 0 for v in pnp.values()) else "FAIL", "merged5-no-pnp0c0",
         f"merged5 PNP0C0C/D/E counts={pnp} (absent by design; see sister verdict)")
    emit("PASS" if not re.search(r"Name\s*\(\s*_AEI\b|Method\s*\(\s*_[EL]\d\d\b", blk)
         else "FAIL", "no-aei", "no _AEI/_Exx/_Lxx on BTNS (HidInterrupt.sys consumes GpioInts)")

    patch_text = PATCH.read_text(errors="ignore")
    neg = ("NEGATIVE" in patch_text and "acpi/merged5/a71-merged5.dsl" in patch_text)
    emit("PASS" if neg else "FAIL", "patch-header",
         f"patch NEGATIVE vs merged5={neg}")
    changed = [l[1:].strip() for l in patch_text.splitlines()
               if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    emit("PASS" if changed and all(c.startswith("//") for c in changed) else "FAIL",
         "patch-scope", f"changed lines={len(changed)} all comment-only (NEGATIVE)")

    dt_checks()
    facp_checks()
    sister_checks()
    inf_checks()

    scratch = ROOT / "tmp" / "phase-pwrbtn"
    scratch.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch)))
    try:
        rel = "acpi/merged5/a71-merged5.dsl"
        work = td / "w"
        (work / "acpi" / "merged5").mkdir(parents=True, exist_ok=True)
        (work / rel).write_text(base_text)
        r = subprocess.run(["patch", "-p1", "-d", str(work), "-i", str(PATCH)],
                           capture_output=True, text=True, timeout=120)
        out = (r.stdout or "") + (r.stderr or "")
        rejs = sorted(str(p.relative_to(work)) for p in work.rglob("*.rej"))
        emit("PASS" if r.returncode == 0 and not rejs else "FAIL", "patch-apply",
             f"patch -p1 rc={r.returncode} rejs={rejs} out={' | '.join(out.strip().splitlines()[:2])}")
        patched_text = (work / rel).read_text(errors="ignore")
        test_text = patched_text
        if args.seed and patched_text:
            seg_start = patched_text.find("Device (BTNS)")
            seg = patched_text[seg_start:seg_start + 4000]
            seg2 = seg.replace("{ 0x0000 }", "{ 0x0001 }", 1)  # power pin 0->1
            if seg2 != seg:
                print("INFO SEED: BTNS power pin 0->1 in temp patched copy")
                test_text = patched_text[:seg_start] + seg2 + patched_text[seg_start + 4000:]
            else:
                emit("FAIL", "seed", "seed power-pin bump did not apply")
        pcode = strip_comments(test_text)
        pblk = device_block(pcode, "BTNS")
        pspecs = parse_gpioints(pblk)
        emit("PASS" if pspecs == EXPECTED_SPECS else "FAIL", "patched-specs",
             f"patched BTNS pins={[s[5] for s in pspecs]} (seed 0->1 must FAIL)")
        dups = {"DeviceBTNS": len(re.findall(r"Device\s*\(\s*BTNS\s*\)", pcode)),
                "PNP0C0C": pcode.count("PNP0C0C"), "PNP0C0D": pcode.count("PNP0C0D"),
                "PNP0C0E": pcode.count("PNP0C0E")}
        emit("PASS" if dups == {"DeviceBTNS": 1, "PNP0C0C": 0, "PNP0C0D": 0, "PNP0C0E": 0}
             else "FAIL", "dup-scan", f"duplicates scan={dups}")
        emit("PASS" if not args.seed and patched_text != base_text else
             ("PASS" if args.seed else "FAIL"), "patched-differs",
             "comment-only patch applied (text differs from base)" if not args.seed
             else "seed text differs (expected)")
        work_dsl = td / "patched.dsl"
        work_dsl.write_text(test_text)
        bc = iasl_counts(iasl, MERGED5, td / "base")
        pc = iasl_counts(iasl, work_dsl, td / "patched")
        print(f"INFO iasl base(merged5)={bc} patched={pc}")
        emit("PASS" if pc and pc[0] == 0 else "FAIL", "iasl-patched",
             f"patched errors={pc[0] if pc else '?'} (must be 0)")
    finally:
        if args.keep_tmp:
            print(f"INFO kept temp dir: {td}")
        else:
            shutil.rmtree(td, ignore_errors=True)

    if AUDIT.is_file():
        atxt = AUDIT.read_text(errors="ignore")
        toks = ("ExclusiveAndWake", "PNP0C0C", "PNP0C0D", "PNP0C0E", "0x00300000",
                "HidInterrupt.sys", "NEGATIVE")
        emit("PASS" if all(s in atxt for s in toks) else "FAIL", "audit-table",
             f"PWRBTN-AUDIT.md tokens present={all(s in atxt for s in toks)}")
    else:
        emit("WARN", "audit-table", "PWRBTN-AUDIT.md not yet written (written after first harness run)")

    print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {sum(counts.values())} checks")
    result = "FAIL" if counts["FAIL"] else "PASS"
    print(f"RESULT {result}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
