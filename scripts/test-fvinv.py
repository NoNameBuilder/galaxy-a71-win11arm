#!/usr/bin/env python3
"""FD7 firmware-volume inventory audit harness (lane CP, host-only).

Standalone stdlib re-run of the FV inventory in acpi/FVINV-AUDIT.md:
decompress FD7's FVMAIN_COMPACT (LZMA GUIDED section inside the FV_IMAGE
FFS, same method as scripts/test-fd7.py, parser rewritten here), walk the
inner FVMAIN FFS files plus the outer FVMAIN_COMPACT FFS files, and assert
the embedded categorized GUID/name/size sets match the artifact exactly:
42 STOCK-XBL-EXTRACTED, 47 WINDOWS-NEEDED, 5 UNUSED-BLOAT, 0
DARWIN-LEFTOVER (HakiShim/DecompressDxe GUIDs absent, no UI name matches
haki|xnu|darwin|apple), DisplayReEnablerDxe absent (patch would add it).
Then apply-test patches/a71pkg-fv-trim.patch on pristine tmp copies of
a71Pkg/Include/DXE.inc + APRIORI.inc (rc0), assert the added INF name is
present in both patched texts and no Darwin INF name appears (the patch
removes nothing -- NEGATIVE finding, see patch header). --seed flips one
byte of the expected UFSDxe GUID in-memory; the harness must FAIL.

Mu source resolution (--mu-src arg, else env MU_SILICIUM_SRC, else
config/a71.env MU_SILICIUM_SRC, else /home/signalss/a71/uefi) mirrors
scripts/test-fd7.py; source values are never printed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import lzma
import os
import re
import shutil
import struct
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"  # SiliciumPkg/Sec/Sec.inf
FD7_SHA256 = "9080675802a59a5fd880a5a6f95fc2fa71bdf5273235e788bf84e494221b1d54"
FD7_SIZE = 3145728
TYPE_NAMES = {0x01: "RAW", 0x02: "FREEFORM", 0x03: "SECURITY_CORE", 0x04: "PEI_CORE",
              0x05: "DXE_CORE", 0x06: "PEIM", 0x07: "DRIVER",
              0x08: "COMBINED_PEIM_DRIVER", 0x09: "APPLICATION", 0x0A: "SMM",
              0x0B: "FV_IMAGE", 0x0C: "COMBINED_SMM_DXE", 0x0D: "SMM_CORE"}
UI_SECTION, PE32_SECTION, DEPEX_SECTION = 0x15, 0x10, 0x13

# Expected FD7 inner-FV inventory (acpi/FVINV-AUDIT.md appendix, from the
# enum parse + Binaries/a71 INF GUID cross-check). (GUID, UI name) -> FFS size.
STOCK_XBL = {
    ("2D7A83E3-E343-4FFB-9109-631F2EE11694", "ScmDxe"): 49222,
    ("6925FAD3-E243-4B69-AD61-3F978C8ABC60", "TzDxe"): 61508,
    ("90A49AFD-422F-08AE-9611-E788D3804845", "EnvDxe"): 65590,
    ("10E193DF-9966-44E7-B17C-59DD831E20FC", "ChipInfoDxe"): 45152,
    ("F541D663-4A48-40AA-AABF-FF158CCAE34C", "SmemDxe"): 36920,
    ("E43128A8-8692-42B6-8AFA-676158578D18", "ULogDxe"): 77880,
    ("CB29F4D1-7F37-4692-A416-93E82E219711", "NpaDxe"): 77878,
    ("ABA01FF8-2CCB-4E12-8B2E-CD3F4A742993", "CmdDbDxe"): 32826,
    ("CB29F4D1-7F37-4692-A416-93E82E219766", "RpmhDxe"): 65608,
    ("B43C22DB-6333-490C-872D-0A73439059FD", "PdcDxe"): 36918,
    ("8E9BD160-B184-11DF-94E2-0800200C9A66", "DALSYSDxe"): 270412,
    ("4DB5DEA6-5302-4D1A-8A82-677A683B0D29", "ClockDxe"): 278618,
    ("1B52138D-3FA3-4E50-B958-20887353F809", "CPRDxe"): 61510,
    ("9A00771F-36D4-4DD5-8916-C48ED9B16B86", "HALIOMMUDxe"): 45332,
    ("AF9763A2-033B-4109-8E17-56A98D380C92", "HWIODxe"): 32840,
    ("569EA0DE-B557-4043-84CF-01103FE516E5", "GpiDxe"): 86282,
    ("04DE8591-D2B3-4077-BBBE-B12070094EB6", "I2CDxe"): 36986,
    ("2A7B4BEF-80CD-49E1-B473-374BA4D673FC", "SPMIDxe"): 45112,
    ("F10F76DB-42C1-533F-34A8-69BE24653110", "SdccDxe"): 110680,
    ("0D35CD8E-97EA-4F9A-96AF-0F0D89F76567", "UFSDxe"): 114758,
    ("8681CC5A-0DF6-441E-B4B8-E915C538F067", "TLMMDxe"): 36936,
    ("AA2E776D-8C9C-4268-998A-8B0A13BF0501", "Vib"): 32848,
    ("4138022F-06C7-4F79-9C94-7E33B511A4E7", "DisplayDxe"): 323806,
    ("B105211B-BBBD-4ADD-A3B0-D1CF4A52154C", "PlatformInfoDxe"): 32856,
    ("5BD181DB-0487-4F1A-AE73-820E165611B3", "ButtonsDxe"): 41090,
    ("5776232E-082D-4B75-9A0E-FE1D13F7A5D9", "PmicDxe"): 143448,
    ("2E3042F3-2BB9-463F-8866-56D75B7C4AB0", "ChargerExDxe"): 36930,
    ("4BCE7F36-428E-4393-99E3-7E0844404DBA", "QcomChargerDxeLA"): 32842,
    ("11FAED4C-B21F-4D88-8E48-C4C28A1E50DF", "UsbPwrCtrlDxe"): 36932,
    ("5A5CB8CA-9382-4E0C-B383-77FB517CD9EB", "AdcDxe"): 41046,
    ("F09AD92E-485C-9CDB-3E05-3385C38F94CC", "TsensDxe"): 32842,
    ("F09AD92E-4E91-490F-AB99-E69939B840B2", "LimitsDxe"): 49204,
    ("7DB0793A-4402-4BE1-906E-D0FABAD2707E", "DDRInfoDxe"): 41022,
    ("94F8A6A7-DC34-4101-88C1-99179CCEAE83", "UsbfnDwc3Dxe"): 110942,
    ("5AF77F10-90DF-4E7E-8325-A17EC09D5443", "UsbMsdDxe"): 53308,
    ("3299A266-15F0-4346-8318-716336736D3E", "UsbDeviceDxe"): 53314,
    ("CD823A4D-7DEC-4531-AE5D-4134FA4127B8", "UsbConfigDxe"): 65654,
    ("3ADF8DDA-1850-44C5-8C63-BB991849BC6F", "HashDxe"): 57392,
    ("5F0937CD-73F9-445E-B320-BB6FD5D3CBDE", "CipherDxe"): 53300,
    ("B0D3689E-11F8-43C6-8ECE-023A29CEC35B", "RngDxe"): 32814,
    ("1D317734-4083-47C6-83EA-E3A42F2A6BFF", "PILDxe"): 106566,
    ("9C1EB71F-DD6C-4ED5-9F6A-5CC0CA789F16", "ShmBridgeDxe"): 41026,
}
UNUSED_BLOAT = {
    ("EBF342FE-B1D3-4EF8-957C-8048606FF671", "SetupBrowser"): 162438,
    ("CC680C97-94CE-4C09-A377-4BED5E6E9CB9", "UFPLoader"): 75316,
    ("643D4788-63C8-40D2-BD7A-6842E66850D1", "ufpdevicefw"): 443974,
    ("FB14ECD8-9432-48B8-A692-AE4BC19D568B", "MassStorage"): 349752,
    ("1201F964-E3D0-C840-AED1-C46C3391DC43", "MassStorage.bmp"): 251144,
}
WINDOWS_NEEDED = {
    ("FC510EE7-FFDC-11D4-BD41-0080C73C8881", ""): 1164,
    ("D6A2CB7F-6A18-4E2F-B43B-9920A733700A", "DxeCore"): 216112,
    ("80CF7257-87AB-47F9-A3FE-D50B76D89541", "PcdDxe"): 91426,
    ("B8D9777E-D72A-451F-9BDB-BAFB52A68415", "ArmCpuDxe"): 97356,
    ("B601F8C4-43B7-4784-95B1-F4226CB40CEE", "RuntimeDxe"): 75854,
    ("F80697E9-7FD6-4665-8646-88E33EF71DFC", "SecurityStubDxe"): 93272,
    ("F099D67F-71AE-4C36-B2A3-DCEB0EB2B7D8", "WatchdogTimer"): 73316,
    ("42857F0A-13F2-4B21-8A23-53D3F714B840", "CapsuleRuntimeDxe"): 75372,
    ("D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C", "ReportStatusCodeRouterRuntimeDxe"): 61562,
    ("6C2004EF-4E0E-4BE4-B14C-340EB4AA5891", "StatusCodeHandlerRuntimeDxe"): 74880,
    ("CBD2E4D5-7068-4FF5-B462-9822B4AD8D60", "VariableRuntimeDxe"): 117342,
    ("FCABE6A7-7953-4A84-B7EC-D29E89B62E87", "EmbeddedMonotonicCounter"): 72298,
    ("6696936D-3637-467C-87CB-14EA8248948C", "SimpleTextInOutSerial"): 75364,
    ("4B28E4C7-FF36-4E10-93CF-A82159E777C5", "ResetSystemRuntimeDxe"): 77924,
    ("B336F62D-4135-4A55-AE4E-4971BBF0885D", "RealTimeClock"): 73828,
    ("4C6E0267-C77D-410D-8100-1495911A989D", "MetronomeDxe"): 72786,
    ("79E4A61C-ED73-4312-94FE-E3E7563362A9", "PrintDxe"): 77386,
    ("9B680FCE-AD6B-4F3A-B60B-F59899003443", "DevicePathDxe"): 116308,
    ("51CCF399-4FDF-4E55-A45B-E123F84D456A", "ConPlatformDxe"): 84030,
    ("408EDCEC-CF6D-477C-A5A8-B4844E3DE281", "ConSplitterDxe"): 93758,
    ("CCCB0C28-4B24-11D5-9A5A-0090273FC14D", "GraphicsConsoleDxe"): 88134,
    ("348C4D62-BFBD-4882-9ECE-C80BB1C4783B", "HiiDatabase"): 178256,
    ("DE371F7C-DEC4-4D21-ADF1-593ABCC15882", "ArmGicDxe"): 96860,
    ("49EA041E-6752-42CA-B0B1-7344FE2546B7", "ArmTimerDxe"): 73824,
    ("6B38F7B4-AD98-40E9-9093-ACA2B5A253C4", "DiskIoDxe"): 83508,
    ("1FA1F39E-FEFF-4AAE-BD7B-38A070A3B609", "PartitionDxe"): 90170,
    ("961578FE-B6B7-44C3-AF35-6BC705CD2B1F", "Fat"): 107048,
    ("CD3BAFB6-50FB-4FE8-8E4E-AB74D2C1A600", "EnglishDxe"): 73782,
    ("6F2A4C11-9D3B-4E77-B0A5-2D6E8C41F3B7", "A71KeysDxe"): 76366,
    ("240612B7-A063-11D4-9A3A-0090273FC14D", "UsbBusDxe"): 106036,
    ("2D2E62CF-9ECF-43B7-8219-94E7FC713DFE", "UsbKbDxe"): 89650,
    ("9FB4B4A7-42C0-4BCD-8540-9BCC6711F83E", "UsbMassStorageDxe"): 89156,
    ("6D33944A-EC75-4855-A54D-809C75241F6C", "BdsDxe"): 436878,
    ("A1E235DE-E825-4591-9623-C43175811826", "SecParti.cfg"): 4728,
    ("21E9BDD9-6C3F-4F10-84A5-BBEC322741F1", "uefipil.cfg"): 2627,
    ("45FE4B7C-150C-45DA-A021-4BEB2048EC6F", "QcomChargerCfg.cfg"): 12664,
    ("F4C010C0-96F1-4B49-BFDA-E982B807F44E", "RamManagerDxe"): 80468,
    ("F9D88642-0737-49BC-81B5-6889CD57D9EA", "SmbiosDxe"): 84556,
    ("50A15B6F-E3A9-4192-9640-369CB367C4DE", "SmBiosTableDxe"): 80982,
    ("9622E42C-8E38-4A08-9E8F-54F784652F6B", "AcpiTableDxe"): 97362,
    ("CB933912-DF8F-4305-B1F9-7B44FA11395C", "AcpiPlatform"): 72802,
    ("7E374E25-8E01-4FEE-87F2-390C23C606CD", "AcpiTables"): 18254,
    ("B8E62775-BB0A-43F0-A843-5BE8B14F8CCD", "BootGraphicsResourceTableDxe"): 75866,
    ("EEC25BDC-67F2-4D95-B1D5-F81B2039D11D", "BootManagerMenuApp"): 148580,
    ("50670071-478F-4BE7-AD13-8754F379C62F", "MsBootPolicy"): 408124,
    ("7BB28B99-61BB-11D5-9A5D-0090273FC14D", "BootLogo.bmp"): 91138,
    ("1554FBBE-A3E6-7C40-97B3-9DAF603A0250", "NoBootOS.bmp"): 91138,
}
DARWIN_GUIDS = {
    "64478724-56DA-44F8-A2D8-0ADCE48D4F4D",  # HakiShim (pristine a71Pkg)
    "8A71DEC0-3D7E-4A11-9C1E-6F0E2D5B7C41",  # DecompressDxe (a71Pkg, orphan)
}
SISTER_MISSING_GUID = "BB137A47-96F3-4A7B-BFA3-BDBFF9678076"  # DisplayReEnablerDxe
EXPECTED_BLOAT_TOTAL = 1282624
EXPECTED_COUNTS = {"STOCK-XBL-EXTRACTED": 42, "WINDOWS-NEEDED": 47, "UNUSED-BLOAT": 5}
DXE_INC_REL = "Platforms/Samsung/a71Pkg/Include/DXE.inc"
APRIORI_REL = "Platforms/Samsung/a71Pkg/Include/APRIORI.inc"

fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def resolve(p):
    p = Path(p)
    return p if p.is_absolute() else (Path.cwd() / p if (Path.cwd() / p).exists() or not (ROOT / p).exists() else ROOT / p)


def env_from_config(key):
    if os.environ.get(key):
        return os.environ[key]
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text().splitlines():
            s = line.strip()
            if s.startswith(key + "="):
                return s.split("=", 1)[1].strip()
    return ""


def resolve_mu_src(arg):
    """Return (path, source-label). Source value is never printed for env/config."""
    if arg:
        return Path(arg), "--mu-src"
    if os.environ.get("MU_SILICIUM_SRC"):
        return Path(os.environ["MU_SILICIUM_SRC"]), "env MU_SILICIUM_SRC"
    cfg = env_from_config("MU_SILICIUM_SRC")
    if cfg:
        return Path(cfg), "config/a71.env MU_SILICIUM_SRC"
    return Path("/home/signalss/a71/uefi"), "default /home/signalss/a71/uefi"


# ---------------- FV / FFS parsing (own parser, test-fd7 method) ----------------

def fvmain_blob(fd_bytes):
    """Decompressed inner FV (FVMAIN) from FVMAIN_COMPACT's GUIDED LZMA section."""
    reasons, start, needle = [], 0, FV_IMAGE_GUID.bytes_le
    while True:
        i = fd_bytes.find(needle, start)
        if i < 0:
            break
        start = i + 1
        sec = i + 24
        if sec + 24 > len(fd_bytes):
            continue
        size = int.from_bytes(fd_bytes[sec:sec + 3], "little")
        if fd_bytes[sec + 3] != 0x02 or size < 28:
            reasons.append(f"@{i:#x}:guided-section header mismatch")
            continue
        if fd_bytes[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            reasons.append(f"@{i:#x}:not LZMA GUID")
            continue
        data_off, = struct.unpack_from("<H", fd_bytes, sec + 20)
        if data_off < 24 or sec + size > len(fd_bytes):
            reasons.append(f"@{i:#x}:bad DataOffset/size")
            continue
        try:
            out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd_bytes[sec + data_off:sec + size])
        except Exception as e:  # noqa: BLE001
            reasons.append(f"@{i:#x}:lzma: {e}")
            continue
        if out.find(b"_FVH") >= 0:
            return out
        reasons.append(f"@{i:#x}:decompressed blob has no _FVH")
    raise ValueError("LZMA FVMAIN extraction failed: " + ("; ".join(reasons[:3]) or "FV_IMAGE GUID not found"))


def ffs_walk(blob, base):
    """Walk FFS files of the FV whose header starts at `base`. Returns list of
    dicts {off, guid, type, size, name, pe, depex}. Raises ValueError on a
    malformed walk that stops well short of the FV end."""
    sig = blob.find(b"_FVH", base)
    if sig < 0 or sig - 0x28 != base:
        raise ValueError(f"no _FVH at FV base {base:#x}")
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    header_len, = struct.unpack_from("<H", blob, base + 0x30)
    ext_off, = struct.unpack_from("<H", blob, base + 0x34)
    if ext_off:
        ext_abs = base + ext_off
        ext_size, = struct.unpack_from("<I", blob, ext_abs + 16)
        start = (ext_abs + ext_size + 7) & ~7
    else:
        start = (base + header_len + 7) & ~7
    end = base + fvlen
    rows, p, skipped = [], start, 0
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g == b"\xff" * 16 or g == b"\x00" * 16:
            p += 8
            skipped += 1
            continue
        ftype = blob[p + 0x12]
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name, pe, depex = "", 0, 0
        q = p + 24
        while q + 4 <= p + size:
            ssize = int.from_bytes(blob[q:q + 3], "little")
            stype = blob[q + 3]
            if ssize < 4 or q + ssize > p + size:
                break
            if stype == UI_SECTION:
                name = blob[q + 4:q + ssize].decode("utf-16-le", "replace").rstrip("\x00")
            elif stype == PE32_SECTION:
                pe = ssize - 4
            elif stype == DEPEX_SECTION:
                depex = ssize - 4
            q = (q + ssize + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": ftype, "size": size, "name": name, "pe": pe, "depex": depex})
        p = (p + size + 7) & ~7
    return rows, fvlen, start


def check_fvs(args):
    fd_path = resolve(args.fd)
    if not fd_path.is_file():
        block(f"FD missing: {fd_path}")
        return None
    fd_bytes = fd_path.read_bytes()
    print(f"FD: {fd_path}")
    print(f"sha256 {sha256(fd_bytes)}")
    print(f"size {len(fd_bytes)}")
    check("FD size == 3145728 (FD7 identity)", len(fd_bytes) == FD7_SIZE, f"got {len(fd_bytes)}")
    check("FD sha256 == FD7 recorded hash", sha256(fd_bytes) == FD7_SHA256,
          f"got {sha256(fd_bytes)[:16]} want {FD7_SHA256[:16]}")
    # Outer FVMAIN_COMPACT (uncompressed, at FD offset 0).
    try:
        outer, outer_len, outer_start = ffs_walk(fd_bytes, 0)
    except ValueError as e:
        block(f"outer FV walk failed: {e}")
        return None
    print(f"OUTER FVMAIN_COMPACT fvlen={outer_len} ffs_start={outer_start:#x} files={len(outer)}")
    for r in outer:
        print(f"OUTER {r['off']:#08x} {r['guid']} type=0x{r['type']:02x}({TYPE_NAMES.get(r['type'], '?')}) "
              f"size={r['size']} name={r['name']!r}")
    by_guid = {r["guid"]: r for r in outer}
    sec = by_guid.get(SEC_GUID)
    check("outer SEC FFS present (9AFFB503..., type SECURITY_CORE)",
          sec is not None and sec["type"] == 0x03,
          f"got {sec['guid'] if sec else 'absent'} type={sec['type'] if sec else '-'}")
    fvimg = by_guid.get(str(FV_IMAGE_GUID).upper())
    check("outer FV_IMAGE FFS present (9E21FD93..., type FV_IMAGE)",
          fvimg is not None and fvimg["type"] == 0x0B,
          f"got {fvimg['guid'] if fvimg else 'absent'} type={fvimg['type'] if fvimg else '-'}")
    # Inner FVMAIN (LZMA-decompressed FV_IMAGE payload).
    try:
        blob = fvmain_blob(fd_bytes)
    except ValueError as e:
        block(str(e))
        return None
    print(f"method: stdlib-lzma decompress of FVMAIN_COMPACT GUIDED section in FD, FFS walk of inner FV")
    fvh = blob.find(b"_FVH")
    base = fvh - 0x28
    try:
        inner, fvlen, istart = ffs_walk(blob, base)
    except ValueError as e:
        block(f"inner FV walk failed: {e}")
        return None
    print(f"INNER FVMAIN base={base:#x} fvlen={fvlen} ffs_start={istart:#x} files={len(inner)}")
    for r in inner:
        print(f"FFS {r['off']:#08x} {r['guid']} type=0x{r['type']:02x}({TYPE_NAMES.get(r['type'], '?')}) "
              f"size={r['size']:7d} PE={r['pe']:7d} dep={r['depex']:4d} name={r['name']!r}")
    return inner, fvlen


def check_inventory(inner, fvlen, args):
    expected = {}
    for label, mapping in (("STOCK-XBL-EXTRACTED", STOCK_XBL),
                           ("WINDOWS-NEEDED", WINDOWS_NEEDED),
                           ("UNUSED-BLOAT", UNUSED_BLOAT)):
        for key, size in mapping.items():
            expected[key] = (label, size)
    if args.seed:
        # Negative control: flip one byte of the expected UFSDxe GUID.
        bad = dict(expected)
        (g, n), (lab, sz) = next((k, v) for k, v in bad.items() if k[1] == "UFSDxe")
        raw = bytearray(uuid.UUID(g).bytes_le)
        raw[0] ^= 0xFF
        bad[(str(uuid.UUID(bytes_le=bytes(raw))).upper(), n)] = (lab, sz)
        del bad[(g, n)]
        expected = bad
        print("SEED applied: expected UFSDxe GUID first byte flipped in-memory (must FAIL)")
    found = {(r["guid"], r["name"]): r["size"] for r in inner}
    check("inner FFS count == 94", len(inner) == 94, f"got {len(inner)}")
    counts = {}
    for key in found:
        if key in expected:
            counts[expected[key][0]] = counts.get(expected[key][0], 0) + 1
    for label, want in EXPECTED_COUNTS.items():
        check(f"category count {label} == {want}", counts.get(label, 0) == want,
              f"got {counts.get(label, 0)}")
    check("found (GUID,name) set == expected categorized set",
          set(found) == set(expected),
          f"missing={sorted(set(expected) - set(found))[:4]} extra={sorted(set(found) - set(expected))[:4]}")
    size_bad = [(k, found[k], expected[k][1]) for k in found if k in expected and found[k] != expected[k][1]]
    check("every FFS size matches expected FD7 size", not size_bad,
          f"mismatches={size_bad[:4]}" if size_bad else "94/94 exact")
    for label, mapping in (("STOCK-XBL-EXTRACTED", STOCK_XBL),
                           ("WINDOWS-NEEDED", WINDOWS_NEEDED),
                           ("UNUSED-BLOAT", UNUSED_BLOAT)):
        sub = sum(found.get(k, 0) for k in mapping)
        want = sum(mapping.values())
        print(f"CATEGORY {label} count={len(mapping)} ffs_bytes={sub} (expected {want})")
        check(f"{label} byte total matches audit total", sub == want, f"got {sub} want {want}")
    bloat_got = sum(found.get(k, 0) for k in UNUSED_BLOAT)
    check("UNUSED-BLOAT total == 1282624", bloat_got == EXPECTED_BLOAT_TOTAL, f"got {bloat_got}")
    total = sum(r["size"] for r in inner)
    print(f"TOTAL inner FFS bytes={total} of FVMAIN fvlen={fvlen} "
          f"(headers/alignment remainder={fvlen - total})")
    check("inner FFS byte total within 16K of FV length", 0 <= fvlen - total <= 16384,
          f"remainder={fvlen - total}")
    found_guids = {r["guid"] for r in inner}
    for g in sorted(DARWIN_GUIDS):
        check(f"DARWIN-LEFTOVER absent by GUID {g}", g not in found_guids)
    check("sister-missing DisplayReEnablerDxe absent in FD7 FV (patch adds it)",
          SISTER_MISSING_GUID not in found_guids)
    kw = re.compile(r"haki|xnu|darwin|apple", re.I)
    hits = [r["name"] for r in inner if kw.search(r["name"])]
    check("no FFS UI name matches haki|xnu|darwin|apple", not hits, f"hits={hits}")
    type_counts = {}
    for r in inner:
        type_counts[r["type"]] = type_counts.get(r["type"], 0) + 1
    print(f"TYPE-COUNTS { {hex(k): v for k, v in sorted(type_counts.items())} }")
    check("no PEIM/PEI_CORE/SMM FFS in inner FV (SEC/PrePi -> DXE direct)",
          not ({0x04, 0x06, 0x0A, 0x0C, 0x0D} & set(type_counts)),
          f"types={sorted(hex(t) for t in type_counts)}")


def check_patch(args, mu_src):
    print("--- trim patch apply-test (tmp copies, pristine DXE.inc/APRIORI.inc) ---")
    patch_path = resolve(args.patch)
    if not patch_path.is_file():
        block(f"trim patch missing: {patch_path}")
        return
    work = Path(args.patch_workdir)
    if not work.is_absolute():
        work = ROOT / work
    allowed = (ROOT / "tmp/phase-fvinv").resolve()
    try:
        inside = work.resolve().is_relative_to(allowed)
    except AttributeError:  # pragma: no cover - py<3.9 fallback
        inside = str(work.resolve()).startswith(str(allowed))
    if not inside:
        block(f"unsafe patch workdir (must be under tmp/phase-fvinv/): {work}")
        return
    if work.exists():
        shutil.rmtree(work)
    for rel in (DXE_INC_REL, APRIORI_REL):
        src = mu_src / rel
        if not src.is_file():
            block(f"pristine {rel} not locatable under MU source")
            return
        dst = work / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    r = subprocess.run(["patch", "--batch", "-p1", "-d", str(work), "-i", str(patch_path)],
                       capture_output=True, text=True, timeout=60)
    print(f"PATCH-STEP {patch_path.name} exit={r.returncode} out={r.stdout.strip()!r} err={r.stderr.strip()!r}")
    check("trim patch applies rc0 on pristine tmp copies", r.returncode == 0)
    if r.returncode != 0:
        block("patch apply failed; parsed-text asserts skipped")
        return
    for rel in (DXE_INC_REL, APRIORI_REL):
        text = (work / rel).read_text(errors="ignore")
        check(f"patched {Path(rel).name} contains DisplayReEnablerDxe INF",
              "INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf" in text)
        check(f"patched {Path(rel).name} has no HakiShim/DecompressDxe INF (Darwin gone)",
              "HakiShim" not in text and "DecompressDxe" not in text)
    patch_text = patch_path.read_text(errors="ignore")
    patch_lines = patch_text.splitlines()
    body = patch_lines[next((i for i, ln in enumerate(patch_lines) if ln.startswith("--- ")), 0):]
    removed = [ln[1:] for ln in body if ln.startswith("-") and not ln.startswith("---")]
    check("patch removes no INF lines (NEGATIVE: zero Darwin removals)",
          not any("INF " in ln for ln in removed), f"removed-INF={removed}")
    check("patch adds DisplayReEnablerDxe INF x2 (DXE.inc + APRIORI.inc)",
          patch_text.count("+  INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf") == 2,
          f"count={patch_text.count('+  INF QcomPkg/Drivers/DisplayReEnablerDxe/DisplayReEnablerDxe.inf')}")
    shutil.rmtree(work)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows7.fd"))
    ap.add_argument("--mu-src", default="", help="Mu source tree (default: env MU_SILICIUM_SRC, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--patch", default=str(ROOT / "patches/a71pkg-fv-trim.patch"))
    ap.add_argument("--patch-workdir", default=str(ROOT / "tmp/phase-fvinv/harness-patchtest"))
    ap.add_argument("--seed", action="store_true", help="flip expected UFSDxe GUID byte (must FAIL)")
    ap.add_argument("--skip-patch", action="store_true", help="skip trim patch apply-test")
    args = ap.parse_args()
    if os.environ.get("FVINV_SEED") == "1":
        args.seed = True
    mu_src, mu_label = resolve_mu_src(args.mu_src)
    locatable = (mu_src / DXE_INC_REL).is_file()
    print(f"mu-src source: {mu_label} (locatable: {'yes' if locatable else 'no'})")
    print("--- FD7 FV inventory ---")
    res = check_fvs(args)
    if res is not None:
        inner, fvlen = res
        check_inventory(inner, fvlen, args)
    if not args.skip_patch:
        if locatable:
            check_patch(args, mu_src)
        else:
            block("MU source not locatable; patch apply-test skipped (see mu-src source line)")
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED (no assert failures, but an input/parse stage blocked)")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
