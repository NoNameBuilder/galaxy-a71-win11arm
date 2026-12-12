#!/usr/bin/env python3
"""BDSWIN harness (stdlib only, host-only).

Snapshot-first: copies the listed Mu/Silicium/a71 sources from the live
tree (/home/signalss/a71/uefi, override $BDSWIN_UEFI) into
tmp/phase-bdswin/src/ read-only style, runs source-token asserts against
the snapshot, then deletes the snapshot (self-clean, even on FAIL).

Asserts:
- PlatformBootManagerLib flow: BootManager.c registers MsBootOptionsLib
  FV options in BeforeConsole; AfterConsole does NO enumeration/refresh.
- MsBootOptionsLib.c registers Internal/USB via gMsBootPolicyFileGuid
  (SSD/USB params), no BOOTAA64/bootmgfw file-path tokens in the file.
- DeviceBootManagerLib.c (a71Pkg) HakiShim prepend logic + a71.dsc
  mapping + Timeout|0; SiliciumPkg.dsc.inc EmuNv TRUE, Recovery FALSE,
  BootManagerInBootOrder FALSE, BootManagerMenuFile GUID bytes, lib maps.
- BdsEntry.c: no RefreshAllBootOption call; dump/UnableToBoot tokens;
  commented-out default-boot (TCBZ2523).
- BmBoot.c: BmEnumerateBootOptions + LogicalPartition skip + media
  expansion via EFI_REMOVABLE_MEDIA_FILE_NAME; UefiSpec.h AARCH64 path.
- RefreshAll callers present only in UiApp FrontPage + BootManagerMenuApp.
- MsBootPolicy (PcBdsPkg): mSddBootSequence={MsBootHDD,Done}, HDD ->
  SelectAndBootDevice(SimpleFileSystem, FilterNoUSB).
- SecureBootHandler.h bootmgfw define (SiPolicy check only).
- Variable emu mode: VariableNonVolatile InitEmu + AllocateRuntimePool;
  VariableDxe emu branch; HakiShim payload path != Windows loader.
- FD11 FV (out/SILICIUM_UEFI-windows11.fd): size/sha, _FVH, 97 FFS,
  needed-module GUID/name presence, HakiShim ABSENT, per-module PE32
  UTF16 BOOTAA64/bootmgfw counts, APRIORI presence of needed DXE drivers.

Seed: --seed (or BDSWIN_SEED=1) flips the BOOTAA64 token ->
BOOTXX64 in the tmp snapshot copy of UefiSpec.h only; the AARCH64
path assert must FAIL (exit 1, SEED-DETECTED).

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (src tree or FD missing).
"""
import argparse
import hashlib
import lzma
import os
import shutil
import struct
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UEFI_SRC = Path(os.environ.get("BDSWIN_UEFI", "/home/signalss/a71/uefi"))
SCRATCH = ROOT / "tmp/phase-bdswin"
SNAP = SCRATCH / "src"
FD_PATH = ROOT / "out/SILICIUM_UEFI-windows11.fd"

FD11_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
FD11_SIZE = 3145728
INNER_N = 97
INNER_FVLEN = 9232384
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
APRIORI_GUID = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
HAKISHIM_GUID = "64478724-56DA-44F8-A2D8-0ADCE48D4F4D"

# (name, guid, ffs_type) needed in FV
NEEDED = [
    ("UFSDxe", "0D35CD8E-97EA-4F9A-96AF-0F0D89F76567", 0x07),
    ("PartitionDxe", "1FA1F39E-FEFF-4AAE-BD7B-38A070A3B609", 0x07),
    ("DiskIoDxe", "6B38F7B4-AD98-40E9-9093-ACA2B5A253C4", 0x07),
    ("Fat", "961578FE-B6B7-44C3-AF35-6BC705CD2B1F", 0x07),
    ("BdsDxe", "6D33944A-EC75-4855-A54D-809C75241F6C", 0x07),
    ("VariableRuntimeDxe", "CBD2E4D5-7068-4FF5-B462-9822B4AD8D60", 0x07),
    ("UiApp", "462CAA21-7614-4503-836E-8AB6F4662331", 0x09),
    ("BootManagerMenuApp", "EEC25BDC-67F2-4D95-B1D5-F81B2039D11D", 0x09),
    ("MsBootPolicy", "50670071-478F-4BE7-AD13-8754F379C62F", 0x09),
    ("UFPLoader", "CC680C97-94CE-4C09-A377-4BED5E6E9CB9", 0x09),
    ("MassStorage", "FB14ECD8-9432-48B8-A692-AE4BC19D568B", 0x09),
]
APRIORI_NEEDED = ["DiskIoDxe", "PartitionDxe", "UFSDxe", "Fat",
                  "VariableRuntimeDxe", "BdsDxe"]

SNAP_FILES = [
    "Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/BootManager.c",
    "Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/KeyCallback.c",
    "Silicon/Silicium/SiliciumPkg/Library/MsBootOptionsLib/MsBootOptionsLib.c",
    "Silicon/Silicium/SiliciumPkg/Library/MsBootPolicyLib/MsBootPolicy.c",
    "Silicon/Silicium/SiliciumPkg/Library/SecureBootHandlerLib/SecureBootHandler.h",
    "Silicon/Silicium/SiliciumPkg/Library/SecureBootHandlerLib/SecureBootHandler.c",
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc",
    "Silicon/Silicium/SiliciumNullPkg/Library/PlatformBootOptionsLibNull/PlatformBootOptionsNull.c",
    "Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.c",
    "Platforms/Samsung/a71Pkg/a71.dsc",
    "Platforms/Samsung/a71Pkg/Application/HakiShim/HakiShim.c",
    "Mu_Basecore/MdeModulePkg/Universal/BdsDxe/BdsEntry.c",
    "Mu_Basecore/MdeModulePkg/Library/UefiBootManagerLib/BmBoot.c",
    "Mu_Basecore/MdeModulePkg/Library/UefiBootManagerLib/BmLoadOption.c",
    "Mu_Basecore/MdePkg/Include/Uefi/UefiSpec.h",
    "Mu_Basecore/MdeModulePkg/Application/UiApp/FrontPage.c",
    "Mu_Basecore/MdeModulePkg/Application/BootManagerMenuApp/BootManagerMenu.c",
    "Mu_Basecore/MdeModulePkg/Universal/Variable/RuntimeDxe/VariableNonVolatile.c",
    "Mu_Basecore/MdeModulePkg/Universal/Variable/RuntimeDxe/VariableDxe.c",
    "Common/Mu/PcBdsPkg/MsBootPolicy/MsBootPolicy.c",
]

fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}")


def a8(x):
    return (x + 7) & ~7


def make_snapshot():
    if not UEFI_SRC.is_dir():
        block(f"UEFI source tree missing: {UEFI_SRC}")
        return False
    for rel in SNAP_FILES:
        src = UEFI_SRC / rel
        if not src.is_file():
            block(f"snapshot source missing: {src}")
            return False
    SNAP.mkdir(parents=True, exist_ok=True)
    for rel in SNAP_FILES:
        dst = SNAP / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(UEFI_SRC / rel, dst)
    print(f"SNAPSHOT inert copies -> {SNAP} ({len(SNAP_FILES)} files, live tree untouched)")
    return True


def cleanup_snapshot():
    if SNAP.exists():
        shutil.rmtree(SNAP, ignore_errors=True)
    # rmdir scratch parent if empty (leave foreign content alone)
    try:
        SCRATCH.rmdir()
    except OSError:
        pass


def snap(rel):
    p = SNAP / rel
    return p.read_text(errors="replace") if p.is_file() else ""


def has(rel, token):
    return token in snap(rel)


def func_slice(text, start_tok, end_tok):
    i = text.find(start_tok)
    if i < 0:
        return ""
    j = text.find(end_tok, i + len(start_tok))
    return text[i:j] if j > 0 else text[i:]


# ---------------------------------------------------------------- FD parse
def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            raise ValueError("FV_IMAGE GUID not found")
        start = i + 1
        sec = i + 24
        size = int.from_bytes(fd[sec:sec + 3], "little")
        if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])


def walk_ffs(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        p = (ea + esz + 7) & ~7
    else:
        p = a8(base + hlen)
    rows, end = [], base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name, pe, raws = "", b"", []
        q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            pay = blob[q + 4:q + ss]
            if st == 0x15:
                name = pay.decode("utf-16-le", "replace").rstrip("\x00")
            elif st == 0x10:
                pe = pay
            elif st == 0x19:
                raws.append(pay)
            q = (q + ss + 3) & ~3
        rows.append({"idx": len(rows), "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": blob[p + 0x12], "size": size, "name": name,
                     "pe": pe, "raws": raws})
        p = a8(p + size)
    return rows, fvlen


def fv_checks():
    if not FD_PATH.is_file():
        block(f"FD missing: {FD_PATH}")
        return
    fd = FD_PATH.read_bytes()
    check("FD11 size == 3145728", len(fd) == FD11_SIZE, f"got {len(fd)}")
    check("FD11 sha256 == recorded b6444567", hashlib.sha256(fd).hexdigest() == FD11_SHA,
          hashlib.sha256(fd).hexdigest()[:16])
    try:
        blob = decompress_inner(fd)
    except Exception as e:
        block(f"FD LZMA extract failed: {e}")
        return
    check("inner FV _FVH intact", blob[8 + 0x28:8 + 0x2C] == b"_FVH")
    try:
        rows, fvlen = walk_ffs(blob, 8)
    except Exception as e:
        block(f"FV walk failed: {e}")
        return
    check("inner FFS count == 97", len(rows) == INNER_N, f"got {len(rows)}")
    check("inner FvLength == 9232384", fvlen == INNER_FVLEN, f"got {fvlen}")
    by_name = {r["name"]: r for r in rows if r["name"]}
    by_guid = {r["guid"]: r for r in rows}
    for nm, guid, typ in NEEDED:
        r = by_name.get(nm)
        check(f"FV {nm} present guid+type", r is not None and r["guid"] == guid and r["type"] == typ,
              f"got {r['guid'] if r else None} type={r['type']:#x}" if r else "absent")
    check("FV HakiShim GUID absent", HAKISHIM_GUID not in by_guid)
    check("FV HakiShim name absent", "HakiShim" not in by_name)
    check("FV blob no HakiOS/HakiShim utf16",
          blob.count("HakiOS".encode("utf-16-le")) == 0 and blob.count("HakiShim".encode("utf-16-le")) == 0)
    boot64 = r"\EFI\BOOT\BOOTAA64.EFI".encode("utf-16-le")
    bootmgfw = r"\EFI\Microsoft\Boot\bootmgfw.efi".encode("utf-16-le")
    for nm, exp64, expmgfw in (("BdsDxe", 1, 1), ("MsBootPolicy", 1, 0),
                               ("BootManagerMenuApp", 1, 0), ("UiApp", 0, 0)):
        r = by_name.get(nm)
        if r is None:
            check(f"PE32 {nm} utf16 counts", False, "module absent")
            continue
        check(f"PE32 {nm} BOOTAA64 utf16 == {exp64}", r["pe"].count(boot64) == exp64,
              f"got {r['pe'].count(boot64)}")
        check(f"PE32 {nm} bootmgfw utf16 == {expmgfw}", r["pe"].count(bootmgfw) == expmgfw,
              f"got {r['pe'].count(bootmgfw)}")
    vr = by_name.get("VariableRuntimeDxe")
    check("PE32 VariableRuntimeDxe emu string present",
          vr is not None and vr["pe"].count(b"emulated non-volatile") >= 1,
          f"got {vr['pe'].count(b'emulated non-volatile') if vr else None}")
    # APRIORI payload GUID order
    ap = []
    if rows and rows[0]["guid"] == APRIORI_GUID:
        raw = rows[0]["raws"][0] if rows[0]["raws"] else b""
        ap = [str(uuid.UUID(bytes_le=raw[k:k + 16])).upper() for k in range(0, len(raw) - 15, 16)]
    check("APRIORI payload == 73 GUIDs", len(ap) == 73, f"got {len(ap)}")
    name_of = {r["guid"]: r["name"] for r in rows}
    ap_names = [name_of.get(g, "?") for g in ap]
    for nm in APRIORI_NEEDED:
        check(f"APRIORI contains {nm}", nm in ap_names)
    if "PartitionDxe" in ap_names and "BdsDxe" in ap_names:
        check("APRIORI PartitionDxe before BdsDxe",
              ap_names.index("PartitionDxe") < ap_names.index("BdsDxe"))


def source_checks():
    bm = "Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/BootManager.c"
    msb = "Silicon/Silicium/SiliciumPkg/Library/MsBootOptionsLib/MsBootOptionsLib.c"
    dev = "Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.c"
    inc = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
    a71dsc = "Platforms/Samsung/a71Pkg/a71.dsc"
    bds = "Mu_Basecore/MdeModulePkg/Universal/BdsDxe/BdsEntry.c"
    bmboot = "Mu_Basecore/MdeModulePkg/Library/UefiBootManagerLib/BmBoot.c"
    bmload = "Mu_Basecore/MdeModulePkg/Library/UefiBootManagerLib/BmLoadOption.c"
    spec = "Mu_Basecore/MdePkg/Include/Uefi/UefiSpec.h"
    front = "Mu_Basecore/MdeModulePkg/Application/UiApp/FrontPage.c"
    menuapp = "Mu_Basecore/MdeModulePkg/Application/BootManagerMenuApp/BootManagerMenu.c"
    policy = "Common/Mu/PcBdsPkg/MsBootPolicy/MsBootPolicy.c"
    sbh = "Silicon/Silicium/SiliciumPkg/Library/SecureBootHandlerLib/SecureBootHandler.h"
    sbc = "Silicon/Silicium/SiliciumPkg/Library/SecureBootHandlerLib/SecureBootHandler.c"
    vnv = "Mu_Basecore/MdeModulePkg/Universal/Variable/RuntimeDxe/VariableNonVolatile.c"
    vdxe = "Mu_Basecore/MdeModulePkg/Universal/Variable/RuntimeDxe/VariableDxe.c"
    haki = "Platforms/Samsung/a71Pkg/Application/HakiShim/HakiShim.c"
    nullopts = "Silicon/Silicium/SiliciumNullPkg/Library/PlatformBootOptionsLibNull/PlatformBootOptionsNull.c"
    keycb = "Silicon/Silicium/SiliciumPkg/Library/BootManagerLib/KeyCallback.c"
    mplib = "Silicon/Silicium/SiliciumPkg/Library/MsBootPolicyLib/MsBootPolicy.c"

    t = snap(bm)
    check("BootManager BeforeConsole registers Ms options",
          "MsBootOptionsLibRegisterDefaultBootOptions ();" in t)
    check("BootManager BeforeConsole then DeviceBootManager",
          t.find("MsBootOptionsLibRegisterDefaultBootOptions ();") >= 0
          and t.find("MsBootOptionsLibRegisterDefaultBootOptions ();") < t.find("DeviceBootManagerBeforeConsole (NULL, NULL);"))
    after = func_slice(t, "PlatformBootManagerAfterConsole ()", "PlatformBootManagerOnDemandConInConnect")
    check("AfterConsole slice found (no enumeration)", after != "")
    check("AfterConsole has no RefreshAllBootOption", "RefreshAllBootOption" not in after)
    check("AfterConsole has no BOOTAA64/bootmgfw", "BOOTAA64" not in after and "bootmgfw" not in after)
    check("PriorityBoot EnterBootManager -> BootManagerMenu",
          "BootManagerFlag = EnterBootManager ();" in t and "MsBootOptionsLibGetBootManagerMenu" in t)
    check("UnableToBoot shutdown path tokens",
          'Print (L"No Operating System Found!' in t and "EfiResetShutdown" in t and "CpuDeadLoop ();" in t)
    check("Platform BdsEntry SetupSecureBoot", "SetupSecureBoot ();" in t)
    check("KeyCallback mEnterBootManager/EnterBootManager()",
          "mEnterBootManager = TRUE" in snap(keycb) and "EnterBootManager ()" in snap(keycb))

    t = snap(msb)
    check("MsBootOptions Internal Storage SSD registration",
          'L"Internal Storage"' in t and '(UINT8 *)"SSD"' in t)
    check("MsBootOptions USB Storage registration",
          'L"USB Storage"' in t and '(UINT8 *)"USB"' in t)
    check("MsBootOptions no BOOTAA64/bootmgfw file tokens",
          "BOOTAA64" not in t and "bootmgfw" not in t)
    check("MsBootOptions GetDefaultBootApp EFI_UNSUPPORTED",
          "MsBootOptionsLibGetDefaultBootApp" in t and "return EFI_UNSUPPORTED;" in t)
    check("MsBootOptions CreateFvBootOption ReadSection PE32",
          "EFI_SECTION_PE32" in t and "ReadSection" in t)

    t = snap(dev)
    check("DeviceBootManager HakiOS description", 'L"HakiOS"' in t)
    check("DeviceBootManager FV-not-found DEBUG", "not found in any FV" in t)
    check("DeviceBootManager BootOrder prepend", "NewOrder[0] = Number;" in t)
    check("DeviceBootManager NV attributes", "EFI_VARIABLE_NON_VOLATILE | EFI_VARIABLE_BOOTSERVICE_ACCESS | EFI_VARIABLE_RUNTIME_ACCESS" in t)

    check("a71.dsc DeviceBootManagerLib mapping",
          "DeviceBootManagerLib|a71Pkg/Library/DeviceBootManagerLib/DeviceBootManagerLib.inf" in snap(a71dsc))
    check("a71.dsc PcdPlatformBootTimeOut|0",
          "PcdPlatformBootTimeOut|0" in snap(a71dsc))
    t = snap(inc)
    check("dsc.inc PcdEmuVariableNvModeEnable|TRUE", "PcdEmuVariableNvModeEnable|TRUE" in t)
    check("dsc.inc PcdPlatformRecoverySupport|FALSE", "PcdPlatformRecoverySupport|FALSE" in t)
    check("dsc.inc PcdBootManagerInBootOrder|FALSE", "PcdBootManagerInBootOrder|FALSE" in t)
    check("dsc.inc PcdBootManagerMenuFile EEC25BDC bytes",
          "0xDC, 0x5B, 0xC2, 0xEE" in t)
    check("dsc.inc PlatformBootManagerLib -> Silicium BootManagerLib",
          "PlatformBootManagerLib|SiliciumPkg/Library/BootManagerLib/BootManagerLib.inf" in t)
    check("dsc.inc MsBootOptionsLib -> Silicium",
          "MsBootOptionsLib|SiliciumPkg/Library/MsBootOptionsLib/MsBootOptionsLib.inf" in t)
    check("dsc.inc MsBootPolicyLib -> Silicium stub lib",
          "MsBootPolicyLib|SiliciumPkg/Library/MsBootPolicyLib/MsBootPolicyLib.inf" in t)
    check("PlatformBootOptionsNull count 0",
          "*BootOptionCount = 0" in snap(nullopts))
    check("Silicium MsBootPolicyLib GetBootSequence unsupported",
          "MsBootPolicyLibGetBootSequence" in snap(mplib) and "EFI_UNSUPPORTED" in snap(mplib))

    t = snap(bds)
    check("BdsEntry [Bds] Entry token", '"[Bds] Entry...\\n"' in t)
    check("BdsEntry calls BeforeConsole/AfterConsole",
          "PlatformBootManagerBeforeConsole ();" in t and "PlatformBootManagerAfterConsole ();" in t)
    check("BdsEntry dump tokens",
          "Begin Load Options Dumping" in t and "End Load Options Dumping" in t)
    check("BdsEntry Unable to boot token", '"[Bds] Unable to boot!\\n"' in t)
    check("BdsEntry TCBZ2523 default-boot disabled comment", "TCBZ2523" in t)
    check("BdsEntry NO RefreshAllBootOption (normal path)", "RefreshAllBootOption" not in t)
    check("BdsEntry PriorityBoot before BootBootOptions loop",
          "PlatformBootManagerPriorityBoot (&BootNext);" in t and "BootBootOptions (LoadOptions" in t)
    check("BdsEntry success->BootManagerMenu in BootBootOptions",
          "EfiBootManagerBoot (BootManagerMenu);" in t)

    t = snap(bmboot)
    check("BmBoot BmEnumerateBootOptions def", "BmEnumerateBootOptions (" in t)
    check("BmBoot skips logical partitions", "Media->LogicalPartition" in t)
    check("BmBoot media expansion BOOTAA64 macro sites >=2",
          t.count("FileDevicePath (Handle, EFI_REMOVABLE_MEDIA_FILE_NAME)") >= 1
          and t.count("EFI_REMOVABLE_MEDIA_FILE_NAME") >= 2)
    check("BmBoot RefreshAllBootOption def", "EfiBootManagerRefreshAllBootOption" in t)
    check("BmBoot Refresh adds new options to NV", "Add new EFI boot options to NV" in t)
    t2 = snap(bmload)
    check("BmLoadOption GetLoadOptions OptionOrder NULL guard",
          "EfiBootManagerGetLoadOptions (" in t2 and "if (OptionOrder == NULL)" in t2)
    check("BmLoadOption AddLoadOptionVariable + free number",
          "EfiBootManagerAddLoadOptionVariable (" in t2 and "BmGetFreeOptionNumber" in t2)

    check("UefiSpec AARCH64 BOOTAA64 define (SEED TARGET)",
          'EFI_REMOVABLE_MEDIA_FILE_NAME_AARCH64      L"\\\\EFI\\\\BOOT\\\\BOOTAA64.EFI"' in snap(spec)
          or r'EFI_REMOVABLE_MEDIA_FILE_NAME_AARCH64      L"\EFI\BOOT\BOOTAA64.EFI"' in snap(spec))
    check("UiApp FrontPage RefreshAll caller", "EfiBootManagerRefreshAllBootOption ();" in snap(front))
    check("BootManagerMenuApp RefreshAll caller", "EfiBootManagerRefreshAllBootOption ();" in snap(menuapp))

    t = snap(policy)
    check("MsBootPolicy mSddBootSequence MsBootHDD+Done",
          "mSddBootSequence" in t and "MsBootHDD" in t)
    check("MsBootPolicy HDD -> SelectAndBootDevice SFS FilterNoUSB",
          "SelectAndBootDevice (&gEfiSimpleFileSystemProtocolGuid, FilterNoUSB)" in t)
    check("MsBootPolicy Selecting device DEBUG", "Selecting device" in t)
    check("MsBootPolicy no bootmgfw token", "bootmgfw" not in t.lower())

    check("SecureBootHandler.h bootmgfw path define",
          r'#define EFI_BOOTMGFW_FILE_PATH L"\\EFI\\Microsoft\\Boot\\bootmgfw.efi"' in snap(sbh))
    check("SecureBootHandler.c opens bootmgfw (SiPolicy check)",
          "EFI_BOOTMGFW_FILE_PATH" in snap(sbc) and "ProcessFileSystem" in snap(sbc))

    t = snap(vnv)
    check("VariableNonVolatile InitEmu def", "InitEmuNonVolatileVariableStore" in t)
    check("VariableNonVolatile AllocateRuntimePool store", "AllocateRuntimePool (VariableStoreLength)" in t)
    check("VariableNonVolatile emulated-mode DEBUG", "emulated non-volatile variable mode" in t)
    check("VariableDxe emu branch skips FTW notify",
          "if (!PcdGetBool (PcdEmuVariableNvModeEnable))" in snap(vdxe)
          and "Emulated non-volatile variable mode does not depend on FVB and FTW" in snap(vdxe))
    check("HakiShim payload path is HakiOS payload, not Windows",
          r'HAKIOS_PAYLOAD_PATH  L"\\EFI\\HakiOS\\haki.payload"' in snap(haki))


def apply_seed():
    p = SNAP / "Mu_Basecore/MdePkg/Include/Uefi/UefiSpec.h"
    txt = p.read_text(errors="replace")
    old = r'L"\\EFI\\BOOT\\BOOTAA64.EFI"'
    n = txt.count(old)
    if n == 0:
        block("seed target BOOTAA64 token not found in snapshot")
        return False
    p.write_text(txt.replace(old, r'L"\\EFI\\BOOT\\BOOTXX64.EFI"', 1))
    print(f"SEED applied: flipped 1x BOOTAA64 -> BOOTXX64 in tmp snapshot {p} (of {n} hits)")
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true",
                    help="flip BOOTAA64 token in tmp snapshot copy, must FAIL exit 1")
    args = ap.parse_args()
    seed = args.seed or os.environ.get("BDSWIN_SEED") == "1"
    ok_snap = False
    try:
        ok_snap = make_snapshot()
        if not ok_snap:
            print("RESULT: BLOCKED (snapshot failed)")
            return 2
        if seed and not apply_seed():
            print("RESULT: BLOCKED (seed failed)")
            return 2
        print(f"UEFI src: {UEFI_SRC}")
        print(f"FD: {FD_PATH}")
        source_checks()
        fv_checks()
    finally:
        cleanup_snapshot()
    check("scratch tmp/phase-bdswin cleaned by harness", not SNAP.exists())
    if seed and fails:
        print(f"SEED-DETECTED: seeded checks FAIL as required ({len(fails)} failed: {', '.join(fails)})")
        print("RESULT: FAIL (seed, expected)")
        return 1
    if blocked and not fails:
        print("RESULT: BLOCKED")
        return 2
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
