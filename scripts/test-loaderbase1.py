#!/usr/bin/env python3
"""LOADERBASE1 harness (stdlib only, read-only on LIVE trees).

Live re-reads LoaderBase/LoaderEnd (:38-39 inits, :44/:45 setters),
KepParseAllocatedMemory callers (sole :77 in KepAllocatePagesHook,
def :32), LoaderEnd derivation Base+EFI_PAGES_TO_SIZE(Pages).
--seed flips 'L' of LoaderBase[LoaderCount] in tmp copy
(tmp/phase-loaderbase1/seed-kep.c, removed by harness) ->
pinned sha FAIL rc1, production untouched. Exit 0/1/2.
"""
import argparse, hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-loaderbase1"
AUDIT = ROOT / "LOADERBASE1-AUDIT.md"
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
EXTS = {".c", ".h", ".inf", ".dec", ".dsc", ".fdf"}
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
def scan(base):
    files = [p for p in base.rglob("*") if p.is_file() and p.suffix.lower() in EXTS]
    out = {}
    for tok in ("LoaderBase", "LoaderEnd", "KepParseAllocatedMemory"):
        hits = []
        for p in sorted(files):
            for i, l in enumerate(lines_of(p), 1):
                if tok in l: hits.append((str(p), i))
        out[tok] = hits
    return len(files), out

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
    k = lines_of(paths[KEP]); kh = lines_of(paths[KEPH])
    # Task 1: inits + sole setter pair
    check("defs :38-40 STATIC LoaderBase/LoaderEnd[MAX_LOADER_RANGES]={0} LoaderCount=0",
          is_(k, 38, "STATIC EFI_PHYSICAL_ADDRESS LoaderBase[MAX_LOADER_RANGES] = {0};")
          and is_(k, 39, "STATIC EFI_PHYSICAL_ADDRESS LoaderEnd[MAX_LOADER_RANGES]  = {0};")
          and is_(k, 40, "STATIC UINT8                LoaderCount                   = 0;"))
    check("guard :43 EfiLoaderCode+count<MAX :44 LoaderBase=Base :45 LoaderEnd=Base+PAGES_TO_SIZE(Pages) :46 ++",
          is_(k, 43, "if (MemoryType == EfiLoaderCode && LoaderCount < MAX_LOADER_RANGES)")
          and is_(k, 44, "LoaderBase[LoaderCount] = Base;")
          and is_(k, 45, "LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);")
          and is_(k, 46, "LoaderCount++;"))
    check("KepParse span :30 STATIC :31 BOOLEAN :32 name :33 Base :34 Pages :35 MemoryType :36 { :58 }",
          k[29].strip() == "STATIC" and k[30].strip() == "BOOLEAN"
          and is_(k, 32, "KepParseAllocatedMemory (")
          and is_(k, 33, "IN EFI_PHYSICAL_ADDRESS Base,")
          and is_(k, 34, "IN UINTN                Pages,")
          and is_(k, 35, "IN EFI_MEMORY_TYPE      MemoryType)")
          and k[35].strip() == "{" and k[57].strip() == "}")
    check("read :50 loop :52 IsWinloadMemory(LoaderBase[i],LoaderEnd[i]) :53 TRUE :57 FALSE",
          is_(k, 50, "for (UINT8 i = 0; i < LoaderCount; i++)")
          and is_(k, 52, "if (IsWinloadMemory (LoaderBase[i], LoaderEnd[i]))")
          and is_(k, 53, "return TRUE;") and is_(k, 57, "return FALSE;"))
    check("MAX_LOADER_RANGES 64 at KernelErrataPatcherLib.h:17; KepParse decl x0 in header",
          is_(kh, 17, "#define MAX_LOADER_RANGES 64")
          and sum("KepParseAllocatedMemory" in l for l in kh) == 0)
    # Task 3: End derivation tokens (size source = Pages, not PE image size)
    check("End derivation size class: IMAGE_SIZE/SizeOfImage/SizeOfRawData x0 in KepParse :30-58",
          all(sum(t in l for l in k[29:58]) == 0 for t in ("IMAGE_SIZE", "SizeOfImage", "SizeOfRawData"))
          and is_(k, 45, "Base + EFI_PAGES_TO_SIZE (Pages)"))
    # Scoped greps (actuals from probe)
    for label, base, exp_files in (
        ("KEP lib", LIVE / LIB, 6),
        ("SiliciumPkg", LIVE / "Silicon/Silicium/SiliciumPkg", 93),
        ("Silicium wide", LIVE / "Silicon/Silicium", 2513),
    ):
        nf, out = scan(base)
        ok = (nf == exp_files
              and [i for _, i in out["LoaderBase"]] == [38, 44, 52]
              and [i for _, i in out["LoaderEnd"]] == [39, 45, 52]
              and [i for _, i in out["KepParseAllocatedMemory"]] == [32, 77]
              and all(f == str(paths[KEP]) for hits in out.values() for f, _ in hits))
        check(f"scoped grep {label}: files={exp_files} LoaderBase[38,44,52] LoaderEnd[39,45,52] KepParse[32,77] 1 file",
              ok, f"files={nf} " + str({t: [i for _, i in v] for t, v in out.items()}))
    # Task 2: sole caller + hook order (line-context)
    check("hook +-6 :71 orig AllocatePages :77 KepParse((EFI_PHYSICAL_ADDRESS)(*Memory),Pages,MemoryType) :78 SUCCESS :82 restore",
          is_(k, 62, "KepAllocatePagesHook (")
          and is_(k, 71, "Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);")
          and is_(k, 77, "if (!KepParseAllocatedMemory ((EFI_PHYSICAL_ADDRESS)(*Memory), Pages, MemoryType))")
          and is_(k, 78, "return EFI_SUCCESS;")
          and is_(k, 82, "gBS->AllocatePages = mOrigAllocatePages;"))
    p71 = find(k, "Status = mOrigAllocatePages (Type, MemoryType, Pages, Memory);")
    p77 = find(k, "if (!KepParseAllocatedMemory")
    p82 = find(k, "gBS->AllocatePages = mOrigAllocatePages;")
    p89 = find(k, "[KEP] Winload .text Memory Range")
    p92 = find(k, "SetWinloadProtection (FALSE);")
    p99 = find(k, "ApplyPlatformErrataPatches (mWinloadBase, mWinloadEnd);")
    p102 = find(k, "SetWinloadProtection (TRUE);")
    check("order 71<77<82<89<92<99<102 deltas[-6,0,+5,+12,+15,+22,+25] vs :77",
          (p71, p77, p82, p89, p92, p99, p102) == (71, 77, 82, 89, 92, 99, 102)
          and [x-77 for x in (p71, p77, p82, p89, p92, p99, p102)] == [-6, 0, 5, 12, 15, 22, 25],
          f"{p71},{p77},{p82},{p89},{p92},{p99},{p102}")
    check("arm :170-171 gBS->AllocatePages=KepAllocatePagesHook :191 CreateEventEx ReadyToBoot",
          is_(k, 170, "gBS->AllocatePages    = KepAllocatePagesHook;")
          and is_(k, 191, "gBS->CreateEventEx"))
    check("distinct mWinload setters Winload.c:42-43 unaffected (WINLOADSET1)",
          is_(lines_of(paths[WL]), 42, "mWinloadBase = Base + SectionHeader[i].VirtualAddress;")
          and is_(lines_of(paths[WL]), 43, "mWinloadEnd  = mWinloadBase + SectionHeader[i].SizeOfRawData;"))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("LOADERBASE-SETTERS-NAMED", "LoaderBase[LoaderCount] = Base;",
               "LoaderEnd[LoaderCount]  = Base + EFI_PAGES_TO_SIZE (Pages);",
               "MAX_LOADER_RANGES 64", "KepAllocatePagesHook", "EFI_PAGES_TO_SIZE")))
    else:
        print("SKIP  audit tokens (LOADERBASE1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-kep.c"
        tampered = bytearray(paths[KEP].read_bytes())
        j = bytes(tampered).find(b"LoaderBase[LoaderCount]")
        check("seed precondition: LoaderBase[LoaderCount] present", j > 0, hex(j))
        tampered[j] ^= 0xFF
        seed_path.write_bytes(bytes(tampered)); raw = seed_path.read_bytes()
        check("KernelErrataPatcherLib.c sha pinned (seed copy)", sha(raw) == PINS[KEP][0], sha(raw)[:12])
        check("seed copy LoaderBase[LoaderCount] count 1->0", raw.count(b"LoaderBase[LoaderCount]") == 0)
        seed_path.unlink(missing_ok=True)
        try: SCRATCH.rmdir()
        except OSError: pass
        check("production KernelErrataPatcherLib.c untouched by seed", sha(paths[KEP].read_bytes()) == PINS[KEP][0])
    if blocked: print("RESULT BLOCKED"); return 2
    if fails: print(f"RESULT FAIL ({len(fails)}): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
