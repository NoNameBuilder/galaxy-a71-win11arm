#!/usr/bin/env python3
"""ERRATAFLUSH1 harness (stdlib only, read-only on LIVE tree).

Live re-grep (ArmPkg + SiliciumPkg, .c/.h) asserts def sites/signatures,
scoped total/caller hits, prototype .h x0, Qcom ErrataPatchesLib.c
:35/:36 MATCH. --seed flips 'W' of WriteBackInvalidateDataCacheRange
in tmp copy (tmp/phase-errataflush1/seed-armcache.c, removed by
harness) -> pinned sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-errataflush1"
AUDIT = ROOT / "ERRATAFLUSH1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
DEF_REL = "Mu_Basecore/ArmPkg/Library/ArmCacheMaintenanceLib/ArmCacheMaintenanceLib.c"
DEF = LIVE / DEF_REL
DEF_PIN = ("023a564661f545cd71457291252cb01b2ae6d5585dc4adb421af829f195a378b", 2602, 148)
QEP_REL = "Silicon/Qualcomm/QcomPkg/Library/ErrataPatchesLib/ErrataPatchesLib.c"
QEP = LIVE / QEP_REL
QEP_PIN = ("93abd8ce8412034885ed2295b2833dbd7c7eee12781d6848faa6cb6c4afbe37a", 1618, 63)
SCOPES = ["Mu_Basecore/ArmPkg", "Silicon/Silicium/SiliciumPkg"]
EXTS = {".c", ".h"}
FUNCS = ["WriteBackInvalidateDataCacheRange", "InvalidateInstructionCacheRange"]
# expected scoped hits: (relpath-to-LIVE, lineno) actuals, sorted
EXPECT = {
    "WriteBackInvalidateDataCacheRange": [
        ("Mu_Basecore/ArmPkg/Drivers/CpuDxe/CpuDxe.c", 117),
        ("Mu_Basecore/ArmPkg/Drivers/CpuDxe/CpuMmuCommon.c", 315),
        ("Mu_Basecore/ArmPkg/Library/ArmCacheMaintenanceLib/ArmCacheMaintenanceLib.c", 95),
        ("Silicon/Silicium/SiliciumPkg/Applications/UFPLoader/UFPPatch.c", 44),
        ("Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c", 276),
        ("Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c", 209),
        ("Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c", 211),
    ],
    "InvalidateInstructionCacheRange": [
        ("Mu_Basecore/ArmPkg/Library/ArmCacheMaintenanceLib/ArmCacheMaintenanceLib.c", 61),
        ("Silicon/Silicium/SiliciumPkg/Applications/UFPLoader/UFPPatch.c", 45),
        ("Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c", 210),
        ("Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c", 212),
    ],
}
SIG = {
    "InvalidateInstructionCacheRange": (59, ["VOID *", "EFIAPI", "InvalidateInstructionCacheRange ("]),
    "WriteBackInvalidateDataCacheRange": (93, ["VOID *", "EFIAPI", "WriteBackInvalidateDataCacheRange ("]),
}
fails = []

def sha(b): return hashlib.sha256(b).hexdigest()
def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def scoped_hits():
    hits = {f: [] for f in FUNCS}
    proto = {f: [] for f in FUNCS}
    nfiles = {s: 0 for s in SCOPES}
    for s in SCOPES:
        base = LIVE / s
        for root, _dirs, files in os.walk(base):
            for fn in sorted(files):
                p = Path(root) / fn
                if p.suffix not in EXTS: continue
                nfiles[s] += 1
                rel = str(p.relative_to(LIVE))
                try: lines = p.read_text(errors="replace").splitlines()
                except OSError: continue
                for i, line in enumerate(lines, 1):
                    for f in FUNCS:
                        if f in line:
                            hits[f].append((rel, i))
                            if p.suffix == ".h": proto[f].append((rel, i))
    for f in FUNCS: hits[f].sort()
    return hits, proto, nfiles

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if not DEF.exists() or not QEP.exists():
        print("BLOCKED  missing live def/Qcom file"); print("RESULT BLOCKED"); return 2
    raw = DEF.read_bytes(); ls = raw.decode(errors="replace").splitlines()
    check("pin ArmCacheMaintenanceLib.c sha+len+lines", sha(raw) == DEF_PIN[0]
          and len(raw) == DEF_PIN[1] and len(ls) == DEF_PIN[2],
          f"{sha(raw)[:12]} len={len(raw)} lines={len(ls)}")
    qraw = QEP.read_bytes(); qls = qraw.decode(errors="replace").splitlines()
    check("pin ErrataPatchesLib.c sha+len+lines (MATCH anchor)", sha(qraw) == QEP_PIN[0]
          and len(qraw) == QEP_PIN[1] and len(qls) == QEP_PIN[2], sha(qraw)[:12])
    # Task 1: def signatures first 3 lines verbatim
    for f, (n0, want3) in SIG.items():
        got3 = ls[n0-1:n0+2]
        check(f"def signature first 3 lines {f} @{n0}", got3 == want3, repr(got3))
    check("def continuation :62-65/:96-99 params+brace",
          ls[61] == "  IN      VOID   *Address," and ls[62] == "  IN      UINTN  Length"
          and ls[63] == "  )" and ls[64] == "{"
          and ls[95] == "  IN      VOID   *Address," and ls[96] == "  IN      UINTN  Length"
          and ls[97] == "  )" and ls[98] == "{")
    check("def file include ArmLib.h :10", ls[9] == "#include <Library/ArmLib.h>", ls[9])
    # Task 2: scoped caller counts (actuals)
    hits, proto, nfiles = scoped_hits()
    check("scope file counts .c/.h ArmPkg=123 SiliciumPkg=70",
          nfiles == {"Mu_Basecore/ArmPkg": 123, "Silicon/Silicium/SiliciumPkg": 70}, str(nfiles))
    for f in FUNCS:
        others = [h for h in EXPECT[f] if h[0] != DEF_REL]
        check(f"scoped hits {f} total={len(EXPECT[f])} callers-excl-def={len(others)} actuals",
              hits[f] == sorted(EXPECT[f]),
              f"got={hits[f]}")
    check("scoped totals WB x7/Inv x4, callers WB x6/Inv x3",
          len(hits["WriteBackInvalidateDataCacheRange"]) == 7
          and len(hits["InvalidateInstructionCacheRange"]) == 4)
    # Task 3: prototype x0 in scoped .h
    check("prototype header x0 per function in scoped .h (87 files)",
          proto["WriteBackInvalidateDataCacheRange"] == []
          and proto["InvalidateInstructionCacheRange"] == [], str(proto))
    # Task 2 re-verify: Qcom :35/:36 MATCH
    check("Qcom :35 WriteBack verbatim MATCH",
          len(qls) >= 36 and qls[34] == "    WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);", qls[34] if len(qls) > 34 else "-")
    check("Qcom :36 Invalidate verbatim MATCH (3 spaces)",
          len(qls) >= 36 and qls[35] == "    InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);", qls[35] if len(qls) > 35 else "-")
    qtxt = qraw.decode(errors="replace")
    check("Qcom counts x1 each", qtxt.count(FUNCS[0]) == 1 and qtxt.count(FUNCS[1]) == 1)
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        need = ["ERRATAFLUSH-DEFS-NAMED",
                "Mu_Basecore/ArmPkg/Library/ArmCacheMaintenanceLib/ArmCacheMaintenanceLib.c:59-61",
                "Mu_Basecore/ArmPkg/Library/ArmCacheMaintenanceLib/ArmCacheMaintenanceLib.c:93-95",
                "VOID *", "EFIAPI",
                "InvalidateInstructionCacheRange (", "WriteBackInvalidateDataCacheRange (",
                "WriteBackInvalidateDataCacheRange ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);",
                "InvalidateInstructionCacheRange   ((VOID *)Current, ARM64_INSTRUCTION_LENGTH);",
                "×7", "×4", "×6", "×3", "CpuDxe.c:117", "CpuMmuCommon.c:315",
                "Winload.c:209", "Winload.c:210", "Winload.c:211", "Winload.c:212",
                "UFPPatch.c:44", "UFPPatch.c:45", "FrameBufferSerialPortLib.c:276",
                "023a5646", "MATCH"]
        check("audit tokens", all(t in txt for t in need),
              f"missing={[t for t in need if t not in txt]}")
    else:
        print("SKIP  audit tokens (ERRATAFLUSH1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-armcache.c"
        tampered = bytearray(raw)
        j = bytes(tampered).find(b"WriteBackInvalidateDataCacheRange")
        check("seed precondition: token present", j > 0, hex(j) if j >= 0 else "-")
        if j > 0: tampered[j] ^= 0xFF
        seed_path.write_bytes(bytes(tampered)); sraw = seed_path.read_bytes()
        check("def sha pinned (seed copy)", sha(sraw) == DEF_PIN[0], sha(sraw)[:12])
        check("seed copy WB at def token flipped (count 1->0 in def copy)",
              sraw.count(b"WriteBackInvalidateDataCacheRange") == 0)
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production def file untouched by seed", sha(DEF.read_bytes()) == DEF_PIN[0])
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
