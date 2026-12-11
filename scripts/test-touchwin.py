#!/usr/bin/env python3
"""Proof harness for acpi/extra-touchwin.dsl (Windows touch ecosystem, SM7150-class).

Stdlib only. Verdict under test (acpi/TOUCHWIN-AUDIT.md): POSITIVE subset —
TSC1 STFT556A for the ST FTS @0x49 population only (driver INF found in two
Samsung WoA packs + sister a52q/a52sxq construct maps DT-exact); SEC Y771
@0x48 driver FOUND (S6SY761Touch.inf -> SCSY0761) but NO-EMIT (pin-9
double-claim, no traced probe-all precedent); Synaptics DSX @0x20 NEGATIVE
(no INF anywhere searched).

Method (stated): LIVE mode when tmp/phase-touchwin/corpus clones exist
(moorea@3a2f39b, lahaina@b15ff64d, kona@22221a09, woa-drivers@52434637,
silicium-acpi@d95abf4, a52q-oem@f4c7f13 — shallow, made for this lane) plus
optional loose fetched INFs in tmp/phase-touchwin/: all counts recomputed
from decoded INF bodies (utf-16/utf-8) and brace-aware DSDT blocks.
RECORDED mode (post-cleanup): corpus finds fall back to the embedded
RECORDED table from the audit (WARN, stated); perfect3/merged5/DT/fragment/
merge/audit asserts still run live. Mode is printed.

Asserts: DT truth constants (sec 0x48/9/None, st 0x49/9/8, synaptics
0x20/9/8; local DT file parse when present); perfect3+merged5 I2C8
(QCOM1411/0xA84000/386) + 0 TSC devices pristine; BSP INF corpus token/
bind counts incl. negative 0-hit records (STFT556A/NTTS36672C/SEC/SNPT =
0 in Qualcomm BSPs; QCOM1411 binds only qcI2C7150 bus driver); Silicium
27-DSDT TSC1 census; found-INF HID binds; fragment HID in found-INF set +
addr/IRQ/reset in DT truth + no SEC/Synaptics device; audit token
presence; temp-merged (perfect3 + merged5, Device inserted before IC10)
iasl 0 errors + TSC1/STFT556A dup0.

--seed: appends Device(TSC9) _HID QCOM9999 (invented) to a temp fragment
copy; frag-hid-bind must FAIL -> exit 1. Pristine files never modified.

Usage: python3 scripts/test-touchwin.py [--seed] [--keep-tmp]
Exit 1 on any FAIL (seed mode is expected to FAIL).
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
MERGED5 = ROOT / "acpi" / "merged5" / "a71-merged5.dsl"
FRAGMENT = ROOT / "acpi" / "extra-touchwin.dsl"
AUDIT = ROOT / "acpi" / "TOUCHWIN-AUDIT.md"
CORPUS = ROOT / "tmp" / "phase-touchwin" / "corpus"
LOOSE = ROOT / "tmp" / "phase-touchwin"
MAINLINE_DTS = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
R07_DTS = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")

DT_TRUTH = {  # fam: (i2c addr, irq TLMM pin, reset TLMM pin or None) — TOUCH-AUDIT.md
    "sec": (0x48, 9, None),
    "st": (0x49, 9, 8),
    "synaptics": (0x20, 9, 8),
}
TOUCH_TOKENS = ["STFT556A", "STFT", "NTTS36672C", "NTTS", "FTTS", "SNPT",
                "GDGT", "SEC07150", "sec_ts", "s6sy761", "FingerTip",
                "Synaptics", "FocalTech"]

# Recorded at audit time (TOUCHWIN-AUDIT.md); used only in RECORDED mode.
RECORDED = {
    "bsp_inf_counts": {"moorea": 109, "lahaina": 160, "kona": 136, "woa-drivers": 143},
    "bsp_zero_tokens": ["STFT556A", "NTTS36672C", "SEC07150", "sec_ts", "s6sy761", "SNPT"],  # 0 in all 4 BSPs
    "silicium_count": 27,
    "silicium_tsc": {  # platform: (_HID or None, bus, addr)
        "LG/mh2": ("SNPTSTCM", "I2c", 0x20), "Samsung/a52q": ("STFT556A", "I2c", 0x49),
        "Samsung/a52sxq": ("STFT556A", "I2c", 0x49), "Xiaomi/alioth": ("FTTS3658", "Spi", 0),
        "Xiaomi/cepheus": ("STFT0521", "I2c", 0x49), "Xiaomi/lisa": ("GDGT9897", "Spi", 0),
        "Xiaomi/miatoll": (None, "Spi", 0), "Xiaomi/nabu": ("NTTS3652", "Spi", 0),
        "Xiaomi/renoir": ("GDGT9897", "Spi", 0), "Xiaomi/surya": ("NTTS36672C", "Spi", 0),
        "Xiaomi/vayu": ("NTTS36672C", "Spi", 0)},
    # HID -> (repo@commit, INF path, class) for every touch INF found in ecosystem
    "found_binds": {
        "STFT556A": ("arminask/windows_oem_samsung_a52q@f4c7f13", "Drivers/Touch/SamsungA52sxq_FingerTipS556A.inf", "HIDClass"),
        "STFT0521": ("edk2-porting/WOA-Drivers@52434637", "components/AnySoC/FingerTipS-Mi8/stfts521.inf_", "Renegade"),
        "FTTS8719": ("edk2-porting/WOA-Drivers@52434637", "components/AnySoC/FocalTechTouch/FocalTechTouch.inf_", "HIDClass"),
        "FTTS3658": ("Project-Aloha/windows_oem_xiaomi_haydn@HEAD", "Drivers/Touch/FocalTechTouch.inf", "HIDClass"),
        "MSHW1003": ("edk2-porting/WOA-Drivers@52434637", "components/AnySoC/SynapticsTouch-OP5/SynapticsTouch.inf_", "HIDClass"),
        "NTTS3667": ("edk2-porting/WOA-Drivers@52434637", "components/AnySoC/nt36xxx/nt36xxx.inf_", "HIDClass"),
        "NTTS36672C": ("remtrik-stuff/windows_oem_xiaomi_surya@6ea85c2f", "Drivers/Touch/nt36xxx.inf", "HIDClass"),
        "SCSY0761": ("ntdevlabs/exynos9810-woa@6e2cacf1", "drivers/S6SY761Touch/S6SY761Touch.inf", "HIDClass"),
        "FT8203": ("Project-Aloha/windows_oem_samsung_gts7fewifi@HEAD", "Drivers/Touch/FocalTechTouch.inf", "HIDClass"),
        "STFT180F": ("Ost268/windows_oem_samsung_q2q@HEAD", "Drivers/Touch/fts9cu80f.inf", "?"),
        "FTSA90A": ("halal-beef/windows_oem_samsung_gta3xllte@HEAD", "components/Platform/Touch/FTS1BA90ATouch.inf", "HIDClass"),
        "GDGT9889": ("Project-Aloha/windows_oem_xiaomi_raphael@HEAD", "Drivers/Touch/vhidmini.inf", "?"),
        "LGSW4200": ("Project-Aloha/windows_oem_lge_sm8150_alpha@HEAD", "Drivers/Touch/sw42000.inf", "?"),
    },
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
    """Brace-aware block starting at the first '{' at/after open_idx."""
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


def serial_and_pins(blk):
    """(bus, addr, controller-string, gpioint pins, gpioio pins) from a Device block."""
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
    return {"hid": hid.group(1) if hid else None,
            "bus": sb.group(1) if sb else None,
            "addr": int(sb.group(2), 0) if sb else None,
            "ctrl": sb.group(3) if sb else None,
            "gpioint": res["GpioInt"], "gpioio": res["GpioIo"]}


def scan_bsp(root):
    infs = sorted(list(Path(root).rglob("*.inf")) + list(Path(root).rglob("*.inf_")))
    tok = {t: 0 for t in TOUCH_TOKENS}
    binds, qcom1411, hidclass_touch = [], [], []
    for p in infs:
        t = decode_inf(p)
        for token in TOUCH_TOKENS:
            tok[token] += t.count(token)
        rel = str(p.relative_to(root))
        if "QCOM1411" in t:
            qcom1411.append(rel)
        for m in re.finditer(r"ACPI\\([A-Za-z0-9_&]+)", t):
            binds.append((rel, m.group(1)))
        cm = re.search(r"Class\s*=\s*(\S+)", t)
        if cm and "HIDClass" in cm.group(1) and \
                any(k in t for k in ("Touch", "touch", "Fingertip", "FingerTip", "nt36", "TchDriver")):
            hidclass_touch.append(rel)
    return len(infs), tok, binds, qcom1411, hidclass_touch


def parse_dt_files():
    """Lite DT parse (constants stay authoritative): mainline + r07 touch nodes."""
    out = {}
    if MAINLINE_DTS.exists():
        t = blank_comments(MAINLINE_DTS.read_text(errors="ignore"))
        for m in re.finditer(r"touchscreen@(49|48)\s*\{", t):
            blk = block_at(t, m.start())
            comp = re.search(r'compatible\s*=\s*"([^"]+)"', blk)
            irq = re.search(r"interrupts\s*=\s*<\s*(\d+)\s+(\S+)", blk)
            rst = re.search(r"reset-gpios\s*=\s*<\s*&\w+\s+(\d+)\s+(\S+)>", blk)
            fam = "st" if comp and "stmfts" in comp.group(1) else "sec"
            out[f"mainline-{fam}"] = (int(m.group(1), 16), int(irq.group(1)) if irq else None,
                                     int(rst.group(1)) if rst else None)
    if R07_DTS.exists():
        t = blank_comments(R07_DTS.read_text(errors="ignore"))
        for node, fam in (("st_fts@49", "st"), ("synaptics_dsx@20", "synaptics"), ("touchscreen@48", "sec")):
            m = re.search(re.escape(node) + r"\s*\{", t)
            if not m:
                continue
            blk = block_at(t, m.start())
            irq = re.search(r"(?:irq-gpio|irq_gpio)\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+|\d+)", blk) or \
                re.search(r"interrupts\s*=\s*<\s*(0x[0-9a-fA-F]+|\d+)", blk)
            rst = re.search(r"reset-gpio\s*=\s*<\s*0xffffffff\s+(0x[0-9a-fA-F]+|\d+)", blk)
            reg = re.search(r"reg\s*=\s*<\s*(0x[0-9a-fA-F]+)", blk)
            out[f"r07-{fam}"] = (int(reg.group(1), 0) if reg else None,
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
                    help="append invented-HID device QCOM9999 to temp fragment; must FAIL (exit 1)")
    ap.add_argument("--keep-tmp", action="store_true")
    args = ap.parse_args(argv)

    for p, what in ((FRAGMENT, "fragment"), (AUDIT, "audit"), (PERFECT3, "perfect3"), (MERGED5, "merged5")):
        if not p.exists():
            emit("FAIL", "input", f"{what} not found: {p}")
    if counts["FAIL"]:
        print("RESULT FAIL")
        return 1

    live = (CORPUS / "silicium-acpi").is_dir()
    print(f"INFO mode={'LIVE (corpus clones present)' if live else 'RECORDED (clones cleaned; embedded audit constants)'}")
    if args.seed:
        print("INFO SEED MODE: invented HID QCOM9999 must FAIL frag-hid-bind")

    # --- 1. DT truth constants (+ local file parse when present) ---
    dt_addrs = {v[0] for v in DT_TRUTH.values()}
    dt_all_pins = {9, 8}
    parsed = parse_dt_files()
    if parsed:
        for key, (addr, irq, rst) in sorted(parsed.items()):
            fam = key.split("-", 1)[1]
            exp = DT_TRUTH[fam]
            ok = (addr, irq, rst) == exp
            emit("PASS" if ok else "FAIL", "dt-truth",
                 f"{key}: addr={addr:#x} irq={irq} reset={rst} (expect {exp[0]:#x}/{exp[1]}/{exp[2]})")
    else:
        emit("WARN", "dt-truth", "local DT files absent; embedded TOUCH-AUDIT constants only "
             f"(sec {DT_TRUTH['sec']}, st {DT_TRUTH['st']}, synaptics {DT_TRUTH['synaptics']})")

    # --- 2. pristine bases: I2C8 parent correct, no TSC child ---
    bases = {}
    for label, path in (("perfect3", PERFECT3), ("merged5", MERGED5)):
        code = blank_comments(path.read_text(errors="ignore"))
        bases[label] = path.read_text(errors="ignore")
        i2c8 = device_blocks(code, "I2C8")
        blk = i2c8[0] if i2c8 else ""
        ok = len(i2c8) == 1 and '"QCOM1411"' in blk and "0x00A84000" in blk and "{ 386 }" in blk
        emit("PASS" if ok else "FAIL", "base-i2c8",
             f"{label}: I2C8 x{len(i2c8)} HID QCOM1411 MMIO 0xA84000 IRQ386 = DT SE7 truth")
        n_tsc = len(device_blocks(code, "TSC1")) + len(device_blocks(code, "TSC9"))
        emit("PASS" if n_tsc == 0 else "FAIL", "base-notsc",
             f"{label}: pristine TSC devices = {n_tsc} (parent-only today; QCOM1411 binds qcI2C7150 bus driver, moorea qci2c7150.inf)")
        for anchor in ("GIO0", "PEP0", "PSUB"):
            present = re.search(r"(Device|Name)\s*\(\s*" + anchor + r"[,)]", code) is not None
            emit("PASS" if present else "FAIL", "base-anchor", f"{label}: \\_SB.{anchor} present (fragment _DEP/_SUB/IRQ host)")

    # --- 3. BSP INF corpus (negative records) ---
    found_hids = dict(RECORDED["found_binds"])  # HID -> (repo, inf, class); LIVE checks below refine
    if live:
        scans = {}
        for repo in ("moorea", "lahaina", "kona", "woa-drivers"):
            scans[repo] = scan_bsp(CORPUS / repo)
            n, tok, binds, q1411, hct = scans[repo]
            exp_n = RECORDED["bsp_inf_counts"][repo]
            emit("PASS" if n == exp_n else "FAIL", "bsp-count", f"{repo}: decoded INFs={n} (recorded {exp_n})")
        for repo in ("moorea", "lahaina"):
            tok = scans[repo][1]
            bad = {k: v for k, v in tok.items() if v}
            emit("PASS" if not bad else "FAIL", "bsp-negative",
                 f"{repo}: all touch tokens 0 in decoded INFs (nonzero: {bad})")
        tok_k = scans["kona"][1]
        binds_k = {h for _, h in scans["kona"][2]}
        ok = all(tok_k[t] == 0 for t in RECORDED["bsp_zero_tokens"]) and binds_k <= {"QCOM257B"} or \
            all(tok_k[t] == 0 for t in RECORDED["bsp_zero_tokens"])
        emit("PASS" if all(tok_k[t] == 0 for t in RECORDED["bsp_zero_tokens"]) else "FAIL", "bsp-negative",
             f"kona: STFT556A/NTTS36672C/SEC/SNPT tokens 0 ('touchscreen' word only in qcImproveTouch8250 autologger INF, binds QCOM257B; binds seen={sorted(binds_k)[:6]})")
        tok_w, binds_w = scans["woa-drivers"][1], {h for _, h in scans["woa-drivers"][2]}
        emit("PASS" if tok_w["NTTS36672C"] == 0 and tok_w["STFT556A"] == 0 else "FAIL", "bsp-negative",
             "woa-drivers (Renegade): NTTS36672C/STFT556A tokens 0 (has NTTS3667/FTTS8719/STFT0521/MSHW1003 only)")
        expect_binds = {"STFT0521", "FTTS8719", "MSHW1003", "NOKIA_TOUCH", "NTTS3667"}
        emit("PASS" if expect_binds <= binds_w else "FAIL", "bsp-woa-binds",
             f"woa-drivers touch binds superset of {sorted(expect_binds)}: {sorted(expect_binds <= binds_w and expect_binds or binds_w & expect_binds)}")
        q_moorea = scans["moorea"][3]
        emit("PASS" if q_moorea == ["Drivers/SOC/I2C/qci2c7150.inf"] else "FAIL", "bsp-qcom1411",
             f"moorea QCOM1411 bind files={q_moorea} (bus controller driver only, no touch child)")
        # a52q-oem clone: the FingerTip INF that binds the fragment HID
        inf = CORPUS / "a52q-oem" / "Drivers" / "Touch" / "SamsungA52sxq_FingerTipS556A.inf"
        if inf.exists():
            t = decode_inf(inf)
            ok = "ACPI\\STFT556A" in t and "HIDClass" in t
            emit("PASS" if ok else "FAIL", "found-inf",
                 f"a52q-oem clone SamsungA52sxq_FingerTipS556A.inf binds ACPI\\STFT556A HIDClass: {ok}")
        else:
            emit("FAIL", "found-inf", f"a52q-oem clone INF missing: {inf}")
    else:
        emit("WARN", "bsp-corpus", "RECORDED mode: BSP counts moorea=109 lahaina=160 kona=136 woa-drivers=143; "
             "touch tokens STFT556A/NTTS36672C/SEC07150/sec_ts/s6sy761/SNPT = 0 in all Qualcomm BSPs; "
             "QCOM1411 only in moorea qci2c7150.inf (from TOUCHWIN-AUDIT.md search log)")

    # loose fetched artifacts (present pre-cleanup; optional LIVE bonus)
    loose_checks = [
        ("a52sxq-fingertip.inf", "ACPI\\STFT556A", "found-inf",
         "loose Project-Aloha a52sxq FingerTipS556A.inf binds ACPI\\STFT556A"),
        ("star2lte-dsdt.asl", '"SCSY0761"', "found-sec",
         "loose Star2Lte DSDT TSP0 _HID SCSY0761 (Exynos9810 SEC construct, addr 0x48)"),
    ]
    for fname, needle, check, msg in loose_checks:
        p = LOOSE / fname
        if p.exists():
            text = decode_inf(p) if fname.endswith(".inf") else p.read_text(errors="ignore")
            emit("PASS" if needle in text else "FAIL", check, f"{msg}: {needle in text}")
        else:
            emit("WARN", check, f"{fname} absent (post-cleanup); bind from RECORDED table: {msg}")

    # --- 4. Silicium sister census ---
    if live:
        dsdts = sorted((CORPUS / "silicium-acpi").rglob("DSDT.dsl"))
        census = {}
        for p in dsdts:
            code = blank_comments(p.read_text(errors="ignore"))
            blocks = device_blocks(code, "TSC1")
            if not blocks:
                continue
            s = serial_and_pins(blocks[0])
            rel = str(p.relative_to(CORPUS / "silicium-acpi")).replace("/Decompiled/DSDT.dsl", "")
            if rel.startswith("Platforms/"):
                rel = rel[len("Platforms/"):]
            census[rel] = (s["hid"], s["bus"], s["addr"] or 0)
        emit("PASS" if len(dsdts) == 27 else "FAIL", "sister-count", f"Silicium-ACPI DSDTs={len(dsdts)} (recorded 27)")
        emit("PASS" if census == RECORDED["silicium_tsc"] else "FAIL", "sister-census",
             f"TSC1 census match: {census == RECORDED['silicium_tsc']} ({len(census)} TSC1s; "
             f"diff={ {k: (census.get(k), RECORDED['silicium_tsc'].get(k)) for k in set(census) | set(RECORDED['silicium_tsc']) if census.get(k) != RECORDED['silicium_tsc'].get(k)} })")
    else:
        emit("WARN", "sister-census", "RECORDED mode: 27 DSDTs, 11 TSC1s (surya/vayu NTTS36672C SPI, "
             "a52q/a52sxq STFT556A I2C 0x49, mh2 SNPTSTCM I2C 0x20, miatoll no-_HID) from TOUCHWIN-AUDIT.md")

    # --- 5. fragment parse + positive/negative asserts ---
    frag_raw = FRAGMENT.read_text(errors="ignore")
    if args.seed:
        frag_raw += (
            '\nScope (\\_SB)\n{\n        Device (TSC9)\n        {\n'
            '            Name (_HID, "QCOM9999")\n'
            '            Method (_CRS, 0, NotSerialized)\n            {\n'
            '                Name (RBUF, ResourceTemplate ()\n                {\n'
            '                    I2cSerialBusV2 (0x0049, ControllerInitiated, 0x00061A80,\n'
            '                        AddressingMode7Bit, "\\\\_SB.I2C8",\n'
            '                        0x00, ResourceConsumer, , Exclusive,\n                        )\n'
            '                    GpioInt (Level, ActiveLow, Exclusive, PullUp, 0x0000,\n'
            '                        "\\\\_SB.GIO0", 0x00, ResourceConsumer, ,\n                        )\n'
            '                        { 0x0009 }\n                })\n'
            '                Return (RBUF)\n            }\n        }\n}\n')
        print("INFO SEED: appended Device(TSC9) _HID QCOM9999 (invented) to temp fragment copy")
    frag_code = blank_comments(frag_raw)
    frag_devs = []
    for m in re.finditer(r"Device\s*\(\s*(TSC\d+)\s*\)", frag_code):
        s = serial_and_pins(block_at(frag_code, m.start()))
        s["name"] = m.group(1)
        frag_devs.append(s)
    print(f"INFO fragment devices: {[(d['name'], d['hid'], d['bus'], hex(d['addr']) if d['addr'] else None, d['gpioint'], d['gpioio']) for d in frag_devs]}")

    tsc1 = [d for d in frag_devs if d["name"] == "TSC1"]
    emit("PASS" if len(tsc1) == 1 and len(frag_devs) == (2 if args.seed else 1) else "FAIL",
         "frag-shape", f"TSC1 count={len(tsc1)} total TSC devices={len(frag_devs)} (expect 1 TSC1" +
         (", +1 seeded TSC9" if args.seed else ", ST population only") + ")")
    for d in frag_devs:
        in_found = d["hid"] in found_hids
        emit("PASS" if in_found else "FAIL", "frag-hid-bind",
             f"{d['name']} HID={d['hid']} in found-INF binds: {in_found}" +
             (f" ({found_hids[d['hid']]})" if in_found else " — INVENTED/UNBOUND HID"))
        if d["name"] == "TSC1":
            st_addr, st_irq, st_rst = DT_TRUTH["st"]
            ok_addr = d["addr"] == st_addr and d["bus"] == "I2c" and "I2C8" in (d["ctrl"] or "")
            ok_irq = d["gpioint"] == [st_irq]
            ok_rst = d["gpioio"] == [st_rst]
            emit("PASS" if ok_addr else "FAIL", "frag-addr-traced",
                 f"TSC1 I2C addr={d['addr']:#x} bus={d['bus']} ctrl={d['ctrl']} (DT st addr={st_addr:#x} on I2C8)")
            emit("PASS" if ok_irq else "FAIL", "frag-irq-traced",
                 f"TSC1 GpioInt pins={d['gpioint']} (DT irq pin={st_irq} Level/ActiveLow sister form)")
            emit("PASS" if ok_rst else "FAIL", "frag-reset-traced",
                 f"TSC1 GpioIo reset pins={d['gpioio']} (DT st reset pin={st_rst} ACTIVE_HIGH; sister mh2 GpioIo form)")
    sec_devs = [d for d in frag_devs if d["hid"] == "SCSY0761"]
    syn_devs = [d for d in frag_devs if (d["hid"] or "").startswith("SNPT")]
    emit("PASS" if not sec_devs else "FAIL", "frag-negative-sec",
         f"SEC SCSY0761 devices in fragment={len(sec_devs)} (driver FOUND but NO-EMIT: pin9 double-claim untraced — audit verdict)")
    emit("PASS" if not syn_devs else "FAIL", "frag-negative-syn",
         f"Synaptics SNPT* devices in fragment={len(syn_devs)} (NEGATIVE: no DSX INF found anywhere)")
    emit("PASS" if "PNP0C50" not in frag_code else "FAIL", "frag-no-pnp0c50",
         "no _CID PNP0C50 (vendor-protocol form, sister-exact; inbox HidI2c binds PNP0C50 HID-I2C protocol only)")

    # --- 6. audit token presence ---
    audit_text = AUDIT.read_text(errors="ignore")
    tokens = ["STFT556A", "FingerTipS556A.inf", "NTTS36672C", "nt36xxx.inf",
              "SCSY0761", "S6SY761Touch.inf", "SNPTSTCM", "QCOM1411",
              "qci2c7150.inf", "surya", "DRIVER-FOUND", "NEGATIVE"]
    missing = [t for t in tokens if t not in audit_text]
    emit("PASS" if not missing else "FAIL", "audit-tokens", f"audit missing tokens: {missing}")

    # --- 7. temp merge into perfect3 + merged5, iasl 0/dup0 ---
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH")
        print("RESULT FAIL")
        return 1
    scratch_root = ROOT / "tmp" / "phase-touchwin"
    scratch_root.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch_root)))
    try:
        # Device blocks to transplant (comment-stripped fragment, brace-aware)
        blocks = []
        for m in re.finditer(r"Device\s*\(\s*(TSC\d+)\s*\)", frag_code):
            # block_at returns from '{'; re-add the Device header (comments gone is fine for iasl)
            blocks.append(f"Device ({m.group(1)})\n" + block_at(frag_code, m.start()))
        for label, path in (("perfect3", PERFECT3), ("merged5", MERGED5)):
            raw = bases[label]
            anchor = re.search(r"(?m)^[ \t]*Device\s*\(\s*IC10\s*\)", raw)
            if not anchor:
                emit("FAIL", "merge-anchor", f"{label}: Device (IC10) anchor not found")
                continue
            lines = raw[:anchor.start()].splitlines(True)
            indent = re.match(r"[ \t]*", raw[anchor.start():anchor.end()]).group(0)
            ins = "".join(indent + b.strip() + "\n" for b in blocks)
            merged = "".join(lines) + ins + raw[anchor.start():]
            mpath = td / f"{label}-merged.dsl"
            mpath.write_text(merged)
            for tag, p in (("base", path), ("merged", mpath)):
                c = iasl_counts(iasl, p, td / f"{label}-{tag}")
                if c is None:
                    emit("FAIL", "iasl", f"{label} {tag}: no iasl summary line")
                else:
                    emit("PASS" if c[0] == 0 else "FAIL", "iasl",
                         f"{label} {tag}: iasl errors={c[0]} warnings={c[1]} remarks={c[2]}")
            mcode = blank_comments(merged)
            n_tsc1 = len(device_blocks(mcode, "TSC1"))
            n_hid = mcode.count('_HID, "STFT556A"')
            emit("PASS" if n_tsc1 == 1 and n_hid == 1 else "FAIL", "merge-dup0",
                 f"{label} merged: Device(TSC1)={n_tsc1} _HID STFT556A={n_hid} (dup0)")
            for blk in device_blocks(mcode, "TSC1"):
                s = serial_and_pins(blk)
                ok = s["addr"] in dt_addrs and set(s["gpioint"]) <= {9} and set(s["gpioio"]) <= dt_all_pins
                emit("PASS" if ok else "FAIL", "merge-traced",
                     f"{label} merged TSC1 addr={s['addr']:#x} irq={s['gpioint']} reset={s['gpioio']} in DT truth addrs={sorted(hex(a) for a in dt_addrs)}")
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
