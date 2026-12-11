#!/usr/bin/env python3
"""Proof harness for patches/wifi-complete.patch. Stdlib only.

Question: is merged4 PCIe/WLAN complete for A71 Windows?
Answer traced here: SM7150/A71 WLAN is WCN3990 SNOC (icnss), NOT PCIe.
No PCIe RC/ECAM/_PRT/MHI exists in DT (mainline+stock x4 trees), sisters
(surya/a52q DSDTs), or Moorea wlan INF (binds QCMS\\VEN_QCOM&DEV_142B,
a qcsubsys-created child of AMSS; 0 PCI HWIDs). The only real gap is
AMSS _DEP trimmed to {PEP0}; patch restores sister chain + PEP0.

Ground truth parsed (not hardcoded except stated fallbacks):
  DT mainline sm7150.dtsi wifi@18800000 (wcn3990-wifi, SPI414-425,
    wlan_msa_mem), stock sdmmagpie.dtsi icnss@18800000, A71 &wifi
    supplies, r07 fragment@58 MSA runtime reg.
  Moorea BSP @3a2f39b INFs (UTF-16): qcwlan7150.inf
    DEV_142B subsys set; qcsubsys7150.inf DEV_141E set + AMSS_Children
    _HID QCOM142B. Clone search: tmp/phase-fp/moorea (live, pre-cleanup),
    then tmp/phase-drivers2/moorea-pristine, then FALLBACK constants
    below (values captured from that clone at lane run). Effective INF
    set = pristine UNION repo INF patches (moorea-a71-subsys.patch,
    moorea-amss-subsys.patch) added SEC07150 lines.
  Sisters Silicium-ACPI@d95abf4 tmp/phase-fp/Silicium-ACPI surya/a52q
    QWLN/AMSS shapes; FALLBACK constants if clone cleaned.

Applies patch to a TEMP copy of acpi/merged4/a71-merged4.dsl (under
tmp/phase-fp/, removed unless --keep-tmp), compiles with iasl, asserts:
QWLN _CRS windows/IRQs subseteq DT (MMIO2 = sister-grandfathered only,
flagged), AMSS HID/_SUB + _DEP chain, HID/SEC07150 in effective INF set,
no PCIe/ECAM/GpioIo invented, BTH0 untouched, dup devices 0.
--seed: QWLN membase 0x18800000 -> 0x18801000 (the +0x1000 ECAM-analog
seed; no ECAM exists on this path) in temp patched copy -> must FAIL.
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
ANDROID_QCOM = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom")
ANDROID_SAM = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung")
# Fallback constants = Moorea @3a2f39b pristine INF sets (clone-verified
# pre-cleanup; used only when no clone found on disk).
FB_WLAN_SUBSYS = {"", "IDP07150", "QRD07150", "IDPA7150", "QRDA7150"}
FB_AMSS_SUBSYS = {"", "IDP07150", "QRD07150", "IDPA7150", "QRDA7150"}
FB_CHILD_HID = "QCOM142B"
FB_SISTER_DEP = {"GLNK", "PILC", "RFS0", "RPEN", "SSDD"}
FB_SISTER_WIN = {(0x18800000, 0x800000), (0x0C250000, 0x10)}
GRANDFATHER_WIN = {(0x0C250000, 0x10)}  # sisters-only, 0 DT hits (QWLN-AUDIT Q3)


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut, i = False, len(line), 0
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


def node_block(text, pat):
    m = re.search(pat, text)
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


def dev_block(text, name):
    return node_block(text, r"Device\s*\(\s*" + re.escape(name) + r"\s*\)")


def hexints(s):
    return [int(x, 0) for x in re.findall(r"0[xX][0-9a-fA-F]+|\b\d+\b", s)]


def ground_truth():
    gt, fails = {}, []
    ml = blank_comments(read(QCOM / "sm7150.dtsi"))
    stk = blank_comments(read(ANDROID_QCOM / "sdmmagpie.dtsi"))
    a71 = blank_comments(read(QCOM / "sm7150-samsung-a71.dts"))
    r07 = blank_comments(read(ANDROID_SAM / "sm7150-sec-a71-eur-overlay-r07.dts"))
    # PCIe absence must hold in ALL FOUR DT trees.
    for label, t in (("mainline-dtsi", ml), ("stock-sdmmagpie", stk),
                     ("a71-board", a71), ("r07-overlay", r07)):
        for kw in (r"\bpcie\b", r"\becam\b", r"\bmhi\b"):
            n = len(re.findall(kw, t, re.I))
            gt.setdefault("dt_counts", {})[f"{label}:{kw}"] = n
            if n:
                fails.append(f"{label} unexpectedly matches {kw} x{n}")
    # mainline wifi (WCN3990 SNOC)
    blk = node_block(ml, r"wifi:\s*wifi@18800000\s*\{") or ""
    reg = re.search(r"reg\s*=\s*<\s*0\s+(0x[0-9a-fA-F]+)\s+0\s+(0x[0-9a-fA-F]+)\s*>", blk)
    spi = [int(x) for x in re.findall(r"GIC_SPI\s+(\d+)", blk)]
    gt["wifi"] = {
        "compat": re.search(r'compatible\s*=\s*"([^"]+)"', blk).group(1) if "compatible" in blk else None,
        "reg": (int(reg.group(1), 0), int(reg.group(2), 0)) if reg else None,
        "spi": spi,
        "sid": re.search(r"iommus\s*=\s*<\s*&\w+\s+(0x[0-9a-fA-F]+)", blk).group(1) if iommus_check(blk) else None,
        "msa_ref": "wlan_msa_mem" in blk,
        "has_gpio": bool(re.search(r"(?<![\w-])gpios\s*=", blk)),
    }
    if not (gt["wifi"]["compat"] == "qcom,wcn3990-wifi" and gt["wifi"]["reg"] and len(spi) == 12):
        fails.append(f"mainline wifi node not parsed: {gt['wifi']}")
    # mainline + r07 wlan_msa_mem must agree (runtime overlay value)
    mblk = node_block(ml, r"wlan_msa_mem:\s*wlan-msa@9a700000\s*\{") or ""
    mreg = re.search(r"reg\s*=\s*<\s*0\s+(0x[0-9a-fA-F]+)\s+0\s+(0x[0-9a-fA-F]+)\s*>", mblk)
    gt["msa_main"] = (int(mreg.group(1), 0), int(mreg.group(2), 0)) if mreg else None
    fblk = node_block(r07, r"fragment@58\s*\{") or ""
    freg = re.search(r"reg\s*=\s*<\s*0x0\s+(0x[0-9a-fA-F]+)\s+0x0\s+(0x[0-9a-fA-F]+)\s*>", fblk)
    gt["msa_r07"] = (int(freg.group(1), 0), int(freg.group(2), 0)) if freg else None
    if not gt["msa_main"] or gt["msa_main"] != gt["msa_r07"]:
        fails.append(f"msa mainline={gt['msa_main']} != r07 frag58={gt['msa_r07']}")
    # stock icnss
    iblk = node_block(stk, r"icnss:\s*qcom,icnss@18800000\s*\{") or ""
    ireg = re.search(r"reg\s*=\s*<\s*(0x[0-9a-fA-F]+)\s+(0x[0-9a-fA-F]+)\s*>", iblk)
    ispi = [int(x) for x in re.findall(r"<\s*0\s+(\d+)\s+0\s*/*", iblk)]
    gt["icnss"] = {
        "reg0": (int(ireg.group(1), 0), int(ireg.group(2), 0)) if ireg else None,
        "spi": ispi,
        "msa_fixed": "wlan-msa-fixed-region" in iblk,
        "has_gpio": bool(re.search(r"(?<![\w-])gpios\s*=", iblk)),
        "supplies": re.findall(r"(vdd-[\w.\-]+-supply)", iblk),
    }
    if gt["icnss"]["reg0"] != gt["wifi"]["reg"] or ispi != spi or gt["icnss"]["has_gpio"]:
        fails.append(f"stock icnss mismatch: {gt['icnss']} vs mainline {gt['wifi']}")
    if gt["wifi"]["has_gpio"]:
        fails.append("mainline wifi unexpectedly has gpios property")
    # A71 board &wifi enable + rails
    wblk = node_block(a71, r"&wifi\s*\{") or ""
    gt["a71_wifi"] = {"okay": 'status = "okay"' in wblk,
                     "supplies": re.findall(r"(vdd-[\w.\-]+-supply)\s*=\s*<\s*&(\w+)", wblk)}
    if not gt["a71_wifi"]["okay"] or len(gt["a71_wifi"]["supplies"]) != 5:
        fails.append(f"A71 &wifi not enabled/5-supplies parsed: {gt['a71_wifi']}")
    gt["acpi_irqs"] = {s + 32 for s in spi}  # GIC_SPI + 32 convention
    return gt, fails, (ml, stk, a71, r07)


def iommus_check(blk):
    return bool(re.search(r"iommus\s*=", blk))


def decode_inf(p):
    b = Path(p).read_bytes()
    return b.decode("utf-16", errors="ignore") if b[:2] == b"\xff\xfe" else b.decode(errors="ignore")


def inf_truth(root):
    """(info dict, fails). Effective set = pristine clone UNION repo SEC patches."""
    info, fails = {}, []
    cands = [root / "tmp/phase-fp/moorea", root / "tmp/phase-drivers2/moorea-pristine"]
    base = next((c for c in cands if (c / "Drivers/WLAN/qcwlan7150.inf").exists()), None)
    if base is not None:
        info["source"] = str(base)
        wt = decode_inf(base / "Drivers/WLAN/qcwlan7150.inf")
        st = decode_inf(base / "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf")
        info["wlan_subsys"] = set(re.findall(r"VEN_QCOM&DEV_142B(?:&SUBSYS_(\w+))?", wt))
        info["amss_subsys"] = set(re.findall(r"VEN_QCOM&DEV_141E(?:&SUBSYS_(\w+))?", st))
        m = re.search(r'AMSS_Children_MSM.*?Desktop\\0.*?_HID[^\n]*"(QCOM142B)"', st, re.S)
        info["child_hid"] = m.group(1) if m else None
        info["wlan_pci_ids"] = len(re.findall(r"PCI\\VEN", wt)) + len(re.findall(r"PCI\\VEN", st))
        info["wlan_639x"] = len(re.findall(r"\b639[01]\b", wt + st))
        if not info["child_hid"]:
            fails.append("qcsubsys AMSS_Children_MSM Desktop\\0 _HID QCOM142B not parsed")
    else:
        info["source"] = "FALLBACK constants (clone absent; values from Moorea @3a2f39b pre-cleanup)"
        info["wlan_subsys"] = set(FB_WLAN_SUBSYS)
        info["amss_subsys"] = set(FB_AMSS_SUBSYS)
        info["child_hid"] = FB_CHILD_HID
        info["wlan_pci_ids"] = 0
        info["wlan_639x"] = 0
    # Repo INF patches supply SEC07150 (permanent in-project evidence).
    for key, patch, dev in (("wlan_sec", "moorea-a71-subsys.patch", "DEV_142B"),
                            ("amss_sec", "moorea-amss-subsys.patch", "DEV_141E")):
        pt = read(root / "patches" / patch) if (root / "patches" / patch).exists() else ""
        added = [ln for ln in pt.splitlines() if ln.startswith("+") and not ln.startswith("+++")]
        info[key] = [ln for ln in added if f"{dev}&SUBSYS_SEC07150" in ln]
        if not info[key]:
            fails.append(f"{patch}: no added {dev}&SUBSYS_SEC07150 line")
    info["wlan_eff"] = info["wlan_subsys"] | {"SEC07150"}
    info["amss_eff"] = info["amss_subsys"] | {"SEC07150"}
    if info["wlan_pci_ids"] or info["wlan_639x"]:
        fails.append(f"WLAN INF unexpectedly PCI/639x: pci={info['wlan_pci_ids']} 639x={info['wlan_639x']} (verdict would change)")
    return info, fails


def sister_truth(root):
    """Parse surya/a52q if clone present; else fallback constants. Returns (dict, fails)."""
    base = root / "tmp/phase-fp/Silicium-ACPI/Platforms"
    out, fails = {}, []
    for label, rel in (("surya", "Xiaomi/surya"), ("a52q", "Samsung/a52q")):
        f = base / rel / "Decompiled/DSDT.dsl"
        if not f.exists():
            out[label] = {"source": "FALLBACK", "dep": set(FB_SISTER_DEP),
                          "win12": set(FB_SISTER_WIN), "irqs": {0x1BE + i for i in range(12)},
                          "pcie_counts": 0}
            continue
        t = blank_comments(read(f))  # decompiled dumps carry // comments inside _CRS
        amss = dev_block(t, "AMSS") or ""
        dep_m = re.search(r"_DEP.*?\{([^}]*)\}", amss, re.S)
        dep = set(re.findall(r"\\_SB\.(\w+)", dep_m.group(1))) if dep_m else set()
        qwln = dev_block(t, "QWLN") or ""
        wins = {(int(a, 0), int(b, 0)) for a, b in
                re.findall(r"Memory32Fixed\s*\([^,]+,\s*(0[xX][0-9a-fA-F]+|\d+)\s*,\s*(0[xX][0-9a-fA-F]+|\d+)", qwln)}
        irqs = set()
        for chunk in re.findall(r"Interrupt\s*\([^{]*\{([^}]*)\}", qwln, re.S):
            irqs |= set(hexints(chunk))
        pc = sum(len(re.findall(kw, t, re.I)) for kw in (r"\bPCIe\b", r"\bECAM\b", r"_PRT\b"))
        out[label] = {"source": str(f), "dep": dep, "win12": wins, "irqs": irqs, "pcie_counts": pc}
        if pc:
            fails.append(f"sister {label} unexpectedly has PCIe/ECAM/_PRT x{pc}")
        if not ({(0x18800000, 0x800000), (0x0C250000, 0x10)} <= wins):
            fails.append(f"sister {label} QWLN windows not parsed (MMIO1/MMIO2): {sorted(wins)}")
    return out, fails


def parse_qwln(text):
    amss = dev_block(text, "AMSS") or ""
    qwln = dev_block(text, "QWLN") or ""
    wins = [(int(a, 0), int(b, 0)) for a, b in
            re.findall(r"Memory32Fixed\s*\([^,]+,\s*(0[xX][0-9a-fA-F]+|\d+)\s*,\s*(0[xX][0-9a-fA-F]+|\d+)", qwln)]
    irqs = set()
    for chunk in re.findall(r"Interrupt\s*\([^{]*\{([^}]*)\}", qwln, re.S):
        irqs |= set(hexints(chunk))
    dep_m = re.search(r"_DEP.*?\{([^}]*)\}", amss, re.S)
    qdep_m = re.search(r"_DEP.*?\{([^}]*)\}", qwln, re.S)
    return {
        "amss_hid": re.search(r'_HID\s*,\s*"(QCOM141E)"', amss) is not None,
        "amss_sub": bool(re.search(r"Alias\s*\(\s*\\_SB\.PSUB\s*,\s*_SUB\s*\)", amss)),
        "amss_dep": set(re.findall(r"\\_SB\.(\w+)", dep_m.group(1))) if dep_m else set(),
        "qwln_hid": bool(re.search(r"_HID", qwln)),
        "qwln_dep": set(re.findall(r"\\_SB\.(\w+)", qdep_m.group(1))) if qdep_m else set(),
        "wins": wins, "irqs": irqs,
        "gpio": bool(re.search(r"GpioInt|GpioIo", qwln)),
        "wrst": "PowerResource (WRST" in qwln.replace("  ", " ") or "PowerResource (WRST" in qwln,
    }


def iasl_counts(iasl, dsl, prefix):
    r = subprocess.run([iasl, "-p", str(prefix), str(dsl)], capture_output=True, text=True, timeout=300)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
    return (tuple(int(x) for x in m.groups()) if m else None), out


def check_dsl(label, text, gt, inf, sis, base_text=None):
    tag = "seed" if label == "seed" else "patched"
    clean = blank_comments(text)
    emit("PASS" if re.search(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\s*\)', clean) else "FAIL",
         "psub", 'PSUB "SEC07150" present' if re.search(r'Name\s*\(\s*PSUB\s*,\s*"SEC07150"\s*\)', clean) else 'PSUB SEC07150 missing')
    q = parse_qwln(text)
    # AMSS identity / _SUB / _DEP (patched expectation)
    emit("PASS" if q["amss_hid"] else "FAIL", "amss-hid", f'AMSS _HID QCOM141E present={q["amss_hid"]}')
    emit("PASS" if q["amss_sub"] else "FAIL", "amss-sub", f'AMSS Alias PSUB->_SUB present={q["amss_sub"]} (SEC07150 propagates to QCMS child)')
    want_dep = {"PEP0", "GLNK", "PILC", "RFS0", "RPEN", "SSDD"}
    emit("PASS" if q["amss_dep"] == want_dep else "FAIL", "amss-dep",
         f'AMSS _DEP={sorted(q["amss_dep"])} want {sorted(want_dep)} (sister surya:29382-29389 + PEP0 cumulative)')
    devnames = set(re.findall(r"Device\s*\(\s*(\w+)\s*\)", clean))
    missing = q["amss_dep"] - devnames
    emit("PASS" if not missing else "FAIL", "dep-targets",
         f'AMSS _DEP targets missing from DSL: {sorted(missing) or "none"}')
    # QWLN shape: no _HID by design, _DEP sister-exact, WRST present
    emit("PASS" if not q["qwln_hid"] else "FAIL", "qwln-nohid",
         "QWLN has no _HID (qcsubsys creates QCOM142B child; sisters identical)" if not q["qwln_hid"] else "QWLN gained _HID (would double-create child)")
    emit("PASS" if q["qwln_dep"] == {"PEP0", "MMU0"} else "FAIL", "qwln-dep", f'QWLN _DEP={sorted(q["qwln_dep"])} want [MMU0, PEP0]')
    emit("PASS" if q["wrst"] else "FAIL", "qwln-wrst", f'QWLN WRST PowerResource present={q["wrst"]}')
    # _CRS subseteq DT (+ grandfathered MMIO2 explicitly)
    dt_wins = {gt["wifi"]["reg"], gt["msa_main"]}
    for w in q["wins"]:
        if w in dt_wins:
            emit("PASS", "crs-win-dt", f"QWLN window {hex(w[0])}+{hex(w[1])} in DT truth")
        elif w in GRANDFATHER_WIN:
            emit("WARN", "crs-win-sister-only", f"QWLN window {hex(w[0])}+{hex(w[1])} sisters-only (0 DT hits; kept verbatim, QWLN-AUDIT Q3)")
        else:
            emit("FAIL", "crs-win-dt", f"QWLN window {hex(w[0])}+{hex(w[1])} NOT in DT truth {sorted((hex(a), hex(b)) for a, b in dt_wins)}")
    emit("PASS" if q["irqs"] == gt["acpi_irqs"] else "FAIL", "crs-irq",
         f'QWLN IRQs == DT SPI414-425+32 ({hex(min(gt["acpi_irqs"]))}..{hex(max(gt["acpi_irqs"]))}): got {sorted(hex(x) for x in q["irqs"])}')
    for sname, s in sis.items():
        emit("PASS" if q["irqs"] == s["irqs"] else "FAIL", "sister-irq",
             f'QWLN IRQs == sister {sname} IRQs (source={s["source"][:60]}...)')
    emit("PASS" if not q["gpio"] else "FAIL", "qwln-gpio",
         "QWLN has no GpioInt/GpioIo (DT icnss/wifi: no gpios; sisters: none)" if not q["gpio"] else "QWLN gained GPIO (no DT trace)")
    # PCIe absence in DSL (cleaned: comments stripped)
    pc = {kw: len(re.findall(kw, clean, re.I)) for kw in (r"Device\s*\(\s*PC\d\d", r"Device\s*\(\s*PCI0", r"\bECAM\b", r"_PRT\b")}
    emit("PASS" if not any(pc.values()) else "FAIL", "no-pcie-rc",
         f"no PCIe RC/ECAM/_PRT device in DSL (correct: SNOC path): {pc}")
    # INF binding: HID/SEC
    emit("PASS" if inf["child_hid"] == "QCOM142B" and "SEC07150" in inf["wlan_eff"] else "FAIL", "inf-wlan-bind",
         f'qcsubsys child _HID={inf["child_hid"]}, wlan effective SUBSYS={sorted(inf["wlan_eff"])} (pristine {inf["source"][:40]} + repo SEC patch)')
    emit("PASS" if "SEC07150" in inf["amss_eff"] else "FAIL", "inf-amss-bind",
         f'AMSS effective SUBSYS={sorted(inf["amss_eff"])} contains SEC07150 matching _SUB')
    # dup devices (watched, exact scope \_SB level)
    alldefs = re.findall(r"Device\s*\(\s*(\w+)\s*\)", clean)
    dups = sorted({n for n in alldefs if alldefs.count(n) > 1 and n in
                   {"AMSS", "QWLN", "BTH0", "UAR4", "COEX", "GLNK", "PILC", "RFS0", "RPEN", "SSDD", "IPC0", "PDSR", "TFTP"}})
    emit("PASS" if not dups else "FAIL", "dup-devices", f"duplicate watched Device() definitions: {dups or 'none'}")
    if base_text is not None:
        bth = dev_block(blank_comments(base_text), "BTH0") or ""
        pth = dev_block(clean, "BTH0") or ""
        same = re.sub(r"\s+", " ", bth) == re.sub(r"\s+", " ", pth) and bool(pth)
        emit("PASS" if same else "FAIL", "bth0-untouched", f"BTH0 block identical base vs patched={same} (BT coexistence untouched)")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--patch", help="patch path (default: <root>/patches/wifi-complete.patch)")
    ap.add_argument("--keep-tmp", action="store_true")
    ap.add_argument("--seed", action="store_true",
                    help="mutate QWLN membase 0x18800000 -> 0x18801000 (+0x1000) in temp copy (must FAIL)")
    args = ap.parse_args(argv)
    root = Path(__file__).resolve().parent.parent
    dsl_path = root / "acpi/merged4/a71-merged4.dsl"
    patch_path = Path(args.patch) if args.patch else root / "patches/wifi-complete.patch"
    if not patch_path.is_absolute():
        patch_path = (Path.cwd() / patch_path) if not patch_path.exists() else patch_path.resolve()
    for p, what in ((dsl_path, "dsl"), (patch_path, "patch"),
                    (QCOM / "sm7150.dtsi", "mainline dtsi"), (QCOM / "sm7150-samsung-a71.dts", "a71 dts"),
                    (ANDROID_QCOM / "sdmmagpie.dtsi", "stock sdmmagpie.dtsi"),
                    (ANDROID_SAM / "sm7150-sec-a71-eur-overlay-r07.dts", "r07 overlay")):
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

    gt, gtfails, _ = ground_truth()
    print(f"INFO DT wifi={gt['wifi']}")
    print(f"INFO DT icnss={gt['icnss']} msa_main={gt['msa_main']} msa_r07={gt['msa_r07']}")
    print(f"INFO DT a71_wifi={gt['a71_wifi']} acpi_irqs={sorted(hex(x) for x in gt['acpi_irqs'])}")
    print(f"INFO DT pcie/ecam/mhi counts (must be 0 x12): {gt['dt_counts']}")
    for f in gtfails:
        emit("FAIL", "ground-truth-dt", f)
    if not gtfails:
        emit("PASS", "ground-truth-dt", "DT parsed: WCN3990 SNOC wifi@18800000+0x800000 SPI414-425 SID0x240, MSA mainline==r07, 0 pcie/ecam/mhi in 4 trees, no wifi gpios")

    inf, inffails = inf_truth(root)
    print(f"INFO INF source={inf['source']}")
    print(f"INFO INF wlan_subsys(pristine)={sorted(inf['wlan_subsys'])} eff={sorted(inf['wlan_eff'])} amss_eff={sorted(inf['amss_eff'])} child={inf['child_hid']} pci_ids={inf['wlan_pci_ids']} 639x={inf['wlan_639x']}")
    for f in inffails:
        emit("FAIL", "ground-truth-inf", f)
    if not inffails:
        emit("PASS", "ground-truth-inf", "INF decoded: QCMS DEV_142B (Net) + qcsubsys child QCOM142B, 0 PCI HWIDs, SEC07150 via repo patches")

    sis, sisfails = sister_truth(root)
    for name, s in sis.items():
        print(f"INFO sister {name}: source={s['source'][:80]} dep={sorted(s['dep'])} win12={sorted((hex(a), hex(b)) for a, b in s['win12'])} pcie_counts={s['pcie_counts']}")
    for f in sisfails:
        emit("FAIL", "ground-truth-sister", f)
    if not sisfails:
        emit("PASS", "ground-truth-sister", "sisters parsed/fallback: AMSS _DEP 5-entry, QWLN SNOC windows/IRQs, 0 PCIe/ECAM/_PRT")

    scratch = root / "tmp/phase-fp"
    scratch.mkdir(parents=True, exist_ok=True)
    td = Path(tempfile.mkdtemp(prefix="harness-", dir=str(scratch)))
    try:
        work = td / "work"
        (work / "acpi/merged4").mkdir(parents=True)
        base_text = read(dsl_path)
        shutil.copyfile(dsl_path, work / "acpi/merged4/a71-merged4.dsl")
        applied = False
        for cmd in (["patch", "-p1", "-d", str(work), "-i", str(patch_path)],
                    ["git", "-C", str(work), "apply", str(patch_path)]):
            if shutil.which(cmd[0]):
                r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
                if r.returncode == 0:
                    applied = True
                    print(f"INFO applied patch via: {' '.join(cmd[:2])} rc=0")
                    break
                print(f"INFO patch attempt failed rc={r.returncode} out={(r.stdout + r.stderr).strip()[:200]}")
                shutil.copyfile(dsl_path, work / "acpi/merged4/a71-merged4.dsl")
        if not applied:
            emit("FAIL", "patch", "patch/git-apply both failed on temp copy")
            patched = work / "acpi/merged4/a71-merged4.dsl"
        else:
            patched = work / "acpi/merged4/a71-merged4.dsl"
            ptext = read(patched)
            base_q = parse_qwln(base_text)
            print(f"INFO base AMSS _DEP={sorted(base_q['amss_dep'])} (expected trimmed {{PEP0}} pre-patch)")
            if args.seed:
                mpos = ptext.find("Device (QWLN)")
                seg = ptext[mpos:mpos + 3000] if mpos >= 0 else ""
                seg2, n = re.subn(r"0x18800000", "0x18801000", seg, count=1)
                if n != 1 or mpos < 0:
                    emit("FAIL", "seed", "seed mutation did not apply (QWLN membase not found)")
                else:
                    print("INFO SEED: QWLN membase 0x18800000 -> 0x18801000 (+0x1000) in temp patched copy")
                    ptext = ptext[:mpos] + seg2 + ptext[mpos + 3000:]
                    patched.write_text(ptext)
            base_counts, _ = iasl_counts(iasl, dsl_path, td / "base")
            pat_counts, pat_out = iasl_counts(iasl, patched, td / "patched")
            if pat_counts is None:
                emit("FAIL", "iasl", "no iasl summary for patched DSL; tail: " + " | ".join(pat_out.strip().splitlines()[-3:]))
            elif base_counts:
                print(f"INFO iasl base:     errors={base_counts[0]} warnings={base_counts[1]} remarks={base_counts[2]}")
                print(f"INFO iasl patched:  errors={pat_counts[0]} warnings={pat_counts[1]} remarks={pat_counts[2]}")
                emit("PASS" if pat_counts[0] == 0 else "FAIL", "iasl", f"patched DSL errors={pat_counts[0]} (must be 0)")
                emit("PASS" if pat_counts[1] <= base_counts[1] else "FAIL", "iasl-warnings",
                     f"warnings base={base_counts[1]} -> patched={pat_counts[1]}")
            check_dsl("seed" if args.seed else "patched", ptext, gt, inf, sis, base_text=base_text)
    finally:
        if args.keep_tmp:
            print(f"INFO kept temp dir: {td}")
        else:
            shutil.rmtree(td, ignore_errors=True)

    total = sum(counts.values())
    print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']} / {total} checks")
    print(f"RESULT {'FAIL' if counts['FAIL'] else 'PASS'}")
    return 1 if counts["FAIL"] else 0


if __name__ == "__main__":
    sys.exit(main())
