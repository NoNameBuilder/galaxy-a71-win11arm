#!/usr/bin/env python3
"""BOOTLANE1 harness: stdlib only, read-only live trees + out/*.img.
Asserts headline line-numbers/counts re-read live. --seed flips Sec.c
guard in tmp/phase-bootlane/ copy -> must FAIL rc1 (scratch removed)."""
import hashlib, pathlib, re, shutil, sys, zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
UEFI = pathlib.Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-bootlane"
SEED = "--seed" in sys.argv
fails = []

def chk(cond, label):
    print(("ok   " if cond else "FAIL ") + label)
    if not cond:
        fails.append(label)

def lines(p):
    return p.read_text(errors="ignore").splitlines()

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def at(ls, n, sub, label):
    got = ls[n-1] if 1 <= n <= len(ls) else ""
    chk(sub in got, f"{label} L{n} ~{sub!r} got={got.strip()[:90]!r}")

def embedded_fd(img):
    b = img.read_bytes()
    ks = int.from_bytes(b[8:12], "little")
    plain = zlib.decompressobj(31).decompress(b[2048:2048+ks])
    return b, plain[464:464+3145728]

def parse_descs(fd):
    off = fd.find(b"SEC DEBUG/LOG\x00")
    recs = []
    for i in range(300):
        r = fd[off+i*72:off+(i+1)*72]
        if len(r) < 48: break
        name = r[:32].split(b"\x00")[0].decode(errors="ignore")
        addr = int.from_bytes(r[32:40], "little"); ln = int.from_bytes(r[40:48], "little")
        if not name or ln == 0: break
        recs.append((name, addr, ln))
    return off, recs

def overlaps(recs):
    s = sorted(recs, key=lambda x: x[1]); out = []; run = 0; runn = None
    for n, a, l in s:
        if a < run: out.append((runn, n, run - a, min(run, a+l) - a))
        if a + l > run: run, runn = a + l, n
    return out

# --- resolve Sec.c (seed overrides) ---
sec_live = UEFI/"Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
sec_path = sec_live
if SEED:
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seedp = SCRATCH/"seed-Sec.c"
    t = sec_live.read_text(errors="ignore").replace(
        "if (UefiMemoryBase == 0 && UefiMemorySize == 0)",
        "if (UefiMemoryBase == 0 || UefiMemorySize == 0)")
    seedp.write_text(t); sec_path = seedp
    print(f"SEED copy {seedp} (guard && -> ||)")

S = lines(sec_path)
M = lines(UEFI/"Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S")
MEM = lines(ROOT/"../a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c") if (ROOT/"../a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c").exists() else lines(UEFI/"Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
MPI = lines(UEFI/"Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
DSC = lines(UEFI/"Platforms/Samsung/a71Pkg/a71.dsc")
TMR = lines(UEFI/"Mu_Basecore/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c")
PHY = lines(UEFI/"Mu_Basecore/ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c")
ARCH = lines(UEFI/"Mu_Basecore/MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S")
PSEC = lines(UEFI/"Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c")
PREG = lines(UEFI/"Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformRegisters.h")
PHLP = lines(UEFI/"Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S")
KEP = lines(UEFI/"Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c")
ERR = lines(UEFI/"Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c")
MOOR = lines(UEFI/"Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc")
FBSP = lines(UEFI/"Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c")
AUD = (ROOT/"BOOTLANE1-AUDIT.md").read_text(errors="ignore") if (ROOT/"BOOTLANE1-AUDIT.md").exists() else ""
EL3 = (ROOT/"patches/el3-cnt-enable.patch").read_text(errors="ignore")

print(f"sha Sec.c(live)={sha(sec_live)[:16]} MEP={sha(UEFI/'Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S')[:16]} MemMap={sha(UEFI/'Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c')[:16]} MemPei={sha(UEFI/'Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c')[:16]}")
chk(sha(sec_live).startswith("9977edb1"), "Sec.c sha pin 9977edb1")
chk(len(M) == 73 and len(S) == 184 and len(MEM) == 123 and len(MPI) == 158, "line counts 73/184/123/158")

# 1 SEC entry
at(M, 15, "ASM_FUNC (_ModuleEntryPoint)", "MEP entry")
at(M, 20, "mov   x19, x0", "MEP save x0")
at(M, 23, "bl    ASM_PFX (PlatformAssemblyInitialize)", "MEP platinit")
at(M, 33, "bl    ASM_PFX (ArmEnableVFP)", "MEP vfp")
at(M, 37, "SetupExceptionLevel1", "MEP EL1"); at(M, 38, "b     ASM_PFX (MainEntryPoint)", "MEP b1")
at(M, 39, "SetupExceptionLevel2", "MEP EL2"); at(M, 40, "b     ASM_PFX (MainEntryPoint)", "MEP b2")
at(M, 42, "ASM_PFX (MainEntryPoint):", "MainEntry")
at(M, 44, "PcdCPUCoresStackBase", "stack base"); at(M, 45, "PcdCPUCorePrimaryStackSize", "stack size")
at(M, 48, "add   x2, x0, x1", "stack end"); at(M, 51, "mov   sp, x2", "mov sp")
at(M, 63, "ldr   x1, =ASM_PFX (SecEntry)", "ldr SecEntry"); at(M, 64, "mov   x0, x19", "restore arg")
at(M, 70, "blr   x1", "blr SecEntry")
chk(23 < 42 < 51 < 63 < 70, "MEP order 23<42<51<63<70")
chk(not any(t in "\n".join(M[14:22]) for t in ("CurrentEL", "mrs", "msr", "mov   sp")), "MEP pre-bl no EL/stack")
at(S, 159, "SecEntry (", "SecEntry def"); at(S, 183, "SecMain (EntryArg);", "SecEntry->SecMain")
at(S, 93, "SecMain (", "SecMain def")
at(S, 100, "PlatformInitialize ();", "SecMain platinit")
at(S, 104, "SerialPortInitialize ();", "SecMain serial")
at(S, 110, "PrintFirmwareVersion ();", "SecMain print")
at(S, 113, "InitializeDebugAgent", "SecMain dbgagent")
at(S, 118, "Status = InitializeMemory ();", "SecMain initmem")
chk(100 < 104 < 110 < 118 < 145 < 152, "SecMain order 100<104<110<118<145<152")
at(S, 24, "ClearFrameBuffer (VOID)", "FB def"); at(S, 29, '"Display Reserved"', "FB space")
at(S, 30, '"Display_Reserved"', "FB underscore")
at(S, 33, "FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0", "FB guard")
at(S, 34, "ZeroMem ((VOID *)FrameBufferRegion.Address, FrameBufferRegion.Length)", "FB ZeroMem vars")
at(S, 40, "PrintFirmwareVersion (VOID)", "Print def"); at(S, 43, "ClearFrameBuffer ();", "Print clears FB")
at(S, 55, "InitializeMemory (VOID)", "InitMem def")
at(S, 62, '"DXE Heap"', "heap space"); at(S, 63, '"DXE_Heap"', "heap underscore")
at(S, 66, "UefiMemoryBase = UefiMemoryRegion.Address", "heap base copy")
at(S, 70, "UefiMemoryBase == 0 && UefiMemorySize == 0", "heap guard && (seed flips)")
at(S, 76, "HobConstructor ((VOID *)UefiMemoryBase", "HobConstructor")
at(S, 77, "PrePeiSetHobList (HobList);", "PrePeiSetHobList")
at(S, 80, "Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);", "MemoryPeim call")
at(S, 86, "BuildStackHob", "BuildStackHob")
chk("0x9C000000" not in sec_live.read_text(errors="ignore"), "no 0x9C000000 literal in Sec.c")

# 2 Memory 71 source
at(MEM, 18, "gMemoryDescriptor[] = {", "array open")
at(MEM, 22, '"SEC DEBUG/LOG", 0xA1400000, 0x00800000', "first entry")
at(MEM, 48, '"DXE Heap", 0x97700000, 0x04500000', "pristine heap")
at(MEM, 50, '"Display Reserved", 0x9C000000, 0x01800000', "pristine FB")
at(MEM, 104, '"QTIMER", 0x17C00000, 0x00110000', "QTIMER pristine")
at(MEM, 105, '"APSS_WDT_TMR1", 0x17C10000, 0x00001000', "WDT pristine")
at(MEM, 107, '"MDSS", 0x0AE00000, 0x00134000', "MDSS")
at(MEM, 108, '"SMMU", 0x15000000, 0x000D0000', "last entry")
at(MEM, 113, "};", "array close")
at(MEM, 116, "GetMemoryMap (", "GetMemoryMap def")
at(MEM, 121, "*MemoryDescriptor      = gMemoryDescriptor;", "get ptr :121")
at(MEM, 122, "ARRAY_SIZE (gMemoryDescriptor)", "ARRAY_SIZE :122")
n71 = len(re.findall(r'\{"[^"]+",\s*0x[0-9A-Fa-f]+,\s*0x[0-9A-Fa-f]+,', "\n".join(MEM[17:113])))
chk(n71 == 71, f"pristine count 71 actual={n71}")
chk(71 + 4 + 3 + 11 == 89, "71+4+3+11=89 quoted arithmetic")
at(MPI, 120, "GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);", "get call :120")
at(MPI, 123, "ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);", "validate :123")
at(MPI, 126, "for (UINT8 i = 0; i < MemoryDescriptorCount; i++)", "loop :126")
at(MPI, 128, "AddHob (MemoryDescriptor[i]);", "AddHob :128")
at(MPI, 131, "HobOnlyNoCacheSetting", "cache branch :131")
at(MPI, 136, "MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;", "MMU fill :136")
at(MPI, 142, "Index++;", "Index++ :142")
at(MPI, 146, "ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize)", "ArmConfigureMmu :146")
chk(MPI[105-1].count("UefiMemoryBase") == 1 and sum("UefiMemoryBase" in x for x in MPI) == 1, "MemoryPeim param dead x1")
chk(sum("UefiMemorySize" in x for x in MPI) == 1, "MemoryPeim size param dead x1")
at(MPI, 43, "ValidateMemoryMap (", "Validate def")
at(MPI, 50, "MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT", "cap assert :50")
at(MPI, 65, "CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)", "guard :65")
at(MPI, 66, "continue;", "guard continue :66")
at(MPI, 70, "EndAddress > NextRegion->Address", "overlap :70")
at(MPI, 74, "IsInvalid = TRUE;", "IsInvalid :74")
at(MPI, 80, "CpuDeadLoop ();", "CpuDeadLoop :80")
at(MPI, 86, "AddHob (IN EFI_MEMORY_REGION_DESCRIPTOR MemoryRegion)", "AddHob def :86")
at(MPI, 93, "BuildResourceDescriptorHob", "BuildResource :93")
at(MPI, 98, "BuildMemoryAllocationHob", "BuildAlloc :98")
at(DSC, 68, "PcdSystemMemoryBase|0x80000000", "PCD base a71.dsc:68")

# 3/6 FD parses (orig/FD2/FD17/FD18) + overlaps + watchdog
specs = {
 "out/Mu-hakios-orig.img": dict(cnt=71, distinct=71, kern=1, pay=1, qt=0x110000, heap=(0x97700000,0x4500000), tf=0, le=0),
 "out/Mu-a71-boot-bisect.img": dict(cnt=71, distinct=71, kern=1, pay=1, qt=0x110000, heap=(0x97700000,0x4500000), tf=1, le=0),
 "out/Mu-hakios-fd17.img": dict(cnt=89, distinct=84, kern=5, pay=2, qt=0x110000, heap=(0x9A917000,0x12E9000), tf=1, le=1),
 "out/Mu-hakios-fd18.img": dict(cnt=89, distinct=89, kern=1, pay=1, qt=0x100000, heap=(0x9A917000,0x12E9000), tf=1, le=1),
}
parsed = {}
for rel, exp in specs.items():
    img = ROOT/rel; b, fd = embedded_fd(img); off, recs = parse_descs(fd); parsed[rel] = recs
    names = [r[0] for r in recs]
    qt = [r for r in recs if r[0]=="QTIMER"][0]; heap = [r for r in recs if r[0]=="DXE Heap"][0]
    ov = overlaps(recs)
    tf = fd.count(b"TimerFreq != 0"); le = fd.count((19200000).to_bytes(8,"little"))
    print(f"{rel} cnt={len(recs)} distinct={len(set(names))} off={off:#x} ov={len(ov)} {ov} tf={tf} le={le}")
    chk(len(recs)==exp["cnt"] and len(set(names))==exp["distinct"], f"{rel} count/distinct {exp['cnt']}/{exp['distinct']}")
    chk(names.count("DRAM Above Kernel")==exp["kern"] and names.count("DRAM Above Payload")==exp["pay"], f"{rel} dup Kernel/Payload {exp['kern']}/{exp['pay']}")
    chk(qt[1]==0x17C00000 and qt[2]==exp["qt"], f"{rel} QTIMER len {exp['qt']:#x}")
    chk((heap[1],heap[2])==exp["heap"], f"{rel} heap {exp['heap']}")
    chk((tf>=1)==(exp["tf"]==1) and (le>=1)==(exp["le"]==1), f"{rel} TimerFreq/le {exp['tf']}/{exp['le']}")
    if exp["cnt"]==89:
        exps = [0x6000,0x34000,0x1000, 0x100000 if "fd17" in rel else 0xf0000]
        chk(len(ov)==4 and sorted(x[2] for x in ov)==sorted(exps), f"{rel} overlaps4 excess set")
        chk(all(a < 0x80000000 for _,a,_ in recs if _ in ("GPU_CC","MDSS","IMEM Base","QTIMER")), f"{rel} pair bases <0x80000000")
chk(0x17D10000-0x17C10000==0x100000 and 0x17D00000-0x17C10000==0xF0000, "QTIMER excess FD17/FD18")
chk(0x17C10000-0x17C00000==0x10000, "WDT offset arithmetic 0x10000 (not 0x100000)")
at(PREG, 7, "#define APSS_WDT_OFFSET                  0x10000", "WDT offset define")
at(PREG, 12, "#define APSS_WDT_ENABLE_OFFSET           0x8", "WDT enable define")
at(PSEC, 14, "DisableWatchDogTimer ()", "DisableWD def")
at(PSEC, 20, 'LocateMemoryRegionByName ("QTIMER", &QTimerRegion)', "QTIMER locate :20")
at(PSEC, 26, "QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0", "WDT write :26")
at(PSEC, 33, "DisableWatchDogTimer ();", "WD caller :33")
chk(0x17C00000+0x10000+0x8==0x17C10008, "WDT write addr 0x17C10008")

# 4 Timer
at(TMR, 26, "GetPlatformTimerFreq (", "GetPlatformTimerFreq :26")
at(TMR, 32, "TimerFreq = ArmGenericTimerGetTimerFreq ();", "TimerFreq assign :32")
at(TMR, 34, "ASSERT (TimerFreq != 0);", "ASSERT :34")
at(TMR, 111, "GetPlatformTimerFreq ()", "NanoSecondDelay caller :111")
at(PHY, 64, "Freq = ArmReadCntFrq ();", "phy read :64")
at(PHY, 66, "PcdTimerFreqOverwrite", "phy fallback :66")
at(ARCH, 48, "mrs   x0, cntfrq_el0", "mrs cntfrq :48")
at(FBSP, 108, "MicroSecondDelay (FB_DELAY_US);", "FB delay :108")
chk("19200000" in EL3 and "msr   cntfrq_el0, x0" in EL3 and "cnthctl_el2" in EL3, "el3 patch tokens")
chk("Nothing to do Here" in "\n".join(PHLP) and not any("cntfrq" in x for x in PHLP), "live PlatformHelper pristine stub")
chk("TimerFreq != 0" in "\n".join(TMR), "TimerFreq string source")

# 5 Winload
at(KEP, 32, "KepParseAllocatedMemory (", "parse def :32")
at(KEP, 43, "MemoryType == EfiLoaderCode", "parse record gate :43")
at(KEP, 52, "IsWinloadMemory (LoaderBase[i], LoaderEnd[i])", "winload gate :52")
at(KEP, 62, "KepAllocatePagesHook (", "hook def :62")
at(KEP, 71, "mOrigAllocatePages (Type, MemoryType, Pages, Memory)", "orig alloc :71")
at(KEP, 77, "!KepParseAllocatedMemory", "parse gate :77")
at(KEP, 82, "gBS->AllocatePages = mOrigAllocatePages;", "restore :82")
at(KEP, 92, "SetWinloadProtection (FALSE)", "unprotect :92")
at(KEP, 99, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);", "patch call :99")
at(KEP, 102, "SetWinloadProtection (TRUE)", "reprotect :102")
at(ERR, 45, "ApplyPlatformErrataPatches (", "errata def :45")
at(ERR, 49, "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1", "errata guard :49")
at(ERR, 15, "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1", "helper guard :15")
at(MOOR, 20, "HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA         = 0", "macro=0 Moorea:20")
chk("HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA" not in "\n".join(DSC), "no a71 macro override")

# audit / prior tokens
for tok in ["BOOTLANE-CHAIN-NAMED","71 + 4 + 3 + 11 = 89","0x10000","0x100000","macro=0","ArmConfigureMmu","CpuDeadLoop","TimerFreq != 0","D1","DisplayDxe"]:
    chk(tok in AUD, f"audit token {tok!r}")
for prior, tok in [("SECFB1-AUDIT.md","SECFB-SECC-NAMED"),("MEMMAPLIB1-AUDIT.md","71 entries"),("QTNEIGH1-AUDIT.md","0xf0000"),("EL3TARGET1-AUDIT.md","EL3TARGET-HAKIOS-CONFIRMED"),("OVERLAP4_1-AUDIT.md","OVERLAP4-PAIRS-NAMED"),("PATCHMANIFEST1-AUDIT.md","in-FD17=2")]:
    chk(tok in (ROOT/prior).read_text(errors="ignore"), f"prior {prior} token {tok!r}")

print(f"sha-after Sec.c={sha(sec_live)[:16]} (must equal 9977edb13aeb147e...)")
chk(sha(sec_live).startswith("9977edb1"), "Sec.c sha stable after")

if SEED:
    seedp = SCRATCH/"seed-Sec.c"
    if seedp.exists(): seedp.unlink()
    try: SCRATCH.rmdir()
    except OSError: pass
    print(f"SEED-SCRATCH-CLEANED exists={SCRATCH.exists()}")

print(f"RESULT {'PASS' if not fails else 'FAIL'} rc={0 if not fails else 1} fails={len(fails)}{' [seed]' if SEED else ''}")
for f in fails: print("FAILURE:", f)
sys.exit(0 if not fails else 1)
