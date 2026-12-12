#!/usr/bin/env python3
"""ARMMMU1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-grep ArmConfigureMmu in ArmPkg+SiliciumPkg+Mu_Basecore scopes:
def UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c:712-906,
proto ArmMmuLib.h:15-21, callers Silicium MemoryInitPei.c:146 (drift
re-verify vs MEMPEIMTAIL1) + ArmPlatformPkg MemoryInitPeiLib.c:36.
First-15 def lines (:714-:728) HOB tokens x0. --seed: scratch copy of
MemoryInitPei.c in tmp/phase-armmmu1/, ArmConfigureMmu ->X at :146, FAIL rc1.
Exit 0 pass / 1 fail / 2 blocked.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-armmmu1"
PEI_C = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
DEF_C = Path("/home/signalss/a71/uefi/Mu_Basecore/UefiCpuPkg/Library/ArmMmuLib/AArch64/ArmMmuLibCore.c")
HDR_H = Path("/home/signalss/a71/uefi/Mu_Basecore/UefiCpuPkg/Include/Library/ArmMmuLib.h")
ARMPLAT_C = Path("/home/signalss/a71/uefi/Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c")
PEI_INF = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPeiLib.inf")
PEI_SHA = "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb"
DEF_SHA = "bf3be06245f00c6d1b24b94eb0068f607387780966297070836799fea2aa3521"
HDR_SHA = "4571fbc4375caa5e753a2921d84eab6b28165813d6bb2247be7ca5fb8c009adb"
ARMPLAT_SHA = "dc5e6ff9d3ae922d1e3b26daee38a4bbab7065754de791232090f13a4ed97af2"
AUDIT = ROOT / "ARMMMU1-AUDIT.md"
fails = []

CALL_LINE = '  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);'
FIRST15 = [
    'ArmConfigureMmu (',                                                            # 714
    '  IN  ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable,',                            # 715
    '  OUT VOID                          **TranslationTableBase OPTIONAL,',         # 716
    '  OUT UINTN                         *TranslationTableSize OPTIONAL',           # 717
    '  )',                                                                           # 718
    '{',                                                                             # 719
    '  VOID        *TranslationTable;',                                              # 720
    '  UINTN       MaxAddressBits;',                                                 # 721
    '  UINT64      MaxAddress;',                                                     # 722
    '  UINTN       T0SZ;',                                                           # 723
    '  UINTN       RootTableEntryCount;',                                            # 724
    '  UINT64      TCR;',                                                            # 725
    '  EFI_STATUS  Status;',                                                         # 726
    '',                                                                              # 727
    '  ASSERT (ArmReadCurrentEL () < AARCH64_EL3);',                                 # 728
]
SCOPES = {
    "ArmPkg": (Path("/home/signalss/a71/uefi/Mu_Basecore/ArmPkg"), 183, 0),
    "SiliciumPkg": (Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg"), 96, 1),
    "Mu_Basecore": (Path("/home/signalss/a71/uefi/Mu_Basecore"), 6955, 5),
}
EXTS = {".c", ".h", ".s", ".S", ".inf", ".dec", ".dsc", ".uni"}
SKIP = {".git", "Build"}

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def lines(p): return Path(p).read_text(errors="ignore").splitlines()
def norm(p): return re.sub(r"\s+", " ", Path(p).read_text(errors="ignore"))
def at(ls, n): return ls[n-1] if 1 <= n <= len(ls) else "<OOB>"

def scan(root):
    hits, files = [], 0
    for dp, dn, fn in __import__("os").walk(root):
        dn[:] = [d for d in dn if d not in SKIP]
        for f in fn:
            if Path(f).suffix not in EXTS: continue
            files += 1
            p = Path(dp) / f
            try:
                for i, l in enumerate(lines(p), 1):
                    if "ArmConfigureMmu" in l: hits.append((str(p), i))
            except OSError: pass
    return files, hits

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in [PEI_C, DEF_C, HDR_H, ARMPLAT_C, PEI_INF]:
        if not p.exists():
            print(f"BLOCKED absent {p}"); return 2
    target, seed_path = PEI_C, None
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-MemoryInitPei.c"
        txt = PEI_C.read_text(errors="ignore")
        assert txt.count("ArmConfigureMmu (") == 1
        seed_path.write_text(txt.replace("ArmConfigureMmu (", "ArmConfigureMmuX (", 1))
        target = seed_path
        print(f"SEED scratch {seed_path} ArmConfigureMmu->ArmConfigureMmuX at :146 FAIL-by-design")
    for p, exp, sz in [(PEI_C, PEI_SHA, 4891), (DEF_C, DEF_SHA, 33384),
                       (HDR_H, HDR_SHA, 5029), (ARMPLAT_C, ARMPLAT_SHA, 7325)]:
        print(f"HASH {p} {p.stat().st_size} {sha(p)}")
        check(f"sha {p.name} MATCH", sha(p) == exp)
        check(f"bytes {p.name} {sz}", p.stat().st_size == sz, str(p.stat().st_size))

    pei, dfn, hdr, apc = lines(target), lines(DEF_C), lines(HDR_H), lines(ARMPLAT_C)
    # Task 2 drift re-verify: Silicium caller (seed-flippable target)
    check("pei line count 158", len(pei) == 158, str(len(pei)))
    check("pei :8 include ArmMmuLib.h", at(pei, 8) == '#include <Library/ArmMmuLib.h>', repr(at(pei, 8)))
    check("pei :145 // Configure MMU", at(pei, 145) == '  // Configure MMU', repr(at(pei, 145)))
    check("pei :146 ArmConfigureMmu verbatim MATCH MEMPEIMTAIL1", at(pei, 146) == CALL_LINE, repr(at(pei, 146)))
    check("pei :147-149 error gate/return", at(pei, 147) == '  if (EFI_ERROR (Status)) {' and at(pei, 149) == '    return Status;', repr(at(pei, 147)))
    check("pei inf :28 ArmMmuLib", at(lines(PEI_INF), 28) == '  ArmMmuLib', repr(at(lines(PEI_INF), 28)))

    # Task 1 definition + proto
    check("def :712-713 EFI_STATUS/EFIAPI", at(dfn, 712) == 'EFI_STATUS' and at(dfn, 713) == 'EFIAPI', repr(at(dfn, 712)))
    check("def first15 :714-:728 verbatim", dfn[713:728] == FIRST15,
          f"diff={[(714+i,a,b) for i,(a,b) in enumerate(zip(dfn[713:728],FIRST15)) if a!=b][:4]}")
    check("def param :715 *MemoryTable", at(dfn, 715) == '  IN  ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable,', repr(at(dfn, 715)))
    check("def param :716 **TranslationTableBase OPTIONAL", at(dfn, 716) == '  OUT VOID                          **TranslationTableBase OPTIONAL,', repr(at(dfn, 716)))
    check("def param :717 *TranslationTableSize OPTIONAL", at(dfn, 717) == '  OUT UINTN                         *TranslationTableSize OPTIONAL', repr(at(dfn, 717)))
    check("def close :901 return / :903 label / :905 return Status / :906 }",
          at(dfn, 901) == '  return EFI_SUCCESS;' and at(dfn, 903) == 'FreeTranslationTable:'
          and at(dfn, 905) == '  return Status;' and at(dfn, 906) == '}', repr(at(dfn, 906)))
    check("def span 712-906 (195 lines)", 906 - 712 + 1 == 195)
    check("hdr proto :15-21", at(hdr, 15) == 'EFI_STATUS' and at(hdr, 17) == 'ArmConfigureMmu (' and at(hdr, 21) == '  );', repr(at(hdr, 17)))
    check("hdr param :20 spacing 2sp OPTIONAL", at(hdr, 20) == '  OUT UINTN                         *TranslationTableSize  OPTIONAL', repr(at(hdr, 20)))
    check("def debug strings :781/:809 x1 each",
          "ArmConfigureMmu: The MaxAddress" in at(dfn, 781) and "ArmConfigureMmu: The MaxAddress" in at(dfn, 809))

    # Task 3 first-body tokens
    f15 = "\n".join(dfn[713:728]); whole = "\n".join(dfn[711:906])
    for tok in ["GetHobList", "BuildStackHob", "Hob"]:
        check(f"first15 :714-728 {tok} x0", f15.count(tok) == 0, str(f15.count(tok)))
        check(f"whole def :712-906 {tok} x0", whole.count(tok) == 0, str(whole.count(tok)))
    check("whole def AllocatePages x1 (later, not first15)", whole.count("AllocatePages") == 1 and f15.count("AllocatePages") == 0)

    # Task 2 other caller (ArmPlatformPkg, Mu_Basecore scope)
    check("armplat :36 ArmConfigureMmu verbatim", at(apc, 36) == CALL_LINE, repr(at(apc, 36)))
    check("armplat :24-28 InitMmu wrapper", at(apc, 24) == 'STATIC' and 'InitMmu (' in at(apc, 26), repr(at(apc, 26)))
    check("armplat :207 InitMmu (MemoryTable); indirect", at(apc, 207) == '  InitMmu (MemoryTable);', repr(at(apc, 207)))
    check("armplat :12 include ArmMmuLib.h", at(apc, 12) == '#include <Library/ArmMmuLib.h>', repr(at(apc, 12)))

    # Scoped live re-grep (live roots, unaffected by seed copy)
    for name, (root, exp_files, exp_hits) in SCOPES.items():
        files, hits = scan(root)
        check(f"scope {name} files={exp_files} hits={exp_hits} actual", files == exp_files and len(hits) == exp_hits,
              f"files={files} hits={len(hits)} {hits[:3]}")
        if name == "SiliciumPkg":
            check("scope SiliciumPkg hit == MemoryInitPei.c:146", hits == [(str(PEI_C), 146)], str(hits))
        if name == "ArmPkg":
            check("scope ArmPkg hits x0 []", hits == [], str(hits))
        if name == "Mu_Basecore":
            check("scope Mu hits == def714/proto17/armplat36/str781/str809",
                  hits == [(str(ARMPLAT_C), 36), (str(DEF_C), 714), (str(DEF_C), 781), (str(DEF_C), 809), (str(HDR_H), 17)] or
                  sorted(hits) == sorted([(str(ARMPLAT_C), 36), (str(DEF_C), 714), (str(DEF_C), 781), (str(DEF_C), 809), (str(HDR_H), 17)]),
                  str(sorted(hits)))

    # Audit + prior tokens
    if AUDIT.exists():
        t = norm(AUDIT)
        for tok in ["ARMMMU-DEF-NAMED", "ArmConfigureMmu (", PEI_SHA[:12], DEF_SHA[:12],
                    "ARM_MEMORY_REGION_DESCRIPTOR *MemoryTable,",
                    "**TranslationTableBase OPTIONAL,", "*TranslationTableSize OPTIONAL",
                    "Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);",
                    "GetHobList", "BuildStackHob", "712-906"]:
            check(f"audit token {tok[:60]!r}", tok in t)
    else:
        check("audit exists", False, str(AUDIT))
    for prior, toks in [
        ("MEMPEIMTAIL1-AUDIT.md", ["ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);", "dced274a", "MemoryInitPei.c:133-158"]),
        ("HOBADD1-AUDIT.md", ["MemoryInitPei.c:102-158", "ArmConfigureMmu", "MemoryPeim"]),
    ]:
        p = ROOT / prior
        check(f"prior {prior} exists", p.exists())
        if p.exists():
            t = norm(p)
            for tok in toks: check(f"prior {prior} token {tok[:50]!r}", tok in t)

    if seed_path is not None:
        print(f"SEED-CLEANUP {seed_path}")
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)} {fails}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
