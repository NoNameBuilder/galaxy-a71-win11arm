#!/usr/bin/env python3
"""ERRATAHELPER1 harness (stdlib only, read-only on LIVE tree).

Live re-reads Qcom ErrataPatchesLib.c segment :11-42, asserts every
nonblank line, guard :15, loop/read/match/write :22/:24/:27/:32,
flush :35-36, step token lines [22,35,36], unaligned-End NONE.
--seed flips 'W' of WriteBackInvalidateDataCacheRange in tmp copy
(tmp/phase-erratahelper1/seed-erratahelper.c, removed by harness)
-> pinned sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-erratahelper1"
AUDIT = ROOT / "ERRATAHELPER1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
QEP_REL = "Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c"
QEP = LIVE / QEP_REL
PIN_SHA, PIN_LEN, PIN_LINES = (
    "93abd8ce8412034885ed2295b2833dbd7c7eee12781d6848faa6cb6c4afbe37a", 1618, 63)
# nonblank :11-42 live actuals: (lineno, exact line text)
SEG = {
    11: "#include <Library/AssemblyUtilsLib.h>",
    13: '#include "ShellCode.h"',
    15: "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1",
    16: "VOID",
    17: "ApplyReadActlrEl1Patch (",
    18: "  IN EFI_PHYSICAL_ADDRESS Base,",
    19: "  IN EFI_PHYSICAL_ADDRESS End)",
    20: "{",
    21: "  // Go thru Winload Memory",
    22: "  for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {",
    23: "    // Get Current Instruction",
    24: "    UINT32 Instruction = ARM64_INSTRUCTION (Current);",
    26: "    // Verify Instruction | mrs x?, actlr_el1",
    27: "    if ((Instruction & ~0x1F) != 0xD5381020) {",
    28: "      continue;",
    29: "    }",
    31: "    // Replace Instruction | mov x?, #0x0",
    32: "    ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);",
    34: "    // Flush Cache",
    35: "    WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);",
    36: "    InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);",
    38: "    // Show Progress",
    39: r'    DEBUG ((EFI_D_WARN, "[WINLOAD] Patched ACTLR_EL1 Instruction at 0x%p\n", Current));',
    40: "  }",
    41: "}",
    42: "#endif",
}
fails = []

def sha(b): return hashlib.sha256(b).hexdigest()
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not QEP.exists():
        print(f"BLOCKED  missing {QEP_REL}"); print("RESULT BLOCKED"); return 2
    raw = QEP.read_bytes()
    ls = raw.decode(errors="replace").splitlines()
    check("pin ErrataPatchesLib.c sha+len+lines", sha(raw) == PIN_SHA
          and len(raw) == PIN_LEN and len(ls) == PIN_LINES,
          f"{sha(raw)[:12]} len={len(raw)} lines={len(ls)}")
    # Task 1: every nonblank :11-42 exact + blanks only at 12,14,25,30,33,37
    seg_ok = len(ls) >= 42 and all(
        ls[n-1] == txt for n, txt in SEG.items())
    blanks = [n for n in range(11, 43) if n not in SEG]
    blank_ok = all(ls[n-1].strip() == "" for n in blanks)
    check("segment :11-42 every nonblank verbatim (26 lines), blanks 12,14,25,30,33,37",
          seg_ok and blank_ok and len(SEG) == 26,
          f"blanks={blanks}")
    check("guard :15 + helper sig :16-20",
          ls[14] == "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1"
          and ls[15] == "VOID" and tok(ls, 17, "ApplyReadActlrEl1Patch (")
          and tok(ls, 22, "Current < End"))
    check("loop :22 [Base,End) step ARM64_INSTRUCTION_LENGTH; read :24; match :27 exact mask",
          tok(ls, 22, "for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {")
          and tok(ls, 24, "UINT32 Instruction = ARM64_INSTRUCTION (Current);")
          and tok(ls, 27, "if ((Instruction & ~0x1F) != 0xD5381020) {")
          and [i for i, l in enumerate(ls, 1) if "0xD5381020" in l] == [27])
    check("write :32 exact", tok(ls, 32, "ARM64_INSTRUCTION (Current) = 0xD2800000 | (Instruction & 0x1F);")
          and [i for i, l in enumerate(ls, 1) if "0xD2800000" in l] == [32])
    # Task 2: flush calls verbatim
    check("flush :35 WriteBackInvalidateDataCacheRange verbatim args",
          ls[34] == SEG[35] and "WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);" in ls[34])
    check("flush :36 InvalidateInstructionCacheRange verbatim args (3 spaces)",
          ls[35] == SEG[36] and "InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);" in ls[35])
    # Task 3: step token lines in segment + unaligned-End NONE
    seg_lines = ls[10:42]  # :11-42
    step_hits = [i + 11 for i, l in enumerate(seg_lines) if "ARM64_INSTRUCTION_LENGTH" in l]
    check("step token ARM64_INSTRUCTION_LENGTH segment lines [22,35,36]",
          step_hits == [22, 35, 36], f"{step_hits}")
    segtxt = "\n".join(seg_lines)
    none_tokens = ["ALIGN", "~0x3", "End &", "End =", "Base &", "ALIGN_DOWN", "ALIGN_UP"]
    absent = [t for t in none_tokens if t in segtxt]
    check("unaligned-End handling NONE: no align mask/rounding tokens in :11-42",
          absent == [], f"present={absent}")
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        need = ["ERRATAHELPER-SEGMENT-NAMED", "NONE",
                "#if HAS_ACTLR_EL1_UNIMPLEMENTED_ERRATA == 1",
                "for (EFI_PHYSICAL_ADDRESS Current = Base; Current < End; Current += ARM64_INSTRUCTION_LENGTH) {",
                "(Instruction & ~0x1F) != 0xD5381020",
                "WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);",
                "InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);",
                "ARM64_INSTRUCTION_LENGTH", "93abd8ce"]
        # every nonblank segment line text must appear in audit quote
        import re
        check("audit tokens + all 26 nonblank segment lines verbatim",
              all(t in txt for t in need) and all(v in txt for v in SEG.values()))
    else:
        print("SKIP  audit tokens (ERRATAHELPER1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-erratahelper.c"
        tampered = bytearray(raw)
        j = bytes(tampered).find(b"WriteBackInvalidateDataCacheRange")
        check("seed precondition: WriteBackInvalidateDataCacheRange present", j > 0, hex(j) if j >= 0 else "-")
        if j > 0:
            tampered[j] ^= 0xFF
        seed_path.write_bytes(bytes(tampered)); sraw = seed_path.read_bytes()
        check("ErrataPatchesLib.c sha pinned (seed copy)", sha(sraw) == PIN_SHA, sha(sraw)[:12])
        check("seed copy WriteBack token count 1->0", sraw.count(b"WriteBackInvalidateDataCacheRange") == 0)
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production ErrataPatchesLib.c untouched by seed", sha(QEP.read_bytes()) == PIN_SHA)
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

def tok(ls, n, t): return 1 <= n <= len(ls) and t in ls[n-1]

if __name__ == "__main__":
    sys.exit(main())
