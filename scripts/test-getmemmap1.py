#!/usr/bin/env python3
"""GETMEMMAP1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-read: MemoryMapLib.c :114-:123 verbatim (both scopes sha pin),
ARRAY_SIZE/71/MAX128, MemoryMapLib.h:118-121 prototype, scoped
GetMemoryMap grep (MemoryInitPeiLib+Sec+Pei dirs) actuals, caller
MemoryInitPei.c returned-pointer lines, MemoryMapHelperLib cross-check.
--seed: scratch copy in tmp/phase-getmemmap1/, gMemoryDescriptor flip, FAIL rc1.
Exit 0 pass / 1 fail / 2 blocked.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-getmemmap1"
UEFI = Path("/home/signalss/a71/uefi")
C_UEFI = UEFI / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
C_HAK = Path("/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
MMAP_H = UEFI / "Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapLib.h"
BASE_H = UEFI / "Mu_Basecore/MdePkg/Include/Base.h"
PEI_C = UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c"
HELPER_C = UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c"
SEC_C = UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
C_SHA = "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99"
PEI_SHA = "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb"
AUDIT = ROOT / "GETMEMMAP1-AUDIT.md"
EXT = (".c", ".h", ".inf", ".dsc", ".dec")

EXPECTED_BODY = [
    '',
    'VOID',
    'GetMemoryMap (',
    '  OUT EFI_MEMORY_REGION_DESCRIPTOR **MemoryDescriptor,',
    '  OUT UINT8                         *MemoryDescriptorCount)',
    '{',
    '  // Pass Data',
    '  *MemoryDescriptor      = gMemoryDescriptor;',
    '  *MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);',
    '}',
]
fails = []

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def lines(p): return Path(p).read_text(errors="ignore").splitlines()
def norm(p): return re.sub(r"\s+", " ", Path(p).read_text(errors="ignore"))
def at(ls, n): return ls[n-1] if 1 <= n <= len(ls) else "<OOB>"

def grep(root):
    root = Path(root); hits = []; files = 0
    if not root.exists(): return files, hits
    it = [root] if root.is_file() else sorted(root.rglob("*"))
    for p in it:
        if not p.is_file() or p.suffix.lower() not in EXT: continue
        if "Build" in p.parts or ".git" in p.parts: continue
        files += 1
        for i, l in enumerate(lines(p), 1):
            if "GetMemoryMap" in l: hits.append((str(p), i, l.strip()))
    return files, hits

def bare(hits): return [h for h in hits if "gBS->GetMemoryMap" not in h[2] and "gBS ->GetMemoryMap" not in h[2]]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    need = [C_UEFI, C_HAK, MMAP_H, BASE_H, PEI_C, HELPER_C, SEC_C]
    if not all(p.exists() for p in need):
        print("BLOCKED absent:", [str(p) for p in need if not p.exists()]); return 2
    target = C_UEFI
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-MemoryMapLib.c"
        seed.write_text(C_UEFI.read_text().replace(
            "*MemoryDescriptor      = gMemoryDescriptor;",
            "*MemoryDescriptor      = gMemoryDescriptorX;"))
        target = seed
        print(f'SEED scratch {seed} gMemoryDescriptor->gMemoryDescriptorX FAIL-by-design')
    for p in (C_UEFI, C_HAK, MMAP_H, PEI_C, HELPER_C, SEC_C):
        print(f"HASH {p} {stat_size(p)} {sha(p)}")

    check("uefi C sha pin 3f4872e5..cbfde99", sha(C_UEFI) == C_SHA)
    check("hakios C sha identical", sha(C_HAK) == C_SHA)
    check("uefi C bytes 9123", stat_size(C_UEFI) == 9123)
    check("pei sha pin", sha(PEI_C) == PEI_SHA)

    d = lines(target)
    check("line count 123", len(d) == 123, str(len(d)))
    check("body :114-:123 verbatim (10)", d[113:123] == EXPECTED_BODY,
          f"diff={[(114+i,a,b) for i,(a,b) in enumerate(zip(d[113:123],EXPECTED_BODY)) if a!=b][:3]}")
    check("C:115 VOID no-return", at(d,115) == "VOID" and "return" not in "\n".join(d[113:123]))
    check("C:121 return descriptor token", at(d,121) == '  *MemoryDescriptor      = gMemoryDescriptor;', repr(at(d,121)))
    check("C:122 return count ARRAY_SIZE", at(d,122) == '  *MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);', repr(at(d,122)))
    check("C:118 count param type", 'OUT UINT8' in at(d,118) and "*MemoryDescriptorCount" in at(d,118))
    check("no standalone literal 71 in C", re.findall(r'(?<!\w)71(?!\w)', "\n".join(d)) == [])
    b = lines(BASE_H)
    check("Base.h:1411 ARRAY_SIZE def", at(b,1411) == '#define ARRAY_SIZE(Array)  (sizeof (Array) / sizeof ((Array)[0]))', repr(at(b,1411)))

    h = lines(MMAP_H)
    check("MMAP_H:11 MAX128 bound", at(h,11) == '#define MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128', repr(at(h,11)))
    check("MMAP_H:118-121 prototype verbatim",
          h[117:121] == ['VOID', 'GetMemoryMap (',
                          '  OUT EFI_MEMORY_REGION_DESCRIPTOR **MemoryDescriptor,',
                          '  OUT UINT8                         *MemoryDescriptorCount);'], repr(h[117:121]))
    check("MMAP_H:116 count doc token", 'The Number of Entries in the Memory Map.' in at(h,116))

    # scoped grep actuals
    scopes = {
        "MemoryInitPeiLib": UEFI / "Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib",
        "Sec-Silicium": UEFI / "Silicon/Silicium/SiliciumPkg/Sec",
        "Sec-Mu": UEFI / "Mu_Basecore/ArmPlatformPkg/Sec",
        "Include-Library": UEFI / "Silicon/Silicium/SiliciumPkg/Include/Library",
        "MemoryMapLibDef": UEFI / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib",
    }
    scoped = {}
    for name, root in scopes.items():
        f, hits = grep(root); scoped[name] = bare(hits)
        print(f"SCOPE {name} files={f} bare={len(scoped[name])} {scoped[name]}")
    check("scope MemoryInitPeiLib bare==1 @120",
          len(scoped["MemoryInitPeiLib"]) == 1 and scoped["MemoryInitPeiLib"][0][1] == 120
          and scoped["MemoryInitPeiLib"][0][2] == 'GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);')
    check("scope Sec-Silicium bare==0", scoped["Sec-Silicium"] == [])
    check("scope Sec-Mu bare==0", scoped["Sec-Mu"] == [])
    check("scope header bare==1 @119 proto", len(scoped["Include-Library"]) == 1 and scoped["Include-Library"][0][1] == 119)
    check("scope def bare==1 @116", len(scoped["MemoryMapLibDef"]) == 1 and scoped["MemoryMapLibDef"][0][1] == 116)

    mu_pei = []
    for name in ("PlatformPei", "MemoryInitPei", "PeilessSec"):
        f, hits = grep(UEFI / f"Mu_Basecore/ArmPlatformPkg/{name}"); mu_pei += bare(hits)
        print(f"SCOPE MuPei/{name} files={f} bare={len(bare(hits))}")
    check("scope Mu Pei dirs bare==0", mu_pei == [])

    sil_hits = grep(UEFI / "Silicon/Silicium/SiliciumPkg")[1]
    sil_bare, sil_gbs = bare(sil_hits), [x for x in sil_hits if "gBS->GetMemoryMap" in x[2]]
    print(f"SCOPE SiliciumPkg-wide total={len(sil_hits)} bare={len(sil_bare)} gBS={len(sil_gbs)}")
    check("SiliciumPkg-wide bare==4 (calls Pei:120 Helper:18/:51 + header:119)", len(sil_bare) == 4, str(sil_bare))
    # bare 4 = Pei:120, Helper:18, Helper:51, header:119 (def lives in a71Pkg)
    check("SiliciumPkg-wide gBS-> ==4 distinct", len(sil_gbs) == 4, str(sil_gbs))

    pei, sec, helper = lines(PEI_C), lines(SEC_C), lines(HELPER_C)
    check("PEI:10 include MemoryMapLib.h", at(pei,10) == '#include <Library/MemoryMapLib.h>', repr(at(pei,10)))
    check("PEI:110 descriptor decl NULL", at(pei,110).strip().startswith('EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor'))
    check("PEI:113 count=0", at(pei,113).strip().startswith('UINT8') and 'MemoryDescriptorCount' in at(pei,113) and '= 0;' in at(pei,113))
    check("PEI:120 call verbatim", at(pei,120) == '  GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);', repr(at(pei,120)))
    check("PEI:123 Validate use", at(pei,123) == '  ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);', repr(at(pei,123)))
    check("PEI:126 loop count guard", at(pei,126) == '  for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {', repr(at(pei,126)))
    check("PEI:128 AddHob(ptr[i])", at(pei,128) == '    AddHob (MemoryDescriptor[i]);', repr(at(pei,128)))
    check("PEI:131 HobOption use", 'MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting' in at(pei,131), repr(at(pei,131)))
    check("PEI:136 .Address use", at(pei,136).strip() == 'MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;', repr(at(pei,136)))
    check("PEI:50 MAX128 assert", at(pei,50) == '  ASSERT (MemoryDescriptorCount - 1 < MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT);', repr(at(pei,50)))
    check("SEC:80 MemoryPeim indirect, no bare", at(sec,80).strip() == 'Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);' and 'GetMemoryMap' not in at(sec,80))
    check("HELPER:18/:51 calls", at(helper,18).strip() == at(helper,51).strip() == 'GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);')
    check("HELPER:21/:54 loops", 'i < MemoryDescriptorCount' in at(helper,21) and 'i < MemoryDescriptorCount' in at(helper,54))
    check("HELPER:23 .Name / :56 .Address", 'MemoryDescriptor[i].Name' in at(helper,23) and 'MemoryDescriptor[i].Address' in at(helper,56))

    if AUDIT.exists():
        t = norm(AUDIT)
        for tok in ["GETMEMMAP-CALLERS-NAMED", "3f4872e5", "*MemoryDescriptor = gMemoryDescriptor;",
                    "*MemoryDescriptorCount = ARRAY_SIZE (gMemoryDescriptor);", "MemoryMapLib.h:118-121",
                    "MemoryInitPei.c:120", "MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT 128",
                    "sizeof (Array) / sizeof ((Array)[0])"]:
            check(f"audit token {tok!r}", tok in t)
    else:
        check("audit exists", False, str(AUDIT))
    for prior, toks in [("MEMMAPTAIL1-AUDIT.md", ["GetMemoryMap", "3f4872e5"]),
                        ("HOBADD1-AUDIT.md", ["GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);", "MemoryPeim"])]:
        p = ROOT / prior
        check(f"prior {prior} exists", p.exists())
        if p.exists():
            t = norm(p)
            for tok in toks: check(f"prior {prior} token {tok!r}", tok in t)
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)} {fails}"))
    return 1 if fails else 0

def stat_size(p): return Path(p).stat().st_size

if __name__ == "__main__":
    sys.exit(main())
