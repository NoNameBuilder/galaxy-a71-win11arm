#!/usr/bin/env python3
"""WINLOADSET1 harness (stdlib only, read-only on LIVE trees).

Live re-reads GetTextMemory setter :25-49 (assign :42-43), DOS/NT
caller IsWinloadMemory, winload.sys x0 in fn+-40, scoped grep counts
(KEP lib / Silicium / BdsDxe), caller/Kep-hook order, guard +-6.
--seed flips 'm' of `mWinloadBase = Base + ...` in tmp copy
(tmp/phase-winloadset1/seed-winload.c, removed by harness) ->
pinned sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-winloadset1"
AUDIT = ROOT / "WINLOADSET1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
LIB = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib"
WL = f"{LIB}/Winload.c"; WH = f"{LIB}/Winload.h"
KEP = f"{LIB}/KernelErrataPatcherLib.c"; MA = f"{LIB}/MemoryAttribute.c"
BDS = "Mu_Basecore/MdeModulePkg/Universal/BdsDxe"
PINS = {
    WL: ("ced29f86a0022181c6eedcaa712fee972e575edb6f78208aa2faf734585d95d4", 6219, 223),
    WH: ("db37b2a946b20c090636ae90a0debf958454ac26654a03d617a953d49cc05e3d", 1273, 57),
    KEP: ("d493a1a32877220dd5d8832b7579e5ee4b330988b2826acd6c33b284c68ad841", 5243, 199),
    MA: ("cef98e82440d6384ff18ab5e223c8308cee064f46c7f3994b626b1e8b98c82a2", 1445, 55),
}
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

def grep_scope(root, exts):
    files = hits = 0; found = []
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in exts:
            files += 1
            for i, l in enumerate(p.read_text(errors="replace").splitlines(), 1):
                if "GetTextMemory" in l:
                    hits += 1; found.append((str(p.relative_to(root)), i))
    return files, hits, found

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
    w = lines_of(paths[WL])
    check("setter span :25 STATIC :26 EFI_STATUS :27 GetTextMemory( :28-29 Base/NtHeader :30 { :49 }",
          w[24].strip() == "STATIC" and w[25].strip() == "EFI_STATUS"
          and is_(w, 27, "GetTextMemory (") and is_(w, 28, "IN EFI_PHYSICAL_ADDRESS    Base,")
          and is_(w, 29, "IN EFI_IMAGE_NT_HEADERS64 *NtHeader)") and w[29].strip() == "{"
          and w[48].strip() == "}")
    check("setter PE-section walk :32 SectionHeader :35 NumberOfSections :37 .text :42-43 assign :45 :48",
          is_(w, 32, "EFI_IMAGE_SECTION_HEADER *SectionHeader = (EFI_IMAGE_SECTION_HEADER *)((UINTN)&NtHeader->OptionalHeader + NtHeader->FileHeader.SizeOfOptionalHeader);")
          and is_(w, 35, "for (UINT16 i = 0; i < NtHeader->FileHeader.NumberOfSections; i++)")
          and is_(w, 37, 'AsciiStrnCmp ((CHAR8 *)SectionHeader[i].Name, ".text", EFI_IMAGE_SIZEOF_SHORT_NAME) != 0')
          and is_(w, 42, "mWinloadBase = Base + SectionHeader[i].VirtualAddress;")
          and is_(w, 43, "mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;")
          and is_(w, 45, "return EFI_SUCCESS;") and is_(w, 48, "return EFI_NOT_FOUND;"))
    check("guard +-6 :36-38 comment/if/continue :41 comment; DEBUG x0 in fn :25-49; Base==0 x0 in fn",
          is_(w, 36, "// Verify Section Name") and is_(w, 37, "AsciiStrnCmp")
          and is_(w, 38, "continue;") and is_(w, 41, "// Save .text Memory Range")
          and sum("DEBUG" in l for l in w[24:49]) == 0
          and sum("Base == 0" in l for l in w[24:49]) == 0)
    fn = w[24:49]; win40 = w[0:89]
    check("winload.sys x0 in fn AND +-40 window :1-89; 'winload' lines in :1-89 ==7 [17,20,22,23,42,43,82]",
          sum("winload.sys" in l for l in fn) == 0 and sum("winload.sys" in l for l in win40) == 0
          and [i+1 for i, l in enumerate(win40) if "winload" in l.lower()] == [17, 20, 22, 23, 42, 43, 82],
          str([i+1 for i, l in enumerate(win40) if "winload" in l.lower()]))
    check("caller DOS/NT :87 Base==0 :97 DosHeader :100 e_magic :110 NtHeader+e_lfanew :113 Sig :118 Magic :128 ExportRVA :155 Name :163 winload.sys :165 GetTextMemory(Base,NtHeader)",
          is_(w, 87, "if (Base == 0)") and is_(w, 97, "EFI_IMAGE_DOS_HEADER *DosHeader = (EFI_IMAGE_DOS_HEADER *)Base;")
          and is_(w, 100, "if (DosHeader->e_magic != EFI_IMAGE_DOS_SIGNATURE)")
          and is_(w, 110, "EFI_IMAGE_NT_HEADERS64 *NtHeader = (EFI_IMAGE_NT_HEADERS64 *)(Base + DosHeader->e_lfanew);")
          and is_(w, 113, "if (NtHeader->Signature != EFI_IMAGE_NT_SIGNATURE)")
          and is_(w, 118, "if (NtHeader->OptionalHeader.Magic != EFI_IMAGE_NT_OPTIONAL_HDR64_MAGIC)")
          and is_(w, 128, "UINT32 ExportDirRva  = NtHeader->OptionalHeader.DataDirectory[EFI_IMAGE_DIRECTORY_ENTRY_EXPORT].VirtualAddress;")
          and is_(w, 155, "CHAR8 *EntryExportName = (CHAR8 *)(Base + ImgDirExport->Name);")
          and is_(w, 163, 'AsciiStriCmp (EntryExportName, "winload.sys") == 0')
          and is_(w, 165, "return GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE;"))
    lf, lh, found = grep_scope(LIVE / LIB, {".c", ".h", ".inf", ".dec", ".dsc", ".fdf"})
    check("KEP lib scope 6 files GetTextMemory hits==2 [(Winload.c,27),(Winload.c,165)]",
          lf == 6 and lh == 2 and found == [("Winload.c", 27), ("Winload.c", 165)], f"files={lf} hits={found}")
    sf, sh, sfound = grep_scope(LIVE / "Silicon/Silicium", {".c", ".h", ".inf", ".dec"})
    check("Silicium scope GetTextMemory hits==2 same sites", sh == 2
          and sfound == [("SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c", 27),
                         ("SiliciumPkg/Library/KernelErrataPatcherLib/Winload.c", 165)],
          f"files={sf} hits={sh}")
    bf, bh, bfound = grep_scope(LIVE / BDS, {".c", ".h"})
    check("BdsDxe vicinity 6 files GetTextMemory hits==0", bf == 6 and bh == 0 and bfound == [],
          f"files={bf} hits={bh}")
    k = lines_of(paths[KEP])
    check("caller chain KepParse :43 save :52 IsWinloadMemory; AllocHook :71 orig :77 KepParse gate :82 restore :89 DEBUG :92 FALSE :99 Apply :102 TRUE",
          is_(k, 52, "if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i]))")
          and is_(k, 71, "Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);")
          and is_(k, 77, "if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType))")
          and is_(k, 82, "gBS->AllocatePages = mOrigAllocatePages;")
          and is_(k, 92, "Status = SetWinloadProtection (FALSE);")
          and is_(k, 99, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
          and is_(k, 102, "Status = SetWinloadProtection (TRUE);"))
    check("hook arm ReadyToBoot :170-171 gBS hooks :191 CreateEventEx; EBS :128 zero guard (no setter read needed)",
          is_(k, 170, "gBS->AllocatePages    = KepAllocatePagesHook;")
          and is_(k, 171, "gBS->ExitBootServices = KepExitBootServicesHook;")
          and is_(k, 191, "gEfiEventReadyToBootGuid") and is_(k, 128, "if (mWinloadBase == 0 || mWinloadEnd == 0)"))
    check("defs :22-23 =0 (WINLOADBASE1 MATCH)",
          is_(w, 22, "EFI_PHYSICAL_ADDRESS mWinloadBase = 0;") and is_(w, 23, "EFI_PHYSICAL_ADDRESS mWinloadEnd  = 0;"))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("WINLOADSET-SETTER-NAMED", "GetTextMemory", "mWinloadBase = Base + SectionHeader[i].VirtualAddress;",
               "winload.sys", "IsWinloadMemory", "KepParseAllocatedMemory", "EFI_NOT_FOUND", "NumberOfSections")))
    else:
        print("SKIP  audit tokens (WINLOADSET1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-winload.c"
        tampered = bytearray(paths[WL].read_bytes())
        j = bytes(tampered).find(b"mWinloadBase = Base + SectionHeader")
        check("seed precondition: assignment :42 present", j > 0, hex(j))
        tampered[j] ^= 0xFF
        seed_path.write_bytes(bytes(tampered)); raw = seed_path.read_bytes()
        check("Winload.c sha pinned (seed copy)", sha(raw) == PINS[WL][0], sha(raw)[:12])
        check("seed copy assign count 1->0", raw.count(b"mWinloadBase = Base + SectionHeader") == 0)
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production Winload.c untouched by seed", sha(paths[WL].read_bytes()) == PINS[WL][0])
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
