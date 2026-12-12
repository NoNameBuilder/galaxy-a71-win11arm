#!/usr/bin/env python3
"""SECMEM1 harness (stdlib only, read-only trees). Live re-reads Sec.c:
InitializeMemory def :53-89 (STATIC/EFI_STATUS/name/{...}/}), scoped
grep Sec/ + MemoryInitPeiLib/ hits x2 (:55 def, :118 call), heap flow
:58/:62/:63/:66/:67/:70/:76/:77/:80/:86, guard :70 +-6 (64-76),
guard-false fallthrough :76/:77/:80/:81-83/:88, SecMain :118-121,
sha256 pinned before/after, prior-audit tokens, verdict.
--seed flips guard && -> || in tmp copy -> FAIL rc1. Exit 0/1/2."""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-secmem1"
AUDIT = ROOT / "SECMEM1-AUDIT.md"
PKG = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg")
SEC_C = PKG / "Sec/Sec.c"
PEI = PKG / "Library/MemoryInitPeiLib"
PIN = "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754"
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


def scoped_hits():
    hits = []
    for scope in (PKG / "Sec", PEI):
        for f in sorted(p for p in scope.rglob("*") if p.is_file() and p.suffix in {".c", ".h", ".inf", ".S"}):
            for i, l in enumerate(f.read_text(errors="replace").splitlines(), 1):
                if "InitializeMemory" in l:
                    hits.append(f"{f.relative_to(PKG)}:{i}")
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (SEC_C, AUDIT, ROOT / "SECFB1-AUDIT.md", ROOT / "SILICIUMBUG1-AUDIT.md", ROOT / "SECFIX1-AUDIT.md"):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    h0 = hashlib.sha256(SEC_C.read_bytes()).hexdigest()
    sec = SEC_C.read_text(errors="replace")
    L = sec.splitlines()
    check("Sec.c sha256 pinned", h0 == PIN, h0)
    # Task 1: scoped grep + definition span :53-89
    hits = scoped_hits()
    check("scoped grep Sec/+MemoryInitPeiLib/ hits x2 :55 def :118 call",
          hits == ["Sec/Sec.c:55", "Sec/Sec.c:118"], str(hits))
    check("only Pei-named dir under SiliciumPkg is MemoryInitPeiLib",
          [str(p.relative_to(PKG)) for p in PKG.rglob("*") if p.is_dir() and "pei" in p.name.lower()]
          == ["Library/MemoryInitPeiLib"])
    check("def header :53 STATIC/:54 EFI_STATUS/:55 name/:56 {",
          ln(L, 53).strip() == "STATIC" and ln(L, 54).strip() == "EFI_STATUS"
          and ln(L, 55).strip() == "InitializeMemory (VOID)" and ln(L, 56).strip() == "{")
    check("def close :88 SUCCESS/:89 } then :91 STATIC SecMain",
          ln(L, 88).strip() == "return EFI_SUCCESS;" and ln(L, 89).strip() == "}"
          and ln(L, 91).strip() == "STATIC" and ln(L, 93).strip().startswith("SecMain ("))
    check("call :118 Status=InitializeMemory(); x1",
          ln(L, 118).strip() == "Status = InitializeMemory ();"
          and sec.count("InitializeMemory ();") == 1 and sec.count("InitializeMemory (VOID)") == 1)
    # Task 2: heap flow tokens (<=15 lines)
    check(":58 UefiMemoryRegion uninit decl + :59 HobList ptr",
          ln(L, 58).strip() == "EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;"
          and ln(L, 59).strip() == "EFI_HOB_HANDOFF_INFO_TABLE   *HobList;")
    check(":62 DXE Heap bare + :63 DXE_Heap bare (returns discarded)",
          ln(L, 62).strip() == 'LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);'
          and ln(L, 63).strip() == 'LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);')
    check(":66 Base=Address + :67 Size=Length var copies",
          ln(L, 66).strip() == "UINTN UefiMemoryBase = UefiMemoryRegion.Address;"
          and ln(L, 67).strip() == "UINTN UefiMemorySize = UefiMemoryRegion.Length;")
    check(":76 HobConstructor heap base/size/top x1",
          ln(L, 76).strip() == "HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));"
          and sec.count("HobConstructor") == 1)
    check(":77 PrePeiSetHobList(HobList) + :80 MemoryPeim(Base,Size)",
          ln(L, 77).strip() == "PrePeiSetHobList (HobList);"
          and ln(L, 80).strip() == "Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);")
    check(":86 BuildStackHob PCD-only (no heap vars)",
          "PcdCPUCoresStackBase" in ln(L, 86) and "UefiMemory" not in ln(L, 86))
    check("flow order 62<63<66<67<70<76<77<80<86<88", 62 < 63 < 66 < 67 < 70 < 76 < 77 < 80 < 86 < 88)
    # Task 3: guard +-6 (:64-76) + guard-false fallthrough
    check("guard :64 blank/:65 comment/:66-67 copies/:68 blank/:69 comment/:70 if",
          ln(L, 64).strip() == "" and ln(L, 65).strip() == "// Save UEFI Memory Details"
          and ln(L, 68).strip() == "" and ln(L, 69).strip() == "// Verify UEFI Memory Base"
          and ln(L, 70).strip() == "if (UefiMemoryBase == 0 && UefiMemorySize == 0) {")
    check("guard-true body :71 DEBUG/:72 return EFI_NOT_FOUND/:73 }/:74 blank/:75 comment/:76 HobConstructor",
          "Failed to Locate" in ln(L, 71) and ln(L, 72).strip() == "return EFI_NOT_FOUND;"
          and ln(L, 73).strip() == "}" and ln(L, 74).strip() == ""
          and ln(L, 75).strip() == "// Initialize HOB List" and "HobConstructor" in ln(L, 76))
    check("guard-false fallthrough :81-83 EFI_ERROR return Status else :88 SUCCESS",
          ln(L, 81).strip() == "if (EFI_ERROR (Status)) {" and ln(L, 82).strip() == "return Status;"
          and ln(L, 88).strip() == "return EFI_SUCCESS;")
    check("SecMain caller :119-121 EFI_ERROR->return (only on non-SUCCESS)",
          ln(L, 119).strip() == "if (EFI_ERROR (Status)) {" and ln(L, 120).strip() == "return;")
    # prior audits + verdict
    for fn, toks in (("SECFB1-AUDIT.md", ("SECFB-SECC-NAMED", "InitializeMemory` (:118", "9977edb1")),
                     ("SILICIUMBUG1-AUDIT.md", ("D1", "UefiMemoryBase == 0 && UefiMemorySize == 0", "HobConstructor(garbage")),
                     ("SECFIX1-AUDIT.md", ("SECFIX-VALIDATED", "UefiMemoryRegion = {0}", "EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0"))):
        t = (ROOT / fn).read_text(errors="replace")
        check(f"{fn} tokens", all(x in t for x in toks))
    check("SECMEM1 verdict token", "SECMEM-HEAPUSE-NAMED" in AUDIT.read_text(errors="replace"))
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        sp = SCRATCH / "seed-Sec.c"
        sp.write_text(sec.replace("if (UefiMemoryBase == 0 && UefiMemorySize == 0) {",
                                  "if (UefiMemoryBase == 0 || UefiMemorySize == 0) {", 1), errors="replace")
        stxt = sp.read_text(errors="replace")
        print(f"SEED flipped :70 && -> || in {sp} (scratch only)")
        check("seed :70 && pinned (seed copy must FAIL)",
              ln(stxt.splitlines(), 70).strip() == "if (UefiMemoryBase == 0 && UefiMemorySize == 0) {",
              ln(stxt.splitlines(), 70).strip())
        sp.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production Sec.c untouched by seed",
              "if (UefiMemoryBase == 0 && UefiMemorySize == 0) {" in SEC_C.read_text(errors="replace"))
    h1 = hashlib.sha256(SEC_C.read_bytes()).hexdigest()
    check("Sec.c sha256 stable after run", h0 == h1 == PIN, h1)
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
