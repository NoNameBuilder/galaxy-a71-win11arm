#!/usr/bin/env python3
"""IMGATTR lane harness: SetUefiImageMemoryAttributes failure path (FD10).

Stdlib only, host-only. Exit 0 PASS, 1 FAIL.

Live-source tokens (Basecore snapshot feed, embedded fallback labelled per
file when absent): MemoryProtection.c SetUefiImageMemoryAttributes def +
its 3 ASSERT_EFI_ERROR sites (GetDescriptor :279, SetCapabilities :317,
SetAttributes :339, direct gCpu zero-attr :357), SetUefiImageProtection-
Attributes RO/XP splits, GetMemoryProtectionSectionAlignment required
values, ProtectUefiImage DO_NOT_PROTECT/Clear branch + gCpu guard +
aligned-fallback, CpuArch notify gates; Image.c ProtectUefiImage calls
(:279 DxeCore, :1501 per-load) + loader "Loading driver at" DEBUG +
SectionAlignment align-up; Dispatcher.c "Loading driver %g" + CoreLoadImage/
CoreStartImage; MemoryProtectionSupport.c ClearAccess NOT_READY guard +
InitializePageAttributes apply loop + CreateNonProtected (no SA gate);
ImagePropertiesRecordLib RequiredAlignment EFI_ABORTED gate + CodeSegmentSize/
ImageSize ALIGN; Gcd.c CoreConvertSpace failure codes; CpuMmuCommon
CpuSetMemoryAttributes alignment reject; ArmMmuLibCore UpdateRegionMapping
alignment reject + AllocatePages(1) OOR; DxeMemoryProtectionHobLib ZeroMem;
AArch64 ProcessorBind runtime granularity both branches; Silicium DSC
/ALIGN linker flags + deprecated-4K macro.

FD10 binary side (out/SILICIUM_UEFI-windows10.fd, fallback windows11,
else embedded facts labelled FALLBACK): DxeCore PE32 failure-format strings
exactly once at recorded offsets (failed-on :339 format @0x1fb08, caps
format, page-table format, assert expr, loader/dispatcher predecessor
formats); PE headers DxeCore + AP1-AP8 (SA, BaseOfCode, SizeOfImage,
subsystem, section/code VA alignment live-computed; SA required-alignment
simulation (SA & (req-1))==0 for req=0x1000 compiled and req=0x10000
header-default).

Seed: --seed copies MemoryProtection.c to tmp/phase-imgattr/seed/, flips
alignment constant "SectionAlignment = EFI_PAGE_SIZE;" -> "= 0x800;"
(both sites) -> required-alignment token checks FAIL exit 1.
--mp-c PATH overrides the MemoryProtection.c source read.
"""
import argparse, lzma, re, struct, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
MP = FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtection.c"
MPS = FEED / "MdeModulePkg/Core/Dxe/Misc/MemoryProtectionSupport.c"
IMG = FEED / "MdeModulePkg/Core/Dxe/Image/Image.c"
DISP = FEED / "MdeModulePkg/Core/Dxe/Dispatcher/Dispatcher.c"
GCD = FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c"
CPUMMU = FEED / "ArmPkg/Drivers/CpuDxe/CpuMmuCommon.c"
ARMMMU = FEED / "UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c"
IPR = FEED / "MdeModulePkg/Library/ImagePropertiesRecordLib/ImagePropertiesRecordLib.c"
HOBLIB = FEED / "MdeModulePkg/Library/MemoryProtectionHobLib/DxeMemoryProtectionHobLib.c"
PROCBIND = FEED / "MdePkg/Include/AArch64/ProcessorBind.h"
DSC = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
FD10 = ROOT / "out/SILICIUM_UEFI-windows10.fd"
FD11 = ROOT / "out/SILICIUM_UEFI-windows11.fd"
PAGE = 0x1000

# (SA, BaseOfCode, SizeOfImage, subsystem) measured FD10 PE32 (PAGEASSERT lane)
PE_FACTS = {
    "DxeCore": (0x1000, 0x2000, 0x94000, 11),
    "PcdDxe": (0x1000, 0x2000, 0x71000, 11),
    "EnvDxe": (0x1000, 0x1000, 0x10000, 12),
    "ReportStatusCodeRouterRuntimeDxe": (0x10000, 0x10000, 0x6A0000, 12),
    "StatusCodeHandlerRuntimeDxe": (0x10000, 0x10000, 0x690000, 12),
    "RuntimeDxe": (0x10000, 0x10000, 0x6A0000, 12),
    "ArmCpuDxe": (0x1000, 0x2000, 0x77000, 11),
    "ArmGicDxe": (0x1000, 0x2000, 0x88000, 11),
    "MetronomeDxe": (0x1000, 0x2000, 0x6D000, 11),
}
# name -> (subsystem-required alignment compiled FD10 (deprecated 4K) / header-default)
DXECORE_STRINGS = {
    b"%a failed on %llx of length %llx with attributes %llx - %r\n": 0x1FB08,
    b"%a failed setting capabilities on %llx of length %llx with capabilities %llx - %r\n": 0x22140,
    b"%a failed to update page table for %llx of length %llx with attributes 0 - %r\n": None,
    b"!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)": None,
    b"Loading driver at 0x%11p EntryPoint=0x%11p ": 0x1EB10,
    b"Loading driver %g\n": 0x1FC98,
}
FALLBACK = {
    MP: ("SetUefiImageMemoryAttributes ( failed on %llx of length %llx with attributes %llx - %r\n"
         "SectionAlignment = EFI_PAGE_SIZE; SectionAlignment = RUNTIME_PAGE_ALLOCATION_GRANULARITY;\n"
         "if (gCpu != NULL) { SetUefiImageProtectionAttributes (ImageRecord); }\n"
         "ClearAccessAttributesFromMemoryRange ( CreateNonProtectedImagePropertiesRecord\n"
         "InitializePageAttributesForMemoryProtectionPolicy ();\n"
         "if (gDxeMps.ImageProtectionPolicy.Data == 0) { goto Done; }\n"),
    MPS: ("if (gCpu == NULL) { return EFI_NOT_READY; }\n"
          "SetUefiImageMemoryAttributes ( CreateNonProtectedImagePropertiesRecord (\n"
          "if ((MemoryMapEntry->Attribute != 0) && ((MemoryMapEntry->PhysicalStart & EFI_PAGE_MASK) == 0)) {\n"),
    IMG: ("Status = ProtectUefiImage (&Image->Info, Image->LoadedImageDevicePath);\n"
          "Loading driver at 0x%11p EntryPoint=0x%11p \n"),
    DISP: ('DEBUG ((DEBUG_INFO, "Loading driver %g\\n", &DriverEntry->FileName));\n'
           "Status = CoreLoadImage ( Status = CoreStartImage (DriverEntry->ImageHandle, NULL, NULL);\n"),
    GCD: ("if (Length == 0) { return EFI_INVALID_PARAMETER; }\n"
          "Status = EFI_UNSUPPORTED; Status = EFI_OUT_OF_RESOURCES;\n"
          "if (gCpu == NULL) { Status = EFI_NOT_AVAILABLE_YET; }\n"),
    CPUMMU: ("if (!IS_ALIGNED (BaseAddress, SIZE_4KB)) { return EFI_UNSUPPORTED; }\n"
             "Status = ArmSetMemoryAttributes (BaseAddress, Length, EfiAttributes, 0);\n"),
    ARMMMU: ("if (((RegionStart | RegionLength) & EFI_PAGE_MASK) != 0) { return EFI_INVALID_PARAMETER; }\n"
             "TranslationTable = AllocatePages (1);\n"),
    IPR: ("if ((RequiredAlignment != NULL) && ((SectionAlignment & (*RequiredAlignment - 1)) != 0)) {\n"
          "return EFI_ABORTED; }\n"
          "CodeSegmentSize = ALIGN_VALUE (Section[Index].Misc.VirtualSize, SectionAlignment);\n"
          "ImageRecord->ImageSize = ALIGN_VALUE (ImageRecord->ImageSize, EFI_PAGE_SIZE);\n"),
    HOBLIB: ("ZeroMem (&gDxeMps, sizeof (gDxeMps));\n"),
    PROCBIND: ("#define RUNTIME_PAGE_ALLOCATION_GRANULARITY  (0x1000)\n"
               "#define RUNTIME_PAGE_ALLOCATION_GRANULARITY  (0x10000)\n"),
}

FAILURES = []
def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILURES.append(label)

def live(path, label):
    if path.exists():
        return path.read_text(errors="ignore"), "live"
    print(f"FALLBACK {label} absent ({path}); using embedded constants")
    return FALLBACK.get(path, ""), "fallback"

def norm(t):
    return re.sub(r"\s+", " ", t)

def line_is(lines, n, token, label, kind):
    got = lines[n - 1] if 1 <= n <= len(lines) else ""
    check(token in got, f"{kind} {label} line {n}: {token!r} (got {got.strip()!r})")

# ---- minimal FD/FV/FFS/PE plumbing (pageassert/dxepost method) ----
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
def a8(x):
    return (x + 7) & ~7
def fv_header_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        return fvlen, a8(ea + esz)
    return fvlen, a8(base + hlen)
def walk_ffs(blob, base):
    fvlen, start = fv_header_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            payload = blob[q + 4:q + ss]
            secs.append((st, payload))
            if st == 0x15:
                name = payload.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append({"idx": len(rows), "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": blob[p + 0x12], "size": size, "name": name, "secs": secs})
        p = a8(p + size)
    return rows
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
def pe_facts(pe):
    e, = struct.unpack_from("<I", pe, 0x3C)
    nsec, = struct.unpack_from("<H", pe, e + 6)
    optsize, = struct.unpack_from("<H", pe, e + 20)
    opt = e + 24
    boc, sa, soi = (struct.unpack_from("<I", pe, opt + off)[0] for off in (20, 32, 56))
    subsys, = struct.unpack_from("<H", pe, opt + 68)
    secs = []
    for k in range(nsec):
        s = pe[opt + optsize + k * 40: opt + optsize + k * 40 + 40]
        vs, va = struct.unpack_from("<II", s, 8)
        chars, = struct.unpack_from("<I", s, 36)
        secs.append((va, vs, chars))
    code = [x for x in secs if x[2] & 0x20]
    return (sa, boc, soi, subsys), secs, code

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--mp-c", help="explicit MemoryProtection.c to read (seed override)")
    ap.add_argument("--seed", action="store_true",
                    help="write tmp seed copy of MemoryProtection.c with alignment token flipped, must FAIL exit 1")
    args = ap.parse_args()

    # ---------- MemoryProtection.c ----------
    if args.seed:
        src = MP.read_text(errors="ignore")
        flipped = src.replace("SectionAlignment = EFI_PAGE_SIZE;",
                              "SectionAlignment = 0x800;")
        seed_path = ROOT / "tmp/phase-imgattr/seed/MemoryProtection.c"
        seed_path.parent.mkdir(parents=True, exist_ok=True)
        seed_path.write_text(flipped, errors="ignore")
        print(f"SEED tmp copy {seed_path} (EFI_PAGE_SIZE -> 0x800 x{src.count('SectionAlignment = EFI_PAGE_SIZE;')})")
        mp_path = seed_path
    elif args.mp_c:
        mp_path = Path(args.mp_c)
    else:
        mp_path = MP
    if mp_path.exists():
        mp, kmp = mp_path.read_text(errors="ignore"), "seed" if args.seed else "live"
    else:
        print(f"FALLBACK MemoryProtection.c absent ({mp_path}); using embedded constants")
        mp, kmp = FALLBACK[MP], "fallback"
        mp_path = MP
    ml, nmp = mp.splitlines(), norm(mp)
    mp_label = f"MemoryProtection.c[{kmp}]"
    if kmp == "live":
        for n, tok in [
            (249, "SetUefiImageMemoryAttributes ("),
            (270, "Status = CoreGetMemorySpaceDescriptor (CurrentAddress, &Descriptor);"),
            (300, "Status = CoreSetMemorySpaceCapabilities ("),
            (323, "Status = CoreSetMemorySpaceAttributes ("),
            (332, '"%a failed on %llx of length %llx with attributes %llx - %r\\n"'),
            (339, "ASSERT_EFI_ERROR (Status);"),
            (342, "if (((FinalAttributes & (EFI_MEMORY_ACCESS_MASK | EFI_CACHE_ATTRIBUTE_MASK)) == 0) && (gCpu != NULL)) {"),
            (347, "Status = gCpu->SetMemoryAttributes (gCpu, CurrentAddress, CurrentLength, 0);"),
            (357, "ASSERT_EFI_ERROR (Status);"),
            (461, "SectionAlignment = RUNTIME_PAGE_ALLOCATION_GRANULARITY;"),
            (469, "SectionAlignment = EFI_PAGE_SIZE;"),
            (566, 'DEBUG ((DEBUG_INFO, "%a - 0x%x\\n", __func__, LoadedImage));'),
            (571, "case DO_NOT_PROTECT:"),
            (576, "CreateNonProtectedImagePropertiesRecord ((EFI_PHYSICAL_ADDRESS)(UINTN)LoadedImage->ImageBase, LoadedImage->ImageSize);"),
            (593, "RequiredAlignment = GetMemoryProtectionSectionAlignment (LoadedImage->ImageCodeType);"),
            (595, "Status = CreateImagePropertiesRecord (LoadedImage->ImageBase, LoadedImage->ImageSize, &RequiredAlignment, ImageRecord);"),
            (617, "if (gCpu != NULL) {"),
            (618, "SetUefiImageProtectionAttributes (ImageRecord);"),
            (629, "if ((ProtectionPolicy == PROTECT_IF_ALIGNED_ELSE_ALLOW)) {"),
            (1131, "if (gCpu == NULL) {"),
            (1135, "InitializePageAttributesForMemoryProtectionPolicy ();"),
            (1144, "if (gDxeMps.ImageProtectionPolicy.Data == 0) {"),
            (1179, "ProtectUefiImage (LoadedImage, LoadedImageDevicePath);"),
        ]:
            line_is(ml, n, tok, mp_label, kmp)
    # alignment-constant tokens: must hold in live AND seeded copy must break them
    check(nmp.count("SectionAlignment = EFI_PAGE_SIZE;") == 2,
          f"{kmp} required-alignment BSCode/LoaderCode == EFI_PAGE_SIZE x2 (got {nmp.count('SectionAlignment = EFI_PAGE_SIZE;')})")
    check("SectionAlignment = RUNTIME_PAGE_ALLOCATION_GRANULARITY;" in nmp,
          f"{kmp} required-alignment RTCode == RUNTIME_PAGE_ALLOCATION_GRANULARITY")
    check(nmp.count("ASSERT_EFI_ERROR (Status);") >= 4,
          f"{kmp} SetUefiImageMemoryAttributes ASSERT_EFI_ERROR sites >=4 (got {nmp.count('ASSERT_EFI_ERROR (Status);')})")
    for tok in ("If the CpuArch protocol is not installed yet, the DxeCore",
                "enqueues the protection request. Once the CpuArch is installed, the",
                "if (gCpu != NULL) { SetUefiImageProtectionAttributes (ImageRecord); }",
                "ClearAccessAttributesFromMemoryRange ("):
        check(tok in nmp, f"{kmp} token: {tok[:60]}")

    # ---------- MemoryProtectionSupport.c ----------
    mps, km = live(MPS, "MemoryProtectionSupport.c"); nms = norm(mps)
    if km == "live":
        msl = mps.splitlines()
        for n, tok in [
            (1682, "InitializePageAttributesForMemoryProtectionPolicy ("),
            (1758, "if ((MemoryMapEntry->Attribute != 0) && ((MemoryMapEntry->PhysicalStart & EFI_PAGE_MASK) == 0)) {"),
            (1809, "if (gCpu == NULL) {"),
            (1810, "return EFI_NOT_READY;"),
        ]:
            line_is(msl, n, tok, "MPSupport", km)
    check("SetUefiImageMemoryAttributes (" in nms, f"{km} SetUefiImageMemoryAttributes call sites present")
    check("CreateNonProtectedImagePropertiesRecord (" in nms, f"{km} CreateNonProtected record fn present")
    body = nms[nms.find("CreateNonProtectedImagePropertiesRecord ("):][:900]
    check("SectionAlignment" not in body, f"{km} CreateNonProtected body has no SectionAlignment gate (DO_NOT path never alignment-checks)")

    # ---------- Image.c / Dispatcher.c ----------
    im, ki = live(IMG, "Image.c"); nim = norm(im)
    if ki == "live":
        il = im.splitlines()
        for n, tok in [
            (279, "Status = ProtectUefiImage (&Image->Info, Image->LoadedImageDevicePath);"),
            (282, "Status = (Status == EFI_NOT_READY) ? EFI_SUCCESS : Status;"),
            (693, "Image->NumberOfPages = EFI_SIZE_TO_PAGES (Size);"),
            (869, '"Loading driver at 0x%11p EntryPoint=0x%11p "'),
            (910, 'DEBUG ((DEBUG_INFO | DEBUG_LOAD, "%a", EfiFileName));'),
            (1501, "Status = ProtectUefiImage (&Image->Info, Image->LoadedImageDevicePath);"),
            (1502, "if (EFI_ERROR (Status)) {"),
        ]:
            line_is(il, n, tok, "loader", ki)
        check("(Image->ImageContext.ImageAddress + Image->ImageContext.SectionAlignment - 1) & ~((EFI_PHYSICAL_ADDRESS)Image->ImageContext.SectionAlignment - 1)" in nim,
              f"{ki} loader align_up(ImageAddress, SectionAlignment) token (no 4K floor in loader)")
    check(nim.count("ProtectUefiImage (&Image->Info, Image->LoadedImageDevicePath);") == 2,
          f"{ki} ProtectUefiImage call sites == 2 (DxeCore init + per-load)")
    di, kd = live(DISP, "Dispatcher.c"); ndi = norm(di)
    if kd == "live":
        dl = di.splitlines()
        for n, tok in [
            (455, 'DEBUG ((DEBUG_INFO, "Loading driver %g\\n", &DriverEntry->FileName));'),
            (456, "Status = CoreLoadImage ("),
            (520, "Status = CoreStartImage (DriverEntry->ImageHandle, NULL, NULL);"),
        ]:
            line_is(dl, n, tok, "dispatcher", kd)

    # ---------- Gcd.c / CpuMmuCommon.c / ArmMmuLibCore.c failure codes ----------
    gc, kg = live(GCD, "Gcd.c"); ngc = norm(gc)
    if kg == "live":
        gl = gc.splitlines()
        for n, tok in [
            (765, "if (Length == 0) {"),
            (767, "return EFI_INVALID_PARAMETER;"),
            (785, "Status = CoreSearchGcdMapEntry (BaseAddress, Length, &StartLink, &EndLink, Map);"),
            (787, "Status = EFI_UNSUPPORTED;"),
            (871, "if ((Entry->Capabilities & Attributes) != Attributes) {"),
            (904, "Status = CoreAllocateGcdMapEntry (&TopEntry, &BottomEntry);"),
            (906, "Status = EFI_OUT_OF_RESOURCES;"),
            (936, "if (gCpu == NULL) {"),
            (937, "Status = EFI_NOT_AVAILABLE_YET;"),
        ]:
            line_is(gl, n, tok, "GCD CoreConvertSpace", kg)
        check(ngc.count("((BaseAddress & EFI_PAGE_MASK) != 0) || ((Length & EFI_PAGE_MASK) != 0)") >= 2,
              f"{kg} GCD page-align rejects x2 (SET_ATTRIBUTES runtime-gated + SET_CAPABILITIES)")
    for tok in ("EFI_NOT_AVAILABLE_YET", "gCpu->SetMemoryAttributes ("):
        check(tok in ngc, f"{kg} token: {tok}")
    cm, kc = live(CPUMMU, "CpuMmuCommon.c"); ncm = norm(cm)
    if kc == "live":
        cl = cm.splitlines()
        for n, tok in [(264, "if (!IS_ALIGNED (BaseAddress, SIZE_4KB)) {"),
                       (267, "return EFI_UNSUPPORTED;"),
                       (303, "Status = ArmSetMemoryAttributes (BaseAddress, Length, EfiAttributes, 0);")]:
            line_is(cl, n, tok, "CpuSetMemoryAttributes", kc)
    am, ka = live(ARMMMU, "ArmMmuLibCore.c"); nam = norm(am)
    if ka == "live":
        al = am.splitlines()
        for n, tok in [(517, "if (((RegionStart | RegionLength) & EFI_PAGE_MASK) != 0) {"),
                       (525, "return EFI_INVALID_PARAMETER;")]:
            line_is(al, n, tok, "UpdateRegionMapping", ka)
    check("TranslationTable = AllocatePages (1);" in nam and "return EFI_OUT_OF_RESOURCES;" in nam,
          f"{ka} table-page AllocatePages(1) NULL -> EFI_OUT_OF_RESOURCES token")

    # ---------- IPRlib alignment gate / HobLib zero / ProcBind / DSC ----------
    ip, kip = live(IPR, "ImagePropertiesRecordLib.c"); nip = norm(ip)
    if kip == "live":
        ipl = ip.splitlines()
        for n, tok in [
            (1081, "if ((RequiredAlignment != NULL) && ((SectionAlignment & (*RequiredAlignment - 1)) != 0)) {"),
            (1089, "return EFI_ABORTED;"),
            (1137, "ImageRecordCodeSection->CodeSegmentSize = ALIGN_VALUE (Section[Index].Misc.VirtualSize, SectionAlignment);"),
            (1161, "ImageRecord->ImageSize = ALIGN_VALUE (ImageRecord->ImageSize, EFI_PAGE_SIZE);"),
        ]:
            line_is(ipl, n, tok, "IPRLib", kip)
    hb, kh = live(HOBLIB, "DxeMemoryProtectionHobLib.c"); nhb = norm(hb)
    check("ZeroMem (&gDxeMps, sizeof (gDxeMps));" in nhb,
          f"{kh} settings-HOB absent -> ZeroMem(&gDxeMps) (ImageProtectionPolicy.Data==0 on FD10)")
    pb, kp = live(PROCBIND, "ProcessorBind.h"); npb = norm(pb)
    check("#define RUNTIME_PAGE_ALLOCATION_GRANULARITY (0x1000)" in npb,
          f"{kp} RUNTIME_PAGE_ALLOCATION_GRANULARITY deprecated-4K branch == 0x1000")
    check("#define RUNTIME_PAGE_ALLOCATION_GRANULARITY (0x10000)" in npb,
          f"{kp} RUNTIME_PAGE_ALLOCATION_GRANULARITY default branch == 0x10000")
    if DSC.exists():
        dsc = norm(DSC.read_text(errors="ignore"))
        check("-D __DEPRECATED_AARCH64_4K_RUNTIME_GRANULARITY" in dsc,
              "live Silicium DSC defines __DEPRECATED_AARCH64_4K_RUNTIME_GRANULARITY (RT required == 0x1000 compiled)")
        check("/ALIGN:0x1000" in dsc, "live Silicium DSC DXE_CORE/DRIVER/APP /ALIGN:0x1000 linker token")
        check("/ALIGN:0x10000" in dsc, "live Silicium DSC DXE_RUNTIME_DRIVER /ALIGN:0x10000 linker token")
    else:
        print("FALLBACK Silicium DSC absent; using embedded /ALIGN tokens (0x1000 BS / 0x10000 RT)")

    # ---------- FD binary: DxeCore strings + PE headers AP0-AP8 ----------
    fd_path = FD10 if FD10.exists() else (FD11 if FD11.exists() else None)
    if fd_path is None:
        print("FALLBACK FD absent; using embedded PE facts " + str({k: v[0] for k, v in PE_FACTS.items()}))
        for name, (sa, boc, soi, subsys) in PE_FACTS.items():
            req = PAGE  # compiled FD10: RT required also 0x1000 (deprecated macro)
            check(sa % PAGE == 0 and (sa & (req - 1)) == 0,
                  f"fallback PE {name} SA page-multiple + required-ok")
    else:
        try:
            blob = decompress_inner(fd_path.read_bytes())
            rows = walk_ffs(blob, 8)
        except Exception as e:
            check(False, f"FD parse failed for {fd_path}: {e}")
            rows = []
        if rows:
            print(f"FD SOURCE {fd_path} FFS={len(rows)}")
            dxe = next((r for r in rows if r["name"] == "DxeCore"), None)
            check(dxe is not None, "DxeCore FFS present")
            if dxe:
                pe = [d for s, d in dxe["secs"] if s == 0x10][0]
                for needle, off in DXECORE_STRINGS.items():
                    occ = []
                    i = pe.find(needle)
                    while i >= 0:
                        occ.append(i); i = pe.find(needle, i + 1)
                    if off is not None:
                        check(occ == [off], f"DxeCore PE string exactly once @PE+{off:#x}: {needle.decode()!r} (got {[hex(x) for x in occ]})")
                    else:
                        check(len(occ) == 1, f"DxeCore PE string exactly once: {needle.decode()!r} (got {[hex(x) for x in occ]})")
                for needle in (b"%a - Failed to get memory space descriptor for address %llx with status %r. Cannot protect image.\n",):
                    check(pe.count(needle) == 1, f"DxeCore PE sibling GetDescriptor format exactly once: {needle[:40]!r}")
            for name, want in PE_FACTS.items():
                r = next((x for x in rows if x["name"] == name), None)
                if r is None:
                    check(False, f"PE {name} present in FD")
                    continue
                pe = [d for s, d in r["secs"] if s == 0x10]
                if not pe:
                    check(False, f"PE {name} PE32 section present")
                    continue
                got, secs, code = pe_facts(pe[0])
                check(got == want, f"PE {name} (SA,BOC,SoI,subsys) == embedded {want} (got {tuple(hex(x) if isinstance(x,int) else x for x in got)})")
                sa, boc, soi, subsys = got
                # compiled FD10 required alignment: BS/Loader 0x1000, RT 0x1000 (deprecated macro);
                # header-default RT would be 0x10000 -- simulate both, report EnvDxe nuance
                req_compiled = PAGE
                req_default = 0x10000 if subsys == 12 else PAGE
                check(sa % PAGE == 0 and boc % PAGE == 0 and soi % PAGE == 0,
                      f"PE {name} SA/BaseOfCode/SizeOfImage page-aligned")
                check((sa & (req_compiled - 1)) == 0,
                      f"PE {name} SA passes compiled required alignment {req_compiled:#x}")
                print(f"PE {name} subsys={subsys} SA={sa:#x} default-RT-required-pass={(sa & (req_default - 1)) == 0}")
                badva = [hex(v) for v, _s, _c in secs if v % PAGE]
                check(badva == [], f"PE {name} all section VAs 4K-aligned (bad {badva[:3]})")
                badcode = [hex(v) for v, _s, _c in code if v % sa] if sa else ["sa0"]
                check(badcode == [], f"PE {name} all code-section VAs SectionAlignment-aligned (bad {badcode[:3]})")
                badsz = [hex((s + sa - 1) & ~(sa - 1)) for _v, s, _c in code if ((s + sa - 1) & ~(sa - 1)) % PAGE]
                check(badsz == [], f"PE {name} ALIGN(VirtualSize,SA) page-aligned for all code sections (bad {badsz[:3]})")

    print("RESULT " + ("FAIL" if FAILURES else "PASS"))
    return 1 if FAILURES else 0

if __name__ == "__main__":
    sys.exit(main())
