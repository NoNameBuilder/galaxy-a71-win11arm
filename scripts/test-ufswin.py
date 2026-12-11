#!/usr/bin/env python3
"""UFSWIN harness (stdlib). Live mode scans a Moorea BSP dir (--bsp);
default static mode asserts embedded tables vs patch+audit+DSL.
--seed flips IDP07150->SEC07150 in a tmp INF copy and must FAIL."""
import pathlib, re, sys, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi/merged8/a71-merged8.dsl"
AUDIT = ROOT / "acpi/UFSWIN-AUDIT.md"
PATCH_NEG = ROOT / "patches/ufs-inf-fix.patch"
PATCH_UKE = ROOT / "patches/uke-wiring-fix.patch"

# Embedded BSP@3a2f39b tables (logs/phase-ufswin-scan.log / -sisters.log)
EXP_INF_COUNT = 109
EXP_SYS_TOTAL = 83
EXP_SUBSYS_TOTAL = 90
EXP_SUBSYS_FILES = {
    "Drivers/Audio/Device/qcauddev7150.inf": 8,
    "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf": 4,
    "Drivers/Graphics/DXKM/qcdx7150.inf": 2,
    "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf": 8,
    "Drivers/WLAN/qcwlan7150.inf": 4,
    "Extensions/Audio/ACDB/qcacsp7150.inf": 2,
    "Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf": 3,
    "Extensions/Audio/Device/qcauddev_ext7150.inf": 1,
    "Extensions/Bluetooth/qcbtfmuart_ext7150.inf": 4,
    "Extensions/Cellular/RILComponentExtension/qcWMRil_mbb_ext7150.inf": 4,
    "Extensions/HexagonLoader/qcpilEXT7150.inf": 4,
    "Extensions/PMIC/BatteryCurrentLimiter/qcfgbclext7150.inf": 4,
    "Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf": 12,
    "Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf": 12,
    "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf": 6,
    "Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf": 2,
    "Libraries/Cellular/VideoOverLTESink/qcimssink_mbb_ext7150.inf": 2,
    "Libraries/Cellular/VideoOverLTESource/qcimssrc_mbb_ext7150.inf": 2,
    "Services/Cellular/IMSData/QcIMSDataDaemon_mbb_ext7150.inf": 2,
    "Services/Cellular/IMSQMI/QcIMSQMIDaemon_mbb_ext7150.inf": 2,
    "Services/RCS/QcRCSPresSvc_mbb_ext7150.inf": 2,
}
ZERO_TOKENS = ["QCOM24A5", "24A5", "SEC07150", "storport", "ufshc",
               "UfsUcode", "UKE", "sdhci", "storahci", "stornvme", "PNP0D40"]
SISTER_QCDX = "ACPI\\VEN_QCOM&DEV_143A&SUBSYS_IDP07150"
SISTER_SMMU = "ACPI\\VEN_QCOM&DEV_1409&REV_0001"
SISTER_BT = "ACPI\\VEN_QCOM&DEV_1471&SUBSYS_IDP07150"
UKE_SUBSYS = "ACPI\\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150"
UKE_REV = "ACPI\\VEN_QCOM&DEV_24A5&REV_0001"

fails = []
def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(name)

def decode(p):
    b = p.read_bytes()
    for enc in ("utf-16", "utf-8-sig", "utf-8"):
        try:
            t = b.decode(enc)
            if "\x00" not in t:
                return t
        except Exception:
            pass
    return b.decode("utf-16", errors="ignore")

def dsl_checks():
    t = DSL.read_text(errors="ignore")
    check("DSL-PSUB-SEC07150", 'Name (PSUB, "SEC07150")' in t)
    m = re.search(r"Device \(UFS0\)(.*?)\n        // microSD", t, re.S)
    blk = m.group(1) if m else ""
    check("DSL-UFS0-block-found", bool(blk))
    check("DSL-UFS0-HID-QCOM24A5", 'Name (_HID, "QCOM24A5")' in blk)
    check("DSL-UFS0-SUB-alias", r"Alias (\_SB.PSUB, _SUB)" in blk)
    check("DSL-UFS0-no-CID-or-HRV", "_CID" not in blk and "_HRV" not in blk)
    check("DSL-UFS0-CRS-tokens",
          all(s in blk for s in ["0x01D84000", "0x00014000", "{ 297 }", "{ 119 }",
                                 r"\_SB.PEP0", r"\_SB.GIO0"]))

def patch_checks():
    neg = PATCH_NEG.read_text(errors="ignore")
    hunks = [ln for ln in neg.splitlines()
             if ln.startswith(("diff --git", "+++", "---", "@@"))]
    check("PATCH-negative-comment-only", not hunks, f"hunks={len(hunks)}")
    uke = PATCH_UKE.read_text(errors="ignore")
    check("UKEFIX-SUBSYS_SEC07150-line", f"+%UkeUfs.DeviceDesc% = UkeUfs_Inst, {UKE_SUBSYS}" in uke)
    check("UKEFIX-REV_0001-line", f"+%UkeUfs.DeviceDesc% = UkeUfs_Inst, {UKE_REV}" in uke)
    aud = AUDIT.read_text(errors="ignore")
    check("AUDIT-quotes-loaded", all(s in aud for s in
          [UKE_SUBSYS, UKE_REV, SISTER_QCDX, SISTER_SMMU, SISTER_BT,
           "QCOM24A5", "SEC07150", "109"]))
    for rel, n in EXP_SUBSYS_FILES.items():
        check(f"AUDIT-table-{rel.rsplit('/',1)[-1]}", f"| {n} | 0 | `{rel}`" in aud)

def scan_bsp(bsp):
    infs = sorted(bsp.rglob("*.inf")) + sorted(bsp.rglob("*.INF"))
    seen, uniq = set(), []
    for p in infs:
        if str(p).lower() not in seen:
            seen.add(str(p).lower()); uniq.append(p)
    check("BSP-INF-count-109", len(uniq) == EXP_INF_COUNT, f"n={len(uniq)}")
    name_hits = [str(p) for p in bsp.rglob("*") if p.is_file()
                 and re.search(r"ufs|uke|stor", p.name, re.I)]
    check("BSP-filename-ufs/uke/stor-0", not name_hits, f"hits={len(name_hits)}")
    tot = {tok: 0 for tok in ZERO_TOKENS}
    rev = 0; rev_files = set(); subsys = {}
    texts = {}
    for p in uniq:
        rel = p.relative_to(bsp).as_posix(); t = decode(p); texts[rel] = t
        for tok in ZERO_TOKENS:
            tot[tok] += t.count(tok)
        n = 0
        for ln in t.splitlines():
            if "=" in ln:
                rhs = ln.split("=", 1)[1] if ln.count("=") >= 1 else ""
                if "&SUBSYS_" in rhs:
                    n += 1
                if "&REV_0001" in rhs:
                    rev += 1; rev_files.add(rel)
        if n:
            subsys[rel] = n
    for tok in ZERO_TOKENS:
        check(f"BSP-token-{tok}-0", tot[tok] == 0, f"n={tot[tok]}")
    check("BSP-SEC07150-per-file-all-0",
          all(texts[rel].count("SEC07150") == 0 for rel in texts))
    check("BSP-SUBSYS-models-total-90", sum(subsys.values()) == EXP_SUBSYS_TOTAL,
          f"n={sum(subsys.values())}")
    check("BSP-SUBSYS-per-file-table", subsys == EXP_SUBSYS_FILES,
          f"files={len(subsys)}")
    check("BSP-REV_0001-2-qcsmmu-only", rev == 2 and
          rev_files == {"Drivers/SOC/SMMU/qcsmmu7150.inf"}, f"n={rev}")
    check("BSP-sister-qcdx-verbatim", SISTER_QCDX in texts.get("Drivers/Graphics/DXKM/qcdx7150.inf", ""))
    check("BSP-sister-smmu-verbatim", SISTER_SMMU in texts.get("Drivers/SOC/SMMU/qcsmmu7150.inf", ""))
    check("BSP-sister-bt-verbatim", SISTER_BT in texts.get("Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf", ""))
    syss = list(bsp.rglob("*.sys"))
    check("BSP-sys-total-83", len(syss) == EXP_SYS_TOTAL, f"n={len(syss)}")
    check("BSP-sys-storage-0", not [p for p in syss if re.search(r"ufs|stor|uke|disk|sdhci", p.name, re.I)])
    return texts

def main():
    args = sys.argv[1:]
    bsp = None; seed = "--seed" in args
    if "--bsp" in args:
        bsp = pathlib.Path(args[args.index("--bsp") + 1])
        if not bsp.is_absolute():
            bsp = ROOT / bsp
    elif (ROOT / "tmp/phase-ufswin/moorea").is_dir():
        bsp = ROOT / "tmp/phase-ufswin/moorea"
    mode = "LIVE" if bsp else "STATIC"
    print(f"MODE {mode} bsp={bsp} seed={seed}")
    dsl_checks(); patch_checks()
    texts = scan_bsp(bsp) if bsp else None
    if seed:
        src = None
        if texts:
            src = texts["Drivers/Graphics/DXKM/qcdx7150.inf"]
        else:
            src = f"%X% = Y, {SISTER_QCDX}\n"
        scratch = ROOT / "tmp/phase-ufswin/seed"
        scratch.mkdir(parents=True, exist_ok=True)
        flipped = src.replace("IDP07150", "SEC07150")
        (scratch / "qcdx7150.inf").write_text(flipped, encoding="utf-16")
        n = decode(scratch / "qcdx7150.inf").count("SEC07150")
        check("SEED-coverage-SEC07150-still-0", n == 0, f"flipped SEC07150 count={n}")
    print(f"RESULT {'FAIL' if fails else 'PASS'} ({len(fails)} failures)")
    if fails:
        print("FAILED: " + ", ".join(fails))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
