#!/usr/bin/env python3
"""DISPLAY1 harness: checker merged9 rc0 + HID-token bind asserts vs DISPLAY1-AUDIT.md table.
Stdlib only. Scratch only tmp/phase-display1/ (seed flip copy). --seed flips QCOM143A->QCOM9999
in the tmp INF copy; bound check must FAIL (exit 1, expected)."""
import pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-display1"
DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
VENDOR = ROOT / "vendor/drivers"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
AUDIT = ROOT / "DISPLAY1-AUDIT.md"
fails = []

def ck(name, cond, detail=""):
    print(("PASS " if cond else "FAIL ") + name + (f" {detail}" if detail and not cond else ""))
    if not cond: fails.append(name)

def inf_text(p):
    b = p.read_bytes()
    return b.decode("utf-16", errors="replace") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8", errors="replace")

def bound_143a(text):
    return "ACPI\\QCOM143A" in text

def main():
    seed = "--seed" in sys.argv or "--seed-only" in sys.argv
    if seed:
        src = VENDOR / "Drivers/Graphics/DXKM/qcdx7150.inf"
        dst_dir = SCRATCH / "seed"
        dst_dir.mkdir(parents=True, exist_ok=True)
        dst = dst_dir / "qcdx7150.inf"
        dst.write_bytes(src.read_bytes())
        t = inf_text(dst).replace("QCOM143A", "QCOM9999").replace("DEV_143A", "DEV_9999")
        ok = bound_143a(t)  # must be False after flip
        print("SEED-ONLY RESULT: " + ("PASS (unexpected)" if ok else "FAIL (expected: flipped HID unbound)"))
        shutil.rmtree(SCRATCH, ignore_errors=True)
        return 1 if not ok else 0
    # 1. checker merged9
    r = subprocess.run(["nice", "-n", "10", sys.executable, str(ROOT / "scripts/check-acpi.py"), str(DSL)],
                       capture_output=True, text=True, errors="replace", timeout=120)
    out = r.stdout + r.stderr
    ck("checker rc0", r.returncode == 0, f"rc={r.returncode}")
    ck("checker summary 74/0/38", "SUMMARY pass=74 fail=0 warn=38" in out)
    ck("checker RESULT PASS", "RESULT PASS" in out)
    # 2. merged9 HID tokens + negatives
    dsl = DSL.read_text(errors="ignore")
    ck("GPU0 QCOM143A", 'Device (GPU0)' in dsl and '"QCOM143A"' in dsl)
    ck("GPU0 _DOD stub Zero", "Name (_DOD, Package (0x01) { Zero })" in dsl)
    ck("MON0 _ADR only", "Device (MON0)" in dsl)
    ck("IMM0/IMM1 QCOM149B x2", dsl.count('"QCOM149B"') == 2)
    ck("MMU0/MMU1 QCOM1409 x2", dsl.count('"QCOM1409"') == 2)
    for tok in ["Device (MDP", "Device (DSI", "Device (PANEL", "Device (DISP"]:
        ck(f"merged9 negative {tok}", tok not in dsl)
    ck("merged9 no _BCL", "_BCL" not in dsl)
    # 3. vendor INF census + bind lines
    unis = [p for p in sorted(VENDOR.rglob("*")) if p.is_file() and p.suffix.lower() == ".inf"]
    ck("INF count 110", len(unis) == 110, f"n={len(unis)}")
    qcdx = VENDOR / "Drivers/Graphics/DXKM/qcdx7150.inf"
    qt = inf_text(qcdx)
    ck("qcdx plain QCOM143A", "ACPI\\QCOM143A" in qt)
    ck("qcdx SEC07150 line", "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_SEC07150" in qt)
    ck("qcdx Class Display", re.search(r"^\s*Class\s*=\s*Display", qt, re.M) is not None)
    disp = [str(p.relative_to(VENDOR)) for p in unis if re.search(r"^\s*Class\s*=\s*Display", inf_text(p), re.M)]
    ck("only Display-class INF is qcdx", disp == ["Drivers/Graphics/DXKM/qcdx7150.inf"], str(disp))
    iommu = inf_text(VENDOR / "Drivers/SOC/IOMMU/qciommu7150.inf")
    ck("qciommu plain QCOM149B", "ACPI\\QCOM149B" in iommu)
    smmu = inf_text(VENDOR / "Drivers/SOC/SMMU/qcsmmu7150.inf")
    ck("qcsmmu DEV_1409 REV_0001", smmu.count("DEV_1409&REV_0001") >= 2)
    ck("no INF binds panel/S6E3FA9", all("S6E3FA9" not in inf_text(p) for p in unis))
    # 4. DXKM binary: generic DSI present, A71 panel absent
    sys_bin = (VENDOR / "Drivers/Graphics/DXKM/qcdxkm7150.sys").read_bytes()
    ck("qcdxkm.sys DSI strings", sys_bin.count(b"DSI") >= 50)
    ck("qcdxkm.sys no S6E3FA9", b"S6E3FA9" not in sys_bin and b"AMB667" not in sys_bin)
    # 5. panel descriptor (feed tree XML) + DXE presence
    xml = (UEFI / "Platforms/Samsung/a71Pkg/RawFiles/Panel_ss_a71_S6E3FA9_fhd_cmd.xml").read_text(errors="ignore")
    ck("panel XML cmd 1080x2400", "Command Mode Panel (1080x2400" in xml and "<HorizontalActive>1080</HorizontalActive>" in xml and "<VerticalActive>2400</VerticalActive>" in xml)
    ck("panel XML 4 lanes + init seq", "<DSILanes>4</DSILanes>" in xml and "<DSIInitSequence>" in xml)
    dxe_inc = (UEFI / "Platforms/Samsung/a71Pkg/Include/DXE.inc").read_text(errors="ignore")
    ck("DXE.inc packages DisplayDxe", "Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf" in dxe_inc)
    ck("DisplayDxe.efi present", (UEFI / "Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi").exists())
    # 6. audit table tokens
    if AUDIT.exists():
        a = AUDIT.read_text(errors="ignore")
        for tok in ["DISPLAY-GAP-NAMED", "QCOM143A", "BIND-YES", "S6E3FA9", "USER-HARDWARE-INFO-NEEDED"]:
            ck(f"audit token {tok}", tok in a)
    else:
        ck("audit exists", False)
    print("RESULT " + ("PASS" if not fails else f"FAIL {fails}"))
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
