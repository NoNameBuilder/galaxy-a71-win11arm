#!/usr/bin/env python3
"""TIMERASSERT1 harness (stdlib only, read-only trees).

Live re-grep: pinned counts for ArmArchTimerLib assert chain, PCD tokens,
setter callers, 19200000 tokens, SEC reachability chain.
--seed: flip TimerFreq != 0 -> != 9 in a tmp copy; check must FAIL rc1.
Exit 0 PASS / 1 FAIL / 2 usage-error.
"""
import os, sys, shutil

PROJ = "/home/signalss/galaxy-a71-win11arm"
FEED = "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c"
UEFI = "/home/signalss/a71/uefi"
SCRATCH = os.path.join(PROJ, "tmp/phase-timerassert1")

A71_SCOPED = [  # a71 platform chain roots (live trees)
    f"{UEFI}/Platforms/Samsung/a71Pkg",
    f"{UEFI}/Silicon/Qualcomm/MooreaPkg",
    f"{UEFI}/Silicon/Qualcomm/QcomPkg",
    f"{UEFI}/Silicon/Silicium/SiliciumPkg",
    f"{FEED}/ArmPkg",
]
EXTS = (".c", ".h", ".dec", ".dsc", ".inc", ".inf", ".fdf", ".S")

fails = []
def check(name, cond, detail=""):
    print(f"{'ok  ' if cond else 'FAIL'} {name} {detail}")
    if not cond:
        fails.append(name)

def read(p):
    with open(p, errors="ignore") as f:
        return f.read()

def count_in(text, tok):
    return text.count(tok)

def grep_count(roots, tok):
    n = 0; hits = []
    for root in roots:
        if not os.path.isdir(root):
            continue
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in ("Build", ".git")]
            for f in fn:
                if f.endswith(EXTS):
                    p = os.path.join(dp, f)
                    c = count_in(read(p), tok)
                    if c:
                        n += c; hits.append(p)
    return n, hits

def run_checks(armarch_path):
    t = read(armarch_path)
    check("assert-token-x1", count_in(t, "ASSERT (TimerFreq != 0);") == 1,
          f"got {count_in(t, 'ASSERT (TimerFreq != 0);')}")
    check("getter-source", count_in(t, "TimerFreq = ArmGenericTimerGetTimerFreq ();") == 1)
    check("GetPlatformTimerFreq-lines-x3", count_in(t, "GetPlatformTimerFreq (") == 3,
          f"got {count_in(t, 'GetPlatformTimerFreq (')}")
    check("NanoSecondDelay-caller", "MulDivWithRounding (NanoSeconds, GetPlatformTimerFreq (), 1000000000U, TRUE)" in t)
    check("GetTimeInNanoSecond-caller", "GetPlatformTimerFreq (), FALSE" in t)

    phy = read(f"{FEED}/ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c")
    check("feed-phy-reg-read-x1", count_in(phy, "return ArmReadCntFrq ();") == 1)
    check("feed-phy-no-pcd-fallback", "PcdTimerFreqOverwrite" not in phy)
    uphy = read(f"{UEFI}/Mu_Basecore/ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c")
    check("uefi-phy-pcd-fallback-x1", count_in(uphy, "FixedPcdGet64 (PcdTimerFreqOverwrite)") == 1)
    asm = read(f"{UEFI}/Mu_Basecore/MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S")
    check("ArmReadCntFrq-mrs-cntfrq", "mrs   x0, cntfrq_el0" in asm)

    n, _ = grep_count(A71_SCOPED, "PcdArmArchTimerFreq")
    check("PcdArmArchTimerFreq-scoped-x0", n == 0, f"got {n}")
    dec = read(f"{UEFI}/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dec")
    check("PcdTimerFreqOverwrite-dec-default0",
          "gSiliciumPkgTokenSpaceGuid.PcdTimerFreqOverwrite|0|UINT64|0x0000A100" in dec)
    # a71-chain DSC overrides of PcdTimerFreqOverwrite: none (DEC line lives in SiliciumPkg.dec, not a .dsc/.inc)
    n_ov = 0
    for root in [A71_SCOPED[0], A71_SCOPED[1], A71_SCOPED[2], A71_SCOPED[3]]:
        for dp, dn, fn in os.walk(root):
            dn[:] = [d for d in dn if d not in ("Build", ".git")]
            for f in fn:
                if f.endswith((".dsc", ".inc")):
                    n_ov += count_in(read(os.path.join(dp, f)), "PcdTimerFreqOverwrite")
    check("PcdTimerFreqOverwrite-a71-dsc-overrides-x0", n_ov == 0, f"got {n_ov}")

    moorea = read(f"{UEFI}/Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc")
    check("USE_PHYSICAL_TIMER=1", "USE_PHYSICAL_TIMER                         = 1" in moorea)
    sil_dsc = read(f"{UEFI}/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
    check("phy-lib-mapping", "ArmGenericTimerCounterLib|ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.inf" in sil_dsc)
    check("TimerLib-mapping", "TimerLib|ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.inf" in sil_dsc)
    check("PcdFrameBufferDelay-10000", "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferDelay|10000" in sil_dsc)

    n_set, hit_files = grep_count(A71_SCOPED, "ArmGenericTimerSetTimerFreq")
    names = sorted(os.path.basename(h) for h in hit_files)
    check("setter-occurrences-x3-defdecl-only",
          n_set == 3 and names == ["ArmGenericTimerCounterLib.h",
                                    "ArmGenericTimerPhyCounterLib.c",
                                    "ArmGenericTimerVirtCounterLib.c"],
          f"got {n_set} {names}")

    n19, _ = grep_count(A71_SCOPED, "19200000")
    check("19200000-live-scoped-x0", n19 == 0, f"got {n19}")
    patch = read(f"{PROJ}/patches/el3-cnt-enable.patch")
    check("19200000-patch-x1", count_in(patch, "19200000") == 1)
    helper = read(f"{UEFI}/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S")
    check("live-PlatformHelper-stub", "// Nothing to do Here." in helper and "19200000" not in helper)

    sec = read(f"{UEFI}/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
    check("Sec.c-debug-newline", 'DEBUG ((EFI_D_WARN, "\\n"));' in sec)
    check("Sec.c-no-direct-delay-calls",
          "MicroSecondDelay" not in sec and "NanoSecondDelay" not in sec and "GetTimeInNanoSecond" not in sec)
    fb = read(f"{UEFI}/Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c")
    check("FB-MicroSecondDelay-x1", count_in(fb, "MicroSecondDelay (FB_DELAY_US);") == 1)
    mm = read(f"{UEFI}/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
    check("DisplayReserved-descriptor", '"Display Reserved"' in mm)
    seclog = read(f"{UEFI}/Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.c")
    check("SecLog-no-TimerLib", "TimerLib" not in seclog)

    secte = read(f"{PROJ}/SECTE1-AUDIT.md")
    check("SECTE1-tokens", "`ArmArchTimerLib.c`" in secte and "`TimerFreq != 0`" in secte)
    audit = read(f"{PROJ}/TIMERASSERT1-AUDIT.md")
    check("audit-token-verdict", "TIMERASSERT-RISK" in audit)

def main():
    seed = "--seed" in sys.argv
    target = f"{FEED}/ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c"
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        seed_path = os.path.join(SCRATCH, "seed-ArmArchTimerLib.c")
        data = read(target).replace("ASSERT (TimerFreq != 0);", "ASSERT (TimerFreq != 9);")
        assert data != read(target)
        with open(seed_path, "w") as f:
            f.write(data)
        print(f"seed copy: {seed_path} (TimerFreq != 0 -> != 9)")
        try:
            run_checks(seed_path)
        finally:
            os.remove(seed_path)
    else:
        run_checks(target)
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
