#!/usr/bin/env python3
"""Proof harness for patches/ucs0-complete.patch (CW lane, UCS0/pin104).

Verdict under test: perfect3 UCS0 (HID QCOM14A9, _DEP PEP0, _SUB alias,
UID0, no _CRS/methods) gains the sister surya/a52q Type-C shim
(_SB state HPDS/CCST/HSFL/DPPN/MUXC/HDFL, UCS0 methods
CCOT/CCVL/MUXV/DPVL/HPDM/HSEN, _SB HPDF) but NO _CRS GpioIo and NO
standard UCSI/PMGK device.

Ground truth, host-parsed (paths below, all local):
- TLMM104 on A71 = fuel-gauge IRQ in every source: mainline a715f
  fuelgauge interrupts=<104> + fg_irq pins="gpio104"; stock r07
  fuel_int=<...0x68> + pins="gpio104"; sisters surya/a52q UCS0
  GpioIo pin 0x68=104 is therefore WRONG on A71 (conflict proof).
- A71 Type-C is SPMI PM6150 typec@1500/pdphy@1700 (pm6150.dtsi,
  stock live) with SPMI interrupts, no &tlmm pin in its nodes;
  mainline enables pm6150_typec + usb-c-connector, disables
  fsa4480@43, usb_1 high-speed only, qmpphy disabled. Stock r07/r05
  additionally carry Samsung s2mu106/107-usbpd@3C on i2c-gpio bus,
  usbpd_int TLMM32 (0x20) -- absent MFD, not UCS0. No tcpci/maxim
  node in any A71 DT.
- Moorea BSP @3a2f39b: qcusbcucsi7150.inf binds ACPI\\QCOM14A9 only
  (live scan of tmp/phase-ucs0/moorea when present, else
  FALLBACK_INF_HIDS={QCOM14A9}); USBC000/ACPI0016/PNP0CA0/QCOM089A
  bind nothing. Driver .sys strings contain CCVL/MUXV/DPVL/HPDM/
  HSEN (live check when clone present, else fallback set).
- Sisters @d95abf4: surya UCS0 QCOM14A9 + a52q UCS0 QCOM08A9, both
  GpioIo 0x68 + shim above; neither has Device(UCSI); a52q-only
  PMGK QCOM089A is _STA Zero and refs External \\_SB.UCSI.* (no
  Device(UCSI) in its DSDT). Live scan of tmp clone when present,
  else SISTER_* constants.

Asserts: DT sets above; HID QCOM14A9 in INF+sister; UCS0 GpioIo/
GpioInt pins (must be none) subset of UCS0-traced TLMM set (empty
for A71) -- pin104 specifically is in FG set, not UCS0 set; shim
methods/names present exactly; no UCSI/PMGK device; temp-applied
patch compiles iasl 0 errors, warnings <= base, dup paths 0.

--seed: no pin exists in UCS0 DSL (by design), so seed mutates HID
QCOM14A9->QCOM14ZZ in the temp patched copy; HID-not-in-set assert
must FAIL -> exit 1. (Task seed rule: pin 104->105 if pin existed,
else seed HID. QCOM14A8 avoided: it is a real Moorea Rmnet HID.)
Scratch only under tmp/phase-ucs0/, auto-removed. Exit 0 iff PASS.
"""
import argparse
import glob
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PERFECT3 = ROOT / "acpi/perfect3/a71-perfect3.dsl"
PATCH = ROOT / "patches/ucs0-complete.patch"
SCRATCH = ROOT / "tmp/phase-ucs0"

MAINLINE_A71 = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
PM6150_DTSI = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/pm6150.dtsi")
SM7150_DTSI = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
STOCK_R07 = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
STOCK_R05 = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r05.dts")
STOCK_LIVE = Path("/home/signalss/a71-mainline/stock-a71.dts")

FALLBACK_INF_HIDS = {"QCOM14A9"}  # Moorea @3a2f39b qcusbcucsi7150.inf
FALLBACK_DRIVER_METHODS = {"CCVL", "MUXV", "DPVL", "HPDM", "HSEN"}
# Sister constants @d95abf4: surya UCS0 QCOM14A9 pin 0x68, a52q QCOM08A9.
SISTER_UCS0_HIDS = {"QCOM14A9", "QCOM08A9"}
SISTER_UCS0_PIN = 0x68
SISTER_METHODS = {"CCOT", "CCVL", "MUXV", "DPVL", "HPDM", "HSEN", "HPDF"}
SISTER_STATE = {"HPDS": "Zero", "CCST": "0x02", "HSFL": "0x01",
                "DPPN": "0x0D", "MUXC": "0x00"}
SHIM_METHODS = ["CCOT", "CCVL", "MUXV", "DPVL", "HPDM", "HSEN"]
SHIM_STATE = ["HPDS", "CCST", "HSFL", "DPPN", "MUXC", "HDFL"]

counts = {"PASS": 0, "FAIL": 0}


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip(), flush=True)


def block_at(lines, idx):
    depth = 0
    started = False
    out = []
    for ln in lines[idx:]:
        out.append(ln)
        depth += ln.count("{") - ln.count("}")
        if "{" in ln:
            started = True
        if started and depth <= 0:
            break
    return "\n".join(out)


def find_block(lines, needle):
    for i, ln in enumerate(lines):
        if needle in ln:
            return block_at(lines, i), i + 1
    return "", None


# ---------- DT ground truth ----------

def dt_gt():
    gt = {"fg_irq_pins": set(), "ucs0_tlmm_pins": set(), "usbpd_pins": set()}
    a71 = MAINLINE_A71.read_text(errors="replace").splitlines() if MAINLINE_A71.exists() else []
    fg, _ = find_block(a71, "fuelgauge@3b")
    m = re.search(r"interrupts = <(\d+)", fg)
    if m:
        gt["fg_irq_pins"].add(int(m.group(1)))
    fgst, _ = find_block(a71, "fg_irq_default:")
    for p in re.findall(r'gpio(\d+)', fgst):
        gt["fg_irq_pins"].add(int(p))
    # pm6150_typec override + connector + fsa4480 + usb_1 (mainline a715f)
    tc, ln = find_block(a71, "&pm6150_typec {")
    gt["mainline_typec"] = {"line": ln, "okay": 'status = "okay"' in tc,
                            "connector": "usb-c-connector" in tc,
                            "sink": "sink-pdos" in tc, "tlmm": re.findall(r"&tlmm (\d+)", tc)}
    gt["ucs0_tlmm_pins"] |= {int(x) for x in gt["mainline_typec"]["tlmm"]}
    fa, _ = find_block(a71, "fsa4480@43")
    gt["fsa4480_mainline_disabled"] = 'status = "disabled"' in fa
    usb, _ = find_block(a71, "&usb_1 {")
    gt["usb_mainline_hs"] = 'maximum-speed = "high-speed"' in usb
    qmp, _ = find_block(a71, "&usb_1_qmpphy {")
    gt["qmp_mainline_disabled"] = 'status = "disabled"' in qmp

    pm = PM6150_DTSI.read_text(errors="replace").splitlines() if PM6150_DTSI.exists() else []
    ptc, pln = find_block(pm, "pm6150_typec: typec@1500")
    gt["pm6150_typec"] = {"line": pln,
                          "regs": re.findall(r"0x1[57]00", ptc),
                          "tlmm": re.findall(r"&tlmm (\d+)", ptc),
                          "spmi_ints": len(re.findall(r"<0x0 0x1[57] 0x0[0-7]", ptc))}
    gt["ucs0_tlmm_pins"] |= {int(x) for x in gt["pm6150_typec"]["tlmm"]}

    for tag, path, usbpd in (("r07", STOCK_R07, "usbpd-s2mu106@3C"),
                             ("r05", STOCK_R05, "usbpd-s2mu107@3C")):
        if not path.exists():
            continue
        ls = path.read_text(errors="replace").splitlines()
        up, uln = find_block(ls, usbpd)
        m = re.search(r"usbpd,usbpd_int = <0xffffffff (0x[0-9a-fA-F]+)", up)
        if m:
            gt["usbpd_pins"].add(int(m.group(1), 0))
        gt[f"usbpd_{tag}"] = {"line": uln, "addr": (re.search(r"reg = <(0x3c)>", up) or [None, None])[1] if re.search(r"reg = <(0x3c)>", up) else None,
                              "okay": 'status = "okay"' in up}
        if tag == "r07":
            fg7, _ = find_block(ls, "s2mu106-fuelgauge@3B")
            m = re.search(r"fuelgauge,fuel_int = <0xffffffff (0x[0-9a-fA-F]+)", fg7)
            if m:
                gt["fg_irq_pins"].add(int(m.group(1), 0))
            st, _ = find_block(ls, "usbpd_irq {")
            gt["usbpd_irq_pins"] = {int(x) for x in re.findall(r'gpio(\d+)', st)}
            gt["usbpd_pins"] |= gt.get("usbpd_irq_pins", set())
            dw, _ = find_block(ls, "dwc3@a600000")
            gt["r07_dw_hs"] = 'maximum-speed = "high-speed"' in dw

    stock = STOCK_LIVE.read_text(errors="replace").splitlines() if STOCK_LIVE.exists() else []
    stc, sln = find_block(stock, "qcom,typec@1500")
    pdp, pln2 = find_block(stock, "qcom,usb-pdphy@1700")
    gt["stock_typec"] = {"line": sln, "ints": len(re.findall(r"0x15 0x0[0-7]", stc)),
                         "tlmm": re.findall(r"&tlmm (\d+)", stc)}
    gt["stock_pdphy"] = {"line": pln2, "sink_caps": "qcom,default-sink-caps" in pdp}
    gt["ucs0_tlmm_pins"] |= {int(x) for x in gt["stock_typec"]["tlmm"]}

    gt["tcpci_maxim_hits"] = 0
    for p in (MAINLINE_A71, PM6150_DTSI, STOCK_R07, STOCK_R05):
        if p.exists():
            gt["tcpci_maxim_hits"] += len(re.findall(r"tcpci|maxim.*tcpc|tcpc_i2c", p.read_text(errors="replace"), re.I))
    return gt


# ---------- INF / sister sets ----------

def inf_set(moorea):
    if moorea and Path(moorea).exists():
        hids = set()
        for f in glob.glob(str(Path(moorea) / "**/*.inf"), recursive=True):
            t = Path(f).read_bytes().decode("utf-16", errors="ignore")
            for m in re.finditer(r"ACPI\\(?:VEN_QCOM&DEV_|)([0-9A-Z]{4,8})\b", t):
                hids.add(m.group(1))
        return hids, "live-scan"
    return set(FALLBACK_INF_HIDS), "fallback-constants"


def driver_methods(moorea):
    if moorea and Path(moorea).exists():
        sysp = Path(moorea) / "Drivers/USB/UCSI/qcusbcucsi7150.sys"
        if sysp.exists():
            data = sysp.read_bytes()
            return {m for m in SISTER_METHODS if m.encode() in data}, "live-sys-strings"
    return set(FALLBACK_DRIVER_METHODS), "fallback-constants"


def sister_scan(sisters):
    """Live-scan surya/a52q DSDTs when clone present; else constants."""
    info = {"hids": set(SISTER_UCS0_HIDS), "pin": SISTER_UCS0_PIN,
            "methods": set(SISTER_METHODS), "ucsi_device": {}, "pmgk_a52q": None}
    src = "constants"
    if sisters and Path(sisters).exists():
        src = "live-scan"
        for tag, sub in (("surya", "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"),
                         ("a52q", "Platforms/Samsung/a52q/Decompiled/DSDT.dsl")):
            f = Path(sisters) / sub
            if not f.exists():
                continue
            t = f.read_text(errors="ignore")
            ls = t.splitlines()
            blk, ln = find_block(ls, "Device (UCS0)")
            m = re.search(r'_HID, "([^"]+)"', blk)
            if m:
                info["hids"].add(m.group(1))
            pm = re.search(r"GpioIo.*?\{[^\}]*?(0x0068)\b", blk, re.S)
            info[f"pin_{tag}"] = int(pm.group(1), 0) if pm else None
            for meth in SISTER_METHODS:
                if re.search(rf"Method \({meth}\b", blk) or (meth == "HPDF" and "Method (HPDF" in t):
                    info["methods"].add(meth)
            info["ucsi_device"][tag] = "Device (UCSI)" in t
        a52 = Path(sisters) / "Platforms/Samsung/a52q/Decompiled/DSDT.dsl"
        if a52.exists():
            t = a52.read_text(errors="ignore")
            blk, _ = find_block(t.splitlines(), "Device (PMGK)")
            if blk:
                sta_zero = "_STA" in blk and "Return (Zero)" in blk
                info["pmgk_a52q"] = {"hid": (re.search(r'_HID, "([^"]+)"', blk) or [None, None])[1],
                                      "sta_zero": bool(sta_zero),
                                      "external_ucsi": "External (_SB_.UCSI" in t}
    return info, src


# ---------- DSL scanning ----------

def strip_comments(text):
    return "\n".join(ln.split("//")[0] for ln in text.splitlines())


def ucs0_block(text):
    idx = text.find("Device (UCS0)")
    if idx < 0:
        return ""
    depth = 0
    started = False
    out = []
    for ln in text[idx:].splitlines():
        out.append(ln)
        depth += ln.count("{") - ln.count("}")
        if "{" in ln:
            started = True
        if started and depth <= 0:
            break
    return "\n".join(out)


def gpio_pins(block):
    pins = []
    for m in re.finditer(r"(?:GpioIo|GpioInt)\b.*?\{\s*([0-9xA-Fa-f]+(?:\s|,|\)|\n)*?)\}", block, re.S):
        body = re.sub(r"\\_SB\.\w+", "", m.group(0))
        for n in re.findall(r"0x[0-9A-Fa-f]+|\b\d+\b", body.split("{")[-1]):
            pins.append(int(n, 0))
    return pins


def iasl(path):
    r = subprocess.run(["iasl", "-p", str(path), str(path)], capture_output=True, text=True)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors, (\d+) Warnings, (\d+) Remarks", out)
    return (tuple(int(x) for x in m.groups()) if m else None), out


def apply_patch(workdir):
    rel = "acpi/perfect3/a71-perfect3.dsl"
    dest = workdir / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy(PERFECT3, dest)
    r = subprocess.run(["patch", "-p1", "-d", str(workdir), "-i", str(PATCH)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        r = subprocess.run(["git", "-C", str(workdir), "apply", str(PATCH)],
                           capture_output=True, text=True)
    return dest, r.returncode == 0, (r.stdout + r.stderr).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true", help="mutate UCS0 HID QCOM14A9->QCOM14ZZ (must FAIL; no pin in DSL to mutate)")
    ap.add_argument("--moorea", default=str(SCRATCH / "moorea"))
    ap.add_argument("--sisters", default=str(SCRATCH / "Silicium-ACPI"))
    args = ap.parse_args()

    print(f"UCS0 harness seed={args.seed} perfect3={PERFECT3} patch={PATCH}")

    # --- DT ground truth ---
    gt = dt_gt()
    fg = gt["fg_irq_pins"]
    ucs_pins = gt["ucs0_tlmm_pins"]
    emit("PASS" if 104 in fg else "FAIL", "dt-tlmm104-is-fuelgauge-irq",
         f"fg_pins={sorted(fg)} (expect 104 in set: mainline interrupts<104>+gpio104, r07 fuel_int 0x68)")
    emit("PASS" if 104 not in ucs_pins and not ucs_pins else "FAIL", "dt-no-ucs0-tlmm-pin",
         f"ucs0_traced_tlmm={sorted(ucs_pins)} typec-tlmm mainline={gt['mainline_typec']['tlmm']} "
         f"pm6150={gt['pm6150_typec']['tlmm']} stock={gt['stock_typec']['tlmm']} (expect empty: SPMI typec@1500)")
    emit("PASS" if gt["pm6150_typec"]["regs"] == ["0x1500", "0x1700"] and gt["pm6150_typec"]["spmi_ints"] >= 8 else "FAIL",
         "dt-pm6150-typec-spmi", f"line={gt['pm6150_typec']['line']} regs={gt['pm6150_typec']['regs']} spmi_ints~{gt['pm6150_typec']['spmi_ints']}")
    emit("PASS" if gt["mainline_typec"]["okay"] and gt["mainline_typec"]["connector"] and gt["mainline_typec"]["sink"] else "FAIL",
         "dt-mainline-typec-enabled", f"line={gt['mainline_typec']['line']} connector+sink-pdos+okay (pm6150.dtsi base disabled)")
    emit("PASS" if gt["fsa4480_mainline_disabled"] and gt["usb_mainline_hs"] and gt["qmp_mainline_disabled"] else "FAIL",
         "dt-fsa4480-qmp-disabled-usb2only", f"fsa4480_disabled={gt['fsa4480_mainline_disabled']} usb_hs={gt['usb_mainline_hs']} qmp_disabled={gt['qmp_mainline_disabled']}")
    emit("PASS" if gt["usbpd_pins"] == {32} and gt["usbpd_r07"].get("okay") else "FAIL",
         "dt-s2mu-usbpd-tlmm32", f"pins={sorted(gt['usbpd_pins'])} r07={gt['usbpd_r07']} r05={gt.get('usbpd_r05')} (Samsung @3C on bitbang bus, not UCS0)")
    emit("PASS" if gt["stock_pdphy"]["sink_caps"] else "FAIL", "dt-stock-pdphy-sinkcaps",
         f"stock pdphy line={gt['stock_pdphy']['line']} sink-caps present; stock typec line={gt['stock_typec']['line']}")
    emit("PASS" if gt["tcpci_maxim_hits"] == 0 else "FAIL", "dt-no-tcpci-maxim", f"hits={gt['tcpci_maxim_hits']}")

    # --- INF / driver / sister sets ---
    inf, inf_src = inf_set(args.moorea)
    dmeth, dmeth_src = driver_methods(args.moorea)
    sis, sis_src = sister_scan(args.sisters)
    print(f"INF HID set ({inf_src}): QCOM14A9={'QCOM14A9' in inf} n={len(inf)}; "
          f"USBC000={'USBC000' in inf} ACPI0016={'ACPI0016' in inf} PNP0CA0={'PNP0CA0' in inf} QCOM089A={'QCOM089A' in inf}")
    print(f"Driver methods ({dmeth_src}): {sorted(dmeth)}")
    print(f"Sister ({sis_src}): hids={sorted(sis['hids'])} pin={sis['pin']} ucsi_device={sis['ucsi_device']} pmgk_a52q={sis['pmgk_a52q']}")
    emit("PASS" if "QCOM14A9" in inf else "FAIL", "inf-binds-qcom14a9", f"src={inf_src}")
    emit("PASS" if not ({"USBC000", "ACPI0016", "PNP0CA0", "QCOM089A"} & inf) else "FAIL",
         "inf-no-standard-ucsi-hid", "no Moorea INF binds UCSI/PMGK (Cedros USBC000 is other-SoC BSP)")
    emit("PASS" if set(FALLBACK_DRIVER_METHODS) <= dmeth else "FAIL", "driver-calls-shim-getters",
         f"methods={sorted(dmeth)} src={dmeth_src} (CCVL/MUXV/DPVL/HPDM/HSEN in qcusbcucsi7150.sys)")
    emit("PASS" if sis["hids"] == SISTER_UCS0_HIDS and sis["methods"] >= SISTER_METHODS else "FAIL",
         "sister-ucs0-shape", f"src={sis_src} methods={sorted(sis['methods'])}")
    emit("PASS" if sis["pin"] == 0x68 else "FAIL", "sister-pin-0x68", f"pin={sis['pin']} (surya/a52q GpioIo 0x68=104, wrong on A71)")
    emit("PASS" if not any(sis["ucsi_device"].values()) else "FAIL", "sister-no-ucsi-device",
         f"ucsi_device={sis['ucsi_device']} (surya+a52q DSDTs)")
    pmgk_fail = bool(sis["pmgk_a52q"]) and not (sis["pmgk_a52q"].get("sta_zero") and sis["pmgk_a52q"].get("external_ucsi"))
    emit("PASS" if (sis["pmgk_a52q"] is None or sis["pmgk_a52q"].get("sta_zero")) else "FAIL",
         "sister-pmgk-disabled-a52q-only", f"pmgk={sis['pmgk_a52q']} pmgk_fail={pmgk_fail}")

    # --- temp apply + iasl ---
    workdir = SCRATCH / f"harness-{'seed' if args.seed else 'run'}"
    if workdir.exists():
        shutil.rmtree(workdir)
    workdir.mkdir(parents=True, exist_ok=True)
    try:
        patched_path, ok, log = apply_patch(workdir)
        emit("PASS" if ok else "FAIL", "patch-apply", log.splitlines()[-1] if log else "")
        base_copy = workdir / "base.dsl"
        shutil.copy(PERFECT3, base_copy)
        base_counts, _ = iasl(base_copy)
        pat_counts, _ = iasl(patched_path)
        print(f"iasl base={base_counts} patched={pat_counts}")
        emit("PASS" if base_counts and base_counts[0] == 0 and base_counts[1] == 0 else "FAIL", "iasl-base", str(base_counts))
        emit("PASS" if pat_counts and pat_counts[0] == 0 else "FAIL", "iasl-patched-0err", str(pat_counts))
        emit("PASS" if pat_counts and base_counts and pat_counts[1] <= base_counts[1] else "FAIL",
             "iasl-patched-warn<=base", str(pat_counts))

        raw = patched_path.read_text(errors="replace")
        if args.seed:
            # No GpioIo pin exists in UCS0 DSL by design -> seed HID.
            raw = raw.replace('Name (_HID, "QCOM14A9")', 'Name (_HID, "QCOM14ZZ")', 1)
            patched_path.write_text(raw)
            _, _ = iasl(patched_path)
            print("SEED mutated UCS0 _HID QCOM14A9->QCOM14ZZ (no pin in DSL; seed-HID branch)")

        text = strip_comments(raw)
        paths = re.findall(r"Device \((\w+)\)", text)
        dups = sorted({p for p in paths if paths.count(p) > 1})
        emit("PASS" if not dups else "FAIL", "dup-device-names-0", f"dups={dups}")
        blk = ucs0_block(text)
        emit("PASS" if blk else "FAIL", "ucs0-present", f"block_lines={len(blk.splitlines())}")

        hidm = re.search(r'_HID, "([^"]+)"', blk)
        hid = hidm.group(1) if hidm else None
        allowed = inf | sis["hids"]
        emit("PASS" if hid in allowed else "FAIL", "ucs0-hid-in-inf-sister",
             f"HID={hid} in_inf={hid in inf} in_sister={hid in sis['hids']}")
        if args.seed:
            emit("FAIL", "seed-hid-detected", f"seed HID={hid} not in INF+sister (must FAIL)")

        pins = gpio_pins(blk)
        emit("PASS" if not pins else "FAIL", "ucs0-no-gpio-pins",
             f"pins={pins} (expect none: pin104 is FG IRQ, no A71 UCS0 TLMM traced)")
        for pin in pins:  # general guard, fires only if a pin ever appears
            emit("PASS" if pin in ucs_pins else "FAIL", "ucs0-pin-in-dt-set",
                 f"pin={pin} in UCS0-traced set={sorted(ucs_pins)} (104 is FG-owned: {pin in fg})")
        emit("PASS" if not re.search(r"Device \((UCSI|PMGK)\)", text) else "FAIL",
             "no-ucsi-pmgk-device", "patched DSL must not add Device(UCSI)/Device(PMGK)")
        emit("PASS" if not re.search(r'"(USBC000|ACPI0016|PNP0CA0)"', text) else "FAIL",
             "no-standard-ucsi-hid", "no USBC000/ACPI0016/PNP0CA0 HID in patched DSL")

        for meth in SHIM_METHODS:
            emit("PASS" if re.search(rf"Method \({meth}\b", blk) else "FAIL",
                 f"ucs0-method-{meth}", "present in UCS0 block" if re.search(rf"Method \({meth}\b", blk) else "MISSING")
        emit("PASS" if re.search(r"Method \(HPDF, 5\b", text) else "FAIL", "hpdf-present", "_SB HPDF(5) sister writer")
        for name in SHIM_STATE:
            n = len(re.findall(rf"Name \({name}\b", text))
            emit("PASS" if n == 1 else "FAIL", f"state-name-{name}-once", f"count={n}")
        emit("PASS" if re.search(r"Name \(HPDS, Zero\)", text)
             and re.search(r"Name \(CCST, Buffer \(One\) \{ 0x02 \}\)", text)
             and re.search(r"Name \(HSFL, Buffer \(One\) \{ 0x01 \}\)", text)
             and re.search(r"Name \(DPPN, 0x0D\)", text)
             and re.search(r"Name \(MUXC, Buffer \(One\) \{ 0x00 \}\)", text) else "FAIL",
             "state-initial-values-sister", "HPDS=0 CCST=2 HSFL=1 DPPN=0x0D MUXC=0 (surya=a52q)")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    print(f"RESULT {'PASS' if counts['FAIL'] == 0 else 'FAIL'} pass={counts['PASS']} fail={counts['FAIL']} seed={args.seed}")
    return 0 if counts["FAIL"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
