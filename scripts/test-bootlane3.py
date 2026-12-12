#!/usr/bin/env python3
"""BOOTLANE3 harness: stdlib only, read-only. Exit 0 PASS / 1 FAIL / 2 ERR."""
import hashlib, pathlib, sys
ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
SCRATCH = ROOT / "tmp/phase-bootlane3"
FEED = pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
UEFI = pathlib.Path("/home/signalss/a71/uefi")
HAKIOS = pathlib.Path("/home/signalss/a71/hakios-devices/a71/uefi")
fails = []
def chk(cond, msg):
    print(("OK   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
def read(p): return p.read_text(errors="ignore")
def lines(p): return read(p).splitlines()
def ln(p, n):  # 1-based stripped
    ls = lines(p); return ls[n-1].strip() if 1 <= n <= len(ls) else ""
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

ARCH_FEED = FEED/"ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c"
ARCH_UEFI = UEFI/"Mu_Basecore/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c"
SHA_ARCH = "0a5305fb658fdc562e33e09d0e6c80a0b5f44fcf97b71d8ad4a70512254d8035"
for lbl, p in [("feed", ARCH_FEED), ("uefi", ARCH_UEFI)]:
    chk(p.exists() and sha(p) == SHA_ARCH and p.stat().st_size == 6228, f"ArmArchTimerLib {lbl} sha/size {SHA_ARCH[:8]}")
    chk(ln(p,26) == "GetPlatformTimerFreq (", f"{lbl} :26 GetPlatformTimerFreq")
    chk(ln(p,30) == "UINTN  TimerFreq;", f"{lbl} :30 decl")
    chk(ln(p,32) == "TimerFreq = ArmGenericTimerGetTimerFreq ();", f"{lbl} :32 call")
    chk(ln(p,34) == "ASSERT (TimerFreq != 0);", f"{lbl} :34 ASSERT")
    chk(ln(p,36) == "return TimerFreq;", f"{lbl} :36 return")
    seg = lines(p)[22:36]
    chk(sum(1 for l in seg if l.strip().startswith("#")) == 0, f"{lbl} lines23-36 #if count 0")
    chk(read(p).count("ASSERT (TimerFreq != 0);") == 1, f"{lbl} ASSERT count 1")
chk(len(list(HAKIOS.rglob("ArmArchTimerLib.c"))) == 0, "hakios overlay ArmArchTimerLib.c x0")

for lbl, base in [("hakios", HAKIOS), ("uefi", UEFI)]:
    dsc = base/"Platforms/Samsung/a71Pkg/a71.dsc"
    chk(ln(dsc,133) == "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf", f"{lbl} a71.dsc:133 SecLog")
    inf = base/"Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf"
    chk(read(inf).count("[LibraryClasses]") == 0 and read(inf).count("TimerLib") == 0, f"{lbl} SecLog.inf no LibraryClasses/TimerLib")
inf_h = HAKIOS/"Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf"
inf_u = UEFI/"Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf"
chk(sha(inf_h) == sha(inf_u), "SecLog.inf hakios==uefi sha")
seclog_c = HAKIOS/"Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.c"
t = read(seclog_c)
chk(t.count("TimerLib") == 0 and t.count("MicroSecondDelay") == 0 and t.count("ASSERT") == 0, "SecLog.c TimerLib/MicroSecondDelay/ASSERT x0")
FB_INF = UEFI/"Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf"
chk(ln(FB_INF,21) == "MemoryMapHelperLib" and ln(FB_INF,22) == "TimerLib", "FrameBuffer.inf:21-22 MemoryMapHelperLib/TimerLib")
FB_C = UEFI/"Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c"
chk(ln(FB_C,5) == "#include <Library/TimerLib.h>" and ln(FB_C,108) == "MicroSecondDelay (FB_DELAY_US);", "FrameBuffer.c:5/:108 TimerLib use")

PHY_FEED = FEED/"ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c"
PHY_UEFI = UEFI/"Mu_Basecore/ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c"
chk(ln(PHY_FEED,58) == "ArmGenericTimerGetTimerFreq (" and ln(PHY_FEED,62) == "return ArmReadCntFrq ();", "feed Phy:58/:62 plain return")
chk(read(PHY_FEED).count("PcdTimerFreqOverwrite") == 0 and read(PHY_FEED).count("FixedPcdGet64") == 0, "feed Phy fallback tokens x0")
chk(ln(PHY_UEFI,64) == "Freq = ArmReadCntFrq ();" and ln(PHY_UEFI,65) == "if (!Freq) {" and ln(PHY_UEFI,66) == "Freq = FixedPcdGet64 (PcdTimerFreqOverwrite);" and ln(PHY_UEFI,69) == "return Freq;", "uefi Phy:64-69 fallback body")
chk(read(PHY_UEFI).count("PcdTimerFreqOverwrite") == 1 and read(PHY_UEFI).count("FixedPcdGet64") == 1, "uefi Phy fallback tokens x1")
PHYI_FEED = FEED/"ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.inf"
PHYI_UEFI = UEFI/"Mu_Basecore/ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.inf"
chk(read(PHYI_FEED).count("PcdTimerFreqOverwrite") == 0 and read(PHYI_FEED).count("SiliciumPkg.dec") == 0, "feed Phy.inf PCD x0")
chk(read(PHYI_UEFI).count("PcdTimerFreqOverwrite") == 1 and ln(PHYI_UEFI,33) == "gSiliciumPkgTokenSpaceGuid.PcdTimerFreqOverwrite", "uefi Phy.inf:33 FixedPcd")
DEC = UEFI/"Silicon/Silicium/SiliciumPkg/SiliciumPkg.dec"
chk(ln(DEC,47) == "gSiliciumPkgTokenSpaceGuid.PcdTimerFreqOverwrite|0|UINT64|0x0000A100", "SiliciumPkg.dec:47 default 0")
for rel in ["Platforms/Samsung/a71Pkg/a71.dsc"]:
    chk(read(UEFI/rel).count("PcdTimerFreqOverwrite") == 0, f"a71.dsc PcdTimerFreqOverwrite x0 ({rel})")

SHA_S = "f9c95cea9b147353bff1e3f61f6ae7b32bf1ca3fbf6483ec88d65035f32c55af"
for lbl, p in [("feed", FEED/"MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S"),
               ("uefi", UEFI/"Mu_Basecore/MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S")]:
    chk(sha(p) == SHA_S, f"ArchTimerSupport {lbl} sha")
    chk(ln(p,47) == "ASM_FUNC(ArmReadCntFrq)" and ln(p,48).startswith("mrs   x0, cntfrq_el0"), f"{lbl} .S:47-48 mrs cntfrq_el0")
    chk("highest implemented EL level (EL3 on model)" in ln(p,52), f"{lbl} .S:52 EL3-write note")
    chk(ln(p,53) == "ASM_FUNC(ArmWriteCntFrq)" and ln(p,54).startswith("msr   cntfrq_el0, x0"), f"{lbl} .S:53-54 ArmWriteCntFrq")
PATCH = ROOT/"patches/el3-cnt-enable.patch"
chk(ln(PATCH,19) == "+  mrs   x0, cntfrq_el0" and ln(PATCH,21) == "+  ldr   x0, =19200000" and ln(PATCH,22) == "+  msr   cntfrq_el0, x0", "el3 patch:19-22 set-if-zero")
GPATCH = ROOT/"patches/a71pkg-gic-timer-fix.patch"
chk("PcdArmArchTimerVirtIntrNum|19" in read(GPATCH) and "PcdArmArchTimerHypIntrNum|16" in read(GPATCH), "gic patch Virt19/Hyp16")

IMG_PINS = {
 "out/Mu-hakios-orig.img": (1488896, "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"),
 "out/Mu-a71-boot-bisect.img": (1517568, "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"),
 "out/Mu-a71-boot16-fd16.img": (1564672, "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"),
}
for rel, (sz, h) in IMG_PINS.items():
    p = ROOT/rel
    chk(p.exists() and p.stat().st_size == sz and sha(p) == h, f"img hash-spot {rel} {h[:8]}")

def audit_tokens(fname, tokens):
    p = ROOT/fname
    if not p.exists(): chk(False, f"{fname} exists"); return
    t = read(p)
    for tok in tokens: chk(tok in t, f"{fname} token: {tok[:70]}")

audit_tokens("BOOTLANE2-AUDIT.md", ["189488", "214576", "216112", "360104", "495272", "499368", "323584 / 126", "DEPEX 126 (orig/FD17/FD18) vs 162 (FD2/FD16)"])
audit_tokens("CNTFRQ1-AUDIT.md", ["orig patch=NO assert=NO", "FD2 patch=NO assert=YES", "FD16 patch=YES assert=YES"])
audit_tokens("MEMMAP1-AUDIT.md", ["R08=1", "R09=3", "R11=3", "R12=13", "R18=1", "21 FD16-only"])
audit_tokens("MEMMAPSPLIT1-AUDIT.md", ["FD16 89, r08rev 88, r11rev 86, r09rev 87"])
audit_tokens("FD2MODADD1-AUDIT.md", ["gross +3/−1", "AcpiTableDxe", "HakiShim"])
audit_tokens("XHCI1-AUDIT.md", ["ABSENT orig/FD2, PRESENT FD16+FD17", "idx53-54", "FD16 **73**"])
audit_tokens("PATCHMANIFEST1-AUDIT.md", ["in-FD17=2", "missing=6", "FD18-DELTA-ORDER"])
audit_tokens("FD17DEPEX1-AUDIT.md", ["A966CC4F-EE6C-424D-A762-8ED3B5A4A501", "47861DFF-556F-4269-9B28-062EC3ECB30D", "NO-PRODUCER-IN-SCOPE", "NO-DISPATCH-EFFECT-APRIORI-BYPASS"])
audit_tokens("DEPEX1-AUDIT.md", ["PREEXISTING-UNPUBLISHED", "only occurrence in any shipped binary is the DEPEX itself".replace("only occurrence","Occur") if False else "NO-PRODUCER-IN-SCOPE"])

AUDIT_TOKENS = [
 "BOOTLANE3-NAMED",
 "0a5305fb658fdc562e33e09d0e6c80a0b5f44fcf97b71d8ad4a70512254d8035",
 "ASSERT (TimerFreq != 0);",
 "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf",
 "return ArmReadCntFrq ();",
 "Freq = FixedPcdGet64 (PcdTimerFreqOverwrite);",
 "gSiliciumPkgTokenSpaceGuid.PcdTimerFreqOverwrite|0|UINT64|0x0000A100",
 "mrs   x0, cntfrq_el0",
 "A966CC4F-EE6C-424D-A762-8ED3B5A4A501",
 "47861DFF-556F-4269-9B28-062EC3ECB30D",
 "NO-PRODUCER-IN-SCOPE",
 "NO-DISPATCH-EFFECT-APRIORI-BYPASS",
 "r08rev88", "r11rev86", "r09rev87",
 "in-FD17=2",
]
def check_audit(path, label):
    t = read(path)
    for tok in AUDIT_TOKENS: chk(tok in t, f"{label} token: {tok[:60]}")

seed_mode = "--seed" in sys.argv
if seed_mode:
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed = SCRATCH/"seed-BOOTLANE3-AUDIT.md"
    seed.write_text(read(ROOT/"BOOTLANE3-AUDIT.md").replace("ASSERT (TimerFreq != 0);", "ASSERT (TimerFreq != 1);"))
    print(f"SEED wrote {seed} (all TimerFreq != 0 asserts -> != 1)")
    check_audit(seed, "seeded-audit")
    # remove scratch in-run
    for f in SCRATCH.glob("*"): f.unlink()
    SCRATCH.rmdir()
    print(f"SEED scratch removed, exists={SCRATCH.exists()}")
else:
    check_audit(ROOT/"BOOTLANE3-AUDIT.md", "audit")

if fails:
    print(f"RESULT FAIL ({len(fails)} failures)")
    sys.exit(1)
print("RESULT PASS")
sys.exit(0)
