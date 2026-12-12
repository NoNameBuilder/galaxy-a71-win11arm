#!/usr/bin/env python3
"""PLATSECLIB1 harness (stdlib only, read-only trees, nice -n 10, <=30s).

Live re-list: PlatformSecLib dir inventory (name/size/sha/lines, classes),
PlatformInitialize def in PlatformSec.c (span, DisableWatchDogTimer call),
PlatformSecLib.inf LIBRARY_CLASS/BASE_NAME. Hash before/after in-run.
--seed: scratch copy of PlatformSec.c in tmp/phase-platseclib1/,
PlatformInitialize->PlatformInitializex flip, must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-platseclib1"
LIB = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib")
SEC = LIB / "PlatformSec.c"
SECREG = LIB / "PlatformRegisters.h"
INF = LIB / "PlatformSecLib.inf"
ASM = LIB / "AArch64/PlatformHelper.S"
# actuals (live census at audit time)
EXPECTED = {
    "PlatformRegisters.h": (260, 14, "fb69529388f7f12d405e708a993571d50a2ae28facfa153433bca7a15f162386"),
    "PlatformSec.c": (908, 40, "43525fec015bab2d3f1f29b63f76a2bafbd8841905a34641c2c04c3170523139"),
    "PlatformSecLib.inf": (668, 29, "dab61bab1564128ffd970ea2f57be4fbf669527039809f34f99df0030369ac98"),
    "AArch64/PlatformHelper.S": (212, 10, "a550e2262b9426ae46e2e1da5225ec57d1a1740c0ed79845c06c5f4ed6137db8"),
}
fails = []

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def lines_of(p):
    return Path(p).read_text(errors="ignore").splitlines()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (LIB, SEC, SECREG, INF, ASM):
        if not p.exists():
            print(f"BLOCKED  absent {p}")
            return 2
    all_paths = [SEC, SECREG, INF, ASM]
    h0 = {p: sha(p) for p in all_paths}
    for p in all_paths:
        print(f"HASH  {p.relative_to(LIB)} {h0[p]} size={p.stat().st_size}")
    # Task 1: live re-list inventory (stdlib os.listdir/walk only)
    inv = {}
    subdirs = []
    for root, dirs, files in os.walk(LIB):
        dirs.sort()
        rel_root = os.path.relpath(root, LIB)
        if rel_root != ".":
            subdirs.append(rel_root)
        for f in sorted(files):
            fp = Path(root) / f
            rel = str(fp.relative_to(LIB))
            inv[rel] = (fp.stat().st_size, len(lines_of(fp)), sha(fp))
            print(f"INV  {rel} size={inv[rel][0]} lines={inv[rel][1]} sha256={inv[rel][2]}")
    check("INV total files ==4", len(inv) == 4, str(len(inv)))
    check("INV inventory == expected actuals (name/size/lines/sha)", inv == EXPECTED)
    check("INV subdirs == ['AArch64']", subdirs == ["AArch64"], str(subdirs))
    classes = {}
    for rel in inv:
        ext = Path(rel).suffix
        classes[ext] = classes.get(ext, 0) + 1
    check("INV classes .c=1 .h=1 .inf=1 .S=1 other=0",
          classes == {".h": 1, ".c": 1, ".inf": 1, ".S": 1}, str(classes))
    check("INV top-level == PlatformRegisters.h/PlatformSec.c/PlatformSecLib.inf",
          sorted(Path(r).name for r in inv if "/" not in r) == ["PlatformRegisters.h", "PlatformSec.c", "PlatformSecLib.inf"])
    # Task 2: PlatformInitialize grep scoped to lib dir; target may be seed copy
    target = SEC
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed = SCRATCH / "seed-PlatformSec.c"
        seed.write_text(SEC.read_text(errors="ignore").replace("PlatformInitialize", "PlatformInitializex"))
        target = seed
        print(f"SEED  scratch copy {seed} PlatformInitialize->PlatformInitializex")
        # live inventory still asserted above from real LIB; seed affects only SEC checks
    sl = lines_of(target)
    hits_pi = [i + 1 for i, l in enumerate(sl) if "PlatformInitialize" in l]
    hits_wdt_call = [i + 1 for i, l in enumerate(sl) if l.strip() == "DisableWatchDogTimer ();"]
    check("PI grep scoped: only :30 signature hit (PlatformInitializex in seed -> line still 30 but name differs)",
          hits_pi == [30], str(hits_pi))
    check("PI :30 PlatformInitialize () signature", sl[29].strip() == "PlatformInitialize ()", sl[29].strip())
    check("PI span :29-40 VOID/{/} (29 VOID, 31 {, 40 } EOF)", sl[28].strip() == "VOID" and sl[30].strip() == "{" and sl[39].strip() == "}" and len(sl) == 40)
    check("PI SEC EOF ==40", len(sl) == 40, str(len(sl)))
    check("PI WDT call line ==33 verbatim 'DisableWatchDogTimer ();'", hits_wdt_call == [33] and sl[32].strip() == "DisableWatchDogTimer ();", str(hits_wdt_call))
    neigh = [sl[i].strip() for i in range(27, 38)]  # :28-:38, +-5 around :33
    expected_neigh = ["", "VOID", "PlatformInitialize ()", "{", "// Disable WatchDog Timer", "DisableWatchDogTimer ();", "", "// Set MDP SIDs", "//CONST UINT16 MdpStreams[] = { 0x800, 0x801 };", "", "// Detach IOMMU Domains"]
    check("PI neighbours +-5 (:28-:38) verbatim stripped", neigh == expected_neigh, str(neigh))
    check("PI :35-39 commented MDP/IOMMU lines inert",
          sl[34].strip() == "// Set MDP SIDs" and sl[38].strip() == "//ArmSmmuDetach (MdpStreams, ARRAY_SIZE (MdpStreams));")
    # scoped grep across whole lib dir (live, not seed)
    grep_hits = []
    for root, dirs, files in os.walk(LIB):
        for f in sorted(files):
            fp = Path(root) / f
            for i, l in enumerate(lines_of(fp), 1):
                if "PlatformInitialize" in l:
                    grep_hits.append(f"{fp.relative_to(LIB)}:{i}:{l.strip()}")
    check("PI scoped grep lib dir == exactly PlatformSec.c:30 (AssemblyInitialize in .S distinct)",
          grep_hits == ["PlatformSec.c:30:PlatformInitialize ()"], str(grep_hits))
    asm = lines_of(ASM)
    check(".S AArch64/PlatformHelper.S:8 PlatformAssemblyInitialize distinct token",
          "PlatformAssemblyInitialize" in asm[7] and asm[7].strip().startswith("ASM_FUNC"))
    # context from read-first audits
    rl = lines_of(SECREG)
    check("SECREG EOF14 :7/:12 WDT pair", len(rl) == 14 and "APSS_WDT_OFFSET" in rl[6] and "0x10000" in rl[6] and "APSS_WDT_ENABLE_OFFSET" in rl[11] and "0x8" in rl[11])
    check("SEC :14-27 DisableWatchDogTimer def / :26 MmioWrite32",
          sl[13].strip() == "DisableWatchDogTimer ()" and sl[25].strip() == "MmioWrite32 (QTimerRegion.Address + APSS_WDT_OFFSET + APSS_WDT_ENABLE_OFFSET, 0x0);")
    # Task 3: INF class + base name
    il = lines_of(INF)
    lib_lines = [(i + 1, l.strip()) for i, l in enumerate(il) if "LIBRARY_CLASS" in l]
    base_lines = [(i + 1, l.strip()) for i, l in enumerate(il) if "BASE_NAME" in l]
    check("INF EOF ==29", len(il) == 29, str(len(il)))
    check("INF LIBRARY_CLASS x1 :12 verbatim", lib_lines == [(12, "LIBRARY_CLASS                  = PlatformSecLib")], str(lib_lines))
    check("INF BASE_NAME x1 :8 verbatim", base_lines == [(8, "BASE_NAME                      = PlatformSecLib")], str(base_lines))
    check("INF [Sources] PlatformSec.c :15 / [Sources.AArch64] PlatformHelper.S :18",
          il[14].strip() == "PlatformSec.c" and il[17].strip() == "AArch64/PlatformHelper.S")
    h1 = {p: sha(p) for p in all_paths}
    for p in all_paths:
        print(f"HASH-AFTER  {p.relative_to(LIB)} {h1[p]}")
    check("hash stable in-run (read-only trees)", h0 == h1)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)} seed={args.seed}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
