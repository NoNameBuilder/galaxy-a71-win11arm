#!/usr/bin/env python3
"""ERRATAPATCH1 harness (stdlib only, read-only on LIVE trees).

Live re-reads Qcom ErrataPatchesLib.c def :44-53 + helper scan
:15/:22/:24/:27, macro scoped grep (5 scopes), write :32 + flush
:35-36. --seed flips 'A' of ApplyPlatformErrataPatches in tmp copy
(tmp/phase-erratapatch1/seed-errata.c, removed by harness) -> pinned
sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-erratapatch1"
AUDIT = ROOT / "ERRATAPATCH1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
QEP = "Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c"
MOO = "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc"
QINC = "Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc"
A71DSC = "Platforms/Samsung/a71Pkg/a71.dsc"
KEP = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/KernelErrataPatcherLib.c"
PINS = {
    QEP: ("93abd8ce8412034885ed2295b2833dbd7c7eee12781d6848faa6cb6c4afbe37a", 1618, 63),
    MOO: ("6c068ce30cc3d3afabd5c2ff65804b1c4a439512ff0128f954d975b009a371cc", 2144, 83),
    QINC: ("57986ebaec6204ffe1c9d226591c5395acbfb7caad849116f0ca703e393972da", 1705, 54),
    A71DSC: ("ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53", 5712, 153),
    KEP: ("d493a1a32877220dd5d8832b7579e5ee4b330988b2826acd6c33b284c68ad841", 5243, 199),
}
MACRO = "HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA"
fails = []; blocked = False

def sha(b): return hashlib.sha256(b).hexdigest()
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok
def block(label):
    global blocked; blocked = True; print(f"BLOCKED  {label}")
def lines_of(p): return p.read_text(errors="replace").splitlines() if p.exists() else []
def is_(ls, n, tok): return 1 <= n <= len(ls) and tok in ls[n-1]
def tok_lines(ls, tok):
    return [i for i, l in enumerate(ls, 1) if tok in l]
def scoped(root):
    exts = {".c", ".h", ".dsc", ".inc", ".inf"}
    cand = [root] if root.is_file() else sorted(
        p for p in root.rglob("*") if p.is_file() and (p.suffix in exts or p.name.endswith(".dsc.inc")))
    hits = []
    for p in cand:
        for i, l in enumerate(lines_of(p), 1):
            if MACRO in l: hits.append((str(p.relative_to(LIVE)), i))
    return len(cand), hits

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    paths = {rel: LIVE / rel for rel in PINS}
    for rel, p in paths.items():
        if not p.exists(): block(f"missing {rel}")
    if blocked: print("RESULT BLOCKED"); return 2
    for rel, (es, el, en) in PINS.items():
        b = paths[rel].read_bytes()
        check(f"pin {rel} sha+len+lines", sha(b) == es and len(b) == el
              and len(b.decode(errors="replace").splitlines()) == en, f"{sha(b)[:12]} len={len(b)}")
    q = lines_of(paths[QEP]); moo = lines_of(paths[MOO])
    qinc = lines_of(paths[QINC]); a71 = lines_of(paths[A71DSC]); kep = lines_of(paths[KEP])
    # Task 1: def span :44-53 + helper scan loop
    check("def :44 VOID :45 name :46 Base :47 End :48 { :49 #if :51 helper :52 #endif :53 }",
          is_(q, 44, "VOID") and is_(q, 45, "ApplyPlatformErrataPatches (")
          and is_(q, 46, "IN EFI_PHYSICAL_ADDRESS Base,") and is_(q, 47, "IN EFI_PHYSICAL_ADDRESS End")
          and q[47].strip() == "{" and is_(q, 49, "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1")
          and is_(q, 51, "ApplyReadActlrEl1Patch (Base, End);")
          and is_(q, 52, "#endif") and q[52].strip() == "}")
    check("caller spot KEPPATCH1 :99 call-only token (drift none)",
          is_(kep, 99, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);"))
    check("helper/scan :15 #if :17 name :22 loop [Base,End) :24 read :26 mrs-comment :27 pattern 0xD5381020 :28 continue",
          is_(q, 15, "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1")
          and is_(q, 17, "ApplyReadActlrEl1Patch (")
          and is_(q, 22, "for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {")
          and is_(q, 24, "UINT32 Instruction = ARM64_INSTRUCTION (Current);")
          and is_(q, 26, "// Verify Instruction | mrs x?, actlr_el1")
          and is_(q, 27, "if ((Instruction & ~0x1F) != 0xD5381020) {")
          and q[27].strip() == "continue;" and tok_lines(q, "0xD5381020") == [27])
    # Task 2: macro definition + scoped grep + guards ±4
    check("macro definition MooreaPkg.dsc.inc:20 = 0 verbatim",
          is_(moo, 20, "HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA         = 0"))
    check("a71 chain: a71.dsc:35 Moorea :20=0 :25 Qcom inc :37 ErrataPatchesLib->Qcom; a71 override x0",
          is_(a71, 35, "!include MooreaPkg/MooreaPkg.dsc.inc")
          and is_(moo, 25, "!include QcomPkg/QcomPkg.dsc.inc")
          and is_(qinc, 37, "ErrataPatchesLib|QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.inf")
          and tok_lines(a71, MACRO) == [])
    scopes = [
        ("QcomErrataDir", LIVE / "Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib", 8,
         [(f"{QEP}", 15), (f"{QEP}", 49),
          ("Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ShellCode.h", 14)]),
        ("MooreaPkgDir", LIVE / "Silicon/Qualcomm/MooreaPkg", 6, [(MOO, 20)]),
        ("QcomPkgDir", LIVE / "Silicon/Qualcomm/QcomPkg", 81,
         [(f"{QEP}", 15), (f"{QEP}", 49),
          ("Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ShellCode.h", 14), (QINC, 13)]),
        ("a71PkgDir", LIVE / "Platforms/Samsung/a71Pkg", 20, []),
        ("SiliciumPkgDir", LIVE / "Silicon/Silicium/SiliciumPkg", 96, []),
    ]
    for name, root, expn, exphits in scopes:
        n, hits = scoped(root)
        check(f"scoped grep {name} files={expn} hits={sorted(exphits)}", n == expn and hits == sorted(exphits), f"n={n} hits={hits}")
    check("CC_FLAGS propagation QcomPkg.dsc.inc:13 token",
          is_(qinc, 13, "-D HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA=$(HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA)"))
    check("guard :15 ±4 (:11-19): include AssemblyUtils/ShellCode, #if, VOID helper Base/End",
          is_(q, 11, "#include <Library/AssemblyUtilsLib.h>") and q[11].strip() == ""
          and is_(q, 13, '#include "ShellCode.h"') and q[13].strip() == ""
          and is_(q, 15, "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1")
          and q[15].strip() == "VOID" and is_(q, 17, "ApplyReadActlrEl1Patch (")
          and is_(q, 18, "IN EFI_PHYSICAL_ADDRESS Base,") and is_(q, 19, "IN EFI_PHYSICAL_ADDRESS End)"))
    check("guard :49 ±4 (:45-53): name Base/End { #if comment helper #endif }",
          is_(q, 45, "ApplyPlatformErrataPatches (") and is_(q, 49, "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1")
          and is_(q, 50, "// Apply ACTLR_EL1 Errata Patch") and is_(q, 52, "#endif") and q[52].strip() == "}")
    # Task 3: write + flush/cache + count
    check("write :31 comment :32 ARM64_INSTRUCTION=0xD2800000|reg x1; flush :35 WriteBack :36 Invalidate; DEBUG :39",
          is_(q, 31, "// Replace Instruction | mov x?, #0x0")
          and is_(q, 32, "ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);")
          and is_(q, 34, "// Flush Cache")
          and is_(q, 35, "WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);")
          and is_(q, 36, "InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);")
          and is_(q, 39, '[WINLOAD] Patched ACTLR_EL1 Instruction at 0x%p')
          and tok_lines(q, "ARM64_INSTRUCTION (Current) =") == [32]
          and tok_lines(q, "0xD2800000") == [32])
    check("count token x0: 'Count' absent in def file (Current cursor only)",
          tok_lines(q, "Count") == [])
    check("a71 compiled effect x0: macro=0 ifdefs out helper :15-42 + call :49-52",
          is_(moo, 20, "= 0") and is_(q, 42, "#endif") and tok_lines(q, "ApplyReadActlrEl1Patch (Base, End);") == [51])
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("ERRATAPATCH-DEF-NAMED", "ApplyPlatformErrataPatches (",
               "0xD5381020", "0xD2800000", MACRO,
               "MooreaPkg.dsc.inc:20", "ShellCode.h:14", "QcomPkg.dsc.inc:13",
               "WriteBackInvalidateDataCacheRange", "InvalidateInstructionCacheRange")))
    else:
        print("SKIP  audit tokens (ERRATAPATCH1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-errata.c"
        tampered = bytearray(paths[QEP].read_bytes())
        j = bytes(tampered).find(b"ApplyPlatformErrataPatches")
        check("seed precondition: ApplyPlatformErrataPatches present", j > 0, hex(j))
        tampered[j] ^= 0xFF
        seed_path.write_bytes(bytes(tampered)); raw = seed_path.read_bytes()
        check("ErrataPatchesLib.c sha pinned (seed copy)", sha(raw) == PINS[QEP][0], sha(raw)[:12])
        check("seed copy ApplyPlatformErrataPatches count 1->0", raw.count(b"ApplyPlatformErrataPatches") == 0)
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production ErrataPatchesLib.c untouched by seed", sha(paths[QEP].read_bytes()) == PINS[QEP][0])
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
