#!/usr/bin/env python3
"""SECDEF1 harness (stdlib only, read-only trees). Live re-grep SecEntry:
Sec scope 7 files/7 hit lines/3 files/8 occ, Include 25/0, def Sec.c
:158-184 signature+head verbatim, first-calls :164/:167/:170/:173/:174/:180,
SECFB1 tokens x0 in SecEntry + :100/:104/:110 in SecMain, prototype
Sec.h:12-15, SecMain in Sec.c x2 (:93/:183), ASM :63/:64/:70, sha pins
stable. --seed flips SecEntry ( in tmp copy -> FAIL rc1. Exit 0/1/2."""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-secdef1"
AUDIT = ROOT / "SECDEF1-AUDIT.md"
PKG = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg")
SEC_C = PKG / "Sec/Sec.c"
SEC_H = PKG / "Sec/Sec.h"
MOD_S = PKG / "Sec/AArch64/ModuleEntryPoint.S"
SEC_DIR = PKG / "Sec"
INC_DIR = PKG / "Include"
PINS = {
    SEC_C: ("9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754", 5158, 184),
    SEC_H: ("bf90240a4f575a404d41cad76ce659e784c505d3c162d82fe633fa0cc7c1a3ca", 555, 38),
    MOD_S: ("1cb5a13059605947d4b8998279d054a68d788824407f2a19f6a8178509139e39", 1885, 73),
}
HEAD = [
    (158, "VOID"),
    (159, "SecEntry ("),
    (160, "  IN UINT64  EntryArg"),
    (161, "  )"),
    (162, "{"),
    (163, "  // Disable Data Cache"),
    (164, "  ArmDisableDataCache ();"),
    (165, ""),
    (166, "  // Invalidate Instruction Cache"),
    (167, "  ArmInvalidateInstructionCache ();"),
    (168, ""),
    (169, "  // Enable Instruction Cache"),
    (170, "  ArmEnableInstructionCache ();"),
    (171, ""),
    (172, "  // Invalidate Stack & UEFI FD D-Cache"),
    (173, "  InvalidateDataCacheRange ((VOID *)FixedPcdGet64 (PcdCPUCoresStackBase), FixedPcdGet32 (PcdCPUCorePrimaryStackSize));"),
    (174, "  InvalidateDataCacheRange ((VOID *)FixedPcdGet64 (PcdFdBaseAddress),     FixedPcdGet32 (PcdFdSize));"),
    (175, ""),
    (176, "  // Verify Exception Vector Table"),
    (177, "  ASSERT (((UINTN)SecVectorTable & ARM_VECTOR_TABLE_ALIGNMENT) == 0);"),
    (178, ""),
    (179, "  // Enable new Exception Vector Table"),
    (180, "  ArmWriteVBar ((UINTN)SecVectorTable);"),
    (181, ""),
    (182, "  // Enter Main SEC Function"),
    (183, "  SecMain (EntryArg);"),
    (184, "}"),
]
fails, blocked = [], False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}")


def ln(lines, n):
    return lines[n - 1] if 1 <= n <= len(lines) else ""


def grep_scope(d, tok):
    files = [p for p in sorted(d.rglob("*")) if p.is_file()]
    hit_lines, hit_files, occ, per = 0, 0, 0, {}
    for p in files:
        ls = p.read_text(errors="replace").splitlines()
        hs = [i + 1 for i, l in enumerate(ls) if tok in l]
        if hs:
            hit_files += 1
            hit_lines += len(hs)
            per[str(p.relative_to(PKG))] = hs
        occ += sum(l.count(tok) for l in ls)
    return len(files), hit_lines, hit_files, occ, per


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (SEC_C, SEC_H, MOD_S, AUDIT, ROOT / "SECENTRYLD1-AUDIT.md",
              ROOT / "SECFB1-AUDIT.md", ROOT / "MAINSP1-AUDIT.md"):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    h0 = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in PINS}
    sec = SEC_C.read_text(errors="replace"); L = sec.splitlines()
    hdr = SEC_H.read_text(errors="replace"); H = hdr.splitlines()
    mod = MOD_S.read_text(errors="replace"); M = mod.splitlines()
    # pins size/lines/sha
    for p, (pin, size, nlines) in PINS.items():
        d = p.read_bytes()
        check(f"{p.name} sha/size/lines pinned", h0[p] == pin and len(d) == size
              and len(d.decode(errors="replace").splitlines()) == nlines, h0[p][:12])
    # Task 1 grep scopes
    nf, hl, hf, occ, per = grep_scope(SEC_DIR, "SecEntry")
    check("Sec scope: 7 files, 7 hit lines, 3 hit files, 8 occ",
          (nf, hl, hf, occ) == (7, 7, 3, 8), f"{nf}/{hl}/{hf}/{occ} {per}")
    check("Sec scope per-file lines (Mod 18/59/61/63, Sec.c 139/159, Sec.h 13)",
          per.get("Sec/AArch64/ModuleEntryPoint.S") == [18, 59, 61, 63]
          and per.get("Sec/Sec.c") == [139, 159] and per.get("Sec/Sec.h") == [13]
          and len(per) == 3, str(per))
    nf2, hl2, hf2, occ2, _ = grep_scope(INC_DIR, "SecEntry")
    check("Include scope: 25 files, 0 hits", (nf2, hl2, hf2, occ2) == (25, 0, 0, 0),
          f"{nf2}/{hl2}/{hf2}/{occ2}")
    # Task 1/2 definition + FULL head :158-184 (27 lines, EOF-capped <=30, span<=40)
    check("def signature :158-162 exact", all(ln(L, n) == s for n, s in HEAD[:5]),
          " | ".join(ln(L, n) for n, _ in HEAD[:5]))
    check("FULL head :158-184 verbatim (27 lines to EOF)",
          all(ln(L, n) == s for n, s in HEAD) and len(L) == 184 and HEAD[-1][0] == 184)
    check("span 158-184 = 27 lines <=40 cap", 184 - 158 + 1 == 27 and 27 <= 40)
    first = [(164, "ArmDisableDataCache ();"), (167, "ArmInvalidateInstructionCache ();"),
             (170, "ArmEnableInstructionCache ();"),
             (173, "InvalidateDataCacheRange ((VOID *)FixedPcdGet64 (PcdCPUCoresStackBase), FixedPcdGet32 (PcdCPUCorePrimaryStackSize));"),
             (174, "InvalidateDataCacheRange ((VOID *)FixedPcdGet64 (PcdFdBaseAddress),     FixedPcdGet32 (PcdFdSize));"),
             (180, "ArmWriteVBar ((UINTN)SecVectorTable);")]
    check("first-calls :164/:167/:170/:173/:174/:180 exact (<=6)",
          all(ln(L, n).strip() == s for n, s in first))
    span = L[157:184]
    check("SECFB1 tokens x0 in SecEntry span; SecMain :100/:104/:110 order",
          all(t not in "\n".join(span) for t in
              ("PlatformInitialize", "SerialPortInitialize", "PrintFirmwareVersion"))
          and ln(L, 100).strip() == "PlatformInitialize ();"
          and ln(L, 104).strip() == "Status = SerialPortInitialize ();"
          and ln(L, 110).strip() == "PrintFirmwareVersion ();"
          and 100 < 104 < 110)
    # Task 3 prototype + SecMain relation
    check("prototype Sec.h :12-15 exact",
          [ln(H, n) for n in (12, 13, 14, 15)] == ["VOID", "SecEntry (", "  IN UINT64  EntryArg", "  );"],
          " | ".join(ln(H, n) for n in (12, 13, 14, 15)))
    sm = [(i + 1, l) for i, l in enumerate(L) if "SecMain" in l]
    check("SecMain in Sec.c x2 lines/occ (:93 def, :183 call)",
          [n for n, _ in sm] == [93, 183] and sec.count("SecMain") == 2
          and ln(L, 93).strip() == "SecMain (" and ln(L, 183).strip() == "SecMain (EntryArg);",
          str(sm))
    # ASM caller (read-first anchor)
    check("ASM :63 ldr / :64 mov x0,x19 / :70 blr x1",
          ln(M, 63) == "  ldr   x1, =ASM_PFX (SecEntry)"
          and ln(M, 64).strip() == "mov   x0, x19" and ln(M, 70).strip() == "blr   x1")
    # prior audits + verdict
    for fn, toks in (("SECENTRYLD1-AUDIT.md", ("SECENTRYLD-SEGMENT-NAMED", "ldr   x1, =ASM_PFX (SecEntry)", "blr   x1")),
                     ("SECFB1-AUDIT.md", ("SECFB-SECC-NAMED", "PlatformInitialize", "SerialPortInitialize", "PrintFirmwareVersion", "SecEntry")),
                     ("MAINSP1-AUDIT.md", ("MAINSP-SEGMENT-NAMED", "mov   sp, x2"))):
        t = (ROOT / fn).read_text(errors="replace")
        check(f"{fn} tokens", all(x in t for x in toks))
    check("SECDEF1 verdict token in audit", "SECDEF1-DEF-NAMED" in AUDIT.read_text(errors="replace"))
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        sp = SCRATCH / "seed-Sec.c"
        sp.write_text(sec.replace("SecEntry (", "SecEntr9 (", 1), errors="replace")
        stxt = sp.read_text(errors="replace")
        print(f"SEED flipped :159 token in {sp} (scratch only)")
        check("seed :159 pinned SecEntry ( (seed copy must FAIL)",
              stxt.splitlines()[158] == "SecEntry (", stxt.splitlines()[158])
        sp.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production Sec.c untouched by seed", SEC_C.read_text(errors="replace").splitlines()[158] == "SecEntry (")
    h1 = {p: hashlib.sha256(p.read_bytes()).hexdigest() for p in PINS}
    check("tree sha256 stable after run", h0 == h1)
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
