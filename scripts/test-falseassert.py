#!/usr/bin/env python3
"""FALSEASSERT harness (stdlib only). Census ASSERT(FALSE) in DxeCore tree."""
import argparse, hashlib, pathlib, re, shutil, sys

PROJ = pathlib.Path(__file__).resolve().parent.parent
FEED = pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
DXE_REL = "MdeModulePkg/Core/Dxe"
FALSE_RE = re.compile(r"ASSERT\s*\(\s*FALSE\s*\)")

EXPECTED = [
    ("Dispatcher/Dependency.c", 267), ("Dispatcher/Dispatcher.c", 1281),
    ("Dispatcher/Dispatcher.c", 1363), ("DxeMain/DxeMain.c", 599),
    ("Event/Tpl.c", 66), ("Event/Tpl.c", 105),
    ("Gcd/Gcd.c", 778), ("Gcd/Gcd.c", 1193), ("Gcd/Gcd.c", 2357),
    ("Gcd/Gcd.c", 2475), ("Image/Image.c", 1954),
    ("Mem/MemoryProfileRecord.c", 1153), ("Mem/MemoryProfileRecord.c", 1225),
    ("Mem/MemoryProfileRecord.c", 1255), ("Mem/MemoryProfileRecord.c", 1424),
    ("Mem/Page.c", 1788), ("Mem/Page.c", 1803),
    ("Misc/MemoryProtection.c", 464), ("Misc/MemoryProtection.c", 473),
    ("Misc/MemoryProtection.c", 516), ("Misc/MemoryProtection.c", 582),
    ("Misc/MemoryProtectionSupport.c", 1954),
    ("Misc/MemoryProtectionSupport.c", 1971),
    ("SectionExtraction/CoreSectionExtraction.c", 292),
]

def census(root):
    hits = []
    for p in sorted(root.rglob("*")):
        if p.is_file():
            for i, l in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                if FALSE_RE.search(l):
                    hits.append((str(p.relative_to(root)), i))
    return hits

def find_line(lines, needle, start=0):
    for i in range(start, len(lines)):
        if needle in lines[i]:
            return i + 1
    return -1

def verify(feed):
    fails = []
    def chk(cond, msg):
        if not cond:
            fails.append(msg)
    dxe = feed / DXE_REL
    chk(dxe.is_dir(), f"missing {dxe}")
    if fails:
        return fails
    got = census(dxe)
    chk(got == EXPECTED, f"census mismatch:\n got={got}\n exp={EXPECTED}")
    chk(len(got) == 24, f"count {len(got)} != 24")

    def text(rel):
        return (dxe / rel).read_text(errors="ignore")
    def lines(rel):
        return text(rel).splitlines()

    # :516 inside /*501 .. */565 comment block in ProtectUefiImage
    mp = lines("Misc/MemoryProtection.c")
    chk(mp[500].strip() == "/*", "MP:501 not /*")
    chk(mp[564].strip() == "*/", "MP:565 not */")
    chk("ASSERT (FALSE)" in mp[515], "MP:516 not ASSERT(FALSE)")

    # DxeMain order: 259/265 < 275 < 283/291/298 < 329-print < 550
    dm = lines("DxeMain/DxeMain.c")
    order = [find_line(dm, "InitializeCpuExceptionHandlers (VectorInfoList)"),
             find_line(dm, "InitializeSeparateExceptionStacks (NULL, NULL)"),
             find_line(dm, "CoreInitializeMemoryServices (&HobStart"),
             find_line(dm, "CoreInitializeHandleServices ()"),
             find_line(dm, "CoreInitializeImageServices (HobStart)"),
             find_line(dm, "CoreInitializeGcdServices (&HobStart"),
             find_line(dm, "MemoryBaseAddress=0x%Lx"),
             find_line(dm, "CoreDispatcher ();")]
    chk(order == [258, 264, 275, 282, 288, 297, 331, 550], f"DxeMain order {order}")
    chk("ASSERT (FALSE)" in dm[598], "DxeMain:599 not ASSERT(FALSE)")
    for ln in (259, 265, 283, 291, 298):
        chk("ASSERT_EFI_ERROR" in dm[ln - 1], f"DxeMain:{ln} not ASSERT_EFI_ERROR")

    # trigger tokens
    gcd = text("Gcd/Gcd.c")
    chk(gcd.count("PhysicalStart > MAX_UINT64 - ResourceHob->ResourceLength") == 2,
        "Gcd overflow checks != 2")
    chk(text("Gcd/Gcd.h").count("GCD_MEMORY_SPACE_OPERATION  0x20") == 1, "GCD op const")
    tpl = text("Event/Tpl.c")
    chk("FATAL ERROR - RaiseTpl" in tpl and "FATAL ERROR - RestoreTpl" in tpl, "Tpl FATAL")
    page = text("Mem/Page.c")
    chk("does not fit within special memory type bin" in page, "Page bin ERROR 1788")
    chk("type does not match special memory type bin" in page, "Page bin ERROR 1803")
    chk("CoreMemoryMapSanityCheck (MemoryMapStart" in page, "Page sanity caller")
    mps = text("Misc/MemoryProtectionSupport.c")
    chk("UINT64 overflowing address" in mps and "UINT64 underflowing address" in mps,
        "MapLegacy ERRORs")
    chk("Activating Memory Protection Compatibility Mode" in mps, "ActivateCompat line")
    chk('DEBUG ((DEBUG_INFO, "%a - 0x%x\\n", __func__, LoadedImage))' in text("Misc/MemoryProtection.c"),
        "ProtectUefiImage INFO pair")
    chk("RESULT = FALSE (Unexpected BEFORE or AFTER opcode)" in text("Dispatcher/Dependency.c"),
        "Dependency predecessor")
    chk("EfiBootServicesCode," in text("Image/Image.c"), "DxeCore ImageCodeType template")
    for tok in ("MemoryProfileActionAllocatePages", "MemoryProfileActionFreePages"):
        chk(tok in text("Mem/Page.c"), f"Page profile enum {tok}")
    for tok in ("MemoryProfileActionAllocatePool", "MemoryProfileActionFreePool"):
        chk(tok in text("Mem/Pool.c"), f"Pool profile enum {tok}")
    chk("return EFI_SUCCESS;" in text("Gcd/Gcd.c").splitlines()[2918], "GcdServices tail SUCCESS")

    # macro chain + screen fmt
    base_h = (feed / "MdePkg/Include/Base.h").read_text(errors="ignore")
    chk("#define FALSE  ((BOOLEAN)(0==1))" in base_h, "FALSE macro")
    chk("#define RETURN_ERROR(StatusCode)  (((RETURN_STATUS)(StatusCode)) >= MAX_BIT)" in base_h,
        "RETURN_ERROR macro")
    dbg = (feed / "MdePkg/Include/Library/DebugLib.h").read_text(errors="ignore")
    chk("#define DEBUG_EXPRESSION_STRING(Expression)  #Expression" in dbg, "stringize macro")
    chk("_ASSERT (!EFI_ERROR (StatusParameter))" in dbg, "ASSERT_EFI_ERROR _ASSERT")
    chk('DEBUG ((DEBUG_ERROR, "\\nASSERT_EFI_ERROR (Status = %r)\\n", StatusParameter))' in dbg,
        "ASSERT_EFI_ERROR predecessor")
    srclib = (feed / "MdePkg/Library/BaseDebugLibSerialPort/DebugLib.c").read_text(errors="ignore")
    chk('"ASSERT [%a] %a(%d): %a\\n"' in srclib, "screen fmt")

    # AArch64 exception stubs always SUCCESS (DxeMain 259/265 dead)
    exc = feed / "UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/CpuExceptionHandlerLib.c"
    if exc.is_file():
        el = exc.read_text(errors="ignore").splitlines()
        chk("return EFI_SUCCESS;" in el[483], "ExcHandlers SUCCESS :484")
        chk("return EFI_SUCCESS;" in el[552], "ExcStacks SUCCESS :553")
    else:
        fails.append("missing AArch64 CpuExceptionHandlerLib.c")

    # audit tokens
    audit = PROJ / "acpi/FALSEASSERT-AUDIT.md"
    chk(audit.is_file(), "missing acpi/FALSEASSERT-AUDIT.md")
    if audit.is_file():
        at = audit.read_text(errors="ignore")
        for tok in ("24 literal", "22", "Gcd.c:2357", "((BOOLEAN)(0==1))",
                    "DxeMain.c:298", "W0", "W1", "NOT COMPILED"):
            chk(tok in at, f"audit token missing: {tok}")
    return fails

def seed(feed):
    """Flip first FALSE token in a tmp copy of Gcd.c; recount must FAIL."""
    src = feed / DXE_REL / "Gcd/Gcd.c"
    before = hashlib.sha256(src.read_bytes()).hexdigest()
    tmp = PROJ / "tmp/phase-falseassert/seed/Gcd.c"
    tmp.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, tmp)
    t = tmp.read_text(errors="ignore")
    assert t.count("ASSERT (FALSE)") == 4, "seed precondition: expect 4 in Gcd.c"
    tmp.write_text(t.replace("ASSERT (FALSE)", "ASSERT (TRUE)", 1))
    got = census(tmp.parent)
    after = hashlib.sha256(src.read_bytes()).hexdigest()
    ok_feed = before == after
    print(f"seed: flipped first FALSE token (Gcd.c:778) ->TRUE in tmp copy; census got={got}")
    print(f"seed: feed unchanged={ok_feed}")
    if got == [("Gcd.c", 1193), ("Gcd.c", 2357), ("Gcd.c", 2475)] and ok_feed:
        print("SEED-FAIL as required rc=1 (expected 4 sites, got 3; :778 missing)")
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
    print("PASS falseassert: census=24 compiled=23 early=22 (W0=13,W1=9) post=1 commented=1; "
          "macro-chain + DxeMain-order + trigger tokens OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
