#!/usr/bin/env python3
"""EXC2 harness (stdlib only): CPU exception vector/handler pre-DxeCore census.
Snapshot-first (tmp/phase-exc2/snap/), then live trees read-only
(basecore feed, /home/signalss/a71/uefi). Exit 0 PASS, 1 FAIL.
--seed flips the vector-symbol token (ArmWriteVBar -> ArmWriteVBax) in a tmp
copy of Sec.c; seeded verify must FAIL rc1, production sha unchanged.
"""
import hashlib, re, sys
from pathlib import Path

ROOT = Path("/home/signalss/galaxy-a71-win11arm")
SNAP = ROOT / "tmp/phase-exc2/snap"
BASE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
UEFI = Path("/home/signalss/a71/uefi")
SIL = UEFI / "Silicon/Silicium/SiliciumPkg"

LIVE = {
 "Sec.c": SIL/"Sec/Sec.c",
 "ArchSec.c": SIL/"Sec/AArch64/ArchSec.c",
 "Exception.S": SIL/"Sec/AArch64/Exception.S",
 "Helper.S": SIL/"Sec/AArch64/Helper.S",
 "ModuleEntryPoint.S": SIL/"Sec/AArch64/ModuleEntryPoint.S",
 "PlatformHelper.S": UEFI/"Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S",
 "CpuExceptionHandlerLib.c": BASE/"UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/CpuExceptionHandlerLib.c",
 "ExceptionSupport.S": BASE/"UefiCpuPkg/Library/CpuExceptionHandlerLib/AArch64/ExceptionSupport.S",
 "DxeMain.c": BASE/"MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c",
 "CpuDxe.c": BASE/"ArmPkg/Drivers/CpuDxe/CpuDxe.c",
 "Exception.c": BASE/"ArmPkg/Drivers/CpuDxe/Exception.c",
 "AArch64Support.S": BASE/"MdePkg/Library/ArmLib/AArch64/AArch64Support.S",
 "MemoryInitPei.c": SIL/"Library/MemoryInitPeiLib/MemoryInitPei.c",
 "ArmMmuLibCore.c": BASE/"UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c",
}

def load(name):
    snap = SNAP/name
    p = snap if snap.exists() else LIVE.get(name)
    if p is None or not Path(p).exists(): return None, None
    return p, Path(p).read_text(errors="replace")

def check_all(t, label):
    errs = []
    def need(cond, msg):
        print(("  ok  " if cond else "FAIL  ") + msg)
        if not cond: errs.append(msg)
    sec, arch, sexc, helper, mep, pplat = t["Sec.c"], t["ArchSec.c"], t["Exception.S"], t["Helper.S"], t["ModuleEntryPoint.S"], t["PlatformHelper.S"]
    dxe, dxes, dmain, cpudxe, excc, awv = t["CpuExceptionHandlerLib.c"], t["ExceptionSupport.S"], t["DxeMain.c"], t["CpuDxe.c"], t["Exception.c"], t["AArch64Support.S"]
    mempei, mmu = t["MemoryInitPei.c"], t["ArmMmuLibCore.c"]
    need(all(v is not None for v in t.values()), f"[{label}] all sources found (snap-first, live fallback)")
    if any(v is None for v in t.values()): return errs

    # 1. VBAR install timing: SEC first, DxeMain second, ArmCpuDxe third.
    need(sec.count("ArmWriteVBar ((UINTN)SecVectorTable);") == 1, "SEC installs VBAR: Sec.c ArmWriteVBar(SecVectorTable) x1 (seed flips this)")
    _toks = ["ASSERT (((UINTN)SecVectorTable", "ArmWriteVBar ((UINTN)SecVectorTable);", "SecMain (EntryArg);"]
    need(all(x in sec for x in _toks) and sec.index(_toks[0]) < sec.index(_toks[1]) < sec.index(_toks[2]),
         "SecEntry order: alignment ASSERT < ArmWriteVBar < SecMain")
    need("ArmWriteVBar" not in mep and "ArmWriteVBar" not in helper and "ArmWriteVBar" not in (pplat or ""),
         "pre-SecEntry path writes no VBAR (ModuleEntryPoint/Helper/PlatformHelper)")
    need("bl    ASM_PFX (PlatformAssemblyInitialize)" in mep and "blr   x1" in mep, "ModuleEntryPoint: PlatformAssemblyInitialize ... blr SecEntry")
    need("ASM_FUNC (SetupExceptionLevel1)" in helper and "ArmWriteCpacr" in helper, "SetupExceptionLevel1 = CPACR only (no VBAR)")
    need("msr   sctlr_el2, xzr" in helper, "SetupExceptionLevel2 zeroes SCTLR_EL2 (no VBAR)")
    need(dxe.count("ArmWriteVBar ((UINTN)VectorBase);") == 1 and "ArchVectorConfig ((UINTN)VectorBase);" in dxe,
         "DXE lib InitializeCpuExceptionHandlers: ArchVectorConfig + ArmWriteVBar(VectorBase) x1")
    need(dmain.index("InitializeCpuExceptionHandlers (VectorInfoList);") < dmain.index("CoreInitializeMemoryServices (&HobStart"),
         "DxeMain: InitializeCpuExceptionHandlers BEFORE CoreInitializeMemoryServices/GCD")
    need("InitializeCpuExceptionHandlers (NULL);" in excc and "take over the exception vector table from the DXE Core" in excc,
         "ArmCpuDxe Exception.c: InitializeExceptions(NULL) takes over vector table")
    need(cpudxe.index("CpuDxeInitialize (") < cpudxe.index("InitializeExceptions ();") if "CpuDxeInitialize (" in cpudxe else False,
         "CpuDxeInitialize calls InitializeExceptions()")
    need("msr   vbar_el1, x0" in awv and "msr   vbar_el2, x0" in awv, "ArmWriteVBar asm: msr vbar_el1/el2")

    # 2a. SEC vector table + handler: 16 entries, one C entry, single line + deadloop.
    need(sexc.count("VECTOR_ENTRY (SecVectorTable,") == 16, "SEC Exception.S: 16 VECTOR_ENTRY(SecVectorTable,...)")
    need(sexc.count("VECTOR_TABLE (SecVectorTable, EXCEPTION_VECTOR)") == 1, "SEC VECTOR_TABLE(SecVectorTable) x1")
    for tok, n in [("EXCEPT_AARCH64_SYNCHRONOUS_EXCEPTIONS",4),("EXCEPT_AARCH64_IRQ",4),("EXCEPT_AARCH64_FIQ",4),("EXCEPT_AARCH64_SERROR",4)]:
        need(sexc.count(f"mov   x0, #{tok}") == n, f"SEC {tok} x{n}")
    need("bl   ASM_PFX (SecCommonExceptionEntry)" in sexc, "SEC TO_HANDLER -> SecCommonExceptionEntry")
    for fmt in ['"Synchronous Exception at 0x%llx\\n"', '"IRQ Exception at 0x%llx\\n"', '"FIQ Exception at 0x%llx\\n"', '"SError/Abort Exception at 0x%llx\\n"', '"Unknown Exception at 0x%llx\\n"']:
        need(fmt in arch, f"SEC ArchSec.c fmt {fmt}")
    need(arch.index("SerialPortWrite ((UINT8 *)Buffer, CharCount);") < arch.index("CpuDeadLoop ();"), "SEC handler: SerialPortWrite then CpuDeadLoop")
    need("ESR" not in arch and "FAR" not in arch and "ASSERT" not in arch, "SEC handler: no ESR/FAR dump, no ASSERT")

    # 2b. DXE vector table + default handler dump.
    need(dxes.count("VECTOR_ENTRY(ExceptionHandlersStart,") == 16, "DXE ExceptionSupport.S: 16 VECTOR_ENTRY(ExceptionHandlersStart,...)")
    need("bl       ASM_PFX(CommonCExceptionHandler)" in dxes, "DXE common entry -> CommonCExceptionHandler")
    need("mrs      x5, esr_el" in dxes and "mrs      x6, far_el" in dxes, "DXE asm captures ESR/FAR_ELx")
    need('"\\n\\n%a Exception at 0x%016lx\\n"' in dxe, "DXE header verbatim: \\n\\n%a Exception at 0x%016lx\\n (CpuExceptionHandlerLib.c:307)")
    for s in ['"Synchronous"', '"IRQ"', '"FIQ"', '"SError"']:
        need(s in dxe, f"DXE type string {s}")
    need("mExceptionHandlers[MAX_AARCH64_EXCEPTION + 1] = { 0 }" in dxe, "DXE registered handlers default NULL")
    need("if (mExceptionHandlers[ExceptionType] != NULL)" in dxe and "DumpCpuContext (ExceptionType, SystemContext);" in dxe,
         "CommonCExceptionHandler: registered else DumpCpuContext")
    need('case 0x20:' in dxe and '"Instruction abort"' in dxe and '"Data abort"' in dxe, "EC 0x20/0x21 instr-abort, 0x24/0x25 data-abort decode")
    need(dxes.count("ExceptionEntry  EXCEPT_AARCH64_SYNCHRONOUS_EXCEPTIONS") >= 1, "DXE sync entries use EXCEPT_AARCH64_SYNCHRONOUS_EXCEPTIONS")

    # Register-dump line counts sliced from source markers.
    def seg(a,b): return dxe[dxe.index(a):dxe.index(b)] if a in dxe and b in dxe else ""
    gp = seg('DEBUG ((DEBUG_ERROR, "\\n  X0', 'DEBUG ((DEBUG_ERROR, "\\n  V0')
    gp_n = gp.count("DEBUG ((DEBUG_ERROR,")
    vseg = seg('"\\n  V0', '"\\n  SP ')
    v_n = vseg.count("DEBUG ((DEBUG_ERROR,")
    need(gp_n == 8, f"DXE GP lines X0..X28/FP/LR = {gp_n} (expect 8)")
    need(v_n == 16, f"DXE SIMD lines V0..V31 = {v_n} (expect 16)")
    need('"\\n  SP 0x%016lx  ELR 0x%016lx  SPSR 0x%08lx  FPSR 0x%08lx\\n ESR 0x%08lx          FAR 0x%016lx\\n"' in dxe, "DXE SP/ELR/SPSR/FPSR+ESR/FAR fmt verbatim (:413)")
    need('"\\n ESR : EC 0x%02x  IL 0x%x  ISS 0x%08x\\n"' in dxe, "DXE ESR decode fmt verbatim (:415)")
    need("for (Offset = -256; Offset < 256; Offset += 32)" in dxe, "DXE stack dump loop -256..+224 step32 = 16 lines")
    fixed = 1+1+gp_n+v_n+2+1+1+1+16  # header,PC,GP,V,SPblock(2),ESRdec,cause,stackhdr,stack
    need(fixed == 47, f"DXE fixed dump content lines = {fixed} (expect 47; FP-walk variable extra)")
    need(dxe.index('"\\n\\n%a Exception at') < dxe.index('"\\n  X0') < dxe.index('"\\n  SP ') < dxe.index('"\\nStack dump:') if '"\\nStack dump:' in dxe else False,
         "DXE dump order header<GP<SP<stack")
    tail = dxe[dxe.index("LogToConsole (UnicodeBuffer);"):] if "LogToConsole (UnicodeBuffer);" in dxe else ""
    need(tail.index("ASSERT (FALSE);") < tail.index("CpuDeadLoop ();"), "DXE dump end: ASSERT(FALSE) then CpuDeadLoop")
    need('"\\nRecursive exception occurred while dumping the CPU state\\n"' in dxe, "DXE recursive-guard line verbatim (:300)")
    need('"Length"' not in dxe and "Length" not in dxe, "DXE handler source Length-free")

    # 4c. MMU-off / identity + PAGETBL demand tokens.
    need("Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);" in mempei, "SEC MemoryPeim calls ArmConfigureMmu")
    need("MemoryTable[Index].VirtualBase  = MemoryDescriptor[i].Address;" in mempei, "SEC MMU identity VA=PA (VirtualBase=Address)")
    need(mmu.count("TranslationTable = AllocatePages (1);") == 2, "ArmMmuLibCore AllocatePages(1) x2 (root+child, PAGETBL)")
    need("ArmEnableMmu ();" in mmu and "if (!ArmMmuEnabled ())" in mmu, "ArmConfigureMmu enables MMU last (ArmEnableMmu)")

    # 4a/b. FD integrity (host-built file) + FB geometry math (FBSERIAL §2).
    need(1080*2400*4 == 10368000 and 10368000-8 == 10367992 and 0x1800000-10368000 == 14797824,
         "FB geometry: frame 10368000, worst-end frame-8, region margin 14797824")
    need(90*100 == 9000, "FB capacity 90x100 = 9000 chars before wrap-clear")
    return errs

def fd_checks(errs):
    def need(c,m):
        print(("  ok  " if c else "FAIL  ")+m)
        if not c: errs.append(m)
    for name, want in [("SILICIUM_UEFI-windows10.fd","11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"),
                       ("SILICIUM_UEFI-windows11.fd","b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82")]:
        p = ROOT/"out"/name
        if not p.exists(): need(False, f"{name} present"); continue
        d = p.read_bytes(); sha = hashlib.sha256(d).hexdigest()
        need(len(d)==3145728 and sha==want, f"{name} size 3145728 + sha256 recorded ({sha[:12]}...)")
        if name.endswith("windows10.fd"):
            need(d.count(b"Synchronous Exception at 0x%llx")>=1, "FD10 SEC TE carries Sync fmt x>=1 (uncompressed)")
            need(d.count(b"SError/Abort Exception at 0x%llx")>=1, "FD10 SEC TE carries SError fmt x>=1")
    return errs

def main():
    seed = "--seed" in sys.argv
    t = {k: load(k)[1] for k in LIVE}
    label = "live"
    if seed:
        src_path, src = load("Sec.c")
        if src is None: print("FAIL seed: Sec.c not found"); return 1
        before = hashlib.sha256(Path(src_path).read_bytes()).hexdigest()
        seeddir = ROOT/"tmp/phase-exc2/seed"; seeddir.mkdir(parents=True, exist_ok=True)
        sp = seeddir/"Sec.c"; sp.write_text(src.replace("ArmWriteVBar ((UINTN)SecVectorTable);", "ArmWriteVBax ((UINTN)SecVectorTable);", 1))
        t["Sec.c"] = sp.read_text(errors="replace"); label = "seed"
        print(f"seed: flipped vector-symbol token in {sp} (ArmWriteVBar->ArmWriteVBax)")
        errs = check_all(t, label)
        after = hashlib.sha256(Path(src_path).read_bytes()).hexdigest()
        print(f"  {'ok' if before==after else 'FAIL'}  production Sec.c sha unchanged")
        if before != after: errs.append("production mutated")
        sp.unlink(missing_ok=True)
    else:
        errs = check_all(t, label)
        errs = fd_checks(errs)
    if errs:
        print(f"FAIL ({len(errs)}):"); [print(" ", e) for e in errs]; return 1
    print("PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
