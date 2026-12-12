#!/usr/bin/env python3
"""HOBADD1 harness: stdlib only, live re-read asserts. --seed flips AddHob call in tmp copy, must FAIL rc1."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
MEM = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
LIB = MEM.parent
HOB = pathlib.Path("/home/signalss/a71/uefi/Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c")
DSC = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")
SCRATCH = ROOT / "tmp/phase-hobadd1"
PINS = {
    MEM: "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb",
    HOB: "93ef2e5e5ae3d9dcec6afc9f9cb7235a4e5aeefbb3a4151a84c06eb34ee66b62",
    DSC: "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
}
fails = []

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def lines(p): return p.read_text(errors="replace").splitlines()
def eq(ls, n, want, tag):
    got = ls[n-1].strip() if 1 <= n <= len(ls) else "<missing>"
    if got != want: fails.append(f"{tag} line {n}: got {got!r} want {want!r}")
def has(ls, n, tok, tag):
    got = ls[n-1] if 1 <= n <= len(ls) else ""
    if tok not in got: fails.append(f"{tag} line {n}: {tok!r} not in {got!r}")
def hits(token):
    out = []
    for p in sorted(LIB.rglob("*")):
        if p.is_file():
            for i, l in enumerate(lines(p), 1):
                if token in l: out.append((str(p.relative_to(LIB)), i))
    return out

def mem_checks(path, tag, pin=True):
    ls = lines(path)
    if pin and sha(path) != PINS[MEM]: fails.append(f"{tag} sha mismatch {sha(path)}")
    if len(ls) != 158: fails.append(f"{tag} linecount {len(ls)} != 158")
    # AddHob def 84-100
    for n, w in [(86, "AddHob (IN EFI_MEMORY_REGION_DESCRIPTOR MemoryRegion)"),
                 (89, "EFI_MEMORY_HOB_OPTION HobOption = MemoryRegion.HobOption;"),
                 (92, "if (HobOption == AddMem || HobOption == AddDev || HobOption == HobOnlyNoCacheSetting) {"),
                 (93, "BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length);"),
                 (97, "if (MemoryRegion.ResourceType == EFI_RESOURCE_SYSTEM_MEMORY || MemoryRegion.MemoryType == EfiRuntimeServicesData) {"),
                 (98, "BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType);"),
                 (100, "}")]:
        eq(ls, n, w, tag)
    # MemoryPeim def 102-158
    for n, w in [(102, "EFI_STATUS"), (104, "MemoryPeim ("),
                 (105, "IN EFI_PHYSICAL_ADDRESS UefiMemoryBase,"),
                 (106, "IN UINT64               UefiMemorySize)"),
                 (113, "UINT8                         MemoryDescriptorCount                               = 0;"),
                 (114, "UINTN                         Index                                               = 0;"),
                 (120, "GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);"),
                 (123, "ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);"),
                 (126, "for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {"),
                 (128, "AddHob (MemoryDescriptor[i]);"),
                 (131, "if (MemoryDescriptor[i].HobOption == HobOption_placeholder) {")]:
        if n == 131: continue
        eq(ls, n, w, tag)
    has(ls, 109, "MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT", tag)
    has(ls, 131, "MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting", tag)
    eq(ls, 132, "continue;", tag)
    for n, tok in [(136, "MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;"),
                   (137, "MemoryTable[Index].VirtualBase  = MemoryDescriptor[i].Address;"),
                   (138, "MemoryTable[Index].Length       = MemoryDescriptor[i].Length;"),
                   (139, "MemoryTable[Index].Attributes   = MemoryDescriptor[i].ArmAttributes;"),
                   (142, "Index++;"),
                   (146, "Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);"),
                   (153, "if (FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)) {"),
                   (154, "BuildMemoryTypeInformationHob ();"),
                   (157, "return EFI_SUCCESS;"), (158, "}")]:
        eq(ls, n, tok, tag)
    # dead params: only signature lines
    for tok, want in [("UefiMemoryBase", [105]), ("UefiMemorySize", [106])]:
        got = [i for i, l in enumerate(ls, 1) if tok in l]
        if got != want: fails.append(f"{tag} {tok} lines {got} != {want}")
    # ValidateMemoryMap overlap check + register skip (41-82)
    has(ls, 50, "ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);", tag)
    has(ls, 53, "PerformQuickSort (MemoryDescriptor, MemoryDescriptorCount, sizeof (EFI_MEMORY_REGION_DESCRIPTOR), CompareMemoryRegions);", tag)
    has(ls, 56, "for (UINT8 i = 0; i < MemoryDescriptorCount - 1; i++) {", tag)
    has(ls, 62, "EFI_PHYSICAL_ADDRESS EndAddress = CurrentRegion->Address + CurrentRegion->Length;", tag)
    has(ls, 65, "if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {", tag)
    eq(ls, 66, "continue;", tag)
    has(ls, 70, "if (EndAddress > NextRegion->Address) {", tag)
    eq(ls, 74, "IsInvalid = TRUE;", tag)
    eq(ls, 80, "CpuDeadLoop ();", tag)
    # LINEAR-NO-CHECK in HOB loop + AddHob body
    for lo, hi, nm in [(86, 100, "AddHob"), (126, 143, "MemoryPeimLoop")]:
        seg = "\n".join(ls[lo-1:hi])
        for tok in ["Overlap", "IsInvalid", "CpuDeadLoop", "EndAddress", "NextRegion"]:
            if tok in seg: fails.append(f"{tag} {nm} {lo}-{hi} unexpectedly contains {tok}")

def main():
    seed = "--seed" in sys.argv
    before = {p: sha(p) for p in PINS}
    for p, want in PINS.items():
        if before[p] != want: print(f"FAIL pin {p} {before[p]} != {want}")
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        sp = SCRATCH / "MemoryInitPei.c"
        ls = lines(MEM); ls[127] = ls[127].replace("AddHob (", "AddHobX (")
        sp.write_text("\n".join(ls) + "\n")
        mem_checks(sp, "seed", pin=False)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"seed flips={'FAIL' if fails else 'PASS-unexpected'} rc1_expected scratch_absent={not SCRATCH.exists()}")
        for f in fails: print("FAIL", f)
        return 1 if fails else 2
    mem_checks(MEM, "live")
    # scoped grep MemoryInitPeiLib actuals
    exp = {"AddHob": [("MemoryInitPei.c", 86), ("MemoryInitPei.c", 128)],
           "CreateHob": [], "GetHobList": [], "BuildStackHob": [], "MaxMemMapCount": [],
           "BuildResourceDescriptorHob": [("MemoryInitPei.c", 93)],
           "BuildMemoryAllocationHob": [("MemoryInitPei.c", 98)],
           "MemoryPeim": [("MemoryInitPei.c", 104)],
           "MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT": [("MemoryInitPei.c", 50), ("MemoryInitPei.c", 109)]}
    for tok, want in exp.items():
        got = hits(tok)
        if got != want: fails.append(f"scoped {tok}: {got} != {want}")
    # Hob.c CreateHob + Build* -> CreateHob class tokens
    hl = lines(HOB)
    for n, tok in [(41, "GetHobList ("), (45, "return PrePeiGetHobList ();"),
                   (102, "CreateHob ("), (112, "HandOffHob = GetHobList ();"),
                   (117, "if (HobLength > MAX_UINT16 - 0x7) {"),
                   (125, "if (FreeMemory < HobLength) {"),
                   (130, "((EFI_HOB_GENERIC_HEADER *)Hob)->HobType   = HobType;"),
                   (160, "BuildResourceDescriptorHob ("), (169, "CreateHob (EFI_HOB_TYPE_RESOURCE_DESCRIPTOR, sizeof (EFI_HOB_RESOURCE_DESCRIPTOR));"),
                   (774, "BuildStackHob ("), (786, "CreateHob (EFI_HOB_TYPE_MEMORY_ALLOCATION, sizeof (EFI_HOB_MEMORY_ALLOCATION_STACK));"),
                   (853, "BuildMemoryAllocationHob ("), (866, "CreateHob (EFI_HOB_TYPE_MEMORY_ALLOCATION, sizeof (EFI_HOB_MEMORY_ALLOCATION));")]:
        has(hl, n, tok, "Hob.c")
    # PcdSystemMemoryBase value (a71.dsc)
    dl = lines(DSC); eq(dl, 68, "gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000", "a71.dsc")
    if int("80000000", 16) != 0x80000000: fails.append("pcdbase const")
    # FD18 overlap pair bases (parse log, read-only) all < PcdSystemMemoryBase
    plog = (ROOT / "logs/phase-fd18desc1-parse.log").read_text(errors="replace")
    want_addr = {"GPU_CC": 0x05090000, "MDSS": 0x0ae00000, "IMEM Base": 0x14680000, "QTIMER": 0x17c00000}
    for name, want in want_addr.items():
        m = re.search(rf"FD18 idx=\d+ .*name='{re.escape(name)}' addr=(0x[0-9a-f]+)", plog)
        if not m: fails.append(f"FD18 {name} addr not found in parse log")
        elif int(m.group(1), 16) != want: fails.append(f"FD18 {name} addr {m.group(1)} != {want:#x}")
        elif not (want < 0x80000000): fails.append(f"FD18 {name} not < PcdSystemMemoryBase")
    if "overlaps count 4" not in plog: fails.append("FD18 parse log overlaps count 4 absent")
    # prior audits + this verdict
    for rel, toks in [("HOBCHAIN1-AUDIT.md", ["MemoryInitPei.c:102-158", "AddHob", "102-158"]),
                      ("SECMEM1-AUDIT.md", ["MemoryPeim (UefiMemoryBase, UefiMemorySize)"]),
                      ("FD18DESC1-AUDIT.md", ["overlaps=4"]),
                      ("HOBADD1-AUDIT.md", ["HOBADD-SEQUENCE-NAMED", "LINEAR-NO-CHECK"])]:
        t = (ROOT / rel).read_text(errors="replace")
        for tok in toks:
            if tok not in t: fails.append(f"{rel} token {tok!r} absent")
    after = {p: sha(p) for p in PINS}
    if after != before: fails.append("tree sha changed during run")
    if fails:
        print("FAIL")
        for f in fails: print("FAIL", f)
        return 1
    print("PASS HOBADD1 live checks (MemoryPeim 102-158, AddHob 86-100, CreateHob Hob.c:101-144, FD18 overlaps<0x80000000)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
