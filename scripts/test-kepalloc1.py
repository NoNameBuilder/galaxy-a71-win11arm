#!/usr/bin/env python3
"""KEPALLOC1 harness (stdlib only, read-only on LIVE trees).

Live re-reads KepAllocatePagesHook span :60-108 (signature/first-15
:60-74, parse gate :77 +-8, SetWinloadProtection :92/:102 vs
WINLOADPROT1, mOrigAllocatePages tokens, MemoryType/EfiLoaderCode).
--seed flips 'K' of KepAllocatePagesHook in tmp copy
(tmp/phase-kepalloc1/seed-kep.c, removed by harness) ->
pinned sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-kepalloc1"
AUDIT = ROOT / "KEPALLOC1-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
LIB = "Silicon/Silicium/SiliciumPkg/Library/KernelErrataPatcherLib"
KEP = f"{LIB}/KernelErrataPatcherLib.c"; KEPH = f"{LIB}/KernelErrataPatcherLib.h"
WL = f"{LIB}/Winload.c"; WH = f"{LIB}/Winload.h"; MA = f"{LIB}/MemoryAttribute.c"
PINS = {
    KEP: ("d493a1a32877220dd5d8832b7579e5ee4b330988b2826acd6c33b284c68ad841", 5243, 199),
    KEPH: ("542e4fec020fb0045982dcc0295094332db799850896bee4ee87898136400ad0", 686, 40),
    WL: ("ced29f86a0022181c6eedcaa712fee972e575edb6f78208aa2faf734585d95d4", 6219, 223),
    WH: ("db37b2a946b20c090636ae90a0debf958454ac26654a03d617a953d49cc05e3d", 1273, 57),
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
    span = k[59:108]  # :60-108
    # Task 1: span + signature + first-15
    check("span :60-108 = 49 lines, :60 EFI_STATUS :61 EFIAPI :62 name :67 { :108 }",
          len(span) == 49 and k[59].strip() == "EFI_STATUS"
          and k[60].strip() == "EFIAPI" and is_(k, 62, "KepAllocatePagesHook (")
          and k[66].strip() == "{" and k[107].strip() == "}")
    check("sig params :63 Type :64 MemoryType :65 Pages :66 *Memory verbatim",
          is_(k, 63, "IN     EFI_ALLOCATE_TYPE     Type,")
          and is_(k, 64, "IN     EFI_MEMORY_TYPE       MemoryType,")
          and is_(k, 65, "IN     UINTN                 Pages,")
          and is_(k, 66, "IN OUT EFI_PHYSICAL_ADDRESS *Memory)"))
    check("first-15 :60-74: :68 Status decl :70 comment :71 orig call :72 EFI_ERROR :73 return Status :74 }",
          is_(k, 68, "EFI_STATUS Status;") and k[68].strip() == ""
          and is_(k, 70, "// Allocate Specified Pages")
          and is_(k, 71, "Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);")
          and is_(k, 72, "if (EFI_ERROR (Status))")
          and is_(k, 73, "return Status;") and k[73].strip() == "}")
    check("span tail :99 patch :107 return EFI_SUCCESS :108 close",
          is_(k, 99, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
          and is_(k, 107, "return EFI_SUCCESS;") and k[107].strip() == "}")
    # Task 2: parse gate +-8 + protection actuals (drift vs WINLOADPROT1: none)
    check("gate +-8 :69 blank :76 comment :77 KepParse(*Memory,Pages,MemoryType) :78 SUCCESS :82 restore :85 CRC=0",
          k[68].strip() == "" and is_(k, 76, "// Parse Allocated Memory")
          and is_(k, 77, "if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType))")
          and is_(k, 78, "return EFI_SUCCESS;")
          and is_(k, 82, "gBS->AllocatePages = mOrigAllocatePages;")
          and is_(k, 85, "gBS->Hdr.CRC32 = 0;"))
    p77 = find(k, "if (!KepParseAllocatedMemory")
    p92 = find(k, "Status = SetWinloadProtection (FALSE);")
    p99 = find(k, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
    p102 = find(k, "Status = SetWinloadProtection (TRUE);")
    check("protect actuals :92 FALSE :102 TRUE :99 between = WINLOADPROT1 stated (drift none), deltas vs :77 [+15,+22,+25]",
          (p77, p92, p99, p102) == (77, 92, 99, 102)
          and [x - 77 for x in (p92, p99, p102)] == [15, 22, 25]
          and is_(k, 91, "// Unprotect Winload .text Section")
          and is_(k, 101, "// Reprotect Winload .text Section"),
          f"{p77},{p92},{p99},{p102}")
    check("orig tokens mOrigAllocatePages file [21,71,82,167] span [71,82] (2 quoted in segment)",
          tok_lines(k, "mOrigAllocatePages") == [21, 71, 82, 167]
          and tok_lines(k, "mOrigAllocatePages", 60, 108) == [71, 82]
          and is_(k, 21, "STATIC EFI_ALLOCATE_PAGES     mOrigAllocatePages    = NULL;")
          and is_(k, 167, "mOrigAllocatePages    = gBS->AllocatePages;"))
    # Task 3: MemoryType filter
    check("MemoryType span [64,71,77] file [35,43,64,71,77]; EfiLoaderCode span x0 file [43] (NO-FILTER hook / callee-save filter)",
          tok_lines(k, "MemoryType", 60, 108) == [64, 71, 77]
          and tok_lines(k, "MemoryType") == [35, 43, 64, 71, 77]
          and tok_lines(k, "EfiLoaderCode", 60, 108) == []
          and tok_lines(k, "EfiLoaderCode") == [43]
          and is_(k, 43, "if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES) {")
          and all("==" not in k[i-1] for i in (64, 71, 77)))
    check("helper def :30 STATIC :32 name :44-45 setters (callee chain via :77)",
          k[29].strip() == "STATIC" and is_(k, 32, "KepParseAllocatedMemory (")
          and is_(k, 44, "LoaderBase[LoaderCount] = Base;")
          and is_(k, 45, "LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);"))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("KEPALLOC-HOOK-NAMED", "KepAllocatePagesHook (",
               "IN     EFI_MEMORY_TYPE       MemoryType,",
               "if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType))",
               "Status = SetWinloadProtection (FALSE);",
               "Status = SetWinloadProtection (TRUE);",
               "if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES) {",
               "mOrigAllocatePages")))
    else:
        print("SKIP  audit tokens (KEPALLOC1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-kep.c"
        tampered = bytearray(paths[KEP].read_bytes())
        j = bytes(tampered).find(b"KepAllocatePagesHook")
        check("seed precondition: KepAllocatePagesHook present", j > 0, hex(j))
        tampered[j] ^= 0xFF
        seed_path.write_bytes(bytes(tampered)); raw = seed_path.read_bytes()
        check("KernelErrataPatcherLib.c sha pinned (seed copy)", sha(raw) == PINS[KEP][0], sha(raw)[:12])
        check("seed copy KepAllocatePagesHook count 2->1", raw.count(b"KepAllocatePagesHook") == 1)
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production KernelErrataPatcherLib.c untouched by seed", sha(paths[KEP].read_bytes()) == PINS[KEP][0])
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
