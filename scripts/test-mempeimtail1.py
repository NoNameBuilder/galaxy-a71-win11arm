#!/usr/bin/env python3
"""MEMPEIMTAIL1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-read MemoryInitPei.c:133-158 tail verbatim (sha pin),
MMU fill :136-139, Index++ :142, ArmConfigureMmu :146,
BuildMemoryTypeInformationHob :154, return :157, close :158=EOF.
Cache branch :131 HobOnlyNoCacheSetting -> :132 continue (x0 in segment),
AddHob :128 before branch. --seed: scratch flip Index++ at :142, FAIL rc1.
Exit 0 pass / 1 fail / 2 blocked.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-mempeimtail1"
PEI_C = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
PEI_SHA = "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb"
AUDIT = ROOT / "MEMPEIMTAIL1-AUDIT.md"
fails = []

# :133-:158 verbatim expected (live actuals)
EXPECTED = [
    '    }',                                                                                                  # 133
    '',                                                                                                     # 134
    '    // Save Attributes',                                                                               # 135
    '    MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;',                                   # 136
    '    MemoryTable[Index].VirtualBase  = MemoryDescriptor[i].Address;',                                   # 137
    '    MemoryTable[Index].Length       = MemoryDescriptor[i].Length;',                                    # 138
    '    MemoryTable[Index].Attributes   = MemoryDescriptor[i].ArmAttributes;',                             # 139
    '',                                                                                                     # 140
    '    // Increase Memory Table Index',                                                                   # 141
    '    Index++;',                                                                                         # 142
    '  }',                                                                                                  # 143
    '',                                                                                                     # 144
    '  // Configure MMU',                                                                                   # 145
    '  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);',              # 146
    '  if (EFI_ERROR (Status)) {',                                                                          # 147
    '    DEBUG ((EFI_D_ERROR, "Failed to Configure MMU! Status = %r\\n", Status));',                        # 148
    '    return Status;',                                                                                   # 149
    '  }',                                                                                                  # 150
    '',                                                                                                     # 151
    '  // Build Memory Type Info HOB',                                                                      # 152
    '  if (FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)) {',                                     # 153
    '    BuildMemoryTypeInformationHob ();',                                                                # 154
    '  }',                                                                                                  # 155
    '',                                                                                                     # 156
    '  return EFI_SUCCESS;',                                                                                # 157
    '}',                                                                                                    # 158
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
        seed.write_text(PEI_C.read_text().replace("    Index++;", "    IndexX++;", 1))
        target = seed
        print(f"SEED scratch {seed} Index++->IndexX++ FAIL-by-design")
    print(f"HASH {PEI_C} {PEI_C.stat().st_size} {sha(PEI_C)}")
    check("pei sha pin dced274a..ed80ef2edb MATCH", sha(PEI_C) == PEI_SHA)
    check("pei bytes 4891", PEI_C.stat().st_size == 4891, str(PEI_C.stat().st_size))

    d = lines(target)
    check("line count 158 (EOF == def-end claim)", len(d) == 158, str(len(d)))
    seg = d[132:158]
    check("segment :133-:158 verbatim (26 lines)", seg == EXPECTED,
          f"diff={[(133+i,a,b) for i,(a,b) in enumerate(zip(seg,EXPECTED)) if a!=b][:4]}")
    check("fill :136 PhysicalBase", at(d,136)=='    MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;', repr(at(d,136)))
    check("fill :137 VirtualBase", at(d,137)=='    MemoryTable[Index].VirtualBase  = MemoryDescriptor[i].Address;', repr(at(d,137)))
    check("fill :138 Length", at(d,138)=='    MemoryTable[Index].Length       = MemoryDescriptor[i].Length;', repr(at(d,138)))
    check("fill :139 Attributes=ArmAttributes", at(d,139)=='    MemoryTable[Index].Attributes   = MemoryDescriptor[i].ArmAttributes;', repr(at(d,139)))
    check("idx :142 Index++", at(d,142)=='    Index++;', repr(at(d,142)))
    check("loop close :143 '  }'", at(d,143)=='  }', repr(at(d,143)))
    check(":146 ArmConfigureMmu verbatim", at(d,146)=='  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);', repr(at(d,146)))
    check(":147 if (EFI_ERROR (Status))", at(d,147)=='  if (EFI_ERROR (Status)) {', repr(at(d,147)))
    check(":149 return Status;", at(d,149)=='    return Status;', repr(at(d,149)))
    check(":153 FeaturePcdGet gate", at(d,153)=='  if (FeaturePcdGet (PcdPrePiProduceMemoryTypeInformationHob)) {', repr(at(d,153)))
    check(":154 BuildMemoryTypeInformationHob ();", at(d,154)=='    BuildMemoryTypeInformationHob ();', repr(at(d,154)))

    # Task2 cache branch: condition just before segment
    check(":128 AddHob before branch", at(d,128)=='    AddHob (MemoryDescriptor[i]);', repr(at(d,128)))
    check(":131 condition HobOnlyNoCacheSetting verbatim", at(d,131)=='    if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting) {', repr(at(d,131)))
    check(":132 continue;", at(d,132)=='      continue;', repr(at(d,132)))
    seg_text = "\n".join(seg)
    check("segment :133-158 HobOnlyNoCacheSetting x0", seg_text.count("HobOnlyNoCacheSetting")==0, str(seg_text.count("HobOnlyNoCacheSetting")))
    check("segment :133-158 continue x0", seg_text.count("continue")==0, str(seg_text.count("continue")))

    # Task3 function end + EOF
    check("last3 :156 blank / :157 return EFI_SUCCESS; / :158 }",
          at(d,156)=='' and at(d,157)=='  return EFI_SUCCESS;' and at(d,158)=='}',
          f"{at(d,156)!r} {at(d,157)!r} {at(d,158)!r}")
    check("file ends at :158 (no lines after)", len(d)==158 and at(d,158)=='}')

    if AUDIT.exists():
        t = norm(AUDIT)
        for tok in ["MEMPEIMTAIL-SEGMENT-NAMED", PEI_SHA[:12],
                    "MemoryTable[Index].PhysicalBase = MemoryDescriptor[i].Address;",
                    "MemoryTable[Index].Attributes = MemoryDescriptor[i].ArmAttributes;",
                    "if (MemoryDescriptor[i].HobOption == HobOnlyNoCacheSetting) {",
                    "ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);",
                    "BuildMemoryTypeInformationHob ();", "return EFI_SUCCESS;"]:
            check(f"audit token {tok!r}", tok in t)
    else:
        check("audit exists", False, str(AUDIT))
    for prior, toks in [
        ("MEMPEIMHEAD1-AUDIT.md", ["MemoryInitPei.c:102-135", "HobOnlyNoCacheSetting", "continue;"]),
        ("HOBADD1-AUDIT.md", ["HobOnlyNoCacheSetting", "continue;", "BuildMemoryTypeInformationHob", "MemoryInitPei.c:102-158"]),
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
