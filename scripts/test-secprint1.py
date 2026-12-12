#!/usr/bin/env python3
"""SECPRINT1 harness (stdlib only, read-only on trees).
Live re-greps actual Sec.c / ModuleEntryPoint.S / FrameBuffer / patch /
DebugLib / ArmArchTimerLib; asserts pinned call-site tokens + counts,
in-file order (PlatformAssemblyInitialize bl < blr SecEntry; SecMain def
< PrintFirmwareVersion call < SecMain call in SecEntry; cnthctl msr <
cntfrq msr in patch), linkage, prior-audit tokens, verdict token.
--seed flips PrintFirmwareVersion in tmp copy of Sec.c -> FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED."""
import argparse, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-secprint1"
AUDIT = ROOT / "SECPRINT1-AUDIT.md"
PATCH = ROOT / "patches/el3-cnt-enable.patch"
UEFI = Path("/home/signalss/a71/uefi")
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
SEC_C = UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
SEC_INF = UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.inf"
MEP_S = UEFI / "Silicon/Silicium/SiliciumPkg/Sec/AArch64/ModuleEntryPoint.S"
FB_C = UEFI / "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c"
FB_H = UEFI / "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBuffer.h"
PH_S = UEFI / "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
PSL_INF = UEFI / "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/PlatformSecLib.inf"
DBG_H = FEED / "MdePkg/Include/Library/DebugLib.h"
ALT_C = FEED / "ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c"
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


def lines(t, tok):
    return [i + 1 for i, l in enumerate(t.splitlines()) if tok in l]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    paths = [SEC_C, SEC_INF, MEP_S, FB_C, FB_H, PH_S, PSL_INF, DBG_H, ALT_C, AUDIT, PATCH,
             ROOT / "TIMERASSERT1-AUDIT.md", ROOT / "CNTFRQ1-AUDIT.md", ROOT / "SECTE1-AUDIT.md"]
    for p in paths:
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    sec = SEC_C.read_text(errors="replace")
    mep = MEP_S.read_text(errors="replace")
    fb = FB_C.read_text(errors="replace")
    fbh = FB_H.read_text(errors="replace")
    ph = PH_S.read_text(errors="replace")
    ptxt = PATCH.read_text(errors="replace")
    dbg = DBG_H.read_text(errors="replace")
    alt = ALT_C.read_text(errors="replace")
    # Task 1: PrintFirmwareVersion + DEBUG gate + counts (actuals)
    check("Sec.c #ifndef MDEPKG_NDEBUG x2 @21,102", sec.count("#ifndef MDEPKG_NDEBUG") == 2
          and lines(sec, "#ifndef MDEPKG_NDEBUG") == [21, 102], str(lines(sec, "#ifndef MDEPKG_NDEBUG")))
    check("Sec.c PrintFirmwareVersion (VOID) x1 @40 + call x1 @110",
          sec.count("PrintFirmwareVersion (VOID)") == 1 and lines(sec, "PrintFirmwareVersion (VOID)") == [40]
          and sec.count("PrintFirmwareVersion ();") == 1 and lines(sec, "PrintFirmwareVersion ();") == [110])
    check('Sec.c DEBUG ((EFI_D_WARN, "\\n")); x2 @46,49',
          sec.count('DEBUG ((EFI_D_WARN, "\\n"));') == 2 and lines(sec, 'DEBUG ((EFI_D_WARN, "\\n"));') == [46, 49])
    check("Sec.c SecMain ( x2 @93,183 + PlatformInitialize x1 < PrintFw call",
          sec.count("SecMain (") == 2 and lines(sec, "SecMain (") == [93, 183]
          and sec.count("PlatformInitialize ();") == 1 and lines(sec, "PlatformInitialize ();") == [100]
          and lines(sec, "PlatformInitialize ();")[0] < lines(sec, "PrintFirmwareVersion ();")[0]
          and lines(sec, "SecMain (")[0] < lines(sec, "PrintFirmwareVersion ();")[0] < lines(sec, "SecMain (")[1])
    check("DebugLib.h EFI_D_WARN x1 @68 + DEBUG(Expression) x2 @436,443",
          dbg.count("#define EFI_D_WARN") == 1 and lines(dbg, "#define EFI_D_WARN") == [68]
          and dbg.count("#define DEBUG(Expression)") == 2 and lines(dbg, "#define DEBUG(Expression)") == [436, 443])
    check("FB MicroSecondDelay (FB_DELAY_US); x1 @108 + AdvanceNewLine def < call",
          fb.count("MicroSecondDelay (FB_DELAY_US);") == 1 and lines(fb, "MicroSecondDelay (FB_DELAY_US);") == [108]
          and lines(fb, "AdvanceNewLine (")[0] == 101)
    check("FB_H FB_DELAY_US define x1 @10", fbh.count("FB_DELAY_US") == 1
          and lines(fbh, "FB_DELAY_US") == [10] and "FixedPcdGet32 (PcdFrameBufferDelay)" in fbh)
    check("ALT ASSERT TimerFreq x1 + GetPlatformTimerFreq x3",
          alt.count("ASSERT (TimerFreq != 0);") == 1 and alt.count("GetPlatformTimerFreq (") == 3)
    # Task 2: patch write site
    check("patch cntfrq x2 cnthctl x2 19200000 x1 msrs x1",
          ptxt.count("cntfrq_el0") == 2 and ptxt.count("cnthctl_el2") == 2 and ptxt.count("19200000") == 1
          and ptxt.count("msr   cntfrq_el0, x0") == 1 and ptxt.count("msr   cnthctl_el2, x1") == 1)
    check("patch set-if-zero cbnz + CurrentEL + PlatformAssemblyInitialize",
          "cbnz  x0, 2f" in ptxt and "mrs   x0, CurrentEL" in ptxt and ptxt.count("PlatformAssemblyInitialize") == 1)
    check("patch order cnthctl msr < cntfrq msr (EL2 enable before write)",
          ptxt.index("msr   cnthctl_el2, x1") < ptxt.index("msr   cntfrq_el0, x0"))
    check("live Moorea PlatformHelper.S stub", ph.count("// Nothing to do Here.") == 1
          and ph.count("PlatformAssemblyInitialize") == 1 and ph.count("cntfrq_el0") == 0
          and ph.count("cnthctl_el2") == 0 and ph.count("19200000") == 0)
    check("Sec.inf PlatformSecLib x1 + TimerLib x1 + SEC GUID x1",
          SEC_INF.read_text(errors="replace").count("PlatformSecLib") == 1
          and SEC_INF.read_text(errors="replace").count("TimerLib") == 1
          and SEC_INF.read_text(errors="replace").count("9AFFB503-E643-4141-8B90-17E8588B1D35") == 1)
    check("PlatformSecLib.inf AArch64/PlatformHelper.S x1",
          PSL_INF.read_text(errors="replace").count("AArch64/PlatformHelper.S") == 1)
    # Task 3: call order in ModuleEntryPoint.S
    check("MEP _ModuleEntryPoint @15", lines(mep, "ASM_FUNC (_ModuleEntryPoint)") == [15])
    check("MEP bl PlatformAssemblyInitialize @23 < blr x1 @70 (SecEntry)",
          lines(mep, "bl    ASM_PFX (PlatformAssemblyInitialize)") == [23]
          and lines(mep, "blr   x1") == [70]
          and lines(mep, "bl    ASM_PFX (PlatformAssemblyInitialize)")[0] < lines(mep, "blr   x1")[0])
    check("MEP PlatformAssemblyInitialize bl < MainEntryPoint refs",
          all(lines(mep, "bl    ASM_PFX (PlatformAssemblyInitialize)")[0] < n for n in lines(mep, "MainEntryPoint")))
    # prior-audit + this-audit tokens
    def audit_toks(fn, toks):
        t = (ROOT / fn).read_text(errors="replace") if (ROOT / fn).exists() else ""
        check(f"{fn} tokens", all(x in t for x in toks))
    audit_toks("TIMERASSERT1-AUDIT.md", ("TIMERASSERT-RISK", "MicroSecondDelay (FB_DELAY_US)"))
    audit_toks("CNTFRQ1-AUDIT.md", ("CNTFRQ-TABLE-NAMED", "FD16 patch=YES assert=YES", "0x73030"))
    audit_toks("SECTE1-AUDIT.md", ("ArmArchTimerLib.c", "TimerFreq != 0", "0xA920"))
    audit_toks("SECPRINT1-AUDIT.md", ("SECPRINT-ORDER-NAMED", "write-before-delay = **YES**",
                                     "PrintFirmwareVersion (VOID)", "MicroSecondDelay (FB_DELAY_US);",
                                     "msr   cntfrq_el0, x0"))
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-Sec.c"
        tampered = sec.replace("PrintFirmwareVersion", "PrintFirmwareVer9ion", 1)
        seed_path.write_text(tampered, errors="replace")
        stxt = seed_path.read_text(errors="replace")
        print(f"SEED  flipped PrintFirmwareVersion token in {seed_path}")
        check("seed Sec.c PrintFirmwareVersion (VOID) x1 pinned (seed copy)",
              stxt.count("PrintFirmwareVersion (VOID)") == 1 and sec.count("PrintFirmwareVersion (VOID)") == 1,
              f"seed_count={stxt.count('PrintFirmwareVersion (VOID)')}")
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production Sec.c untouched by seed", "PrintFirmwareVersion (VOID)" in SEC_C.read_text(errors="replace"))
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
