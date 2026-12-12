#!/usr/bin/env python3
"""ARMPLATMMU1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-read second ArmConfigureMmu caller:
Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c:36 in InitMmu
:24-40. Segment :20-45 asserted verbatim; no for/while in InitMmu before
:36; grand-caller MemoryPeim while :106/:142 -> InitMmu :207 quoted;
args vs Silicium MemoryInitPei.c:146 split on top-level commas, stripped,
compared positionwise. --seed: scratch copy in tmp/phase-armplatmmu1/,
ArmConfigureMmu ->X at :36, FAIL rc1 (seed+scratch deleted in-run).
Exit 0 pass / 1 fail / 2 blocked.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-armplatmmu1"
APC = Path("/home/signalss/a71/uefi/Mu_Basecore/ArmPlatformPkg/MemoryInitPei/MemoryInitPeiLib.c")
SIL = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")
APC_SHA = "dc5e6ff9d3ae922d1e3b26daee38a4bbab7065754de791232090f13a4ed97af2"
SIL_SHA = "dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb"
AUDIT = ROOT / "ARMPLATMMU1-AUDIT.md"
fails = []

CALL_LINE = '  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);'
# Full :20-45 incl blanks (harness actuals; audit quotes nonblank subset)
SEG = [
    'BuildMemoryTypeInformationHob (',                                                # 20
    '  VOID',                                                                          # 21
    '  );',                                                                            # 22
    '',                                                                                # 23
    'STATIC',                                                                          # 24
    'VOID',                                                                            # 25
    'InitMmu (',                                                                       # 26
    '  IN ARM_MEMORY_REGION_DESCRIPTOR  *MemoryTable',                                 # 27
    '  )',                                                                             # 28
    '{',                                                                               # 29
    '  VOID           *TranslationTableBase;',                                         # 30
    '  UINTN          TranslationTableSize;',                                          # 31
    '  RETURN_STATUS  Status;',                                                        # 32
    '',                                                                                # 33
    '  // Note: Because we called PeiServicesInstallPeiMemory() before to call InitMmu() the MMU Page Table resides in',  # 34
    '  //      DRAM (even at the top of DRAM as it is the first permanent memory allocation)',                            # 35
    '  Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);',                            # 36
    '  if (EFI_ERROR (Status)) {',                                                     # 37
    '    DEBUG ((DEBUG_ERROR, "Error: Failed to enable MMU\\n"));',                    # 38
    '  }',                                                                             # 39
    '}',                                                                               # 40
    '',                                                                                # 41
    '/*++',                                                                            # 42
    '',                                                                                # 43
    'Routine Description:',                                                           # 44
    '',                                                                                # 45
]
WHILE_LINE = '  while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {'
WHILE2_LINE = '    while ((NextHob.Raw = GetNextResourceHob (NextHob.Raw)) != NULL) {'
FOR_LINE = '  for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {'

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def lines(p): return Path(p).read_text(errors="ignore").splitlines()
def norm(p): return re.sub(r"\s+", " ", Path(p).read_text(errors="ignore"))
def at(ls, n): return ls[n-1] if 1 <= n <= len(ls) else "<OOB>"

def args_of(line):
    inside = line[line.index("(") + 1: line.rindex(")")]
    return [a.strip() for a in inside.split(",")]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in [APC, SIL]:
        if not p.exists():
            print(f"BLOCKED absent {p}"); return 2
    target, seed_path = APC, None
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-MemoryInitPeiLib.c"
        txt = APC.read_text(errors="ignore")
        assert txt.count("ArmConfigureMmu (") == 1
        seed_path.write_text(txt.replace("ArmConfigureMmu (", "ArmConfigureMmuX (", 1))
        target = seed_path
        print(f"SEED scratch {seed_path} ArmConfigureMmu->ArmConfigureMmuX at :36 FAIL-by-design")
    for p, exp, sz, nl in [(APC, APC_SHA, 7325, 215), (SIL, SIL_SHA, 4891, 158)]:
        print(f"HASH {p} {p.stat().st_size} {sha(p)}")
        check(f"sha {p.name} MATCH", sha(p) == exp)
        check(f"bytes/lines {p.name} {sz}/{nl}", p.stat().st_size == sz and len(lines(p)) == nl,
              f"{p.stat().st_size}/{len(lines(p))}")

    apc, sil = lines(target), lines(SIL)
    # Task 1 segment :20-45 verbatim (seed-flippable target)
    check("segment :20-45 verbatim (incl blanks)", apc[19:45] == SEG,
          f"diff={[(20+i,a,b) for i,(a,b) in enumerate(zip(apc[19:45],SEG)) if a!=b][:4]}")
    check("segment :36 MATCH ARMMMU1 token line", at(apc, 36) == CALL_LINE, repr(at(apc, 36)))
    # Task 2 enclosing fn InitMmu :24-40, no loop before call
    check("InitMmu sig :24-29 STATIC/VOID/InitMmu/MemoryTable",
          [at(apc, n) for n in (24, 25, 26, 27, 28)] == SEG[4:9], repr(at(apc, 26)))
    check("InitMmu open :29 {", at(apc, 29) == '{', repr(at(apc, 29)))
    check("InitMmu close :40 }", at(apc, 40) == '}', repr(at(apc, 40)))
    pre = "\n".join(apc[23:36])  # :24-36
    body = "\n".join(apc[23:40])  # :24-40
    check("InitMmu :24-36 for/while x0", pre.count("for (") == 0 and pre.count("while (") == 0,
          f"for={pre.count('for (')} while={pre.count('while (')}")
    check("InitMmu :24-40 for/while x0", body.count("for (") == 0 and body.count("while (") == 0)
    check("InitMmu guard after :37-39 DEBUG only",
          at(apc, 37) == '  if (EFI_ERROR (Status)) {' and 'Failed to enable MMU' in at(apc, 38), repr(at(apc, 37)))
    # Grand-caller (distinct fn) context: MemoryPeim :60-215, loops before :207
    check("MemoryPeim sig :60-63 (same file)", at(apc, 60) == 'MemoryPeim (' and 'UefiMemoryBase' in at(apc, 61), repr(at(apc, 60)))
    check("MemoryPeim while :106 verbatim", at(apc, 106) == WHILE_LINE, repr(at(apc, 106)))
    check("MemoryPeim while :142 verbatim", at(apc, 142) == WHILE2_LINE, repr(at(apc, 142)))
    check("MemoryPeim InitMmu call :207", at(apc, 207) == '  InitMmu (MemoryTable);', repr(at(apc, 207)))
    check("include :12 ArmMmuLib.h", at(apc, 12) == '#include <Library/ArmMmuLib.h>', repr(at(apc, 12)))
    # Task 3 arg compare: split top-level commas, strip, positionwise
    check("silicium :146 verbatim (ARMMMU1)", at(sil, 146) == CALL_LINE, repr(at(sil, 146)))
    check("silicium loop :126 (HOBADD1 contrast)", at(sil, 126) == FOR_LINE, repr(at(sil, 126)))
    a_t, a_s = args_of(at(apc, 36)), args_of(at(sil, 146))
    check(f"args target {a_t}", a_t == ['MemoryTable', '&TranslationTableBase', '&TranslationTableSize'], str(a_t))
    check(f"args silicium {a_s}", a_s == ['MemoryTable', '&TranslationTableBase', '&TranslationTableSize'], str(a_s))
    for i, (x, y) in enumerate(zip(a_t, a_s), 1):
        check(f"arg{i} SAME {x!r}=={y!r}", x == y)
    check("full call lines identical", at(apc, 36) == at(sil, 146))

    # Audit + priors
    check("audit exists", AUDIT.exists(), str(AUDIT))
    if AUDIT.exists():
        t = norm(AUDIT)
        for tok in ["ARMPLATMMU-CALLER-NAMED", APC_SHA[:12], SIL_SHA[:12], "InitMmu",
                    "Status = ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);",
                    "for/while x0", "MemoryTable", "&TranslationTableBase", "&TranslationTableSize"]:
            check(f"audit token {tok[:60]!r}", tok in t)
    for prior, toks in [
        ("ARMMMU1-AUDIT.md", ["MemoryInitPeiLib.c:36", "ArmConfigureMmu (MemoryTable, &TranslationTableBase, &TranslationTableSize);", "dc5e6ff9", "dced274a"]),
        ("HOBADD1-AUDIT.md", ["MemoryInitPei.c:102-158", "for (UINT8 i = 0; i < MemoryDescriptorCount; i++)", "ArmConfigureMmu"]),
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
