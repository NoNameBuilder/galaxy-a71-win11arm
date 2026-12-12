#!/usr/bin/env python3
"""HOBCHAIN1 harness (stdlib only, read-only trees). Live re-grep S1
(SiliciumPkg/Sec + Library/MemoryInitPeiLib) HobConstructor x1 Sec.c:76,
PrePeiSetHobList x1 Sec.c:77, MemoryPeim x3 (Sec.c:80/Sec.h:25/
MemoryInitPei.c:104), GetHobList/CreateHobList x0 in S1, BuildStackHob
x1 Sec.c:86, order 76<77<80<86; S2 linked defs Hob.c HobConstructor
:67-99 + GetHobList :41-45 + CreateHob :112, PrePiHobListPointer.c
PrePei* :24/:39 TPIDRURW, headers, Sec.inf/DSC linkage, MemoryPeim body
:120/:128/:146/:154 + AddHob :93/:98 + unused params, Sec.c sha pinned.
--seed flips Sec.c:77 in tmp copy -> FAIL rc1. Exit 0/1/2."""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-hobchain1"
AUDIT = ROOT / "HOBCHAIN1-AUDIT.md"
PKG = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg")
MU = Path("/home/signalss/a71/uefi/Mu_Basecore")
SEC_C = PKG / "Sec/Sec.c"
PIN = "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754"
HOB_C = MU / "EmbeddedPkg/Library/PrePiHobLib/Hob.c"
PTR_C = MU / "ArmPlatformPkg/Library/PrePiHobListPointerLib/PrePiHobListPointer.c"
PREPI_H = MU / "EmbeddedPkg/Include/Library/PrePiLib.h"
PTR_H = MU / "EmbeddedPkg/Include/Library/PrePiHobListPointerLib.h"
MEM_C = PKG / "Library/MemoryInitPeiLib/MemoryInitPei.c"
fails, blocked = [], False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def ln(lines, n):
    return lines[n - 1] if 1 <= n <= len(lines) else ""


def lines_of(p):
    return p.read_text(errors="replace").splitlines()


def s1_hits(tok):
    hits = []
    for scope in (PKG / "Sec", PKG / "Library/MemoryInitPeiLib"):
        for f in sorted(p for p in scope.rglob("*") if p.is_file() and p.suffix in {".c", ".h", ".inf", ".S"}):
            for i, l in enumerate(lines_of(f), 1):
                if tok in l:
                    hits.append(f"{f.relative_to(PKG)}:{i}")
    return hits


def main():
    global blocked
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    need = [SEC_C, AUDIT, ROOT / "SECMEM1-AUDIT.md", ROOT / "SECFB1-AUDIT.md",
            HOB_C, PTR_C, PREPI_H, PTR_H, MEM_C, PKG / "Sec/Sec.inf", PKG / "SiliciumPkg.dsc.inc"]
    for p in need:
        if not p.exists():
            print(f"BLOCKED  missing {p}")
            blocked = True
    if blocked:
        print("RESULT BLOCKED")
        return 2
    h0 = hashlib.sha256(SEC_C.read_bytes()).hexdigest()
    sec = SEC_C.read_text(errors="replace")
    L = sec.splitlines()
    check("Sec.c sha256 pinned", h0 == PIN, h0)
    # Task1/2: S1 scoped grep actuals
    check("S1 HobConstructor x1 Sec.c:76 only (no def in S1)",
          s1_hits("HobConstructor") == ["Sec/Sec.c:76"], str(s1_hits("HobConstructor")))
    check("S1 PrePeiSetHobList x1 Sec.c:77 only (no def in S1)",
          s1_hits("PrePeiSetHobList") == ["Sec/Sec.c:77"], str(s1_hits("PrePeiSetHobList")))
    check("S1 MemoryPeim x3 Sec.c:80 Sec.h:25 MemoryInitPei.c:104",
          s1_hits("MemoryPeim") == ["Sec/Sec.c:80", "Sec/Sec.h:25", "Library/MemoryInitPeiLib/MemoryInitPei.c:104"],
          str(s1_hits("MemoryPeim")))
    check("S1 GetHobList x0 + CreateHobList x0", s1_hits("GetHobList") == [] and s1_hits("CreateHobList") == [])
    check("S1 BuildStackHob x1 Sec.c:86", s1_hits("BuildStackHob") == ["Sec/Sec.c:86"])
    check("Sec.c :76 HobConstructor / :77 PrePei / :80 MemoryPeim / :86 BuildStack exact",
          ln(L, 76).strip() == "HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));"
          and ln(L, 77).strip() == "PrePeiSetHobList (HobList);"
          and ln(L, 80).strip() == "Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);"
          and "BuildStackHob" in ln(L, 86) and "PcdCPUCoresStackBase" in ln(L, 86))
    check("chain order 62<66<67<76<77<80<86", 62 < 66 < 67 < 76 < 77 < 80 < 86
          and "UefiMemoryBase = UefiMemoryRegion.Address" in ln(L, 66))
    # Task1: HobConstructor def S2 (PrePiHobLib, SEC HobLib)
    H = lines_of(HOB_C)
    check("Hob.c:67-68 type+name / :69-72 params / :74 {",
          "EFI_HOB_HANDOFF_INFO_TABLE *" in ln(H, 67) and ln(H, 68).strip() == "HobConstructor ("
          and "EfiMemoryBegin" in ln(H, 69) and "EfiFreeMemoryTop" in ln(H, 72) and ln(H, 74).strip() == "{")
    check("Hob.c creation :78 Hob=Bottom :79 HobEnd=Hob+1 :81 HANDOFF :85 END_OF_HOB_LIST",
          ln(H, 78).strip() == "Hob    = EfiFreeMemoryBottom;"
          and ln(H, 79).strip() == "HobEnd = (EFI_HOB_GENERIC_HEADER *)(Hob+1);"
          and "EFI_HOB_TYPE_HANDOFF" in ln(H, 81) and "EFI_HOB_TYPE_END_OF_HOB_LIST" in ln(H, 85))
    check("Hob.c fields :92-96 + :98 return Hob / :99 }",
          "EfiMemoryTop" in ln(H, 92) and "EfiFreeMemoryBottom" in ln(H, 95)
          and "EfiEndOfHobList" in ln(H, 96) and ln(H, 98).strip() == "return Hob;" and ln(H, 99).strip() == "}")
    check("Hob.c HobConstructor substring x1 + CreateHobList x0",
          "\n".join(H).count("HobConstructor") == 1 and "CreateHobList" not in "\n".join(H))
    check("PrePiLib.h:273-274 HobConstructor proto",
          ln(lines_of(PREPI_H), 273).strip() == "EFI_HOB_HANDOFF_INFO_TABLE *" and ln(lines_of(PREPI_H), 274).strip() == "HobConstructor (")
    check("Hob.c GetHobList :41 def / :45 return PrePeiGetHobList() / CreateHob :112 GetHobList()",
          ln(H, 41).strip() == "GetHobList (" and ln(H, 45).strip() == "return PrePeiGetHobList ();"
          and ln(H, 112).strip() == "HandOffHob = GetHobList ();")
    check("Hob.c SetHobList wrapper :56/:60 return PrePeiSetHobList(HobList)",
          ln(H, 56).strip() == "SetHobList (" and ln(H, 60).strip() == "return PrePeiSetHobList (HobList);")
    # Task2: PrePeiSetHobList def S2 (PrePiHobListPointerLib, SEC)
    P = lines_of(PTR_C)
    check("Ptr.c PrePeiGet :24 name / :28 ArmReadTpidrurw",
          ln(P, 24).strip() == "PrePeiGetHobList (" and ln(P, 28).strip() == "return (VOID *)ArmReadTpidrurw ();")
    check("Ptr.c PrePeiSet :37-39 / :43 ArmWriteTpidrurw((UINTN)HobList) / :45 SUCCESS / :46 }",
          ln(P, 37).strip() == "EFI_STATUS" and ln(P, 39).strip() == "PrePeiSetHobList ("
          and ln(P, 43).strip() == "ArmWriteTpidrurw ((UINTN)HobList);"
          and ln(P, 45).strip() == "return EFI_SUCCESS;" and ln(P, 46).strip() == "}")
    check("Ptr.h:21 PrePeiGet proto / :33 PrePeiSet proto",
          ln(lines_of(PTR_H), 21).strip() == "PrePeiGetHobList (" and ln(lines_of(PTR_H), 33).strip() == "PrePeiSetHobList (")
    # linkage Sec.inf + DSC SEC section
    SI = lines_of(PKG / "Sec/Sec.inf")
    check("Sec.inf :35 PrePiLib :40 PrePiHobListPointerLib :43 MemoryInitPeiLib :48 HobLib",
          ln(SI, 35).strip() == "PrePiLib" and ln(SI, 40).strip() == "PrePiHobListPointerLib"
          and ln(SI, 43).strip() == "MemoryInitPeiLib" and ln(SI, 48).strip() == "HobLib")
    D = lines_of(PKG / "SiliciumPkg.dsc.inc")
    check("DSC :176 MemoryInitPeiLib|Silicium :196 PrePiLib|EmbeddedPkg",
          "MemoryInitPeiLib|SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.inf" in ln(D, 176)
          and "PrePiLib|EmbeddedPkg/Library/PrePiLib/PrePiLib.inf" in ln(D, 196))
    check("DSC SEC :344 header / :345 HobLib|PrePiHobLib / :348 PrePiHobListPointerLib|ArmPlatformPkg",
          ln(D, 344).strip() == "[LibraryClasses.common.SEC]"
          and "HobLib|EmbeddedPkg/Library/PrePiHobLib/PrePiHobLib.inf" in ln(D, 345)
          and "PrePiHobListPointerLib|ArmPlatformPkg/Library/PrePiHobListPointerLib/PrePiHobListPointerLib.inf" in ln(D, 348))
    # Task3: MemoryPeim def + body
    M = lines_of(MEM_C)
    mt = "\n".join(M)
    check("MemoryInitPei.c:102 EFI_STATUS/:104 MemoryPeim( /:105-106 params /:107 {",
          ln(M, 102).strip() == "EFI_STATUS" and ln(M, 104).strip() == "MemoryPeim ("
          and "UefiMemoryBase" in ln(M, 105) and "UefiMemorySize" in ln(M, 106) and ln(M, 107).strip() == "{")
    check("MemoryPeim body :120 GetMemoryMap / :123 Validate / :128 AddHob / :146 ArmConfigureMmu / :154 BuildMemTypeInfo / :157 SUCCESS",
          "GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);" in ln(M, 120)
          and "ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);" in ln(M, 123)
          and ln(M, 128).strip() == "AddHob (MemoryDescriptor[i]);"
          and "ArmConfigureMmu (MemoryTable" in ln(M, 146)
          and ln(M, 154).strip() == "BuildMemoryTypeInformationHob ();"
          and ln(M, 157).strip() == "return EFI_SUCCESS;" and ln(M, 158).strip() == "}")
    check("AddHob def :86 / :93 BuildResourceDescriptorHob / :98 BuildMemoryAllocationHob",
          ln(M, 86).strip().startswith("AddHob (") and "BuildResourceDescriptorHob (MemoryRegion.ResourceType" in ln(M, 93)
          and "BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType);" in ln(M, 98))
    check("MemoryInitPei.c GetHobList x0 BuildStackHob x0 HobList x0 (params only :105/:106)",
          "GetHobList" not in mt and "BuildStackHob" not in mt and "HobList" not in mt
          and mt.count("UefiMemoryBase") == 1 and mt.count("UefiMemorySize") == 1)
    check("Hob.c Build* via CreateHob :169 Resource :774/:786 Stack :853/:866 Alloc",
          "CreateHob (EFI_HOB_TYPE_RESOURCE_DESCRIPTOR" in ln(H, 169)
          and ln(H, 774).strip() == "BuildStackHob (" and "EFI_HOB_TYPE_MEMORY_ALLOCATION" in ln(H, 786)
          and ln(H, 853).strip() == "BuildMemoryAllocationHob (" and "EFI_HOB_TYPE_MEMORY_ALLOCATION" in ln(H, 866))
    check("Sec.h:25 MemoryPeim proto", ln(lines_of(PKG / "Sec/Sec.h"), 25).strip() == "MemoryPeim (")
    # prior audits + verdict
    for fn, toks in (("SECMEM1-AUDIT.md", ("SECMEM-HEAPUSE-NAMED", "HobConstructor` (:76)", "PrePeiSetHobList` (:77)", "BuildStackHob` (:86)")),
                     ("SECFB1-AUDIT.md", ("SECFB-SECC-NAMED", "9977edb1", "InitializeMemory` (:118"))):
        t = (ROOT / fn).read_text(errors="replace")
        check(f"{fn} tokens", all(x in t for x in toks))
    check("HOBCHAIN1 verdict token", "HOBCHAIN-LINKS-NAMED" in AUDIT.read_text(errors="replace"))
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        sp = SCRATCH / "seed-Sec.c"
        sp.write_text(sec.replace("PrePeiSetHobList (HobList);", "PrePeiSetHobListX (HobList);", 1), errors="replace")
        stxt = sp.read_text(errors="replace")
        print(f"SEED flipped :77 PrePeiSetHobList -> PrePeiSetHobListX in {sp} (scratch only)")
        check("seed :77 PrePeiSetHobList pinned (seed copy must FAIL)",
              ln(stxt.splitlines(), 77).strip() == "PrePeiSetHobList (HobList);",
              ln(stxt.splitlines(), 77).strip())
        sp.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production Sec.c untouched by seed", "PrePeiSetHobList (HobList);" in SEC_C.read_text(errors="replace"))
    h1 = hashlib.sha256(SEC_C.read_bytes()).hexdigest()
    check("Sec.c sha256 stable after run", h0 == h1 == PIN, h1)
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
