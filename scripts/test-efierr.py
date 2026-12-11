#!/usr/bin/env python3
"""EFIERR harness (stdlib only). DxeMain ASSERT_EFI_ERROR sites 259/265/283/291/298."""
import argparse, hashlib, pathlib, shutil, sys

PROJ = pathlib.Path(__file__).resolve().parent.parent
FEED = pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
DXE = "MdeModulePkg/Core/Dxe"

def lines_of(p):
    return p.read_text(errors="ignore").splitlines()

def find(lines, needle, start=0):
    for i in range(start, len(lines)):
        if needle in lines[i]:
            return i + 1
    return -1

def verify(feed, dxemain=None):
    fails = []
    def chk(cond, msg):
        if not cond:
            fails.append(msg)
    dm_path = dxemain or (feed / DXE / "DxeMain/DxeMain.c")
    chk(dm_path.is_file(), f"missing {dm_path}")
    if fails:
        return fails
    dm = lines_of(dm_path)

    # exact site lines (seed shifts these -> FAIL)
    for ln in (259, 265, 283, 291, 298):
        chk("ASSERT_EFI_ERROR (Status);" in dm[ln - 1], f"DxeMain:{ln} not ASSERT_EFI_ERROR site: {dm[ln-1]!r}")
    # exact call lines
    for ln, tok in [(258, "Status = InitializeCpuExceptionHandlers (VectorInfoList);"),
                    (264, "Status = InitializeSeparateExceptionStacks (NULL, NULL);"),
                    (275, "CoreInitializeMemoryServices (&HobStart, &MemoryBaseAddress, &MemoryLength);"),
                    (282, "Status = CoreInitializeHandleServices ();"),
                    (288, "Status = CoreInitializeImageServices (HobStart);"),
                    (290, "if (Status != EFI_NOT_READY) {"),
                    (297, "Status = CoreInitializeGcdServices (&HobStart, MemoryBaseAddress, MemoryLength);")]:
        chk(tok in dm[ln - 1], f"DxeMain:{ln} missing {tok!r}: {dm[ln-1]!r}")
    chk(dm[291].strip() == "}", f"DxeMain:292 not gate close: {dm[291]!r}")
    # order: 258/264 < 275 < 282/288/297 < 329-print < 475 < 550
    order = [find(dm, "InitializeCpuExceptionHandlers (VectorInfoList)"),
             find(dm, "InitializeSeparateExceptionStacks (NULL, NULL)"),
             find(dm, "CoreInitializeMemoryServices (&HobStart"),
             find(dm, "CoreInitializeHandleServices ()"),
             find(dm, "CoreInitializeImageServices (HobStart)"),
             find(dm, "CoreInitializeGcdServices (&HobStart"),
             find(dm, "MemoryBaseAddress=0x%Lx"),
             find(dm, "CoreInitializeMemoryProtection ();"),
             find(dm, "CoreDispatcher ();")]
    chk(order == [258, 264, 275, 282, 288, 297, 331, 475, 550], f"DxeMain order {order}")
    chk(order[6] > order[5], "MemoryBaseAddress print not after 298 site")

    # macro chain + screen fmt (§1)
    dbg = (feed / "MdePkg/Include/Library/DebugLib.h").read_text(errors="ignore")
    for tok in ("#define ASSERT_EFI_ERROR(StatusParameter)",
                "_ASSERT (!EFI_ERROR (StatusParameter))",
                'DEBUG ((DEBUG_ERROR, "\\nASSERT_EFI_ERROR (Status = %r)\\n", StatusParameter))',
                "DebugAssertEnabled ()",
                "#define DEBUG_EXPRESSION_STRING(Expression)  #Expression",
                "#define _ASSERT(Expression)  DebugAssert (__FILE_NAME__, DEBUG_LINE_NUMBER, DEBUG_EXPRESSION_STRING (Expression))"):
        chk(tok in dbg, f"DebugLib.h token missing: {tok!r}")
    chk("#define EFI_ERROR(A)  RETURN_ERROR(A)" in (feed / "MdePkg/Include/Uefi/UefiBaseType.h").read_text(errors="ignore"), "EFI_ERROR macro")
    chk("#define RETURN_ERROR(StatusCode)  (((RETURN_STATUS)(StatusCode)) >= MAX_BIT)" in (feed / "MdePkg/Include/Base.h").read_text(errors="ignore"), "RETURN_ERROR macro")
    chk("#define MAX_BIT  0x8000000000000000ULL" in (feed / "MdePkg/Include/AArch64/ProcessorBind.h").read_text(errors="ignore"), "AArch64 MAX_BIT")
    chk('"ASSERT [%a] %a(%d): %a\\n"' in (feed / "MdePkg/Library/BaseDebugLibSerialPort/DebugLib.c").read_text(errors="ignore"), "screen fmt")

    # 259/265: AArch64 lib unconditional SUCCESS; INF links it for DXE_CORE
    exc = feed / "UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/CpuExceptionHandlerLib.c"
    el = lines_of(exc)
    chk("ASSERT (((UINTN)ExceptionHandlersStart & mExceptionVectorAlignmentMask) == 0);" in el[473], "Exc align ASSERT :474")
    chk(el[483].strip() == "return EFI_SUCCESS;", f"ExcHandlers SUCCESS :484 {el[483]!r}")
    chk(el[552].strip() == "return EFI_SUCCESS;", f"ExcStacks SUCCESS :553 {el[552]!r}")
    chk("AArch64/CpuExceptionHandlerLib.c" in (feed / "UefiCpuPkg/Library/CpuExceptionHandlerLib/DxeCpuExceptionHandlerLib.inf").read_text(errors="ignore"), "DXE exc INF AARCH64 src")
    chk("CpuExceptionHandlerLib" in (feed / DXE / "DxeMain.inf").read_text(errors="ignore"), "DxeMain.inf exc lib")

    # 283: only OOM path
    hdl = lines_of(feed / DXE / "Hand/Handle.c")
    chk("gOrderedHandleList = OrderedCollectionInit (PointerCompare, PointerCompare);" in hdl[92], "Handle init :93")
    chk("return EFI_OUT_OF_RESOURCES;" in hdl[95], "Handle OOM :96")
    chk(hdl[98].strip() == "return EFI_SUCCESS;", f"Handle SUCCESS :99 {hdl[98]!r}")
    oc = (feed / "MdePkg/Library/BaseOrderedCollectionRedBlackTreeLib/BaseOrderedCollectionRedBlackTreeLib.c").read_text(errors="ignore")
    chk("Tree = AllocatePool (sizeof *Tree);" in oc, "OrderedCollectionInit alloc")

    # 291: preemptions + ProtectUefiImage DO_NOT path on FD10
    img = lines_of(feed / DXE / "Image/Image.c")
    for ln in (215, 243, 264, 274):
        chk("ASSERT" in img[ln - 1], f"Image:{ln} preempt assert missing: {img[ln-1]!r}")
    chk("ASSERT (DxeCoreHob.Raw != NULL);" in img[214], "Image HOB assert :215")
    chk("Status = ProtectUefiImage (&Image->Info, Image->LoadedImageDevicePath);" in img[278], "Image Protect call :279")
    chk("Status = (Status == EFI_NOT_READY) ? EFI_SUCCESS : Status;" in img[281], "Image NOT_READY conv :282")
    chk(img[284].strip() == "return Status;", f"Image return :285 {img[284]!r}")
    chk("EfiBootServicesCode," in img[50], "DxeCore template ImageCodeType :51")
    mp = lines_of(feed / DXE / "Misc/MemoryProtection.c")
    mpt = "\n".join(mp)
    for tok in ("gDxeMps.ImageProtectionPolicy.Fields.ProtectImageFromFv",
                "return DO_NOT_PROTECT;",
                "if (!IsEnhancedMemoryProtectionActive ())",
                "Settings = GetDxeMemoryProtectionSettings ();",
                "Settings->ImageProtectionPolicy.Fields.ProtectImageFromFv == 1",
                "return PROTECT_ELSE_RAISE_ERROR;",
                "case DO_NOT_PROTECT:",
                "Status = EFI_OUT_OF_RESOURCES;",
                "Status = CreateImagePropertiesRecord (LoadedImage->ImageBase, LoadedImage->ImageSize, &RequiredAlignment, ImageRecord);"):
        chk(tok in mpt, f"MemProt token missing: {tok!r}")
    chk(mp[576].strip() == "return EFI_SUCCESS;", f"Protect DO_NOT SUCCESS :577 {mp[576]!r}")
    chk("ASSERT (FALSE);" in mp[581], "Protect default ASSERT :582")
    chk(mp[637].strip() == "return Status;", f"Protect return :638 {mp[637]!r}")
    mps = lines_of(feed / DXE / "Misc/MemoryProtectionSupport.c")
    chk("mEnhancedMemoryProtectionActive = TRUE" in mps[23], "Enhanced init TRUE :24")
    chk("Ptr = GetFirstGuidHob (&gDxeMemoryProtectionSettingsGuid);" in "\n".join(mps[1840:1852]), "Settings HOB lookup :1844")
    chk(mps[1850].strip() == "return NULL;", f"Settings NULL :1851 {mps[1850]!r}")

    # 298: preempted error returns + unconditional SUCCESS tail
    gcd = lines_of(feed / DXE / "Gcd/Gcd.c")
    for ln, tok in [(2614, "ASSERT (CpuHob != NULL);"), (2626, "ASSERT (Entry != NULL);"),
                    (2641, "ASSERT (Entry != NULL);"), (2886, "ASSERT (NewHobList != NULL);")]:
        chk(tok in gcd[ln - 1], f"Gcd:{ln} preempt {tok!r}: {gcd[ln-1]!r}")
    chk(gcd[2918].strip() == "return EFI_SUCCESS;", f"GcdServices SUCCESS tail :2919 {gcd[2918]!r}")
    gt = "\n".join(gcd)
    chk('"CoreInitializeMemoryServices:\\n"' in gt, "GCD pair line1 :2512")
    chk("BaseAddress - 0x%lx Length - 0x%lx MinimalMemorySizeNeeded - 0x%lx" in gt, "GCD pair line2 :2513")

    # audit verdict tokens
    audit = PROJ / "acpi/EFIERR-AUDIT.md"
    chk(audit.is_file(), "missing acpi/EFIERR-AUDIT.md")
    if audit.is_file():
        at = audit.read_text(errors="ignore")
        for tok in ("Reachable on FD10: 0 of 5", "DxeMain.c(259)", "DxeMain.c(298)",
                    "!(((RETURN_STATUS)(Status)) >= 0x8000000000000000ULL)",
                    "ASSERT_EFI_ERROR (Status = %r)", "MemoryBaseAddress=",
                    "CoreInitializeHandleServices", "dead-construction", "dead-modelled",
                    "0x8000000000000000ULL"):
            chk(tok in at, f"audit token missing: {tok!r}")
    return fails

def seed(feed):
    """Shift line-number tokens in a tmp DxeMain.c copy (+1); verify must FAIL."""
    src = feed / DXE / "DxeMain/DxeMain.c"
    before = hashlib.sha256(src.read_bytes()).hexdigest()
    tmp = PROJ / "tmp/phase-efierr/seed/DxeMain.c"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, tmp)
    body = tmp.read_text(errors="ignore")
    tmp.write_text("// seed shift line\n" + body)
    fails = verify(feed, dxemain=tmp)
    after = hashlib.sha256(src.read_bytes()).hexdigest()
    ok_feed = before == after
    print(f"seed: inserted 1 line at top of tmp DxeMain.c (sites 259/265/283/291/298 -> +1); fails={len(fails)}")
    for f in fails[:8]:
        print(f" - {f}")
    print(f"seed: feed unchanged={ok_feed}")
    if fails and ok_feed and any("DxeMain:259" in f for f in fails):
        print("SEED-FAIL as required rc=1 (line-259 token shifted, exact-line check fired)")
        return 1
    print("SEED UNEXPECTED rc=0")
    return 0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--feed", default=str(FEED))
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    feed = pathlib.Path(args.feed)
    if args.seed:
        return seed(feed)
    fails = verify(feed)
    if fails:
        print("FAIL")
        for f in fails:
            print(" -", f)
        return 1
    print("PASS efierr: sites=259/265/283/291/298 reachable-FD10=0/5; macro-chain + callee-tokens + order OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
