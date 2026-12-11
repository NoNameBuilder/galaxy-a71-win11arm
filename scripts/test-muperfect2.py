#!/usr/bin/env python3
"""Mu-Silicium perfection audit 2 harness (lane MUPERFECT2), stdlib only.

(a) Live FD parse: decompress FVMAIN_COMPACT LZMA guided section from
out/SILICIUM_UEFI-windows{9,10}.fd (test-fd9.py method, adapted read-only),
FFS-filtered GUID scan (8-aligned, type<=0x0D). Assert embedded present
lists: FD10=81 GUIDs, FD9=81+DisplayReEnablerDxe=82; DisplayReEnabler /
HakiShim / Xhci pair absent in FD10; Sec raw-FD present, SimpleFb absent.
(b) Mirror rebuild from pristine Mu tree into tmp/phase-muperfect2/harness/:
apply windows-acpi -> mu-sister-sync -> fv-trim-fix -> gic-timer-fix ->
xhci-input (FD10-relevant subset, FD10 script order) to minimal copies;
assert INF delta vs pristine, PCD tokens/effective values, leftover inert
tokens, and dwc3-host patch dry-run+apply rc0 on the mirrored FD10 copy.
(c) Deliverables: acpi/MUPERFECT2-AUDIT.md canonical line; perfect2 patch
NEGATIVE zero-hunk.
Seed (--seed): flip Virt 19->27 and UiApp INF -> DisplayReEnabler INF in
tmp mirror; must FAIL exit 1. Mirror self-cleans unless --keep-workdir, so
post-cleanup re-run PASSes with no scratch left.
Mu src: --mu-src, else env MU_SILICIUM_SRC, else config/a71.env, else
/home/signalss/a71/uefi (value never printed). Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, os, re, shutil, struct, subprocess, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-muperfect2/harness"
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
DISPLAY_GUID = uuid.UUID("BB137A47-96F3-4A7B-BFA3-BDBFF9678076")
HAKI_GUID = uuid.UUID("64478724-56DA-44F8-A2D8-0ADCE48D4F4D")
XHCI_GUID = uuid.UUID("B7F50E91-A759-412C-ADE4-DCD03E7F7C28")
XHCIEMU_GUID = uuid.UUID("BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1")
SEC_GUID = uuid.UUID("9AFFB503-E643-4141-8B90-17E8588B1D35")
SIMFB_GUID = uuid.UUID("DCFD1E6D-788D-4FFC-8E1B-CA2F75651A92")
FD10_SHA = "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
FD9_SHA = "4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc"
DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
FDF_REL = "Platforms/Samsung/a71Pkg/a71.fdf"
DXE_REL = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
APR_REL = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"
RAW_REL = "Platforms/Samsung/a71Pkg/Include/RAW.inc"
SIL_REL = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
MOOREA_REL = "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc"
ARM_DEC_REL = "Mu_Basecore/ArmPkg/ArmPkg.dec"
MDE_DEC_REL = "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec"
ACPI_INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
MIRROR_RELS = [DSC_REL, FDF_REL, DXE_REL, APR_REL, RAW_REL, SIL_REL, MOOREA_REL, ARM_DEC_REL, MDE_DEC_REL]
PATCHES = ["a71pkg-windows-acpi.patch", "a71pkg-mu-sister-sync.patch",
           "a71pkg-fv-trim-fix.patch", "a71pkg-gic-timer-fix.patch",
           "a71pkg-xhci-input.patch"]
# Embedded FD10 FVMAIN-present GUID set (81): FD10 packaged INFs resolved to
# FILE_GUIDs, minus SimpleFbDxe (!else branch) and Sec (outside blob), plus
# AcpiTables RuleOverride. FD9 = this set + DisplayReEnablerDxe.
FD10_PRESENT = [
    ("ArmPkg/Drivers/ArmGicDxe/ArmGicDxe.inf", "DE371F7C-DEC4-4D21-ADF1-593ABCC15882"),
    ("ArmPkg/Drivers/CpuDxe/CpuDxe.inf", "B8D9777E-D72A-451F-9BDB-BAFB52A68415"),
    ("ArmPkg/Drivers/TimerDxe/TimerDxe.inf", "49EA041E-6752-42CA-B0B1-7344FE2546B7"),
    ("Binaries/a71/QcomPkg/Drivers/AdcDxe/AdcDxe.inf", "5A5CB8CA-9382-4E0C-B383-77FB517CD9EB"),
    ("Binaries/a71/QcomPkg/Drivers/ButtonsDxe/ButtonsDxe.inf", "5BD181DB-0487-4F1A-AE73-820E165611B3"),
    ("Binaries/a71/QcomPkg/Drivers/CPRDxe/CPRDxe.inf", "1B52138D-3FA3-4E50-B958-20887353F809"),
    ("Binaries/a71/QcomPkg/Drivers/ChargerExDxe/ChargerExDxe.inf", "2E3042F3-2BB9-463F-8866-56D75B7C4AB0"),
    ("Binaries/a71/QcomPkg/Drivers/ChipInfoDxe/ChipInfoDxe.inf", "10E193DF-9966-44E7-B17C-59DD831E20FC"),
    ("Binaries/a71/QcomPkg/Drivers/CipherDxe/CipherDxe.inf", "5F0937CD-73F9-445E-B320-BB6FD5D3CBDE"),
    ("Binaries/a71/QcomPkg/Drivers/ClockDxe/ClockDxe.inf", "4DB5DEA6-5302-4D1A-8A82-677A683B0D29"),
    ("Binaries/a71/QcomPkg/Drivers/CmdDbDxe/CmdDbDxe.inf", "ABA01FF8-2CCB-4E12-8B2E-CD3F4A742993"),
    ("Binaries/a71/QcomPkg/Drivers/DALSYSDxe/DALSYSDxe.inf", "8E9BD160-B184-11DF-94E2-0800200C9A66"),
    ("Binaries/a71/QcomPkg/Drivers/DDRInfoDxe/DDRInfoDxe.inf", "7DB0793A-4402-4BE1-906E-D0FABAD2707E"),
    ("Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf", "4138022F-06C7-4F79-9C94-7E33B511A4E7"),
    ("Binaries/a71/QcomPkg/Drivers/EnvDxe/EnvDxe.inf", "90A49AFD-422F-08AE-9611-E788D3804845"),
    ("Binaries/a71/QcomPkg/Drivers/GpiDxe/GpiDxe.inf", "569EA0DE-B557-4043-84CF-01103FE516E5"),
    ("Binaries/a71/QcomPkg/Drivers/HALIOMMUDxe/HALIOMMUDxe.inf", "9A00771F-36D4-4DD5-8916-C48ED9B16B86"),
    ("Binaries/a71/QcomPkg/Drivers/HWIODxe/HWIODxe.inf", "AF9763A2-033B-4109-8E17-56A98D380C92"),
    ("Binaries/a71/QcomPkg/Drivers/HashDxe/HashDxe.inf", "3ADF8DDA-1850-44C5-8C63-BB991849BC6F"),
    ("Binaries/a71/QcomPkg/Drivers/I2CDxe/I2CDxe.inf", "04DE8591-D2B3-4077-BBBE-B12070094EB6"),
    ("Binaries/a71/QcomPkg/Drivers/LimitsDxe/LimitsDxe.inf", "F09AD92E-4E91-490F-AB99-E69939B840B2"),
    ("Binaries/a71/QcomPkg/Drivers/NpaDxe/NpaDxe.inf", "CB29F4D1-7F37-4692-A416-93E82E219711"),
    ("Binaries/a71/QcomPkg/Drivers/PILDxe/PILDxe.inf", "1D317734-4083-47C6-83EA-E3A42F2A6BFF"),
    ("Binaries/a71/QcomPkg/Drivers/PdcDxe/PdcDxe.inf", "B43C22DB-6333-490C-872D-0A73439059FD"),
    ("Binaries/a71/QcomPkg/Drivers/PlatformInfoDxe/PlatformInfoDxe.inf", "B105211B-BBBD-4ADD-A3B0-D1CF4A52154C"),
    ("Binaries/a71/QcomPkg/Drivers/PmicDxe/PmicDxeLa.inf", "5776232E-082D-4B75-9A0E-FE1D13F7A5D9"),
    ("Binaries/a71/QcomPkg/Drivers/QcomChargerDxe/QcomChargerDxeLA.inf", "4BCE7F36-428E-4393-99E3-7E0844404DBA"),
    ("Binaries/a71/QcomPkg/Drivers/RNGDxe/RngDxe.inf", "B0D3689E-11F8-43C6-8ECE-023A29CEC35B"),
    ("Binaries/a71/QcomPkg/Drivers/RpmhDxe/RpmhDxe.inf", "CB29F4D1-7F37-4692-A416-93E82E219766"),
    ("Binaries/a71/QcomPkg/Drivers/SPMIDxe/SPMIDxe.inf", "2A7B4BEF-80CD-49E1-B473-374BA4D673FC"),
    ("Binaries/a71/QcomPkg/Drivers/SdccDxe/SdccDxe.inf", "F10F76DB-42C1-533F-34A8-69BE24653110"),
    ("Binaries/a71/QcomPkg/Drivers/ShmBridgeDxe/ShmBridgeDxeLA.inf", "9C1EB71F-DD6C-4ED5-9F6A-5CC0CA789F16"),
    ("Binaries/a71/QcomPkg/Drivers/SmemDxe/SmemDxe.inf", "F541D663-4A48-40AA-AABF-FF158CCAE34C"),
    ("Binaries/a71/QcomPkg/Drivers/TLMMDxe/TLMMDxe.inf", "8681CC5A-0DF6-441E-B4B8-E915C538F067"),
    ("Binaries/a71/QcomPkg/Drivers/TsensDxe/TsensDxe.inf", "F09AD92E-485C-9CDB-3E05-3385C38F94CC"),
    ("Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf", "2D7A83E3-E343-4FFB-9109-631F2EE11694"),
    ("Binaries/a71/QcomPkg/Drivers/TzDxe/TzDxeLA.inf", "6925FAD3-E243-4B69-AD61-3F978C8ABC60"),
    ("Binaries/a71/QcomPkg/Drivers/UFSDxe/UFSDxe.inf", "0D35CD8E-97EA-4F9A-96AF-0F0D89F76567"),
    ("Binaries/a71/QcomPkg/Drivers/ULogDxe/ULogDxe.inf", "E43128A8-8692-42B6-8AFA-676158578D18"),
    ("Binaries/a71/QcomPkg/Drivers/UsbConfigDxe/UsbConfigDxe.inf", "CD823A4D-7DEC-4531-AE5D-4134FA4127B8"),
    ("Binaries/a71/QcomPkg/Drivers/UsbDeviceDxe/UsbDeviceDxe.inf", "3299A266-15F0-4346-8318-716336736D3E"),
    ("Binaries/a71/QcomPkg/Drivers/UsbMsdDxe/UsbMsdDxe.inf", "5AF77F10-90DF-4E7E-8325-A17EC09D5443"),
    ("Binaries/a71/QcomPkg/Drivers/UsbPwrCtrlDxe/UsbPwrCtrlDxe.inf", "11FAED4C-B21F-4D88-8E48-C4C28A1E50DF"),
    ("Binaries/a71/QcomPkg/Drivers/UsbfnDwc3Dxe/UsbfnDwc3Dxe.inf", "94F8A6A7-DC34-4101-88C1-99179CCEAE83"),
    ("Binaries/a71/QcomPkg/Drivers/Vib/Vib.inf", "AA2E776D-8C9C-4268-998A-8B0A13BF0501"),
    ("EmbeddedPkg/EmbeddedMonotonicCounter/EmbeddedMonotonicCounter.inf", "FCABE6A7-7953-4A84-B7EC-D29E89B62E87"),
    ("EmbeddedPkg/MetronomeDxe/MetronomeDxe.inf", "4C6E0267-C77D-410D-8100-1495911A989D"),
    ("EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe.inf", "B336F62D-4135-4A55-AE4E-4971BBF0885D"),
    ("EmbeddedPkg/SimpleTextInOutSerial/SimpleTextInOutSerial.inf", "6696936D-3637-467C-87CB-14EA8248948C"),
    ("FatPkg/EnhancedFatDxe/Fat.inf", "961578FE-B6B7-44C3-AF35-6BC705CD2B1F"),
    ("MdeModulePkg/Application/UiApp/UiApp.inf", "462CAA21-7614-4503-836E-8AB6F4662331"),
    ("MdeModulePkg/Bus/Usb/UsbBusDxe/UsbBusDxe.inf", "240612B7-A063-11D4-9A3A-0090273FC14D"),
    ("MdeModulePkg/Bus/Usb/UsbKbDxe/UsbKbDxe.inf", "2D2E62CF-9ECF-43B7-8219-94E7FC713DFE"),
    ("MdeModulePkg/Bus/Usb/UsbMassStorageDxe/UsbMassStorageDxe.inf", "9FB4B4A7-42C0-4BCD-8540-9BCC6711F83E"),
    ("MdeModulePkg/Core/Dxe/DxeMain.inf", "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"),
    ("MdeModulePkg/Core/RuntimeDxe/RuntimeDxe.inf", "B601F8C4-43B7-4784-95B1-F4226CB40CEE"),
    ("MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatformDxe.inf", "CB933912-DF8F-4305-B1F9-7B44FA11395C"),
    ("MdeModulePkg/Universal/Acpi/AcpiTableDxe/AcpiTableDxe.inf", "9622E42C-8E38-4A08-9E8F-54F784652F6B"),
    ("MdeModulePkg/Universal/BdsDxe/BdsDxe.inf", "6D33944A-EC75-4855-A54D-809C75241F6C"),
    ("MdeModulePkg/Universal/CapsuleRuntimeDxe/CapsuleRuntimeDxe.inf", "42857F0A-13F2-4B21-8A23-53D3F714B840"),
    ("MdeModulePkg/Universal/Console/ConPlatformDxe/ConPlatformDxe.inf", "51CCF399-4FDF-4E55-A45B-E123F84D456A"),
    ("MdeModulePkg/Universal/Console/ConSplitterDxe/ConSplitterDxe.inf", "408EDCEC-CF6D-477C-A5A8-B4844E3DE281"),
    ("MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe.inf", "CCCB0C28-4B24-11D5-9A5A-0090273FC14D"),
    ("MdeModulePkg/Universal/DevicePathDxe/DevicePathDxe.inf", "9B680FCE-AD6B-4F3A-B60B-F59899003443"),
    ("MdeModulePkg/Universal/Disk/DiskIoDxe/DiskIoDxe.inf", "6B38F7B4-AD98-40E9-9093-ACA2B5A253C4"),
    ("MdeModulePkg/Universal/Disk/PartitionDxe/PartitionDxe.inf", "1FA1F39E-FEFF-4AAE-BD7B-38A070A3B609"),
    ("MdeModulePkg/Universal/Disk/UnicodeCollation/EnglishDxe/EnglishDxe.inf", "CD3BAFB6-50FB-4FE8-8E4E-AB74D2C1A600"),
    ("MdeModulePkg/Universal/HiiDatabaseDxe/HiiDatabaseDxe.inf", "348C4D62-BFBD-4882-9ECE-C80BB1C4783B"),
    ("MdeModulePkg/Universal/PCD/Dxe/Pcd.inf", "80CF7257-87AB-47F9-A3FE-D50B76D89541"),
    ("MdeModulePkg/Universal/PrintDxe/PrintDxe.inf", "79E4A61C-ED73-4312-94FE-E3E7563362A9"),
    ("MdeModulePkg/Universal/ReportStatusCodeRouter/RuntimeDxe/ReportStatusCodeRouterRuntimeDxe.inf", "D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C"),
    ("MdeModulePkg/Universal/ResetSystemRuntimeDxe/ResetSystemRuntimeDxe.inf", "4B28E4C7-FF36-4E10-93CF-A82159E777C5"),
    ("MdeModulePkg/Universal/SecurityStubDxe/SecurityStubDxe.inf", "F80697E9-7FD6-4665-8646-88E33EF71DFC"),
    ("MdeModulePkg/Universal/SmbiosDxe/SmbiosDxe.inf", "F9D88642-0737-49BC-81B5-6889CD57D9EA"),
    ("MdeModulePkg/Universal/StatusCodeHandler/RuntimeDxe/StatusCodeHandlerRuntimeDxe.inf", "6C2004EF-4E0E-4BE4-B14C-340EB4AA5891"),
    ("MdeModulePkg/Universal/Variable/RuntimeDxe/VariableRuntimeDxe.inf", "CBD2E4D5-7068-4FF5-B462-9822B4AD8D60"),
    ("MdeModulePkg/Universal/WatchdogTimerDxe/WatchdogTimer.inf", "F099D67F-71AE-4C36-B2A3-DCEB0EB2B7D8"),
    ("SiliciumPkg/Drivers/RamManagerDxe/RamManagerDxe.inf", "F4C010C0-96F1-4B49-BFDA-E982B807F44E"),
    ("SiliciumPkg/Drivers/SmBiosTableDxe/SmBiosTableDxe.inf", "50A15B6F-E3A9-4192-9640-369CB367C4DE"),
    ("a71/AcpiTables.inf (RuleOverride)", "7E374E25-8E01-4FEE-87F2-390C23C606CD"),
    ("a71Pkg/Drivers/A71KeysDxe/A71KeysDxe.inf", "6F2A4C11-9D3B-4E77-B0A5-2D6E8C41F3B7"),
]
fails = []
blocked = False

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def block(label, detail=""):
    global blocked; blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))

def sha256(b): return hashlib.sha256(b).hexdigest()

def env_cfg(k):
    if os.environ.get(k): return os.environ[k]
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text(errors="ignore").splitlines():
            s = line.strip()
            if s.startswith(k + "="): return s.split("=", 1)[1].strip()
    return ""

def mu_src(arg):
    if arg: return Path(arg), "--mu-src"
    if os.environ.get("MU_SILICIUM_SRC"): return Path(os.environ["MU_SILICIUM_SRC"]), "env"
    v = env_cfg("MU_SILICIUM_SRC")
    if v: return Path(v), "config/a71.env"
    return Path("/home/signalss/a71/uefi"), "default"

def blob_of(fd_bytes):
    needle, lz, s = FV_IMAGE_GUID.bytes_le, LZMA_GUID.bytes_le, 0
    while True:
        i = fd_bytes.find(needle, s)
        if i < 0: raise ValueError("FV_IMAGE GUID not found")
        s = i + 1; sec = i + 24
        if sec + 24 > len(fd_bytes): continue
        size = int.from_bytes(fd_bytes[sec:sec+3], "little")
        if fd_bytes[sec+3] != 0x02 or size < 28: continue
        if fd_bytes[sec+4:sec+20] != lz: continue
        off, = struct.unpack_from("<H", fd_bytes, sec + 20)
        if off != 24 or sec + size > len(fd_bytes): continue
        out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd_bytes[sec+off:sec+size])
        if out.find(b"_FVH") >= 0: return out

def ffs_hits(blob, guid):
    out, s, needle = [], 0, guid.bytes_le
    while True:
        i = blob.find(needle, s)
        if i < 0: break
        s = i + 1
        if i + 24 <= len(blob):
            size = int.from_bytes(blob[i+20:i+23], "little")
            if 24 <= size <= len(blob) - i and i % 8 == 0 and blob[i+18] <= 0x0D:
                out.append((i, size))
    return out

def check_live_fd():
    print("--- live FD part (a) ---")
    blobs = {}
    for label, sha in (("windows10", FD10_SHA), ("windows9", FD9_SHA)):
        p = ROOT / f"out/SILICIUM_UEFI-{label}.fd"
        if not p.is_file():
            block(f"{label} FD missing", str(p)); continue
        data = p.read_bytes()
        check(f"{label} sha256 == recorded", sha256(data) == sha, sha256(data)[:16])
        try: blobs[label] = (blob_of(data), data)
        except Exception as e: block(f"{label} LZMA extract failed", str(e))
    if "windows10" not in blobs or "windows9" not in blobs: return
    b10, raw10 = blobs["windows10"]; b9, raw9 = blobs["windows9"]
    check("embedded FD10-present count == 81", len(FD10_PRESENT) == 81, f"count={len(FD10_PRESENT)}")
    missing10 = [n for n, g in FD10_PRESENT if not ffs_hits(b10, uuid.UUID(g))]
    check("FD10: all 81 embedded GUIDs FV-present", not missing10, f"missing={missing10}")
    missing9 = [n for n, g in FD10_PRESENT if not ffs_hits(b9, uuid.UUID(g))]
    check("FD9: all 81 common GUIDs FV-present", not missing9, f"missing={missing9}")
    h9 = ffs_hits(b9, DISPLAY_GUID); h10 = ffs_hits(b10, DISPLAY_GUID)
    check("FD9: DisplayReEnablerDxe present 72288 B", len(h9) == 1 and h9[0][1] == 72288, f"hits={h9}")
    check("FD10: DisplayReEnablerDxe absent (FFS+raw blob+raw FD)",
          not h10 and b10.count(DISPLAY_GUID.bytes_le) == 0 and raw10.count(DISPLAY_GUID.bytes_le) == 0,
          f"ffs={h10} blob_raw={b10.count(DISPLAY_GUID.bytes_le)} fd_raw={raw10.count(DISPLAY_GUID.bytes_le)}")
    for name, guid in (("HakiShim", HAKI_GUID), ("XhciDxe", XHCI_GUID), ("XhciPciEmulationDxe", XHCIEMU_GUID)):
        check(f"FD10: {name} absent", not ffs_hits(b10, guid) and not ffs_hits(b9, guid),
              f"fd10={ffs_hits(b10, guid)} fd9={ffs_hits(b9, guid)}")
    check("FD10/FD9: Sec GUID raw FD x1 (outside FVMAIN blob)",
          raw10.count(SEC_GUID.bytes_le) == 1 and raw9.count(SEC_GUID.bytes_le) == 1)
    check("FD10/FD9: SimpleFbDxe absent raw FD (USE_CUSTOM=1 branch)",
          raw10.count(SIMFB_GUID.bytes_le) == 0 and raw9.count(SIMFB_GUID.bytes_le) == 0)

def active_vals(text, pcd):
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("#"): continue
        m = re.search(r"\b" + re.escape(pcd) + r"\|([^\s|#]+)", s)
        if m: out.append(m.group(1))
    return out

def apply_patch(mirror, pf):
    r = subprocess.run(["patch", "--batch", "-p1", "-d", str(mirror), "-i", str(pf)],
                       capture_output=True, text=True, timeout=60)
    print(f"PATCH {pf.name} exit={r.returncode} out={r.stdout.strip()[:160]!r}")
    return r.returncode == 0

def check_mirror(args, src):
    print("--- mirror part (b) ---")
    for rel in MIRROR_RELS:
        if not (src / rel).is_file(): block(f"pristine input missing {rel}"); return
    for name in PATCHES + ["a71pkg-dwc3-host.patch"]:
        if not (ROOT / "patches" / name).is_file(): block(f"patch missing {name}"); return
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
    mirror = SCRATCH / "mirror"; mirror.mkdir(parents=True)
    pristine = {}
    for rel in MIRROR_RELS:
        dst = mirror / rel; dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src / rel, dst); pristine[rel] = dst.read_text(errors="ignore")
    for name in PATCHES:
        if not apply_patch(mirror, ROOT / "patches" / name):
            block(f"stack apply failed at {name}"); return
    def rd(rel):
        p = mirror / rel
        return p.read_text(errors="ignore") if p.is_file() else ""
    dsc, fdf, dxe, apr, sil = rd(DSC_REL), rd(FDF_REL), rd(DXE_REL), rd(APR_REL), rd(SIL_REL)
    if args.seed:
        d = mirror / DSC_REL; t = d.read_text(errors="ignore")
        t = t.replace("PcdArmArchTimerVirtIntrNum|19", "PcdArmArchTimerVirtIntrNum|27")
        d.write_text(t); dsc = t
        x = mirror / DXE_REL; t2 = x.read_text(errors="ignore")
        t2 = t2.replace("INF MdeModulePkg/Application/UiApp/UiApp.inf",
                        "INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf")
        x.write_text(t2); dxe = t2
        print("SEED applied: Virt 19->27 in tmp a71.dsc; UiApp INF -> DisplayReEnabler INF in tmp DXE.inc")
    # INF delta vs pristine
    check("mirror DXE.inc: UiApp INF present", "INF MdeModulePkg/Application/UiApp/UiApp.inf" in dxe)
    check("mirror DXE.inc: DisplayReEnabler INF absent (DG drop)",
          "INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf" not in dxe)
    check("mirror APRIORI.inc: DisplayReEnabler INF absent + omission comment",
          "DisplayReEnablerDxe.inf" not in apr and "intentionally not packaged" in apr)
    check("mirror APRIORI.inc: UiApp absent (APPLICATION precedent)", "UiApp.inf" not in apr)
    check("mirror a71.dsc: HakiShim component absent, AcpiTables present",
          "a71Pkg/Application/HakiShim/HakiShim.inf" not in dsc and "a71/AcpiTables.inf" in dsc)
    check("mirror a71.fdf: HakiShim INF absent, ACPITABLE RuleOverride present",
          "INF a71Pkg/Application/HakiShim/HakiShim.inf" not in fdf
          and "RuleOverride = ACPITABLE a71/AcpiTables.inf" in fdf)
    check("mirror a71.fdf: AcpiTableDxe+AcpiPlatformDxe present",
          "AcpiTableDxe/AcpiTableDxe.inf" in fdf and "AcpiPlatformDxe/AcpiPlatformDxe.inf" in fdf)
    check("mirror a71.dsc: SecLog+DeviceBootManagerLib a71 overrides removed",
          "SecLogSerialPortLib.inf" not in dsc and "a71Pkg/Library/DeviceBootManagerLib" not in dsc)
    check("mirror SiliciumPkg.dsc.inc: UiApp component present", "MdeModulePkg/Application/UiApp/UiApp.inf" in sil)
    check("mirror RAW.inc identical to pristine", rd(RAW_REL) == pristine[RAW_REL])
    # PCDs
    check("PCD tokens: BootTimeOut|3 + LargeAddressLoad|TRUE cited",
          "PcdPlatformBootTimeOut|3" in dsc and "PcdImageLargeAddressLoad|TRUE" in dsc)
    check("PCD: no active Boot|0 / Large|FALSE overrides",
          not active_vals(dsc, "PcdPlatformBootTimeOut") and not active_vals(dsc, "PcdImageLargeAddressLoad"),
          f"boot={active_vals(dsc, 'PcdPlatformBootTimeOut')} large={active_vals(dsc, 'PcdImageLargeAddressLoad')}")
    check("PCD effective Boot=3 (Silicium inc)", "PcdPlatformBootTimeOut|3" in sil)
    dec = rd(MDE_DEC_REL)
    check("PCD effective Large=TRUE (MdeModulePkg.dec)",
          bool(re.search(r"PcdImageLargeAddressLoad\|TRUE\|", dec)))
    check("PCD Virt=19 Hyp=16 in a71.dsc",
          active_vals(dsc, "PcdArmArchTimerVirtIntrNum") == ["19"]
          and active_vals(dsc, "PcdArmArchTimerHypIntrNum") == ["16"],
          f"virt={active_vals(dsc, 'PcdArmArchTimerVirtIntrNum')} hyp={active_vals(dsc, 'PcdArmArchTimerHypIntrNum')}")
    check("PCD GOP pins kept 4096/1080 (A71-REQUIRED)",
          active_vals(dsc, "PcdVideoHorizontalResolution") == ["4096"]
          and active_vals(dsc, "PcdVideoVerticalResolution") == ["1080"])
    check("PCD DebugPrint leftover kept 0x80000040 (logging-only, expected)",
          active_vals(dsc, "PcdDebugPrintErrorLevel") == ["0x80000040"])
    # DWC3 dry-run + apply on mirrored FD10 copy (after xhci-input in stack)
    dwc = ROOT / "patches/a71pkg-dwc3-host.patch"
    txt = dwc.read_text(errors="ignore")
    check("dwc3 patch: 2 hunks targeting DXE.inc+APRIORI.inc",
          sum(1 for l in txt.splitlines() if l.startswith("@@")) == 2
          and "Include/DXE.inc" in txt and "Include/APRIORI.inc" in txt)
    r = subprocess.run(["patch", "--dry-run", "--batch", "-p1", "-d", str(mirror), "-i", str(dwc)],
                       capture_output=True, text=True, timeout=60)
    print(f"DWC3-DRYRUN exit={r.returncode} out={r.stdout.strip()!r}")
    check("dwc3 dry-run on mirrored FD10 copy rc=0", r.returncode == 0)
    r2 = subprocess.run(["patch", "--batch", "-p1", "-d", str(mirror), "-i", str(dwc)],
                        capture_output=True, text=True, timeout=60)
    print(f"DWC3-APPLY exit={r2.returncode} out={r2.stdout.strip()!r}")
    check("dwc3 apply on mirrored FD10 copy rc=0", r2.returncode == 0)
    if r2.returncode == 0:
        check("dwc3 applied: Xhci pair INF in DXE+APRIORI after UsbfnDwc3Dxe",
              "XhciPciEmulationDxe.inf" in rd(DXE_REL) and "XhciPciEmulationDxe.inf" in rd(APR_REL))

def check_deliverables():
    print("--- deliverables part (c) ---")
    audit = ROOT / "acpi/MUPERFECT2-AUDIT.md"
    ok = audit.is_file() and "FD10-present=81 FD9-present=82 FD9-only=1 FD10-only=0 NEW-DEFECTS=0" in audit.read_text(errors="ignore")
    check("audit canonical line present", ok, str(audit))
    patch = ROOT / "patches/a71pkg-mu-perfect2.patch"
    pt = patch.read_text(errors="ignore") if patch.is_file() else ""
    check("perfect2 patch NEGATIVE zero-hunk", "NEGATIVE" in pt and "@@" not in pt, str(patch))

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mu-src", default="")
    ap.add_argument("--seed", action="store_true", help="flip Virt/GUID token in tmp mirror (must FAIL)")
    ap.add_argument("--keep-workdir", action="store_true")
    args = ap.parse_args()
    src, label = mu_src(args.mu_src)
    print(f"mu-src source: {label} (a71.dsc locatable: {'yes' if (src / DSC_REL).is_file() else 'no'})")
    try:
        check_live_fd()
        check_mirror(args, src)
        check_deliverables()
    finally:
        if not args.keep_workdir and SCRATCH.exists():
            shutil.rmtree(SCRATCH); print(f"cleaned scratch {SCRATCH}")
            parent = SCRATCH.parent
            if parent.is_dir() and not any(parent.iterdir()): parent.rmdir()
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})"); return 1
    if blocked:
        print("RESULT: BLOCKED (no assert failures, input/tool missing)"); return 2
    print("RESULT: PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
