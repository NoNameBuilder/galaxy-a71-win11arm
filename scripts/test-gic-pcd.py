#!/usr/bin/env python3
"""GIC/GTDT timer PCD audit harness (lane BM). Stdlib only, host-only.

Parses effective GIC/arch-timer PCDs (ArmPkg.dec defaults <- MooreaPkg.dsc.inc
<- a71Pkg/a71.dsc, matching the !include chain in a71.dsc), MemoryMapLib
GICD/GICR/QTIMER entries, GTDT.asl and APIC.asl from tmp copies, and the
SM7150 DT gic/timer nodes. Asserts every value == DT-derived expected
(PPI n -> INTID n+16; SPI n -> INTID n+32), except the documented
EXCEPTIONS below. Applies patches/a71pkg-gic-timer-fix.patch to tmp
copies (patch -p1, must exit 0) and re-parses.

Usage:
  test-gic-pcd.py [--mu-src DIR] [--dt FILE] [--skip-patch] [--seed]
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing input).
--seed corrupts the effective GICD base (+0x1000) in the tmp Moorea
dsc.inc copy (a71Pkg/a71.dec is empty; the effective override lives in
MooreaPkg.dsc.inc) and must FAIL.
Audit: acpi/GIC-AUDIT.md
"""
import argparse, os, re, shutil, subprocess, sys
from pathlib import Path

EXCEPTIONS = {
    # name: (value predicate description, reason)
    "PcdGicInterruptInterfaceBase": "0 allowed: GICv3 path uses sysregs; ArmGicV3Dxe does not consume this PCD (only V2 path does).",
    "PcdGicRedistributorsBase-note": "see RedistributorBase assert",
    "PcdGicSgiIntId": "0 allowed: SGI0 is the standard SGI; ArmGicV3Dxe does not consume this PCD.",
    "PcdGicIrsConfigFrameBase": "0 allowed: no IRS frame reg in DT intc node (ITS is a separate, disabled node).",
    "PcdArmArchTimerHypVirtIntrNum": "ArmPkg.dec default kept: DT lists only 4 timer PPIs and GTDT rev2 has no hyp-virt field; TimerDxe does not consume this PCD.",
    "PcdTimerFreqOverwrite": "0 allowed: TimerDxe/ArmArchTimerLib read CNTFRQ; DT clock-frequency 19200000 is firmware context, not a PCD.",
    "GTDT counter blocks": "0xFF.. allowed: no system-counter block in DT timer-mem node (frames only).",
    "APIC perf/vgic/trbe": "not asserted: no DT gic-node trace for GICC perf/vgic/trbe fields (mainline PMU PPI7 disagrees with stock PPI5; see audit).",
}

def num(s):
    return int(s, 0)

def parse_overrides(text):
    out = {}
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r'\b(Pcd\w+)\|([^\s|#]+)', line)
        if m:
            out[m.group(1)] = (m.group(2), i)
    return out

def parse_dec_defaults(text):
    out = {}
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r'\b(Pcd\w+)\|([^|]+)\|[^|]+\|', line)
        if m:
            out[m.group(1)] = (m.group(2).strip(), i)
    return out

def stmt(lines, start, needle):
    """Text of a DT statement containing needle (from that keyword) to ';'."""
    buf = ""
    for ln in lines[start:]:
        buf += ln + "\n"
        pos = buf.find(needle)
        if pos >= 0 and ";" in buf[pos:]:
            return buf[pos:], start + buf.count("\n")
    return buf, start + len(lines)

def find_line(lines, pat):
    for i, ln in enumerate(lines):
        if re.search(pat, ln):
            return i
    return -1

def parse_dt(path):
    text = Path(path).read_text(errors="replace")
    lines = text.splitlines()
    d = {"path": str(path)}
    i = find_line(lines, r'interrupt-controller@17a00000')
    s, _ = stmt(lines, i, "reg")
    nums = [num(x) for x in re.findall(r'0x[0-9a-fA-F]+|\b\d+\b', s.split("reg", 1)[1])]
    d["gicd_base"], d["gicd_size"] = nums[1], nums[3]
    d["gicr_base"], d["gicr_size"] = nums[5], nums[7]
    d["gicd_line"] = i + 1
    i = find_line(lines, r'^\s*timer\s*\{')
    s, _ = stmt(lines, i + 1, "interrupts")
    d["timer_ppi"] = [int(x) for x in re.findall(r'GIC_PPI\s+(\d+)', s)]
    d["timer_intid"] = [p + 16 for p in d["timer_ppi"]]  # sec, phys, virt, hyp
    d["timer_line"] = i + 1
    i = find_line(lines, r'timer@17c20000')
    s, _ = stmt(lines, i, "reg")
    nums = [num(x) for x in re.findall(r'0x[0-9a-fA-F]+', s.split("reg", 1)[1])]
    d["gt_block"] = nums[1]  # reg = <hi lo hi size>: base is nums[1]
    j = find_line(lines, r'frame@17c21000')
    s, _ = stmt(lines, j, "interrupts")
    d["frame_spi"] = [int(x) for x in re.findall(r'GIC_SPI\s+(\d+)', s)]
    s, _ = stmt(lines, j, "reg")
    nums = [num(x) for x in re.findall(r'0x[0-9a-fA-F]+', s.split("reg", 1)[1])]
    d["frame_base"], d["frame_el0"] = nums[0], nums[2]
    d["frame_line"] = j + 1
    d["cpus"] = sorted(set(int(x, 16) for x in re.findall(r'\bcpu@([0-9a-fA-F]+)\s*\{', text)))
    return d

def parse_stock_regions(path):
    """(regions, stride) from stock DTS intc node, or (None, None)."""
    if not path or not Path(path).exists():
        return None, None
    text = Path(path).read_text(errors="replace")
    m = re.search(r'#redistributor-regions\s*=\s*<\s*(0x[0-9a-fA-F]+)\s*>', text)
    s = re.search(r'redistributor-stride\s*=\s*<\s*(0x[0-9a-fA-F]+)\s+(0x[0-9a-fA-F]+)\s*>', text)
    if not m:
        return None, None
    stride = (num(s.group(1)) << 32) | num(s.group(2)) if s else None
    return num(m.group(1)), stride

def parse_gtdt(text):
    def one(label):
        m = re.search(label + r'\s*:\s*([0-9A-Fa-f]+)', text)
        return int(m.group(1), 16) if m else None
    def allv(label):
        return [int(x, 16) for x in re.findall(label + r'\s*:\s*([0-9A-Fa-f]+)', text)]
    frame = text.split("Frame Number", 1)[1] if "Frame Number" in text else ""
    def one_nc(label):  # skip "Counter Block Address" when asking for Block Address
        for x in re.findall(label + r'\s*:\s*([0-9A-Fa-f]+)', text):
            return int(x, 16)
        return None
    blk_m = None
    for ln in text.splitlines():
        if "Counter" in ln:
            continue
        mm = re.search(r'Block Address\s*:\s*([0-9A-Fa-f]+)', ln)
        if mm:
            blk_m = mm
            break
    return {
        "sec": one(r'Secure EL1 Interrupt'), "phys": one(r'Non-Secure EL1 Interrupt'),
        "virt": one(r'Virtual Timer Interrupt'), "hyp": one(r'Non-Secure EL2 Interrupt'),
        "counter_block": one(r'Counter Block Address'),
        "block": int(blk_m.group(1), 16) if blk_m else None, "frame_base": one(r'Base Address'),
        "frame_el0": one(r'EL0 Base Address'),
        "frame_timer": int(re.search(r'Timer Interrupt\s*:\s*([0-9A-Fa-f]+)', frame).group(1), 16) if "Timer Interrupt" in frame else None,
        "frame_virt": int(re.search(r'Virtual Timer Interrupt\s*:\s*([0-9A-Fa-f]+)', frame).group(1), 16) if "Virtual Timer Interrupt" in frame else None,
    }

def parse_apic(text):
    redist = [int(x, 16) for x in re.findall(r'Redistributor Base Address\s*:\s*([0-9A-Fa-f]+)', text)]
    mpidr = [int(x, 16) for x in re.findall(r'ARM MPIDR\s*:\s*([0-9A-Fa-f]+)', text)]
    bases = [int(x, 16) for x in re.findall(r'Base Address\s*:\s*([0-9A-Fa-f]+)', text)]
    ver = re.search(r'Local GIC Hardware ID.*?Version\s*:\s*([0-9A-Fa-f]+)', text, re.S)
    return {"redist": redist, "mpidr": mpidr, "gicd_base": bases[-1] if bases else None,
            "version": int(ver.group(1), 16) if ver else None}

def parse_memmap(text):
    out = {}
    for name, base, size in re.findall(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+)', text):
        out[name] = (num(base), num(size))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mu-src", default=None)
    ap.add_argument("--dt", default=None)
    ap.add_argument("--skip-patch", action="store_true", help="do not apply the proposed patch (pristine check)")
    ap.add_argument("--seed", action="store_true", help="corrupt GICD base +0x1000 in tmp copy; must FAIL")
    args = ap.parse_args()

    proj = Path(__file__).resolve().parent.parent
    mu = args.mu_src or os.environ.get("MU_SILICIUM_SRC")
    if not mu:
        env = proj / "config/a71.env"
        if env.exists():
            m = re.search(r'^MU_SILICIUM_SRC=(\S+)', env.read_text(), re.M)
            mu = m.group(1) if m else None
    mu = Path(mu or "/home/signalss/a71/uefi")
    dt_path = args.dt or "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"
    stock_path = "/home/signalss/a71-mainline/stock-a71.dts"
    patch_file = proj / "patches/a71pkg-gic-timer-fix.patch"

    rel = {
        "a71dsc": "Platforms/Samsung/a71Pkg/a71.dsc",
        "moorea": "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc",
        "armdec": "Mu_Basecore/ArmPkg/ArmPkg.dec",
        "memmap": "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c",
    }
    srcs = {k: mu / v for k, v in rel.items()}
    for k, p in srcs.items():
        if not p.exists():
            print(f"BLOCKED missing {k}: {p}"); return 2
    if not Path(dt_path).exists():
        print(f"BLOCKED missing DT: {dt_path}"); return 2
    for f in ("acpi/moorea-fixed/GTDT.asl", "acpi/moorea-fixed/APIC.asl"):
        if not (proj / f).exists():
            print(f"BLOCKED missing {f}"); return 2

    work = proj / "tmp/phase-gic/harness-work"
    src = work / "src"
    if src.exists():
        shutil.rmtree(src)
    copies = {}
    for k, p in srcs.items():
        dst = src / rel[k]
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dst)
        copies[k] = dst
    for f in ("GTDT.asl", "APIC.asl"):
        dst = work / f
        shutil.copy2(proj / "acpi/moorea-fixed" / f, dst)
        copies[f] = dst

    patch_rc = None
    if not args.skip_patch:
        if not patch_file.exists():
            print(f"FAIL proposed patch missing: {patch_file}"); patch_rc = 1
        else:
            r = subprocess.run(["patch", "-p1", "-d", str(src), "-i", str(patch_file)],
                               capture_output=True, text=True)
            patch_rc = r.returncode
            print(f"patch apply rc={patch_rc}: {(r.stdout + r.stderr).strip()}")
    else:
        print("patch apply SKIPPED (--skip-patch, pristine source)")

    if args.seed:
        t = copies["moorea"].read_text()
        t2 = re.sub(r'(PcdGicDistributorBase\|)0x17A00000', r'\g<1>0x17A01000', t)
        assert t2 != t, "seed anchor not found"
        copies["moorea"].write_text(t2)
        print("SEED: GICD base 0x17A00000 -> 0x17A01000 (+0x1000) in tmp MooreaPkg.dsc.inc copy")

    dt = parse_dt(dt_path)
    regions, stride = parse_stock_regions(stock_path)
    if stride is None:
        stride = dt["gicr_size"] // max(len(dt["cpus"]), 1)
        regions = 1
    dec_def = parse_dec_defaults(copies["armdec"].read_text())
    eff, effsrc = {}, {}
    for label, key in (("ArmPkg.dec", "armdec"), ("MooreaPkg.dsc.inc", "moorea"), ("a71Pkg/a71.dsc", "a71dsc")):
        for name, (val, ln) in parse_overrides(copies[key].read_text()).items():
            eff[name] = val; effsrc[name] = f"{label}:{ln}"
    def pcd(name):
        v, s = eff.get(name), effsrc.get(name, "?")
        try:
            return num(v), s
        except Exception:
            return None, s
    gtdt = parse_gtdt(copies["GTDT.asl"].read_text())
    apic = parse_apic(copies["APIC.asl"].read_text())
    memmap = parse_memmap(copies["memmap"].read_text())

    fails, n = [], [0]
    def check(name, got, exp):
        n[0] += 1
        ok = got == exp
        print(f"{'PASS' if ok else 'FAIL'} {name}: got={got!r} expected={exp!r}")
        if not ok:
            fails.append(name)
    def checkf(name, got, exp):
        n[0] += 1
        ok = got == exp
        print(f"{'PASS' if ok else 'FAIL'} {name}: got={got!r} expected={exp!r}")
        if not ok:
            fails.append(name)

    print(f"DT: {dt_path} intc@{dt['gicd_line']} timer@{dt['timer_line']} frame@{dt['frame_line']} cpus={len(dt['cpus'])} stock_regions={regions} stride=0x{stride:x}")
    print(f"effective PCD sources: " + ", ".join(f"{k}={effsrc.get(k)}" for k in
          ("PcdGicDistributorBase", "PcdGicRedistributorsBase", "PcdArmArchTimerSecIntrNum",
           "PcdArmArchTimerIntrNum", "PcdArmArchTimerVirtIntrNum", "PcdArmArchTimerHypIntrNum")))
    if patch_rc not in (None, 0):
        check("patch applies clean", patch_rc, 0)

    # GIC bases/sizes
    checkf("PcdGicDistributorBase == DT GICD base", pcd("PcdGicDistributorBase")[0], dt["gicd_base"])
    checkf("PcdGicRedistributorsBase == DT GICR base", pcd("PcdGicRedistributorsBase")[0], dt["gicr_base"])
    checkf("MemoryMapLib APSS_GIC500_GICD base/size", memmap.get("APSS_GIC500_GICD"), (dt["gicd_base"], dt["gicd_size"]))
    checkf("MemoryMapLib APSS_GIC500_GICR base/size", memmap.get("APSS_GIC500_GICR"), (dt["gicr_base"], dt["gicr_size"]))
    checkf("GICR size == regions*cpus*stride", dt["gicr_size"], regions * len(dt["cpus"]) * stride)
    checkf("PcdCoreCount == DT cpu count", pcd("PcdCoreCount")[0], len(dt["cpus"]))
    # Arch timer PPIs (DT order: sec, phys, virt, hyp)
    labels = ["PcdArmArchTimerSecIntrNum", "PcdArmArchTimerIntrNum",
              "PcdArmArchTimerVirtIntrNum", "PcdArmArchTimerHypIntrNum"]
    for lab, exp in zip(labels, dt["timer_intid"]):
        checkf(f"{lab} == DT INTID", pcd(lab)[0], exp)
    # GTDT
    checkf("GTDT Secure EL1 == DT sec INTID", gtdt["sec"], dt["timer_intid"][0])
    checkf("GTDT Non-Secure EL1 == DT phys INTID", gtdt["phys"], dt["timer_intid"][1])
    checkf("GTDT Virtual == DT virt INTID", gtdt["virt"], dt["timer_intid"][2])
    checkf("GTDT Non-Secure EL2 == DT hyp INTID", gtdt["hyp"], dt["timer_intid"][3])
    checkf("GTDT block addr == DT timer-mem reg", gtdt["block"], dt["gt_block"])
    checkf("GTDT frame0 base == DT frame reg[0]", gtdt["frame_base"], dt["frame_base"])
    checkf("GTDT frame0 EL0 base == DT frame reg[1]", gtdt["frame_el0"], dt["frame_el0"])
    checkf("GTDT frame timer == DT SPI+32", gtdt["frame_timer"], dt["frame_spi"][0] + 32)
    checkf("GTDT frame virt == DT SPI+32", gtdt["frame_virt"], dt["frame_spi"][1] + 32)
    # APIC (MADT)
    checkf("APIC GICD base == DT GICD base", apic["gicd_base"], dt["gicd_base"])
    checkf("APIC GICD version == 3", apic["version"], 3)
    checkf("APIC GICC count == DT cpu count", len(apic["redist"]), len(dt["cpus"]))
    checkf("APIC GICR bases == GICR base + i*stride",
           apic["redist"], [dt["gicr_base"] + i * stride for i in range(len(dt["cpus"]))])
    checkf("APIC GICC MPIDR Aff0 == DT cpu regs", apic["mpidr"], dt["cpus"])
    # MemoryMap QTIMER covers timer-mem frames
    q = memmap.get("QTIMER")
    check("MemoryMapLib QTIMER covers timer-mem frame0+EL0",
          bool(q) and q[0] <= dt["frame_base"] and q[0] + q[1] >= dt["frame_el0"] + 0x1000, True)
    # Exceptions (asserted, with reasons in EXCEPTIONS)
    for name, exp in (("PcdGicInterruptInterfaceBase", 0), ("PcdGicSgiIntId", 0),
                      ("PcdGicIrsConfigFrameBase", 0), ("PcdTimerFreqOverwrite", 0)):
        v = pcd(name)[0]
        if v is None:  # not in any parsed file: SiliciumPkg.dec default
            v = num(dec_def[name][0]) if name in dec_def else 0
        check(f"EXCEPTION {name}=={exp} ({EXCEPTIONS[name]})", v, exp)
    checkf("EXCEPTION PcdArmArchTimerHypVirtIntrNum kept (no DT entry)",
           (pcd("PcdArmArchTimerHypVirtIntrNum")[0] or num(dec_def["PcdArmArchTimerHypVirtIntrNum"][0])),
           num(dec_def["PcdArmArchTimerHypVirtIntrNum"][0]))
    check("EXCEPTION GTDT counter block == 0xFF.. (" + EXCEPTIONS["GTDT counter blocks"] + ")",
          gtdt["counter_block"], 0xFFFFFFFFFFFFFFFF)

    print(f"RESULT {'PASS' if not fails else 'FAIL'}: {n[0] - len(fails)}/{n[0]} asserts passed"
          + (f"; failures: {', '.join(fails)}" if fails else ""))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
