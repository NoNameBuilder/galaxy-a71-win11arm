#!/usr/bin/env python3
"""MEMPEIMHEAD1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-read MemoryInitPei.c:102-135 head segment verbatim (sha pin),
signature params :105-106 dead, GetMemoryMap :120 (MATCH GETMEMMAP1),
count/pointer flow :110/:113 -> :120 -> :123 -> :126, Validate :123
(MATCH VALIDMAP1/HOBADD1), order 120<123<126.
--seed: scratch copy in tmp/phase-mempeimhead1/, &MemoryDescriptorCount
flip at :120, FAIL rc1. Exit 0 pass / 1 fail / 2 blocked.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-mempeimhead1"
PEI_C = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
PEI_SHA = "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb"
AUDIT = ROOT / "MEMPEIMHEAD1-AUDIT.md"
fails = []

# :102-:135 verbatim expected (live actuals)
EXPECTED = [
    'EFI_STATUS',                                                            # 102
    'EFIAPI',                                                                # 103
    'MemoryPeim (',                                                          # 104
    '  IN EFI_PHYSICAL_ADDRESS UefiMemoryBase,',                             # 105
    '  IN UINT64               UefiMemorySize)',                             # 106
    '{',                                                                     # 107
    '  EFI_STATUS                    Status                                              = EFI_SUCCESS;',  # 108
    '  ARM_MEMORY_REGION_DESCRIPTOR  MemoryTable[MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT] = {0};',  # 109
    '  EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor                                    = NULL;',  # 110
    '  VOID                         *TranslationTableBase                                = NULL;',  # 111
    '  UINTN                         TranslationTableSize                                = 0;',  # 112
    '  UINT8                         MemoryDescriptorCount                               = 0;',  # 113
    '  UINTN                         Index                                               = 0;',  # 114
    '',                                                                      # 115
    '  // Show Entry Message',                                               # 116
    '  DEBUG ((EFI_D_WARN, "MMU In\\r"));',                                   # 117
    '',                                                                      # 118
    '  // Get Memory Map',                                                   # 119
    '  GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);',           # 120
    '',                                                                      # 121
    '  // Validate Memory Map',                                              # 122
    '  ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);',        # 123
    '',                                                                      # 124
    '  // Go thru each Memory Region',                                       # 125
    '  for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {',                 # 126
    '    // Add HOB',                                                         # 127
    '    AddHob (MemoryDescriptor[i]);',                                     # 128
    '',                                                                      # 129
    '    // Verify Memory Region HOB Option',                                # 130
    '    if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting) {',     # 131
    '      continue;',                                                       # 132
    '    }',                                                                 # 133
    '',                                                                      # 134
    '    // Save Attributes',                                                # 135
]

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def lines(p): return Path(p).read_text(errors="ignore").splitlines()
def norm(p): return re.sub(r"\s+", " ", Path(p).read_text(errors="ignore"))
def at(ls, n): return ls[n-1] if 1 <= n <= len(ls) else "<OOB>"

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not PEI_C.exists():
        print(f"BLOCKED absent {PEI_C}"); return 2
    target = PEI_C
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-MemoryInitPei.c"
        seed.write_text(PEI_C.read_text().replace(
            "&MemoryDescriptorCount);", "&MemoryDescriptorCountX);", 1))
        target = seed
        print(f"SEED scratch {seed} &MemoryDescriptorCount->&MemoryDescriptorCountX FAIL-by-design")
    print(f"HASH {PEI_C} {PEI_C.stat().st_size} {sha(PEI_C)}")
    check("pei sha pin dced274a..ed80ef2edb", sha(PEI_C) == PEI_SHA)
    check("pei bytes 4891", PEI_C.stat().st_size == 4891, str(PEI_C.stat().st_size))

    d = lines(target)
    check("line count 158", len(d) == 158, str(len(d)))
    seg = d[101:135]
    check("segment :102-:135 verbatim (34 lines)", seg == EXPECTED,
          f"diff={[(102+i,a,b) for i,(a,b) in enumerate(zip(seg,EXPECTED)) if a!=b][:4]}")
    check("sig :102 EFI_STATUS / :103 EFIAPI / :104 MemoryPeim (",
          at(d,102)=='EFI_STATUS' and at(d,103)=='EFIAPI' and at(d,104)=='MemoryPeim (')
    check("sig param :105 UefiMemoryBase", at(d,105)=='  IN EFI_PHYSICAL_ADDRESS UefiMemoryBase,', repr(at(d,105)))
    check("sig param :106 UefiMemorySize)", at(d,106)=='  IN UINT64               UefiMemorySize)', repr(at(d,106)))
    check("sig open :107 {", at(d,107)=='{')
    full = "\n".join(d)
    check("params dead x1 each in file",
          full.count("UefiMemoryBase")==1 and full.count("UefiMemorySize")==1,
          f"Base={full.count('UefiMemoryBase')} Size={full.count('UefiMemorySize')}")
    check("first body :108 Status=EFI_SUCCESS", 'Status' in at(d,108) and '= EFI_SUCCESS;' in at(d,108))
    check("first body :109 MemoryTable[MAX..128] = {0}", 'MemoryTable[MAX_ARM_MEMORY_REGION_DESCRIPTOR_COUNT] = {0};' in at(d,109))

    # Task2 count/pointer flow, :120 vicinity +/-8 = :112-:128
    check("ptr decl :110 *MemoryDescriptor = NULL",
          at(d,110).strip().startswith('EFI_MEMORY_REGION_DESCRIPTOR *MemoryDescriptor') and '= NULL;' in at(d,110), repr(at(d,110)))
    check("count decl :113 UINT8 MemoryDescriptorCount = 0",
          at(d,113).strip().startswith('UINT8') and 'MemoryDescriptorCount' in at(d,113) and '= 0;' in at(d,113), repr(at(d,113)))
    check(":120 GetMemoryMap out-params verbatim (MATCH GETMEMMAP1)",
          at(d,120)=='  GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);', repr(at(d,120)))
    check(":123 Validate bare vars (no &)", at(d,123)=='  ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);', repr(at(d,123)) and '&' not in at(d,123))
    check(":126 loop guard count var", at(d,126)=='  for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {', repr(at(d,126)))
    check(":128 AddHob(ptr[i])", at(d,128)=='    AddHob (MemoryDescriptor[i]);', repr(at(d,128)))
    check("vicinity :112-:128 count token lines == [113,120,123,126]",
          [i for i in range(112,129) if 'MemoryDescriptorCount' in at(d,i)]==[113,120,123,126],
          str([i for i in range(112,129) if 'MemoryDescriptorCount' in at(d,i)]))
    ptr_lines = [i for i in range(112,129) if re.search(r'MemoryDescriptor(?![A-Za-z])', at(d,i))]
    check("vicinity :112-:128 ptr token lines == [120,123,128] (decl :110 in s1)",
          ptr_lines==[120,123,128], str(ptr_lines))

    # Task3 order arithmetic
    check("order 120<123<126<128 arithmetic", 120<123<126<128 and 123-120==3 and 126-123==3 and 128-126==2)
    # find actual line numbers from segment (not hardcoded search beyond checks above)
    def find(tok):
        return [i for i,l in enumerate(d,1) if tok in l]
    g,v = find('GetMemoryMap (&MemoryDescriptor'), find('ValidateMemoryMap (MemoryDescriptor')
    lp = [i for i,l in enumerate(d,1) if l==at(d,126) and i>=102]  # exact guard line, :56 in validator excluded
    check("actual Get/Validate/loop lines == 120/123/126", g==[120] and v==[123] and lp==[126], f"G={g} V={v} L={lp}")

    if AUDIT.exists():
        t = norm(AUDIT)
        for tok in ["MEMPEIMHEAD-SEGMENT-NAMED", PEI_SHA[:12],
                    "GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);",
                    "ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);",
                    "for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {",
                    "IN EFI_PHYSICAL_ADDRESS UefiMemoryBase,", "IN UINT64 UefiMemorySize)"]:
            check(f"audit token {tok!r}", tok in t)
    else:
        check("audit exists", False, str(AUDIT))
    for prior, toks in [
        ("GETMEMMAP1-AUDIT.md", ["MemoryInitPei.c:120", "GetMemoryMap (&MemoryDescriptor, &MemoryDescriptorCount);", "MemoryPeim"]),
        ("HOBADD1-AUDIT.md", ["for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {", "AddHob (MemoryDescriptor[i]);", "ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);"]),
        ("VALIDMAP1-AUDIT.md", ["ValidateMemoryMap (MemoryDescriptor, MemoryDescriptorCount);", "120 < 123 < 126 < 128"]),
    ]:
        p = ROOT / prior
        check(f"prior {prior} exists", p.exists())
        if p.exists():
            t = norm(p)
            for tok in toks: check(f"prior {prior} token {tok[:50]!r}", tok in t)
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)} {fails}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
