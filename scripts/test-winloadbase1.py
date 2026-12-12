#!/usr/bin/env python3
"""WINLOADBASE1 harness (stdlib only, read-only on LIVE trees).

Live re-reads Winload.c:22-23 defs (=0), :42-43 setters, PE-parse
derivation chain, externs, lib token/assignment counts, zero guards,
hook call order. --seed flips 'm' of `mWinloadBase = 0` in a tmp copy
(tmp/phase-winloadbase1/seed-winload.c, removed by harness) ->
pinned sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-winloadbase1"
AUDIT = ROOT / "WINLOADBASE1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
LIB = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib"
WL = f"{LIB}/Winload.c"
WH = f"{LIB}/Winload.h"
KEP = f"{LIB}/KernelErrataPatcherLib.c"
MA = f"{LIB}/MemoryAttribute.c"
PINS = {
    WL: ("ced29f86a0022181c6eedcaa712fee972e575edb6f78208aa2faf734585d95d4", 6219, 223),
    WH: ("db37b2a946b20c090636ae90a0debf958454ac26654a03d617a953d49cc05e3d", 1273, 57),
    KEP: ("d493a1a32877220dd5d8832b7579e5ee4b330988b2826acd6c33b284c68ad841", 5243, 199),
    MA: ("cef98e82440d6384ff18ab5e223c8308cee064f46c7f3994b626b1e8b98c82a2", 1445, 55),
}
fails = []
blocked = False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}")


def lines_of(p):
    return p.read_text(errors="replace").splitlines() if p.exists() else []


def line_is(ls, n, token):
    return 1 <= n <= len(ls) and token in ls[n - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    paths = {rel: LIVE / rel for rel in PINS}
    for rel, p in paths.items():
        if not p.exists():
            block(f"missing {rel}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    for rel, (exp_sha, exp_len, exp_lines) in PINS.items():
        b = paths[rel].read_bytes()
        check(f"pin {rel} sha+len+lines", sha(b) == exp_sha and len(b) == exp_len
              and len(b.decode(errors="replace").splitlines()) == exp_lines,
              f"{sha(b)[:12]} len={len(b)}")
    wls = lines_of(paths[WL])
    check("Winload.c :22-23 defs =0 (MATCH WINLOADPROT1)",
          line_is(wls, 22, "EFI_PHYSICAL_ADDRESS mWinloadBase = 0;")
          and line_is(wls, 23, "EFI_PHYSICAL_ADDRESS mWinloadEnd  = 0;"))
    check("Winload.c :25-32 STATIC GetTextMemory(Base,NtHeader) SectionHeader=&OptionalHeader+SizeOfOptionalHeader",
          wls[24].strip() == "STATIC" and line_is(wls, 27, "GetTextMemory (")
          and line_is(wls, 28, "IN EFI_PHYSICAL_ADDRESS    Base,")
          and line_is(wls, 32, "EFI_IMAGE_SECTION_HEADER *SectionHeader = (EFI_IMAGE_SECTION_HEADER *)((UINTN)&NtHeader->OptionalHeader + NtHeader->FileHeader.SizeOfOptionalHeader);"))
    check("Winload.c :35 NumberOfSections loop :37 .text AsciiStrnCmp :42-43 setters :45 SUCCESS :48 NOT_FOUND",
          line_is(wls, 35, "for (UINT16 i = 0; i < NtHeader->FileHeader.NumberOfSections; i++)")
          and line_is(wls, 37, 'AsciiStrnCmp ((CHAR8 *)SectionHeader[i].Name, ".text", EFI_IMAGE_SIZEOF_SHORT_NAME) != 0')
          and line_is(wls, 42, "mWinloadBase = Base + SectionHeader[i].VirtualAddress;")
          and line_is(wls, 43, "mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;")
          and line_is(wls, 45, "return EFI_SUCCESS;")
          and line_is(wls, 48, "return EFI_NOT_FOUND;"))
    check("Winload.c PE parse :87 Base==0 :97 DosHeader=Base :100 e_magic :110 NtHeader=Base+e_lfanew :113 Signature :155 EntryExportName=Base+Name :163 winload.sys :165 GetTextMemory(Base,NtHeader)",
          line_is(wls, 87, "if (Base == 0)")
          and line_is(wls, 97, "EFI_IMAGE_DOS_HEADER *DosHeader = (EFI_IMAGE_DOS_HEADER *)Base;")
          and line_is(wls, 100, "if (DosHeader->e_magic != EFI_IMAGE_DOS_SIGNATURE)")
          and line_is(wls, 110, "EFI_IMAGE_NT_HEADERS64 *NtHeader = (EFI_IMAGE_NT_HEADERS64 *)(Base + DosHeader->e_lfanew);")
          and line_is(wls, 113, "if (NtHeader->Signature != EFI_IMAGE_NT_SIGNATURE)")
          and line_is(wls, 155, "CHAR8 *EntryExportName = (CHAR8 *)(Base + ImgDirExport->Name);")
          and line_is(wls, 163, 'AsciiStriCmp (EntryExportName, "winload.sys") == 0')
          and line_is(wls, 165, "return GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE;"))
    check("Winload.c zero guard :177-178 PatchWinloadTransferToKernel returns",
          line_is(wls, 177, "if (mWinloadBase == 0 || mWinloadEnd == 0)")
          and line_is(wls, 178, "return;"))
    check("Winload.c GetTextMemory occ==2 (:27 def,:165 call) IsWinloadMemory def :82",
          sum("GetTextMemory" in l for l in wls) == 2
          and line_is(wls, 82, "IsWinloadMemory ("))
    mls = lines_of(paths[MA])
    check("MA :24-25 extern mWinloadBase/End :36-37 zero->EFI_INVALID_PARAMETER :41 ALIGN_VALUE length",
          line_is(mls, 24, "extern EFI_PHYSICAL_ADDRESS mWinloadBase;")
          and line_is(mls, 25, "extern EFI_PHYSICAL_ADDRESS mWinloadEnd;")
          and line_is(mls, 36, "if (mWinloadBase == 0 || mWinloadEnd == 0)")
          and line_is(mls, 37, "return EFI_INVALID_PARAMETER;")
          and line_is(mls, 41, "UINTN WinloadLength = ALIGN_VALUE ((mWinloadEnd - mWinloadBase), EFI_PAGE_SIZE);"))
    kls = lines_of(paths[KEP])
    check("KEP :27-28 extern both :43-45 save LoaderBase/End=Base+PAGES_TO_SIZE :52 IsWinloadMemory(LoaderBase[i],LoaderEnd[i])",
          line_is(kls, 27, "extern EFI_PHYSICAL_ADDRESS mWinloadBase;")
          and line_is(kls, 28, "extern EFI_PHYSICAL_ADDRESS mWinloadEnd;")
          and line_is(kls, 43, "if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES)")
          and line_is(kls, 44, "LoaderBase[LoaderCount] = Base;")
          and line_is(kls, 45, "LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);")
          and line_is(kls, 52, "if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i]))"))
    check("KEP Alloc order :71 orig :77 KepParse gate :82 restore :89 DEBUG range :92 FALSE :99 ApplyPlatform :102 TRUE",
          line_is(kls, 71, "Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);")
          and line_is(kls, 77, "if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType))")
          and line_is(kls, 82, "gBS->AllocatePages = mOrigAllocatePages;")
          and line_is(kls, 89, 'DEBUG ((EFI_D_WARN, "[KEP] Winload .text Memory Range = 0x%p - 0x%p\\n", mWinloadBase, mWinloadEnd));')
          and line_is(kls, 92, "Status = SetWinloadProtection (FALSE);")
          and line_is(kls, 99, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
          and line_is(kls, 102, "Status = SetWinloadProtection (TRUE);"))
    check("KEP EBS order :128-129 zero guard goto exit :139 FALSE :146 PatchTransfer :149 TRUE :156 delegate orig",
          line_is(kls, 128, "if (mWinloadBase == 0 || mWinloadEnd == 0)")
          and line_is(kls, 129, "goto exit;")
          and line_is(kls, 139, "Status = SetWinloadProtection (FALSE);")
          and line_is(kls, 146, "PatchWinloadTransferToKernel (ShellCode, ShellCodeSize);")
          and line_is(kls, 149, "Status = SetWinloadProtection (TRUE);")
          and line_is(kls, 156, "return gBS->ExitBootServices (ImageHandle, MapKey);"))
    # Lib-wide counts / assignment census (actuals from probe)
    libdir = LIVE / LIB
    libfiles = sorted(p for p in libdir.iterdir() if p.is_file()
                      and p.suffix.lower() in {".c", ".h", ".inf", ".dec", ".dsc", ".fdf"})
    tok_base = tok_end = hit_lines = 0
    assigns = []
    pat = re.compile(r"mWinload(Base|End)\s*=[^=]")
    for p in libfiles:
        for i, l in enumerate(p.read_text(errors="replace").splitlines(), 1):
            tok_base += l.count("mWinloadBase")
            tok_end += l.count("mWinloadEnd")
            if "mWinloadBase" in l or "mWinloadEnd" in l:
                hit_lines += 1
            if pat.search(l):
                assigns.append((p.name, i, l.strip()))
    check("lib scope 6 files: mWinloadBase occ==14 mWinloadEnd occ==11 hitlines==18",
          len(libfiles) == 6 and tok_base == 14 and tok_end == 11 and hit_lines == 18,
          f"files={len(libfiles)} base={tok_base} end={tok_end} lines={hit_lines}")
    check("assignment sites exactly Winload.c [22,23,42,43]; non-zero setters [42,43]",
          [a[1] for a in assigns] == [22, 23, 42, 43]
          and all(a[0] == "Winload.c" for a in assigns)
          and [a[1] for a in assigns if "= 0;" not in a[2] and "=  0;" not in a[2]] == [42, 43],
          f"{assigns}")
    lib_ch = "".join(p.read_text(errors="replace") for p in libfiles
                     if p.suffix.lower() in {".c", ".h"})
    check("lib .c/.h SEC_FV_REBASE occ==0 ImageBase occ==0 (PE-parse derivation only)",
          lib_ch.count("SEC_FV_REBASE") == 0 and lib_ch.count("ImageBase") == 0)
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("WINLOADBASE-SOURCE-NAMED", "mWinloadBase = Base + SectionHeader[i].VirtualAddress;",
               "SizeOfRawData", "SEC_FV_REBASE", "ImageBase", "winload.sys",
               "KepAllocatePagesHook", "KepExitBootServicesHook",
               "EFI_INVALID_PARAMETER", "GetTextMemory (Base, NtHeader)")))
    else:
        print("SKIP  audit tokens (WINLOADBASE1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-winload.c"
        tampered = bytearray(paths[WL].read_bytes())
        j = bytes(tampered).find(b"mWinloadBase = 0;")
        check("seed precondition: 'mWinloadBase = 0;' present", j > 0, hex(j))
        tampered[j] ^= 0xFF  # 'm' of mWinloadBase def
        seed_path.write_bytes(bytes(tampered))
        raw = seed_path.read_bytes()
        check("Winload.c sha pinned (seed copy)", sha(raw) == PINS[WL][0], sha(raw)[:12])
        check("seed copy def count 1->0 (def tampered)",
              raw.count(b"mWinloadBase = 0;") == 0,
              str(raw.count(b"mWinloadBase = 0;")))
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        prod = paths[WL].read_bytes()
        check("production Winload.c untouched by seed", sha(prod) == PINS[WL][0])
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
