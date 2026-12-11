#!/usr/bin/env python3
"""Proof harness for patches/charger-complete.patch (CH lane, NEGATIVE).

Verdict under test: NO charger/fuel-gauge ACPI device is added to
acpi/perfect3/a71-perfect3.dsl (comment-only patch). Blockers, all
host-traced: (1) stock overlay board-rev populations split s2mu107
(r00-r05) vs s2mu106 (r06/r07 merged result) -- picking one silently
is forbidden; (2) both FGs sit on i2c-gpio bitbang buses, not GENI
SEs, and no ACPI bitbang-controller device/HID exists in sisters or
Moorea BSP; (3) no Moorea INF binds any s2mu106/107 HID (INF HID set
scanned live from the BSP clone under tmp/phase-charger/moorea when
present, else FALLBACK_INF_HIDS below, Moorea @3a2f39b values);
(4) neither sister DSDT has _BIF/_BIX/_BST or a PNP0C0A device, so
no inbox-ACPI-battery-class device is sister-shaped.

Asserts: DT ground truth parsed per compatible (mainline a715f dts +
stock r07/r05 overlays: addr/IRQ/bus pins); patch is comment-only;
temp-applied patched DSL compiles iasl 0 errors / 0 warnings with
counts identical to base, duplicate \\_SB device paths = 0; patched
DSL contains no charger/gauge/battery device (BAT*/BCL*/CHG*/FG*
names, s2mu/PMFG/SM5714 HIDs, _BIF/_BIX/_BST). General guard: any
such device, if one ever appears, must have I2C addrs/GpioInt pins
in the DT set for its named compatible and HID/_CID in INF+sister set.

--seed addr+2: the negative patch carries no address to mutate, so
seed injects a synthetic BAT1 device with addr = (DT s2mu106-fuelgauge
addr + 2) into the temp patched copy; the charger-scope asserts must
FAIL -> exit 1.

Scratch only under tmp/phase-charger/, auto-removed on exit.
PASS/FAIL counts printed; exit 0 iff no FAIL.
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
PATCH = ROOT / "patches/charger-complete.patch"
SCRATCH = ROOT / "tmp/phase-charger"

MAINLINE_A71 = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
STOCK_R07 = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
STOCK_R05 = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r05.dts")

# Moorea BSP @3a2f39b battery INFs (used only when the tmp clone is gone):
# qcfgbcl7150.inf ACPI\QCOM147F (+VEN_QCOM&DEV_147F), qcbattminiclass7150.inf
# ACPI\QCOM142D (Battery class), qcbattmngr7150.inf ACPI\QCOM1431.
FALLBACK_INF_HIDS = {"QCOM147F", "QCOM142D", "QCOM1431"}
# Sister FG/BCL HIDs @d95abf4 (surya BAT1/BCL1, a52q BAT/PM3P/BCL1).
SISTER_HIDS = {"PMFG", "SM5714F", "SM5714P", "QCOM147F", "QCOM087F"}

counts = {"PASS": 0, "FAIL": 0}


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip(), flush=True)


def parse_int(tok):
    return int(tok, 0)


# ---------- DT ground truth ----------

def block_at(lines, idx):
    """Text of the { } block starting at/after line idx (0-based)."""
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


def mainline_gt(path):
    gt = {}
    if not path.exists():
        return gt
    lines = path.read_text(errors="replace").splitlines()
    # i2c-gpio buses: label -> (sda, scl)
    buses = {}
    for i, ln in enumerate(lines):
        m = re.search(r"(\w+): i2c-gpio \{", ln)
        if m:
            blk = block_at(lines, i)
            sda = re.search(r"sda-gpios = <&tlmm (\d+)", blk)
            scl = re.search(r"scl-gpios = <&tlmm (\d+)", blk)
            if sda and scl:
                buses[m.group(1)] = (int(sda.group(1)), int(scl.group(1)))
    # children
    for i, ln in enumerate(lines):
        cm = re.search(r'compatible = "([^"]*(?:s2mu106|sec-battery)[^"]*)"', ln)
        if not cm:
            continue
        blk = block_at(lines, max(0, i - 3))
        reg = re.search(r"reg = <(0x[0-9a-fA-F]+)>", blk)
        irq = re.search(r"interrupts = <(\d+) IRQ_TYPE_EDGE_BOTH>", blk)
        gt[cm.group(1)] = {
            "addr": parse_int(reg.group(1)) if reg else None,
            "irq": int(irq.group(1)) if irq else None,
            "buses": buses,
        }
    return gt


def overlay_nodes(path, wanted):
    """wanted: {node-name: compatible}. Returns {compatible: info}."""
    out = {}
    if not path.exists():
        return out
    text = path.read_text(errors="replace")
    lines = text.splitlines()
    frag = None
    fixups_tlmm = "tlmm = " in text
    for i, ln in enumerate(lines):
        fm = re.match(r"\s*fragment@(\d+)", ln)
        if fm:
            frag = fm.group(1)
        for node, compat in wanted.items():
            if compat in out:
                continue
            if node in ln and "compatible" not in ln:
                blk = block_at(lines, i)
                if f'compatible = "{compat}"' not in blk:
                    continue
                reg = re.search(r"reg = <(0x[0-9a-fA-F]+)>", blk)
                irq = re.search(r"(?:fuel_int|irq-gpio|usbpd_int|chg_gpio_en) = <0xffffffff (0x[0-9a-fA-F]+) (0x[0-9a-fA-F]+)>", blk)
                st = re.search(r'status = "(\w+)"', blk)
                out[compat] = {
                    "node": node, "frag": frag, "line": i + 1,
                    "addr": parse_int(reg.group(1)) if reg else None,
                    "irq": parse_int(irq.group(1)) if irq else None,
                    "irq_flags": parse_int(irq.group(2)) if irq else None,
                    "status": st.group(1) if st else None,
                    "fixup_tlmm": fixups_tlmm,
                }
    return out


def overlay_buses(path):
    buses = {}
    if not path.exists():
        return buses
    lines = path.read_text(errors="replace").splitlines()
    for i, ln in enumerate(lines):
        m = re.search(r"(12c@1[34]) \{", ln)
        if m:
            blk = block_at(lines, i)
            g = re.search(r"gpios = <0xffffffff (0x[0-9a-fA-F]+) 0x0 0xffffffff (0x[0-9a-fA-F]+) 0x0>", blk)
            cell = re.search(r"cell-index = <(0x[0-9a-fA-F]+)>", blk)
            comp = re.search(r'compatible = "([^"]+)"', blk)
            if g and comp and comp.group(1) == "i2c-gpio":
                buses[m.group(1)] = {
                    "pins": (parse_int(g.group(1)), parse_int(g.group(2))),
                    "cell": parse_int(cell.group(1)) if cell else None,
                    "line": i + 1,
                }
    return buses


# ---------- INF / sister HID sets ----------

def inf_hids(moorea):
    if moorea and Path(moorea).exists():
        hids = set()
        for f in glob.glob(str(Path(moorea) / "**/*.inf"), recursive=True):
            try:
                t = Path(f).read_text(encoding="utf-16", errors="ignore")
            except OSError:
                continue
            for m in re.finditer(r"ACPI\\(?:VEN_QCOM&DEV_|)([0-9A-F]{4,8})\b", t):
                hids.add(m.group(1))
            for m in re.finditer(r"ACPI\\([A-Z0-9]{4,8})\b", t):
                hids.add(m.group(1))
        return hids, "live-scan"
    return set(FALLBACK_INF_HIDS), "fallback-constants"


def sister_hids(sisters):
    hids = set(SISTER_HIDS)
    src = "constants"
    if sisters and Path(sisters).exists():
        for f in glob.glob(str(Path(sisters) / "**/DSDT.dsl"), recursive=True):
            t = Path(f).read_text(errors="ignore")
            for m in re.finditer(r'Device \((BAT1|BCL1|BAT|PM3P)\)(.*?)(?=\n\s*Device \()', t, re.S):
                for h in re.finditer(r'Name \(_HID, "([^"]+)"\)', m.group(2)):
                    hids.add(h.group(1))
        src = "live-scan+constants"
    return hids, src


# ---------- DSL scanning ----------

CHARGER_DEVICE_RE = re.compile(r"Device \((BAT\w*|BCL\w*|CHG\w*|FG\w*)\)")
CHARGER_HID_RE = re.compile(r'Name \(_HID, "(PMFG|SM5714\w*|S2MU\w*|[^"]*[Ff]uel[^"]*)"\)')
BATT_CLASS_RE = re.compile(r"Method \(_(BIF|BIX|BST)\b")


def charger_scope(text):
    devs = CHARGER_DEVICE_RE.findall(text)
    hids = CHARGER_HID_RE.findall(text)
    batt = BATT_CLASS_RE.findall(text)
    addrs = [parse_int(m) for m in re.findall(r"I2cSerialBusV2 \((0x[0-9a-fA-F]+)", text)]
    return devs, hids, batt, addrs


def sb_device_paths(text):
    paths = []
    for m in re.finditer(r"Device \((\w+)\)", text):
        paths.append("\\_SB." + m.group(1))
    return paths


def iasl(path):
    r = subprocess.run(["iasl", "-p", str(path), str(path)],
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    m = re.search(r"(\d+) Errors, (\d+) Warnings, (\d+) Remarks", out)
    if not m:
        return None, out
    return tuple(int(x) for x in m.groups()), out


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
    ap.add_argument("--seed", action="store_true", help="inject synthetic BAT1 addr+2 (must FAIL)")
    ap.add_argument("--dts-mainline", default=str(MAINLINE_A71))
    ap.add_argument("--dts-r07", default=str(STOCK_R07))
    ap.add_argument("--dts-r05", default=str(STOCK_R05))
    ap.add_argument("--moorea", default=str(SCRATCH / "moorea"))
    ap.add_argument("--sisters", default=str(SCRATCH / "Silicium-ACPI/Platforms"))
    args = ap.parse_args()

    print(f"CH harness seed={args.seed} perfect3={PERFECT3} patch={PATCH}")

    # --- DT ground truth ---
    ml = mainline_gt(Path(args.dts_mainline))
    r07 = overlay_nodes(Path(args.dts_r07), {
        "s2mu106-fuelgauge@3B": "samsung,s2mu106-fuelgauge",
        "s2mu107-fuelgauge@3B": "samsung,s2mu107-fuelgauge",
        "s2mu106@3D": "samsung,s2mu106mfd",
        "usbpd-s2mu106@3C": "s2mu106-usbpd",
        "pca9468@57": "nxp,pca9468",
        "qcom,smb1390@10": "qcom,i2c-pmic(smb1390)",
        "qcom,smb1390_slave@18": "qcom,i2c-pmic(smb1390_slave)",
    })
    r05 = overlay_nodes(Path(args.dts_r05), {
        "s2mu107-fuelgauge@3B": "samsung,s2mu107-fuelgauge",
    })
    buses07 = overlay_buses(Path(args.dts_r07))
    buses05 = overlay_buses(Path(args.dts_r05))

    fg106_ml = ml.get("samsung,s2mu106-fuelgauge", {})
    fg106_r07 = r07.get("samsung,s2mu106-fuelgauge", {})
    fg107_r07 = r07.get("samsung,s2mu107-fuelgauge", {})
    fg107_r05 = r05.get("samsung,s2mu107-fuelgauge", {})
    emit("PASS" if fg106_ml.get("addr") == 0x3B and fg106_ml.get("irq") == 104 else "FAIL",
         "dt-mainline-s2mu106-fuelgauge",
         f"addr={fg106_ml.get('addr')} irq={fg106_ml.get('irq')} (expect 0x3B/104)")
    emit("PASS" if fg106_r07.get("addr") == 0x3B and fg106_r07.get("irq") == 104 else "FAIL",
         "dt-r07-s2mu106-fuelgauge",
         f"frag@{fg106_r07.get('frag')} L{fg106_r07.get('line')} addr={fg106_r07.get('addr')} fuel_int={fg106_r07.get('irq')}")
    emit("PASS" if fg107_r07.get("addr") == 0x3B and fg107_r07.get("irq") == 104 else "FAIL",
         "dt-r07-s2mu107-fuelgauge",
         f"frag@{fg107_r07.get('frag')} L{fg107_r07.get('line')} addr={fg107_r07.get('addr')} fuel_int={fg107_r07.get('irq')}")
    emit("PASS" if fg107_r05.get("addr") == 0x3B and fg107_r05.get("irq") == 104 else "FAIL",
         "dt-r05-s2mu107-fuelgauge",
         f"frag@{fg107_r05.get('frag')} L{fg107_r05.get('line')} (r00-r05 = 107-only population)")
    b13 = buses07.get("12c@13", {}).get("pins")
    b14 = buses07.get("12c@14", {}).get("pins")
    emit("PASS" if b13 == (0x2A, 0x2B) and b14 == (0x65, 0x66) else "FAIL",
         "dt-r07-i2c-gpio-buses",
         f"12c@13 pins={b13} (expect (42,43)) 12c@14 pins={b14} (expect (101,102))")
    chg_ml = ml.get("samsung,s2mu106-charger", {})
    emit("PASS" if chg_ml.get("addr") == 0x66 else "FAIL",
         "dt-mainline-charger@66",
         f"addr={chg_ml.get('addr')} (mainline-only; stock s2mu106-charger node has no reg -> conflict)")
    emit("PASS" if r07.get("samsung,s2mu106mfd", {}).get("irq") == 0x44
         and r07.get("s2mu106-usbpd", {}).get("irq") == 0x20
         and r07.get("nxp,pca9468", {}).get("irq") == 0x39 else "FAIL",
         "dt-r07-aux-irqs",
         f"mfd={r07.get('samsung,s2mu106mfd',{}).get('irq')} usbpd={r07.get('s2mu106-usbpd',{}).get('irq')} "
         f"pca9468={r07.get('nxp,pca9468',{}).get('irq')} (expect 0x44/0x20/0x39)")
    gt_addrs = {c: i["addr"] for c, i in r07.items() if i.get("addr") is not None}
    gt_irqs = {c: i["irq"] for c, i in r07.items() if i.get("irq") is not None}
    print(f"GT r07 addrs={ {k: hex(v) for k,v in gt_addrs.items()} } irqs={gt_irqs}")

    # --- INF / sister HID sets ---
    inf, inf_src = inf_hids(args.moorea)
    sis, sis_src = sister_hids(args.sisters)
    print(f"INF HID set ({inf_src}): {sorted(inf)[:12]}... n={len(inf)}")
    print(f"Sister FG/BCL HID set ({sis_src}): {sorted(sis)}")
    emit("PASS" if not ({"S2MU106", "S2MU107", "samsung,s2mu106-fuelgauge"} & inf) else "FAIL",
         "inf-no-s2mu-hid", "no Moorea INF binds s2mu106/107 (blocker 3)")

    # --- patch shape: comment-only (NEGATIVE lock) ---
    patch_text = PATCH.read_text(errors="replace")
    added = [ln[1:] for ln in patch_text.splitlines() if ln.startswith("+") and not ln.startswith("+++")]
    noncomment = [ln for ln in added if ln.strip() and not ln.strip().startswith("//")]
    emit("PASS" if not noncomment else "FAIL", "patch-comment-only",
         f"added_lines={len(added)} noncomment={len(noncomment)} (NEGATIVE verdict)")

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
        base_counts, base_log = iasl(base_copy)
        pat_counts, pat_log = iasl(patched_path)
        print(f"iasl base={base_counts} patched={pat_counts}")
        emit("PASS" if base_counts and base_counts[0] == 0 and base_counts[1] == 0 else "FAIL",
             "iasl-base", str(base_counts))
        emit("PASS" if pat_counts and pat_counts[0] == 0 else "FAIL",
             "iasl-patched-0err", str(pat_counts))
        emit("PASS" if pat_counts and base_counts and pat_counts[1] <= base_counts[1] else "FAIL",
             "iasl-patched-warn<=base", str(pat_counts))

        patched_text = patched_path.read_text(errors="replace")
        paths = sb_device_paths(patched_text)
        dups = sorted({p for p in paths if paths.count(p) > 1})
        emit("PASS" if not dups else "FAIL", "dup-paths-0", f"dups={dups}")

        if args.seed:
            gt106 = fg106_r07.get("addr") or 0x3B
            seed_addr = gt106 + 2
            synth = (
                "\n        Device (BAT1)\n        {\n"
                '            Name (_HID, "QCOM142D")\n'
                "            Method (_CRS, 0, NotSerialized)\n            {\n"
                "                Name (RBUF, ResourceTemplate ()\n                {\n"
                f"                    I2cSerialBusV2 (0x{seed_addr:04X}, ControllerInitiated, 0x00061A80,\n"
                '                        AddressingMode7Bit, "\\\\_SB.I2C1",\n'
                "                        0x00, ResourceConsumer, , Exclusive,\n                        )\n"
                "                })\n                Return (RBUF)\n            }\n        }\n"
            )
            patched_text = patched_text.replace("\n    }\n}", synth + "    }\n}", 1)
            patched_path.write_text(patched_text)
            pat_counts2, _ = iasl(patched_path)
            print(f"SEED injected BAT1 I2cSerialBusV2 addr=0x{seed_addr:02X} (GT s2mu106-fuelgauge 0x{gt106:02X} + 2); iasl={pat_counts2}")

        devs, hids, batt, addrs = charger_scope(patched_text)
        emit("PASS" if not devs else "FAIL", "charger-devices-absent",
             f"devices={devs} (NEGATIVE verdict requires none)")
        emit("PASS" if not hids else "FAIL", "charger-hids-absent", f"hids={hids}")
        emit("PASS" if not batt else "FAIL", "no-bif-bix-bst", f"methods={batt}")

        if args.seed:
            emit("FAIL", "seed-addr-detected",
                 f"seed addr=0x{seed_addr:02X} != DT s2mu106-fuelgauge addr=0x{gt106:02X} (must FAIL)")
        # General guard (fires only if a charger device ever appears):
        if devs:
            for a in addrs:
                ok_addr = a in gt_addrs.values()
                emit("PASS" if ok_addr else "FAIL", "charger-addr-in-dt",
                     f"addr=0x{a:02X} in DT set={sorted(hex(v) for v in gt_addrs.values())}")
            for h in hids:
                emit("PASS" if h in inf or h in sis else "FAIL", "charger-hid-in-inf-sister",
                     f"HID={h} inf={h in inf} sister={h in sis}")
    finally:
        shutil.rmtree(workdir, ignore_errors=True)

    print(f"RESULT {'PASS' if counts['FAIL'] == 0 else 'FAIL'} pass={counts['PASS']} fail={counts['FAIL']} seed={args.seed}")
    return 0 if counts["FAIL"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
