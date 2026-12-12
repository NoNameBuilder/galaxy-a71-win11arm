#!/usr/bin/env python3
"""SILICIUMBUG1 harness (stdlib only): file-sha + token asserts vs live trees.

Default: PASS (rc0) iff all pins/tokens match. --seed: writes a flipped audit
copy under tmp/phase-silicbug1/ and checks THAT copy -> must FAIL rc1.
"""
import hashlib
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FEED = pathlib.Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb")
UEFI = pathlib.Path("/home/signalss/a71/uefi")

SHA_PINS = {
    FEED / "EmbeddedPkg/Library/PrePiLib/PrePiLib.c":
        "ef2941bf0041fd4b01c53067c6c6bf208537e76c9a254fb6c002448268ae2574",
    FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c":
        "3d82f7ff075dc491c8934979e8153dfb112fcab39148a4559a54c301c7dd034a",
    FEED / "MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c":
        "3679d1a6fbf77411b6aec6d93ca33f92745a6c0e61c7ddd6192c3e42671332f9",
    FEED / "ArmPkg/Library/ArmArchTimerLib/ArmArchTimerLib.c":
        "0a5305fb658fdc562e33e09d0e6c80a0b5f44fcf97b71d8ad4a70512254d8035",
    FEED / "ArmPkg/Library/ArmGenericTimerPhyCounterLib/ArmGenericTimerPhyCounterLib.c":
        "76e5faf02f7c5386297a4b81f61f491cea22e3e5c547528863b67e290fc00069",
    UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c":
        "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754",
    UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c":
        "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb",
    UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c":
        "ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79",
    UEFI / "Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h":
        "c60c4b80e81388d40148cc014a25f22a20a89a1722c6dd0f1e784efa3268816b",
    UEFI / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c":
        "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    UEFI / "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S":
        "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8",
}

# (file, required token) — live defect/context lines the audit quotes.
TOKENS = [
    (UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c",
     "UefiMemoryBase == 0 && UefiMemorySize == 0"),          # D1
    (UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c",
     'LocateMemoryRegionByName ("DXE Heap"'),                 # D1/C4
    (UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c",
     "CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)"),  # D4
    (UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c",
     "MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT"),  # C1
    (UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c",
     "AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)"),  # C4/D3
    (FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c", "ASSERT (Found);"),  # C11
    (FEED / "MdeModulePkg/Core/Dxe/Gcd/Gcd.c",
     "TESTED_MEMORY_ATTRIBUTES"),                            # C10
    (UEFI / "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S",
     "Nothing to do Here."),                                 # already-fixed #2 pristine
    (ROOT / "patches/memmap-heap-fix.patch", "DXE Heap Upper"),  # already-fixed #1
    (ROOT / "patches/el3-cnt-enable.patch", "cnthctl_el2"),      # already-fixed #2
    (ROOT / "patches/memmap-heap2-fix.patch", "0x1D2000"),       # already-fixed #3
]

AUDIT_TOKENS = ["DEFECTS-NAMED", "D1", "D5", "C13", "0x9A917000", "08427148"]


def check_audit(path):
    if not path.is_file():
        return [f"audit missing: {path}"]
    text = path.read_text(errors="replace")
    return [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in text]


def main(argv):
    seed = "--seed" in argv
    audit = ROOT / "SILICIUMBUG1-AUDIT.md"
    fails = []
    for path, want in SHA_PINS.items():
        if not path.is_file():
            fails.append(f"missing file: {path}")
            continue
        got = hashlib.sha256(path.read_bytes()).hexdigest()
        if got != want:
            fails.append(f"sha mismatch {path.name}: got {got} want {want}")
    for path, token in TOKENS:
        if not path.is_file() or token not in path.read_text(errors="replace"):
            fails.append(f"token missing in {path}: {token!r}")
    if seed:
        scratch = ROOT / "tmp/phase-silicbug1"
        scratch.mkdir(parents=True, exist_ok=True)
        flipped = scratch / "SILICIUMBUG1-AUDIT.seed.md"
        flipped.write_text(
            audit.read_text(errors="replace").replace("DEFECTS-NAMED", "BUGLESS-PROVEN-FOR-SCOPE"))
        fails += [f"seed: {m}" for m in check_audit(flipped)]
        print("SEED mode: checking flipped audit copy (must FAIL rc1)")
    else:
        fails += check_audit(audit)
    for f in fails:
        print(f"FAIL: {f}")
    print(f"checks: {len(SHA_PINS)} sha pins, {len(TOKENS)} live tokens, audit tokens {len(AUDIT_TOKENS)}")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
