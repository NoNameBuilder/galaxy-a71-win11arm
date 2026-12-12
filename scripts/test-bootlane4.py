#!/usr/bin/env python3
"""BOOTLANE4 harness: stdlib only, read-only. Exit 0 PASS / 1 FAIL."""
import hashlib, pathlib, re, sys
ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
SCRATCH = ROOT / "tmp/phase-bootlane4"
UEFI = pathlib.Path("/home/signalss/a71/uefi")
HAKIOS = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi")
fails = []
def chk(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
def read(p): return p.read_text(errors="ignore")
def lines(p): return read(p).splitlines()
def ln(p, n):
    ls = lines(p); return ls[n-1].strip() if 1 <= n <= len(ls) else ""
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

# ---- §1 R12 source (hakios clone pristine + patch) ----
MM_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
MM_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
for lbl, base in [("hakios", HAKIOS), ("uefi", UEFI)]:
    p = base / MM_REL
    chk(p.exists() and sha(p) == MM_SHA, f"MemoryMapLib {lbl} sha {MM_SHA[:8]}")
    chk(ln(p,36) == '{"DRAM Above Kernel", 0xA2B00000, 0x04D500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},', f"{lbl} MemoryMapLib:36 pristine Kernel")
    chk(ln(p,43) == '{"DRAM Above Payload", 0xF4000000, 0x0108B00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},', f"{lbl} MemoryMapLib:43 pristine Payload")
    chk(ln(p,48) == '{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},', f"{lbl} MemoryMapLib:48 pristine heap")
MM = HAKIOS / MM_REL
mm_tls = lines(MM)
desc = [l for l in mm_tls if l.strip().startswith('{"')]
chk(len(desc) == 71, f"pristine descriptor count 71 (got {len(desc)})")

PATCH_R12 = ROOT / "patches/a71pkg-memmap-reserved2.patch"
chk(ln(PATCH_R12,1).endswith("a/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"), "reserved2 patch header :1")
pl = lines(PATCH_R12)
plus = [l[1:].strip() for l in pl if l.startswith('+  {"')]
minus = [l[1:].strip() for l in pl if l.startswith('-  {"')]
chk(len(plus) == 13, f"R12 '+' descriptor lines 13 (got {len(plus)})")
chk(len(minus) == 2, f"R12 '-' descriptor lines 2 (got {len(minus)})")
chk(ln(PATCH_R12,18) == '+  {"DRAM Above Kernel", 0xA2B00000, 0x01500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},', "reserved2:18 seg1")
chk(ln(PATCH_R12,19) == '+  {"CDSP SEC", 0xA4000000, 0x00C00000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},', "reserved2:19 CDSP SEC")
chk(ln(PATCH_R12,27) == '+  {"DRAM Above Kernel", 0xE7800000, 0x08800000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},', "reserved2:27 Kernel seg5")
chk(ln(PATCH_R12,40) == '+  {"DRAM Above Payload", 0xF4000000, 0x0C000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},', "reserved2:40 Payload seg1")
chk(ln(PATCH_R12,41) == '+  {"SEC DEBUG RDX", 0x100000000, 0x05900000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},', "reserved2:41 SEC DEBUG RDX")
chk(ln(PATCH_R12,42) == '+  {"DRAM Above Payload", 0x105900000, 0xF7200000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},', "reserved2:42 Payload seg2")
# in-memory patched-alone construction: block1 (10) replaces minus[0], block2 (3) replaces minus[1]
def tuples(ls):
    s = []
    for l in ls:
        m = re.search(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+)', l)
        if m: s.append((m.group(1), int(m.group(2),16), int(m.group(3),16)))
    return s
blocks = [plus[:10], plus[10:]]
res, bi = [], 0
for l in mm_tls:
    if l.strip() in minus:
        for b in blocks[bi]: res.append("  " + b)
        bi += 1
    else:
        res.append(l)
patched_desc = [l for l in res if l.strip().startswith('{"')]
chk(len(patched_desc) == 82, f"patched-alone count 82=71-2+13 (got {len(patched_desc)})")
tp, tpa = set(tuples(mm_tls)), set(tuples(res))
chk(len(tpa - tp) == 13, f"patched-alone new tuples 13 (got {len(tpa-tp)})")
chk(len(tp - tpa) == 2, f"patched-alone superseded 2 (got {len(tp-tpa)})")
chk(any(l.strip().startswith('{"DXE Heap"') and "0x97700000" in l for l in res), "patched-alone heap :48 untouched by R12")
# heap relation per R12 entry
HEAP_A, HEAP_E = 0x9A917000, 0x9A917000 + 0x012E9000
inside = adjacent = outside = 0
min_gap = None
for name, a, l in tuples(plus):
    e = a + l
    if a >= HEAP_A and e <= HEAP_E: inside += 1
    elif a == HEAP_E or e == HEAP_A: adjacent += 1
    else:
        outside += 1
        gap = (a - HEAP_E) if a >= HEAP_E else (HEAP_A - e)
        min_gap = gap if min_gap is None else min(min_gap, gap)
chk(inside == 0 and adjacent == 0 and outside == 13, f"R12 vs heap inside0/adjacent0/outside13 (got {inside}/{adjacent}/{outside})")
chk(min_gap == 0x6F00000, f"R12 nearest gap to heap 0x6F00000 (got {hex(min_gap or 0)})")
chk(HEAP_E == 0x9BC00000, "FD16 heap end 0x9BC00000")

# ---- §2 el3-cnt ----
PATCH_EL3 = ROOT / "patches/el3-cnt-enable.patch"
chk(ln(PATCH_EL3,1).endswith("a/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"), "el3 patch header :1")
chk(ln(PATCH_EL3,19) == "+  mrs   x0, cntfrq_el0", "el3:19 mrs")
chk(ln(PATCH_EL3,20) == "+  cbnz  x0, 2f", "el3:20 cbnz if-nonzero-skip")
chk(ln(PATCH_EL3,21) == "+  ldr   x0, =19200000", "el3:21 value 19200000")
chk(ln(PATCH_EL3,22) == "+  msr   cntfrq_el0, x0", "el3:22 msr")
chk(read(PATCH_EL3).count("cntfrq_el0") == 2 and read(PATCH_EL3).count("19200000") == 1, "el3 patch token counts cntfrq x2 / 19200000 x1")
HELPER = UEFI / "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
chk(sha(HELPER) == "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8", "live PlatformHelper.S sha")
chk(ln(HELPER,8) == "ASM_FUNC (PlatformAssemblyInitialize)" and ln(HELPER,9) == "// Nothing to do Here." and ln(HELPER,10) == "ret", "live PlatformHelper.S:8-10 stub")
ht = read(HELPER)
chk(ht.count("cntfrq_el0") == 0 and ht.count("cnthctl_el2") == 0 and ht.count("19200000") == 0, "live PlatformHelper.S cntfrq/cnthctl/19200000 x0")
chk(len(list(HAKIOS.rglob("PlatformHelper.S"))) == 0, "hakios overlay PlatformHelper.S x0 files")
for lbl, scope, nf in [("MooreaPkg", UEFI/"Silicon/Qualcomm/MooreaPkg", 5), ("a71Pkg", UEFI/"Platforms/Samsung/a71Pkg", 13)]:
    files = [p for p in scope.rglob("*") if p.is_file() and p.suffix in (".S",".c",".h",".inc",".dsc")]
    cc = sum(read(p).count("cntfrq_el0") for p in files)
    nn = sum(read(p).count("19200000") for p in files)
    chk(len(files) == nf and cc == 0 and nn == 0, f"scoped {lbl} {nf} files cntfrq_el0=0 19200000=0 (got {len(files)}/{cc}/{nn})")
# FD2 stack patches touch neither site nor tokens
for pf in ["a71pkg-windows-acpi.patch", "a71pkg-moorea-fixed-acpi.patch"]:
    t = read(ROOT/"patches"/pf)
    chk(t.count("cntfrq") == 0 and t.count("19200000") == 0 and t.count("PlatformHelper") == 0 and t.count("MemoryMapLib") == 0 and t.count("PcdImageLargeAddressLoad") == 0, f"FD2 patch {pf} cntfrq/PlatformHelper/MemoryMapLib/LargeAddress x0")
FD14 = ROOT / "patches/fd14-stack.patch"
chk("PATCH_CNT" in read(FD14) and "el3-cnt-enable" in read(FD14), "fd14-stack introduces el3 (post-FD2)")
# caller chain live lines + order
MOD = UEFI / "Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S"
SEC = UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
FB = UEFI / "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c"
chk(ln(MOD,15) == "ASM_FUNC (_ModuleEntryPoint)" and ln(MOD,23) == "bl    ASM_PFX (PlatformAssemblyInitialize)", "ModEntry:15/:23 PlatformAssemblyInitialize")
chk(ln(MOD,51) == "mov   sp, x2" and ln(MOD,70) == "blr   x1" and ln(MOD,63) == "ldr   x1, =ASM_PFX (SecEntry)", "ModEntry:51 sp / :63 SecEntry / :70 blr")
chk(23 < 51 < 70, "order ModEntry 23<51<70")
chk(ln(SEC,93) == "SecMain (" and ln(SEC,100) == "PlatformInitialize ();" and ln(SEC,104) == "Status = SerialPortInitialize ();" and ln(SEC,110) == "PrintFirmwareVersion ();" and ln(SEC,118) == "Status = InitializeMemory ();", "SecMain:100<104<110<118")
chk(100 < 104 < 110 < 118, "order SecMain 100<104<110<118")
chk(ln(SEC,40) == "PrintFirmwareVersion (VOID)" and ln(SEC,46) == 'DEBUG ((EFI_D_WARN, "\\n"));' and ln(SEC,183) == "SecMain (EntryArg);", "Sec.c:40/:46 first DEBUG / :183 SecMain call")
chk(ln(FB,108) == "MicroSecondDelay (FB_DELAY_US);", "FrameBuffer.c:108 MicroSecondDelay")

# ---- §3 R14 ----
DSC_SHA = "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"
for lbl, base in [("hakios", HAKIOS), ("uefi", UEFI)]:
    dsc = base / "Platforms/Samsung/a71Pkg/a71.dsc"
    chk(sha(dsc) == DSC_SHA, f"a71.dsc {lbl} sha")
    chk(ln(dsc,63) == "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE", f"{lbl} a71.dsc:63 FALSE")
    chk(ln(dsc,52) == "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0", f"{lbl} a71.dsc:52 BootTimeOut 0")
INC = UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
chk(read(INC).count("PcdImageLargeAddressLoad") == 0, "SiliciumPkg.dsc.inc PcdImageLargeAddressLoad x0")
chk(ln(INC,89) == "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|3", "SiliciumPkg.dsc.inc:89 BootTimeOut 3")
chk(len(list(HAKIOS.rglob("SiliciumPkg.dsc.inc"))) == 0, "hakios overlay SiliciumPkg.dsc.inc x0 files")
DEC = UEFI / "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec"
chk(ln(DEC,1366) == "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|TRUE|BOOLEAN|0x30001059", "MdeModulePkg.dec:1366 TRUE default")
SISTER = ROOT / "patches/a71pkg-mu-sister-sync.patch"
chk(ln(SISTER,37) == "-  gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE", "mu-sister:37 removes FALSE")
chk(ln(SISTER,20) == "-  gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0", "mu-sister:20 removes BootTimeOut 0")
added_assign = [l for l in lines(SISTER) if l.startswith("+") and not l.startswith("+  #") and "PcdImageLargeAddressLoad|" in l]
chk(len(added_assign) == 0, "mu-sister adds no PcdImageLargeAddressLoad assignment")

# ---- prior-audit tokens ----
def audit_tokens(fname, tokens):
    p = ROOT / fname
    if not p.exists(): chk(False, f"{fname} exists"); return
    t = read(p)
    for tok in tokens: chk(tok in t, f"{fname} token: {tok[:70]}")
audit_tokens("MEMMAP1-AUDIT.md", ["R12=13", "21 FD16-only", "0x9A917000+0x012E9000"])
audit_tokens("MEMMAPSPLIT1-AUDIT.md", ["FD16 89, r08rev 88, r11rev 86, r09rev 87", "89−1=88", "89−3=86", "89−3+1=87", "R08=1"])
audit_tokens("CNTFRQ1-AUDIT.md", ["FD2 patch=NO assert=YES", "FD16 patch=YES assert=YES", "0x73030"])
audit_tokens("BOOTLANE1-AUDIT.md", ["PrintFirmwareVersion", "MicroSecondDelay (FB_DELAY_US)"])
audit_tokens("BOOTLANE3-AUDIT.md", ["BOOTLANE3-NAMED", "A966CC4F-EE6C-424D-A762-8ED3B5A4A501", "47861DFF-556F-4269-9B28-062EC3ECB30D", "NO-DISPATCH-EFFECT-APRIORI-BYPASS", "0a5305fb"])
audit_tokens("FD17BIN1-AUDIT.md", ["only non-build-path code", "DisplayDxe DEPEX"])
audit_tokens("FD2-REPORT.md", ["a71pkg-windows-acpi.patch", "a71pkg-moorea-fixed-acpi.patch"])

AUDIT_TOKENS = [
 "BOOTLANE4-NAMED",
 "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
 '{"DRAM Above Kernel", 0xA2B00000, 0x04D500000',
 '{"DRAM Above Payload", 0xF4000000, 0x0108B00000',
 '{"CDSP SEC", 0xA4000000, 0x00C00000',
 '{"SEC DEBUG RDX", 0x100000000, 0x05900000',
 "0 inside / 0 adjacent / 13 outside",
 "89−1=88", "89−3=86", "89−3+1=87",
 "19200000",
 "cbnz  x0, 2f",
 "msr   cntfrq_el0, x0",
 "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8",
 "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE",
 "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|TRUE|BOOLEAN|0x30001059",
 "A966CC4F-EE6C-424D-A762-8ED3B5A4A501",
 "47861DFF-556F-4269-9B28-062EC3ECB30D",
 "r08rev 88", "r11rev 86", "r09rev 87",
 "0x9A917000+0x012E9000",
]
def check_audit(path, label):
    t = read(path)
    for tok in AUDIT_TOKENS: chk(tok in t, f"{label} token: {tok[:60]}")

if "--seed" in sys.argv:
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed = SCRATCH / "seed-BOOTLANE4-AUDIT.md"
    seed.write_text(read(ROOT/"BOOTLANE4-AUDIT.md").replace("19200000", "19200001"))
    print(f"SEED wrote {seed} (19200000 -> 19200001)")
    check_audit(seed, "seeded-audit")
    for f in SCRATCH.glob("*"): f.unlink()
    SCRATCH.rmdir()
    print(f"SEED scratch removed, exists={SCRATCH.exists()}")
else:
    check_audit(ROOT/"BOOTLANE4-AUDIT.md", "audit")

if fails:
    print(f"RESULT FAIL ({len(fails)} failures)")
    sys.exit(1)
print("RESULT PASS")
sys.exit(0)
