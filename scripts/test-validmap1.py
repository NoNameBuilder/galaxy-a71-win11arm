#!/usr/bin/env python3
"""VALIDMAP1 harness: stdlib only, live re-read asserts. --seed flips :65 guard in tmp copy, must FAIL rc1."""
import hashlib, pathlib, re, shutil, sys

ROOT = pathlib.Path("/home/signalss/galaxy-a71-win11arm")
BASE = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg")
MEM = BASE / "Library/MemoryInitPeiLib/MemoryInitPei.c"
LIB = MEM.parent
SEC = BASE / "Sec"
PKG = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
DSC = PKG / "a71.dsc"
DEC = PKG / "a71.dec"
SCRATCH = ROOT / "tmp/phase-validmap1"
PINS = {
    MEM: "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb",
    DSC: "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
    DEC: "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    SEC / "Sec.c": "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754",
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
def scoped_hits(dirs, token, relbase):
    out = []
    for d in dirs:
        for p in sorted(d.rglob("*")):
            if p.is_file() and p.suffix in (".c", ".h", ".inf", ".S", ".dec", ".dsc"):
                for i, l in enumerate(lines(p), 1):
                    if token in l: out.append((str(p.relative_to(relbase)), i))
    return sorted(out)

def mem_checks(path, tag, pin=True):
    ls = lines(path)
    if pin and sha(path) != PINS[MEM]: fails.append(f"{tag} sha mismatch {sha(path)}")
    if len(ls) != 158: fails.append(f"{tag} linecount {len(ls)} != 158")
    # ValidateMemoryMap definition 41-82 (STATIC 41 -> closing } 82)
    for n, w in [(41, "STATIC"), (42, "VOID"), (43, "ValidateMemoryMap ("),
                 (44, "IN OUT EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor,"),
                 (45, "IN     UINT8                         MemoryDescriptorCount)"),
                 (46, "{"), (47, "BOOLEAN IsInvalid = FALSE;"),
                 (50, "ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);"),
                 (53, "PerformQuickSort (MemoryDescriptor, MemoryDescriptorCount, sizeof (EFI_MEMORY_REGION_DESCRIPTOR), CompareMemoryRegions);"),
                 (56, "for (UINT8 i = 0; i < MemoryDescriptorCount - 1; i++) {"),
                 (58, "EFI_MEMORY_REGION_DESCRIPTOR *CurrentRegion = &MemoryDescriptor[i];"),
                 (59, "EFI_MEMORY_REGION_DESCRIPTOR *NextRegion    = &MemoryDescriptor[i + 1];"),
                 (62, "EFI_PHYSICAL_ADDRESS EndAddress = CurrentRegion->Address + CurrentRegion->Length;"),
                 (65, "if (CurrentRegion->Address < FixedPcdGet64 (PcdSystemMemoryBase)) {"),
                 (66, "continue;"), (67, "}"),
                 (70, "if (EndAddress > NextRegion->Address) {"),
                 (74, "IsInvalid = TRUE;"), (75, "}"), (76, "}"),
                 (79, "if (IsInvalid) {"), (80, "CpuDeadLoop ();"), (81, "}"), (82, "}")]:
        eq(ls, n, w, tag)
    has(ls, 71, "Overlap!", tag)
    has(ls, 71, "CurrentRegion->Name", tag)
    # vicinity tokens +-8: 65 guard (57-73), 70 overlap (62-78), 80 deadloop (72-88)
    for n, tok in [(57, "Get Current & Next Memory Region"), (61, "Calculate Current End Address"),
                   (64, "Skip Register Regions"), (69, "Check for Overlap"),
                   (73, "Set Memory Map State"), (78, "Check Memory Map State"),
                   (84, "STATIC"), (86, "AddHob (IN EFI_MEMORY_REGION_DESCRIPTOR MemoryRegion)")]:
        has(ls, n, tok, tag)
    # exit tokens: VOID, no return in 41-82; only continue :66 / CpuDeadLoop :80 exits
    seg = "\n".join(ls[40:82])
    if "return" in seg: fails.append(f"{tag} return token in ValidateMemoryMap 41-82")
    if seg.count("CpuDeadLoop") != 1: fails.append(f"{tag} CpuDeadLoop count in 41-82 != 1")
    if seg.count("continue") != 1: fails.append(f"{tag} continue count in 41-82 != 1")
    # caller context: MemoryPeim 102-158 order GetMemoryMap < Validate < loop < AddHob
    for n, w in [(104, "MemoryPeim ("), (120, "GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);"),
                 (123, "ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);"),
                 (126, "for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {"),
                 (128, "AddHob (MemoryDescriptor[i]);"), (158, "}")]:
        eq(ls, n, w, tag)
    if not (120 < 123 < 126 < 128): fails.append(f"{tag} caller order 120<123<126<128 broken")

def main():
    seed = "--seed" in sys.argv
    before = {p: sha(p) for p in PINS}
    for p, want in PINS.items():
        if before[p] != want: print(f"FAIL pin {p} {before[p]} != {want}")
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        sp = SCRATCH / "MemoryInitPei.c"
        ls = lines(MEM); ls[64] = ls[64].replace("< FixedPcdGet64", "> FixedPcdGet64")
        sp.write_text("\n".join(ls) + "\n")
        mem_checks(sp, "seed", pin=False)
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"seed flips={'FAIL' if fails else 'PASS-unexpected'} rc1_expected scratch_absent={not SCRATCH.exists()}")
        for f in fails: print("FAIL", f)
        return 1 if fails else 2
    mem_checks(MEM, "live")
    # callers: scoped MemoryInitPeiLib + Sec (only *pei* dir under SiliciumPkg is the lib)
    pei_dirs = sorted((str(p.relative_to(BASE)) for p in BASE.rglob("*") if p.is_dir() and "pei" in p.name.lower()))
    if pei_dirs != ["Library/MemoryInitPeiLib"]: fails.append(f"pei dirs {pei_dirs} != ['Library/MemoryInitPeiLib']")
    # .c/.h/.inf/.S in scope dirs
    got_lib = scoped_hits([LIB], "ValidateMemoryMap", BASE)
    want_lib = [("Library/MemoryInitPeiLib/MemoryInitPei.c", 43), ("Library/MemoryInitPeiLib/MemoryInitPei.c", 123)]
    if got_lib != want_lib: fails.append(f"ValidateMemoryMap lib hits {got_lib} != {want_lib}")
    got_sec = scoped_hits([SEC], "ValidateMemoryMap", BASE)
    if got_sec != []: fails.append(f"ValidateMemoryMap Sec hits {got_sec} != []")
    # PcdSystemMemoryBase: Platform DEC/DSC vicinity (a71Pkg .dec/.dsc recursive)
    got_pcd = []
    for p in sorted(PKG.rglob("*")):
        if p.is_file() and p.suffix in (".dec", ".dsc"):
            for i, l in enumerate(lines(p), 1):
                if "PcdSystemMemoryBase" in l: got_pcd.append((str(p.relative_to(PKG)), i, l.strip()))
    want_pcd = [("a71.dsc", 68, "gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000")]
    if got_pcd != want_pcd: fails.append(f"Pcd hits {got_pcd} != {want_pcd}")
    if DEC.read_bytes() != b"": fails.append("a71.dec not empty")
    dl = lines(DSC); eq(dl, 68, "gArmTokenSpaceGuid.PcdSystemMemoryBase|0x80000000", "a71.dsc")
    has(dl, 66, "# DDR Memory", "a71.dsc")
    # FD18 bases-below claim: HOBADD1 quoted bases + parse log actuals
    hob = (ROOT / "HOBADD1-AUDIT.md").read_text(errors="replace")
    for tok in ["GPU_CC `0x05090000`", "MDSS `0x0ae00000`", "IMEM Base `0x14680000`", "QTIMER `0x17c00000`", "a71.dsc:68"]:
        if tok not in hob: fails.append(f"HOBADD1 token {tok!r} absent")
    plog = (ROOT / "logs/phase-fd18desc1-parse.log").read_text(errors="replace")
    want_addr = {"GPU_CC": 0x05090000, "MDSS": 0x0ae00000, "IMEM Base": 0x14680000, "QTIMER": 0x17c00000}
    for name, want in want_addr.items():
        m = re.search(rf"FD18 idx=\d+ .*name='{re.escape(name)}' addr=(0x[0-9a-f]+)", plog)
        if not m: fails.append(f"FD18 {name} addr not found")
        elif int(m.group(1), 16) != want: fails.append(f"FD18 {name} addr {m.group(1)} != {want:#x}")
        elif not (want < 0x80000000): fails.append(f"FD18 {name} not < 0x80000000")
    if "overlaps count 4" not in plog: fails.append("FD18 overlaps count 4 absent")
    # prior audits + verdict
    for rel, toks in [("HOBADD1-AUDIT.md", ["ValidateMemoryMap` :41-82", "HOBADD-SEQUENCE-NAMED"]),
                      ("SECMEM1-AUDIT.md", ["MemoryPeim (UefiMemoryBase, UefiMemorySize)", "InitializeMemory"])]:
        t = (ROOT / rel).read_text(errors="replace")
        for tok in toks:
            if tok not in t: fails.append(f"{rel} token {tok!r} absent")
    vt = (ROOT / "VALIDMAP1-AUDIT.md").read_text(errors="replace")
    if "VALIDMAP-CALLER-NAMED" not in vt: fails.append("VALIDMAP1 verdict token absent")
    after = {p: sha(p) for p in PINS}
    if after != before: fails.append("tree sha changed during run")
    if fails:
        print("FAIL")
        for f in fails: print("FAIL", f)
        return 1
    print("PASS VALIDMAP1 live checks (ValidateMemoryMap 41-82, caller :123<loop :126, PcdSystemMemoryBase a71.dsc:68=0x80000000, FD18 bases<base)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
