#!/usr/bin/env python3
"""EL3CNT1 harness: verdict token + anchor re-grep. Stdlib only."""
import argparse
import shutil
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
UEFI = Path("/home/signalss/a71/uefi")
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
TOKEN = "FREEZE-DEAD"
ANCHORS = [
    (FEED, "ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c",
     "ArmWriteCntFrq (FreqInHz)"),
    (FEED, "MdePkg/Library/ArmLib/AArch64/AArch64ArchTimerSupport.S", "cntfrq_el0, x0"),
    (FEED, "ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c", "while (TimerTicks64 > 0)"),
    (FEED, "ArmPkg/Drivers/TimerDxe/TimerDxe.c", "ArmGenericTimerGetTimerFreq ()"),
    (UEFI, "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc", "USE_PHYSICAL_TIMER"),
    (UEFI, "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc",
     "ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.inf"),
    (UEFI, "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc", "FrameBufferSerialPortLib.inf"),
    (UEFI, "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c",
     "MicroSecondDelay (FB_DELAY_US)"),
    (UEFI, "Platforms/Samsung/a71Pkg/a71.dsc", "SecLogSerialPortLib.inf"),
    (FEED, "MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c", "MemoryBaseAddress=0x%Lx"),
]


def check(audit: Path) -> int:
    fails = []
    if not audit.is_file():
        print(f"FAIL missing audit {audit}")
        return 1
    text = audit.read_text(errors="ignore")
    if f"## Verdict: {TOKEN}" not in text:
        fails.append(f"verdict token '{TOKEN}' not found in {audit}")
    for base, rel, needle in ANCHORS:
        p = base / rel
        if not p.is_file():
            fails.append(f"anchor file missing {p}")
        elif needle not in p.read_text(errors="ignore"):
            fails.append(f"anchor '{needle}' not in {p}")
    if fails:
        for f in fails:
            print(f"FAIL {f}")
        return 1
    print(f"PASS {audit.name}: token {TOKEN} + {len(ANCHORS)} anchors")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="flip verdict token in a tmp copy; expected FAIL rc1")
    ap.add_argument("--audit", default=str(PROJECT / "EL3CNT1-AUDIT.md"))
    args = ap.parse_args()
    audit = Path(args.audit)
    if args.seed:
        scratch = PROJECT / "tmp" / "phase-el3cnt1"
        scratch.mkdir(parents=True, exist_ok=True)
        seeded = scratch / "seed-audit.md"
        shutil.copyfile(audit, seeded)
        seeded.write_text(seeded.read_text(errors="ignore").replace(TOKEN, "FREEZE-PLAUSIBLE"))
        rc = check(seeded)
        print(f"SEED flipped copy check rc={rc} (expected 1)")
        return 1 if rc != 0 else 0
    return check(audit)


if __name__ == "__main__":
    sys.exit(main())
