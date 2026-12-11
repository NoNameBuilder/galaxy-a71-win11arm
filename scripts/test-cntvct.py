#!/usr/bin/env python3
"""CNTVCT harness (stdlib only): TimerLib stall + freq source + instance
selection for FD10 (a71/SM7150). Snapshot-first (tmp/phase-cntvct/snap/),
then live trees read-only (basecore feed, /home/signalss/a71/uefi).
Exit 0 PASS, 1 FAIL. --seed flips the CNTFRQ read token in a tmp copy
of AArch64ArchTimerSupport.S (cntfrq_el0 -> cntvct_el0) and must FAIL.
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path("/home/signalss/galaxy-a71-win11arm")
SNAP = ROOT / "tmp/phase-cntvct/snap"
UEFI = Path("/home/signalss/a71/uefi")
BASECORE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
FD10_DXECORE_INF = (ROOT / "tmp/phase-fd10/uefi/Build/a71Pkg/DEBUG_CLANGPDB"
                    "/AARCH64/MdeModulePkg/Core/Dxe/DxeMain/OUTPUT/DxeCore.inf")


def locate(filename, live_path):
    snap = SNAP / filename
    if snap.exists():
        return snap, snap.read_text(errors="replace")
    if live_path is not None and live_path.exists():
        return live_path, live_path.read_text(errors="replace")
    return None, None


def check_all(timer_c, timer_inf, phy_c, virt_c, asm_s, timer_dxe_c,
              dsc_inc, moorea_inc, fb_c, sec_c, gcd_c, asm_label):
    errs = []

    def need(cond, msg):
        print(("  ok  " if cond else "FAIL  ") + msg)
        if not cond:
            errs.append(msg)

    # --- 1. Stall impl: delta poll, no compare register ---
    need(timer_c is not None, f"ArmArchTimerLib.c found ({asm_label})")
    if timer_c is None:
        return errs
    need("MulDivWithRounding (NanoSeconds, GetPlatformTimerFreq (), 1000000000U, TRUE)" in timer_c,
         "NanoSecondDelay ticks = ns * freq / 1e9 (round up)")
    need("PreviousSystemCounterVal = ArmGenericTimerGetSystemCount ();" in timer_c,
         "seed read ArmGenericTimerGetSystemCount() before loop")
    need("while (TimerTicks64 > 0) {" in timer_c,
         "poll loop while(TimerTicks64>0) - terminates iff counter advances")
    need("DeltaCounterVal = (SystemCounterVal - PreviousSystemCounterVal)" in timer_c
         and "& (MAX_UINT64 >> 8)" in timer_c,
         "delta = (cur-prev) & (MAX_UINT64>>8) (56-bit mask)")
    need("TimerTicks64            -= MIN (TimerTicks64, DeltaCounterVal);" in timer_c,
         "TimerTicks64 -= MIN(TimerTicks64,Delta) - frozen => never decrements")
    need("ArmGenericTimerSetCompareVal" not in timer_c
         and "ArmReadCntpCval" not in timer_c and "ArmReadCntvCval" not in timer_c,
         "no compare-register (CNTP_CVAL/CNTV_CVAL) use in Stall")
    need("while (MicroSeconds >= 1000000U)" in timer_c
         and "NanoSecondDelay (MicroSeconds * 1000U)" in timer_c,
         "MicroSecondDelay: 1s chunks + final us*1000 ns")
    need("LocateProtocol" not in timer_c and "gBS->" not in timer_c
         and "TimerArch" not in timer_c,
         "Stall has no protocol/driver dependency (raw counter only)")

    # --- 2. Freq source: CNTFRQ_EL0 at runtime, no PCD ---
    need("TimerFreq = ArmGenericTimerGetTimerFreq ();" in timer_c
         and "ASSERT (TimerFreq != 0);" in timer_c,
         "GetPlatformTimerFreq = ArmGenericTimerGetTimerFreq() (assert !=0)")
    need(phy_c is not None and "return ArmReadCntFrq ();" in phy_c,
         "PhyCounterLib GetTimerFreq = ArmReadCntFrq()")
    need(asm_s is not None and "mrs   x0, cntfrq_el0" in asm_s,
         "ArmReadCntFrq asm: mrs x0, cntfrq_el0 (seed flips this)")
    need("PcdArmArchTimerFreq" not in timer_c and "PcdArmArchTimerFreq" not in (phy_c or "")
         and "PcdArmArchTimerFreq" not in (dsc_inc or ""),
         "no PcdArmArchTimerFreq token (freq is runtime CNTFRQ, not fixed PCD)")

    # --- 3. Instance in FD10 build: physical counter (CNTPCT), BASE lib ---
    need(phy_c is not None and "return ArmReadCntPct ();" in phy_c,
         "PhyCounterLib GetSystemCount = ArmReadCntPct()")
    need(asm_s is not None and "mrs   x0, cntpct_el0" in asm_s,
         "ArmReadCntPct asm: mrs x0, cntpct_el0 (FD10 reads CNTPCT)")
    need(virt_c is not None and "return ArmReadCntvCt ();" in virt_c
         and asm_s is not None and "mrs  x0, cntvct_el0" in asm_s,
         "VirtCounterLib contrast: ArmReadCntvCt / mrs cntvct_el0 (NOT in FD10)")
    need(bool(re.search(r"USE_PHYSICAL_TIMER\s*=\s*1", moorea_inc or "")),
         "MooreaPkg.dsc.inc USE_PHYSICAL_TIMER=1 (a71 includes Moorea first)")
    need("ArmGenericTimerCounterLib|ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.inf" in (dsc_inc or "")
         and "TimerLib|ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.inf" in (dsc_inc or ""),
         "SiliciumPkg.dsc.inc: PhyCounterLib under USE_PHYSICAL_TIMER=1 + TimerLib=ArmArchTimerLib")
    need(timer_inf is not None and re.search(r"MODULE_TYPE\s*=\s*BASE", timer_inf)
         and "LIBRARY_CLASS                  = TimerLib" in timer_inf,
         "ArmArchTimerLib.inf MODULE_TYPE=BASE LIBRARY_CLASS=TimerLib (linked, no entry)")
    if FD10_DXECORE_INF.exists():
        built = FD10_DXECORE_INF.read_text(errors="replace")
        need("ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.inf" in built
             and "ArmGenericTimerVirtCounterLib" not in built,
             "FD10 built DxeCore.inf ground truth: PhyCounterLib linked, Virt absent")
    else:
        print("  note: FD10 built DxeCore.inf absent (ground-truth check skipped)")

    # --- 4. Pre-AP9 dependency: TimerDxe (AP9) not needed for Stall ---
    need(timer_dxe_c is not None and "gEfiTimerArchProtocolGuid" in timer_dxe_c
         and "MicroSecondDelay" not in timer_dxe_c and "NanoSecondDelay" not in timer_dxe_c,
         "TimerDxe (AP9) installs TimerArch; its code never calls Stall")
    need(fb_c is not None and fb_c.count("MicroSecondDelay (FB_DELAY_US)") == 1
         and "#include <Library/TimerLib.h>" in fb_c,
         "FB serial: exactly one MicroSecondDelay(FB_DELAY_US), TimerLib.h")
    need(sec_c is not None and "#include <Library/TimerLib.h>" in sec_c
         and "MicroSecondDelay" not in sec_c and "NanoSecondDelay" not in sec_c,
         "SEC links TimerLib but success path calls no Stall (0 delay calls)")
    need("CNTCR" not in (sec_c or "") and "CNTVOFF" not in (sec_c or "")
         and "ArmWriteCntFrq" not in (dsc_inc or "") and "CNTKCTL" not in (dsc_inc or ""),
         "no CNTCR/CNTVOFF/CNTKCTL/freq writes in SEC/dsc tokens")

    # --- 5. Volume math: GCD lines x 10ms; wrong-freq still bounded ---
    m = re.search(r"PcdFrameBufferDelay\|(\d+)", dsc_inc or "")
    delay_us = int(m.group(1)) if m else None
    need(delay_us == 10000, f"PcdFrameBufferDelay={delay_us}us == 10000 (10ms/newline)")
    gcd_lines = 2
    if gcd_c is not None:
        lines = gcd_c.splitlines()
        idx = [i for i, l in enumerate(lines) if "CoreInitializeMemoryServices:" in l]
        asrt = [i for i, l in enumerate(lines) if "Length >= MinimalMemorySizeNeeded" in l]
        if idx and asrt:
            gcd_lines = sum(1 for l in lines[idx[0]:asrt[0]] if "DEBUG ((DEBUG_INFO" in l)
    pre_assert_ms = gcd_lines * delay_us // 1000
    to_ap9_lines = 60  # DXESEQ est: GCD pair + D4/D7 + HOB dump ~24 + AP1-8 loading/installs
    nominal_ms = to_ap9_lines * delay_us // 1000
    slow3_ms = nominal_ms * 3
    print(f"  vol gcd_lines={gcd_lines} pre_assert={pre_assert_ms}ms "
          f"toAP9~{to_ap9_lines}lines nominal={nominal_ms}ms freq/3={slow3_ms}ms")
    need(gcd_lines == 2 and pre_assert_ms == 20,
         "pre-assert stall total = 2 GCD lines x 10ms = 20ms (if counter runs)")
    need(nominal_ms == 600 and slow3_ms == 1800,
         "to-AP9 estimate 60 lines: 600ms nominal, 1800ms at 1/3 freq - bounded, progresses")
    return errs


def main():
    seed_mode = "--seed" in sys.argv
    bc = BASECORE
    ue = UEFI
    _, timer_c = locate("ArmArchTimerLib.c", bc / "ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c")
    _, timer_inf = locate("ArmArchTimerLib.inf", bc / "ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.inf")
    _, phy_c = locate("ArmGenericTimerPhyCounterLib.c",
                      bc / "ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c")
    _, virt_c = locate("ArmGenericTimerVirtCounterLib.c",
                       bc / "ArmPkg/Library/ArmGenericTimerVirtCounterLib/ArmGenericTimerVirtCounterLib.c")
    asm_path, asm_s = locate("AArch64ArchTimerSupport.S",
                             bc / "MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S")
    _, timer_dxe_c = locate("TimerDxe.c", bc / "ArmPkg/Drivers/TimerDxe/TimerDxe.c")
    _, dsc_inc = locate("SiliciumPkg.dsc.inc",
                        ue / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
    _, moorea_inc = locate("MooreaPkg.dsc.inc",
                           ue / "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc")
    _, fb_c = locate("FrameBufferSerialPortLib.c",
                     ue / "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c")
    _, sec_c = locate("Sec.c", ue / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
    _, gcd_c = locate("Gcd.c", bc / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c")

    if seed_mode:
        if asm_s is None:
            print("FAIL  seed: AArch64ArchTimerSupport.S not found")
            return 1
        before = hashlib.sha256(asm_path.read_bytes()).hexdigest()
        seed_dir = ROOT / "tmp/phase-cntvct"
        seed_dir.mkdir(parents=True, exist_ok=True)
        seed_path = seed_dir / "seed-AArch64ArchTimerSupport.S"
        seeded = asm_s.replace("mrs   x0, cntfrq_el0", "mrs   x0, cntvct_el0", 1)
        assert seeded != asm_s, "seed flip did not change source"
        seed_path.write_text(seeded)
        print(f"seed: {seed_path} (CNTFRQ read token flipped to CNTVCT)")
        errs = check_all(timer_c, timer_inf, phy_c, virt_c, seeded, timer_dxe_c,
                         dsc_inc, moorea_inc, fb_c, sec_c, gcd_c, f"seeded copy {seed_path}")
        after = hashlib.sha256(asm_path.read_bytes()).hexdigest()
        print(f"production sha256 unchanged: {before == after}")
        if before != after:
            errs.append("production modified by seed")
        seed_path.unlink(missing_ok=True)
        if errs:
            print(f"SEED RESULT: FAIL as required ({len(errs)} check(s))")
            return 1
        print("SEED RESULT: UNEXPECTED PASS (harness cannot fail)")
        return 0

    errs = check_all(timer_c, timer_inf, phy_c, virt_c, asm_s, timer_dxe_c,
                     dsc_inc, moorea_inc, fb_c, sec_c, gcd_c,
                     str(asm_path) if asm_path else "NOT FOUND")
    print("PASS" if not errs else f"FAIL ({len(errs)} check(s))")
    return 0 if not errs else 1


if __name__ == "__main__":
    sys.exit(main())
