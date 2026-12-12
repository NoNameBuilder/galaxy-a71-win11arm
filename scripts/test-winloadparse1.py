#!/usr/bin/env python3
"""WINLOADPARSE1 harness (stdlib only, read-only on LIVE trees).

Live re-reads KepParseAllocatedMemory :30-58 (image source = saved
EfiLoaderCode ranges, protocol/handle tokens x0), IsWinloadMemory
:81-169 (DOS :100+-8, e_lfanew :110+-8, winload.sys gate :163+-10,
failure returns, DEBUG x0), KepAllocatePagesHook :77+-6 order.
--seed flips 'e' of e_magic in tmp copy
(tmp/phase-winloadparse1/seed-winload.c, removed by harness) ->
pinned sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-winloadparse1"
AUDIT = ROOT / "WINLOADPARSE1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
LIB = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib"
WL = f"{LIB}/Winload.c"; WH = f"{LIB}/Winload.h"
KEP = f"{LIB}/KernelErrataPatcherLib.c"; MA = f"{LIB}/MemoryAttribute.c"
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
def find(ls, tok):
    for i, l in enumerate(ls, 1):
        if tok in l: return i
    return -1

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
    w = lines_of(paths[WL]); k = lines_of(paths[KEP])
    check("defs :22-23 =0 (WINLOADBASE1 MATCH)",
          is_(w, 22, "EFI_PHYSICAL_ADDRESS mWinloadBase = 0;")
          and is_(w, 23, "EFI_PHYSICAL_ADDRESS mWinloadEnd  = 0;"))
    # KepParse span + image source
    check("KepParse span :30 STATIC :31 BOOLEAN :32 name :33-35 params :36 { :58 }",
          k[29].strip() == "STATIC" and k[30].strip() == "BOOLEAN"
          and is_(k, 32, "KepParseAllocatedMemory (")
          and is_(k, 35, "IN EFI_MEMORY_TYPE      MemoryType)")
          and k[34].strip().endswith(")") and k[35].strip() == "{" and k[57].strip() == "}")
    check("KepParse image source :38-40 static Loader arrays :43 EfiLoaderCode guard :44-45 save :46 count++",
          is_(k, 38, "STATIC EFI_PHYSICAL_ADDRESS LoaderBase[MAX_LOADER_RANGES] = {0};")
          and is_(k, 39, "STATIC EFI_PHYSICAL_ADDRESS LoaderEnd[MAX_LOADER_RANGES]  = {0};")
          and is_(k, 40, "STATIC UINT8                LoaderCount                   = 0;")
          and is_(k, 43, "if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES)")
          and is_(k, 44, "LoaderBase[LoaderCount] = Base;")
          and is_(k, 45, "LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);")
          and is_(k, 46, "LoaderCount++;"))
    check("KepParse scan :50 loop :52 IsWinloadMemory(LoaderBase[i],LoaderEnd[i]) :53 TRUE :57 FALSE",
          is_(k, 50, "for (UINT8 i = 0; i < LoaderCount; i++)")
          and is_(k, 52, "if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i]))")
          and is_(k, 53, "return TRUE;") and is_(k, 57, "return FALSE;"))
    toks = ["Protocol", "Handle", "Locate", "gBS", "EFI_HANDLE"]
    check("protocol/handle tokens x0 in KepParse :30-58 AND IsWinloadMemory :81-169",
          all(sum(t in l for l in k[29:58]) == 0 for t in toks)
          and all(sum(t in l for l in w[80:169]) == 0 for t in toks),
          str({t: (sum(t in l for l in k[29:58]), sum(t in l for l in w[80:169])) for t in toks}))
    # IsWinloadMemory span + DOS/NT vicinity
    check("IsWinloadMemory span :81 BOOLEAN :82 name :83-84 Base/End :85 { :169 }",
          w[80].strip() == "BOOLEAN" and is_(w, 82, "IsWinloadMemory (")
          and is_(w, 83, "IN EFI_PHYSICAL_ADDRESS Base,")
          and is_(w, 84, "IN EFI_PHYSICAL_ADDRESS End)")
          and w[84].strip() == "{" and w[168].strip() == "}")
    check("DOS +-8 :92-93 size/FALSE :97 DosHeader :99-101 e_magic/FALSE :105-106 e_lfanew size/FALSE",
          is_(w, 92, "if (sizeof (EFI_IMAGE_DOS_HEADER) > (End - Base))")
          and is_(w, 93, "return FALSE;")
          and is_(w, 97, "EFI_IMAGE_DOS_HEADER *DosHeader = (EFI_IMAGE_DOS_HEADER *)Base;")
          and is_(w, 100, "if (DosHeader->e_magic != EFI_IMAGE_DOS_SIGNATURE)")
          and is_(w, 101, "return FALSE;")
          and is_(w, 105, "if ((DosHeader->e_lfanew + sizeof (EFI_IMAGE_NT_HEADERS64)) > (End - Base))")
          and is_(w, 106, "return FALSE;"))
    check("NT +-8 :110 NtHeader=Base+e_lfanew :113 Sig :114 FALSE :118 Magic :119 FALSE",
          is_(w, 110, "EFI_IMAGE_NT_HEADERS64 *NtHeader = (EFI_IMAGE_NT_HEADERS64 *)(Base + DosHeader->e_lfanew);")
          and is_(w, 113, "if (NtHeader->Signature != EFI_IMAGE_NT_SIGNATURE)")
          and is_(w, 114, "return FALSE;")
          and is_(w, 118, "if (NtHeader->OptionalHeader.Magic != EFI_IMAGE_NT_OPTIONAL_HDR64_MAGIC)")
          and is_(w, 119, "return FALSE;"))
    plain = [i + 1 for i, l in enumerate(w[80:169], start=80) if l.strip() == "return FALSE;"]
    check("failure returns plain FALSE ==[88,93,101,106,114,119,124,133,138,146,151,159,168] + :165 ternary TRUE:FALSE",
          plain == [88, 93, 101, 106, 114, 119, 124, 133, 138, 146, 151, 159, 168]
          and is_(w, 165, "return GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE;"),
          str(plain))
    check("DEBUG x0 in IsWinloadMemory :81-169 and IsValidString :51-79; helper :63 FALSE :78 ValidString",
          sum("DEBUG" in l for l in w[80:169]) == 0 and sum("DEBUG" in l for l in w[50:79]) == 0
          and w[50].strip() == "STATIC" and is_(w, 53, "IsValidString (")
          and is_(w, 63, "return FALSE;") and is_(w, 78, "return ValidString;"))
    check("gate +-10 :155 EntryExportName :158 IsValidString :163 winload.sys :165 setter :168 FALSE :169 }; winload.sys x1 at :163",
          is_(w, 155, "CHAR8 *EntryExportName = (CHAR8 *)(Base + ImgDirExport->Name);")
          and is_(w, 158, "if (!IsValidString (EntryExportName, (CONST VOID *)End))")
          and is_(w, 163, 'AsciiStriCmp (EntryExportName, "winload.sys") == 0')
          and is_(w, 165, "return GetTextMemory (Base, NtHeader) == EFI_SUCCESS ? TRUE : FALSE;")
          and is_(w, 168, "return FALSE;") and w[168].strip() == "}"
          and [i + 1 for i, l in enumerate(w) if "winload.sys" in l] == [163])
    # Hook order +-6 (MATCH WINLOADSET1)
    check("hook +-6 :71 orig AllocatePages :77 KepParse(*Memory,Pages,MemoryType) :78 return EFI_SUCCESS :82 restore",
          is_(k, 71, "Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);")
          and is_(k, 77, "if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType))")
          and is_(k, 78, "return EFI_SUCCESS;")
          and is_(k, 82, "gBS->AllocatePages = mOrigAllocatePages;"))
    p77 = find(k, "if (!KepParseAllocatedMemory")
    p82 = find(k, "gBS->AllocatePages = mOrigAllocatePages;")
    p89 = find(k, "[KEP] Winload .text Memory Range")
    p92 = find(k, "SetWinloadProtection (FALSE);")
    p99 = find(k, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
    p102 = find(k, "SetWinloadProtection (TRUE);")
    # p92/p102 first hits are in Alloc hook (before EBS hook repeats) by file order
    check("parse-before-protect order 77<82<89<92<99<102 (within-file line arithmetic)",
          (p77, p82, p89, p92, p99, p102) == (77, 82, 89, 92, 99, 102) and p77 < p82 < p89 < p92 < p99 < p102,
          f"{p77},{p82},{p89},{p92},{p99},{p102} deltas={[x-77 for x in (p82,p89,p92,p99,p102)]}")
    check("setter chain tokens :42-43 assign (WINLOADSET1 MATCH)",
          is_(w, 42, "mWinloadBase = Base + SectionHeader[i].VirtualAddress;")
          and is_(w, 43, "mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;"))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("WINLOADPARSE-CHAIN-NAMED", "KepParseAllocatedMemory", "IsWinloadMemory",
               "LoaderBase[LoaderCount] = Base;", "e_magic", "e_lfanew", "winload.sys",
               "return FALSE;", "GetTextMemory (Base, NtHeader)")))
    else:
        print("SKIP  audit tokens (WINLOADPARSE1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-winload.c"
        tampered = bytearray(paths[WL].read_bytes())
        j = bytes(tampered).find(b"e_magic")
        check("seed precondition: e_magic present", j > 0, hex(j))
        tampered[j] ^= 0xFF
        seed_path.write_bytes(bytes(tampered)); raw = seed_path.read_bytes()
        check("Winload.c sha pinned (seed copy)", sha(raw) == PINS[WL][0], sha(raw)[:12])
        check("seed copy e_magic count 1->0", raw.count(b"e_magic") == 0)
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production Winload.c untouched by seed", sha(paths[WL].read_bytes()) == PINS[WL][0])
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
