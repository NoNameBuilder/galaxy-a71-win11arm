#!/usr/bin/env python3
"""KEPPATCH1 harness (stdlib only, read-only on LIVE trees).

Live re-reads KernelErrataPatcherLib.c segment :88-108 (protect FALSE
:92 / patch :99 / protect TRUE :102 vs KEPALLOC1+WINLOADPROT1),
patch-fn scoped grep + def (Qcom a71 chain, macro=0), error path
:103-108. --seed flips 'A' of ApplyPlatformErrataPatches in tmp copy
(tmp/phase-keppatch1/seed-kep.c, removed by harness) -> pinned sha
FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-keppatch1"
AUDIT = ROOT / "KEPPATCH1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
KEPDIR = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib"
KEP = f"{KEPDIR}/KernelErrataPatcherLib.c"; KEPH = f"{KEPDIR}/KernelErrataPatcherLib.h"
EPH = "Silicon/Silicium/SiliciumPkg/Include/Library/ErrataPatchesLib.h"
QEP = "Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c"
SEP = "Silicon/Samsung/SamsungPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c"
NEP = "Silicon/Silicium/SiliciumNullPkg/Library/ErrataPatchesLibNull/ErrataPatchesNull.c"
MOO = "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc"
QINC = "Silicon/Qualcomm/QcomPkg/QcomPkg.dsc.inc"
A71DSC = "Platforms/Samsung/a71Pkg/a71.dsc"
PINS = {
    KEP: ("d493a1a32877220dd5d8832b7579e5ee4b330988b2826acd6c33b284c68ad841", 5243, 199),
    KEPH: ("542e4fec020fb0045982dcc0295094332db799850896bee4ee87898136400ad0", 686, 40),
    EPH: ("ea1b3809fba077ea500cfb69365b395d45f465d3cdde0288a514f16e582bb2cc", 719, 28),
    QEP: ("93abd8ce8412034885ed2295b2833dbd7c7eee12781d6848faa6cb6c4afbe37a", 1618, 63),
    SEP: ("6ac50c14ca24fbace707f71a8b592bc9baee06ea809fe1db19f364b58d11218a", 1624, 63),
    NEP: ("9bd991ffbcd034645a48c3ed3c79e15b72fd594fe94de75323a87151da6e8c0a", 430, 26),
    MOO: ("6c068ce30cc3d3afabd5c2ff65804b1c4a439512ff0128f954d975b009a371cc", 2144, 83),
    QINC: ("57986ebaec6204ffe1c9d226591c5395acbfb7caad849116f0ca703e393972da", 1705, 54),
    A71DSC: ("ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53", 5712, 153),
}
PATCHTOK = "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);"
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
def find(ls, tok):
    for i, l in enumerate(ls, 1):
        if tok in l: return i
    return -1
def tok_lines(ls, tok, lo=1, hi=None):
    hi = hi if hi is not None else len(ls)
    return [i for i in range(lo, hi + 1) if 1 <= i <= len(ls) and tok in ls[i-1]]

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
    k = lines_of(paths[KEP])
    # Task 1: segment :88-108 full (21 lines), tokens :92/:99/:102 drift none
    seg = k[87:108]
    check("segment :88-108 = 21 lines, opens :88 comment, closes :108 }",
          len(seg) == 21 and is_(k, 88, "// Show Winload .text Memory Range")
          and is_(k, 89, "[KEP] Winload .text Memory Range = 0x%p - 0x%p")
          and k[89].strip() == "" and k[107].strip() == "}")
    p92, p99, p102 = (find(k, "Status = SetWinloadProtection (FALSE);"),
                      find(k, PATCHTOK),
                      find(k, "Status = SetWinloadProtection (TRUE);"))
    check("protect/patch actuals :92 FALSE :99 patch :102 TRUE (drift none vs KEPALLOC1/WINLOADPROT1)",
          (p92, p99, p102) == (92, 99, 102)
          and is_(k, 91, "// Unprotect Winload .text Section")
          and is_(k, 98, "// Apply Platform Specific Patches")
          and is_(k, 101, "// Reprotect Winload .text Section"),
          f"{p92},{p99},{p102}")
    check("patch call bare VOID stmt: no Status=/:99, errpatch tokens x0 in :99-101",
          "Status" not in k[98] and tok_lines(k, "EFI_ERROR", 99, 101) == []
          and tok_lines(k, "DEBUG", 99, 101) == [] and k[99].strip() == "")
    check("globals extern :27-28 mWinloadBase/mWinloadEnd; include ErrataPatchesLib.h :13",
          is_(k, 27, "extern EFI_PHYSICAL_ADDRESS mWinloadBase;")
          and is_(k, 28, "extern EFI_PHYSICAL_ADDRESS mWinloadEnd;")
          and is_(k, 13, "#include <Library/ErrataPatchesLib.h>"))
    # Task 2: scoped KEP dir = call only x1; decl external; defs external
    kepdir = LIVE / KEPDIR
    scoped = []
    for f in sorted(kepdir.iterdir()):
        if f.is_file():
            for i, l in enumerate(lines_of(f), 1):
                if "ApplyPlatformErrataPatches" in l: scoped.append((f.name, i))
    check(f"scoped KEP dir grep x1 call-only (no def/decl): {scoped}",
          scoped == [("KernelErrataPatcherLib.c", 99)])
    eph = lines_of(paths[EPH]); q = lines_of(paths[QEP])
    sep = lines_of(paths[SEP]); nep = lines_of(paths[NEP])
    check("decl ErrataPatchesLib.h :10 VOID :11 name :12-13 Base/End",
          k[9].strip() == "VOID" or is_(eph, 10, "VOID")
          and is_(eph, 10, "VOID") and is_(eph, 11, "ApplyPlatformErrataPatches (")
          and is_(eph, 12, "IN EFI_PHYSICAL_ADDRESS Base,")
          and is_(eph, 13, "IN EFI_PHYSICAL_ADDRESS End"))
    check("Qcom def :44 VOID :45 name :46-47 Base/End :48 { :49 ifdef :51 helper call :52 #endif :53 }",
          is_(q, 44, "VOID") and is_(q, 45, "ApplyPlatformErrataPatches (")
          and is_(q, 46, "IN EFI_PHYSICAL_ADDRESS Base,") and is_(q, 47, "IN EFI_PHYSICAL_ADDRESS End")
          and q[47].strip() == "{" and is_(q, 49, "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1")
          and is_(q, 51, "ApplyReadActlrEl1Patch (Base, End);")
          and is_(q, 52, "#endif") and q[52].strip() == "}")
    check("Qcom helper tokens :15 ifdef :22 loop Base..End :24 read :27 pattern 0xD5381020 :32 write 0xD2800000 :35-36 flush",
          is_(q, 15, "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1")
          and is_(q, 22, "for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH)")
          and is_(q, 24, "UINT32 Instruction = ARM64_INSTRUCTION (Current);")
          and is_(q, 27, "if ((Instruction & ~0x1F) != 0xD5381020) {")
          and is_(q, 32, "ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);")
          and is_(q, 35, "WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);")
          and is_(q, 36, "InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);")
          and is_(q, 39, "[WINLOAD] Patched ACTLR_EL1 Instruction at 0x%p"))
    check("modifies summary: Qcom write x1 :32, Samsung contrast pattern 0xD53BE000 :27 write 0xD2A03180 :32, Null body return :15",
          tok_lines(q, "ARM64_INSTRUCTION (Current) =") == [32]
          and is_(sep, 27, "if ((Instruction & ~0x1F) != 0xD53BE000) {")
          and is_(sep, 32, "ARM64_INSTRUCTION (Current) = 0xD2A03180 | (Instruction & 0x1F);")
          and is_(nep, 11, "ApplyPlatformErrataPatches (") and is_(nep, 15, "return;"))
    moo, qinc, a71 = lines_of(paths[MOO]), lines_of(paths[QINC]), lines_of(paths[A71DSC])
    check("a71 chain: a71.dsc:35 Moorea inc :20 macro=0 :25 Qcom inc :37 ErrataPatchesLib->Qcom; a71 override x0",
          is_(a71, 35, "!include MooreaPkg/MooreaPkg.dsc.inc")
          and is_(moo, 20, "HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA         = 0")
          and is_(moo, 25, "!include QcomPkg/QcomPkg.dsc.inc")
          and is_(qinc, 37, "ErrataPatchesLib|QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.inf")
          and tok_lines(a71, "HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA") == []
          and tok_lines(a71, "ErrataPatchesLib") == [])
    check("a71 compiled effect x0 bytes: macro=0 ifdefs out helper :15-42 + call :49-52 (Qcom)",
          is_(q, 42, "#endif") and is_(moo, 20, "= 0")
          and all("ApplyReadActlrEl1Patch (Base, End);" not in q[i-1] or 49 <= i <= 52 for i in range(1, len(q) + 1))
          and tok_lines(q, "ApplyReadActlrEl1Patch (Base, End);") == [51])
    # Task 3: error path :103-108
    check("error path :103 EFI_ERROR :104 DEBUG Reprotect verbatim :105 } :107 SUCCESS :108 }",
          is_(k, 103, "if (EFI_ERROR (Status)) {")
          and is_(k, 104, 'DEBUG ((EFI_D_ERROR, "[KEP] Failed to Reprotect Winload .text Section! Status = %r\\n", Status));')
          and k[104].strip() == "}" and k[105].strip() == ""
          and is_(k, 107, "return EFI_SUCCESS;") and k[107].strip() == "}")
    check("error path tokens: return x1 in :103-108 (:107 only), DEBUG x1 (:104); unprotect contrast return :95",
          tok_lines(k, "return", 103, 108) == [107] and tok_lines(k, "DEBUG", 103, 108) == [104]
          and tok_lines(k, "return EFI_SUCCESS;", 93, 95) == [95])
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("KEPPATCH-SEGMENT-NAMED", PATCHTOK,
               "Status = SetWinloadProtection (FALSE);",
               "Status = SetWinloadProtection (TRUE);",
               "ApplyPlatformErrataPatches (",
               "0xD5381020", "0xD2800000",
               "HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA",
               "Failed to Reprotect Winload .text Section",
               "MooreaPkg.dsc.inc:20")))
    else:
        print("SKIP  audit tokens (KEPPATCH1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-kep.c"
        tampered = bytearray(paths[KEP].read_bytes())
        j = bytes(tampered).find(b"ApplyPlatformErrataPatches")
        check("seed precondition: ApplyPlatformErrataPatches present", j > 0, hex(j))
        tampered[j] ^= 0xFF
        seed_path.write_bytes(bytes(tampered)); raw = seed_path.read_bytes()
        check("KernelErrataPatcherLib.c sha pinned (seed copy)", sha(raw) == PINS[KEP][0], sha(raw)[:12])
        check("seed copy ApplyPlatformErrataPatches count 1->0", raw.count(b"ApplyPlatformErrataPatches") == 0)
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production KernelErrataPatcherLib.c untouched by seed", sha(paths[KEP].read_bytes()) == PINS[KEP][0])
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
