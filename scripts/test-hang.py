#!/usr/bin/env python3
"""Verify FD9 DXE-Heap hang audit: Sec owner + descriptor stage divergence + heap-fix.

Stdlib only. Host-only, no device ops.

Part (a) owner: in the raw FD, locate the Sec FFS by its FILE_GUID
9AFFB503-E643-4141-8B90-17E8588B1D35 (Silicon/Silicium/SiliciumPkg/Sec/Sec.inf,
MODULE_TYPE SEC, FFS file type 0x03) at an 8-aligned offset, then assert the
exact string cluster inside its FFS bounds: lookup literals "DXE Heap" /
"DXE_Heap", "Failed to Locate \\"DXE Heap\\" Memory Region!", the Info Blk
pair + Failed line (PlatformPeiLib linked into Sec), and MemoryInitPeiLib's
Overlap! line. Sec lives in the outer (uncompressed) FV per a71.fdf:128, so
the raw FD scan is primary; the compressed FVMAIN blob is also decompressed
(test-fd9 method) and checked for the "DXE Heap Upper" descriptor copies
that MemoryMapLib links into DXE modules.

Part (b) descriptors: rebuild stage tables in tmp from the pristine Mu
MemoryMapLib.c by applying, in order, memmap-msa -> memmap-fwregions ->
memmap-reserved -> memmap-reserved2, plus the windows-acpi file audit.
Patch files are read from patches/ when present; when absent from the
working tree (sparse checkout), they are recovered read-only via
`git show HEAD:patches/<name>` into the tmp workdir. Asserts per stage:
  pristine (71, hakios): Sec exact-name lookup FOUND (97700000+0x4500000),
  msa (73): FOUND but shrunk (97700000+0x3000000), Upper appears,
  fwregions (75): NOT-FOUND  <-- first divergence, defect stage,
  +reserved (78) / +reserved2 (89, FD9): still NOT-FOUND,
  +memmap-heap-fix (89): FOUND "DXE Heap" = renamed Conv tail
  0x9A917000+0x12E9000, no "DXE Heap Upper", heap partition exact,
  no ValidateMemoryMap-simulated overlaps (>=0x80000000 adjacent).
Expected lookup names are extracted from the owner source
(SiliciumPkg/Sec/Sec.c LocateMemoryRegionByName literals containing
"Heap"), not hardcoded-only; extraction failure is BLOCKED.
--memmap-c PATH instead parses one explicit MemoryMapLib.c as the final
table and applies the patched invariants to it.
--seed renames the patched "DXE Heap" descriptor in the tmp table; the
patched lookup assert must then FAIL. Exit 1 on seed is expected.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import lzma
import os
import re
import shutil
import struct
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SEC_GUID = uuid.UUID("9AFFB503-E643-4141-8B90-17E8588B1D35")
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
MEMMAP_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
SEC_C_REL = "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
SEC_INF_REL = "Silicon/Silicium/SiliciumPkg/Sec/Sec.inf"
PATCH_WIN = "a71pkg-windows-acpi.patch"
STACK = ["a71pkg-memmap-msa.patch", "a71pkg-memmap-fwregions.patch",
         "a71pkg-memmap-reserved.patch", "a71pkg-memmap-reserved2.patch"]
PATCH_FIX = "memmap-heap-fix.patch"
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")
DRAM_BASE = 0x80000000
HEAP_BASE, HEAP_SIZE = 0x97700000, 0x04500000
HEAP_END = HEAP_BASE + HEAP_SIZE
DESC_RE = re.compile(
    r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
    r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')
fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def resolve(p):
    p = Path(p)
    return p if p.is_absolute() else ROOT / p


def resolve_mu_src(arg):
    """Return (path, label). Config/env values are never printed."""
    if arg:
        return Path(arg), "--mu-src"
    if os.environ.get("MU_SILICIUM_SRC"):
        return Path(os.environ["MU_SILICIUM_SRC"]), "env MU_SILICIUM_SRC"
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text().splitlines():
            s = line.strip()
            if s.startswith("MU_SILICIUM_SRC="):
                return Path(s.split("=", 1)[1].strip()), "config/a71.env MU_SILICIUM_SRC"
    return DEFAULT_MU_SRC, "default /home/signalss/a71/uefi"


def parse_descriptors(text):
    out = []
    for lineno, line in enumerate(text.splitlines(), 1):
        m = DESC_RE.search(line)
        if m:
            name, addr, size, hob, rtype, rattr, mtype, arm = m.groups()
            out.append({"name": name, "base": int(addr, 16), "size": int(size, 16),
                        "hob": hob, "rtype": rtype, "rattr": rattr, "mtype": mtype,
                        "arm": arm, "line": lineno})
    return out


def lookup(descs, names):
    """Sec.c idiom: successive LocateMemoryRegionByName; a miss leaves the
    output descriptor untouched, so the last hit wins (AsciiStriCmp)."""
    cur = None
    for n in names:
        for d in descs:
            if d["name"].lower() == n.lower():
                cur = d
                break
    return cur


def validate_overlaps(descs):
    """MemoryInitPeiLib ValidateMemoryMap simulation: sort by base, flag
    adjacent overlap when current base >= PcdSystemMemoryBase (0x80000000)."""
    s = sorted(descs, key=lambda d: d["base"])
    bad = []
    for a, b in zip(s, s[1:]):
        if a["base"] < DRAM_BASE:
            continue
        if a["base"] + a["size"] > b["base"]:
            bad.append(f"{a['name']}..{b['name']}")
    return bad


def heap_segs(descs):
    return sorted([d for d in descs if d["base"] < HEAP_END and d["base"] + d["size"] > HEAP_BASE],
                  key=lambda d: d["base"])


def heap_partition_ok(descs):
    segs = heap_segs(descs)
    if not segs or segs[0]["base"] != HEAP_BASE:
        return False, "first seg != heap base"
    if segs[-1]["base"] + segs[-1]["size"] != HEAP_END:
        return False, "last seg end != heap end"
    for a, b in zip(segs, segs[1:]):
        if b["base"] != a["base"] + a["size"]:
            return False, f"gap/overlap {a['name']} -> {b['name']}"
    return True, f"{len(segs)} segs contiguous"


# ---------------- Part (a): Sec owner in raw FD + inner FV ----------------

def sec_ffs(fd_bytes):
    """Return (offset, size, ffs_bytes) for the aligned Sec FFS, else None."""
    start = 0
    while True:
        i = fd_bytes.find(SEC_GUID.bytes_le, start)
        if i < 0:
            return None
        start = i + 1
        if i % 8 != 0 or i + 24 > len(fd_bytes):
            continue
        size = int.from_bytes(fd_bytes[i + 20:i + 23], "little")
        if fd_bytes[i + 18] == 0x03 and 24 <= size <= len(fd_bytes) - i:
            return i, size, fd_bytes[i:i + size]


def inner_blob(fd_bytes):
    start = 0
    while True:
        i = fd_bytes.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            return None
        start = i + 1
        sec = i + 24
        if sec + 24 > len(fd_bytes):
            continue
        size = int.from_bytes(fd_bytes[sec:sec + 3], "little")
        if fd_bytes[sec + 3] != 0x02 or size < 28:
            continue
        if fd_bytes[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        data_off, = struct.unpack_from("<H", fd_bytes, sec + 20)
        if data_off != 24 or sec + size > len(fd_bytes):
            continue
        try:
            out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(
                fd_bytes[sec + data_off:sec + size])
        except Exception:  # noqa: BLE001
            continue
        if out.find(b"_FVH") >= 0:
            return out


def check_owner(args, heap_names):
    print("--- owner part (a): Sec FFS in raw FD ---")
    fd_path = resolve(args.fd)
    if not fd_path.is_file():
        block(f"FD missing: {fd_path}")
        return
    fd = fd_path.read_bytes()
    hit = sec_ffs(fd)
    check("Sec FFS GUID 9AFFB503-...1D35 at 8-aligned offset, type 0x03 (SEC)",
          hit is not None, f"offset={hex(hit[0])} size={hit[1]}" if hit else "not found")
    if not hit:
        return
    off, size, ffs = hit
    for lit in heap_names + ["DXE_Heap"]:
        check(f"Sec image contains lookup literal {lit!r}", ffs.count(lit.encode()) >= 1)
    exact = ffs.count(b"DXE Heap\x00")
    # FD9: only the lookup literal is NUL-terminated "DXE Heap"; the descriptor
    # copy is "DXE Heap Upper". A witnessed pre-memmap FD has descriptor too (2).
    check("Sec image: NUL-terminated \"DXE Heap\" occurrences == 1 (lookup only, no descriptor)",
          exact == 1, f"count={exact} (defect present in this FD)")
    for s in [b'Failed to Locate "DXE Heap" Memory Region!',
              b'Failed to Locate "Info Blk" Memory Region!',
              b'"%a" (0x%llx) and "%a" (0x%llx) Overlap!',
              b"Info Blk", b"Display Reserved", b"DXE Heap Upper"]:
        check(f"Sec image contains {s[:40]!r}", s in ffs,
              f"count={ffs.count(s)}" if s == b"DXE Heap Upper" else "")
    blob = inner_blob(fd)
    check("inner FVMAIN blob decompresses (test-fd9 LZMA method)", blob is not None,
          f"size={len(blob)}" if blob else "")
    if blob is not None:
        n = blob.count(b"DXE Heap Upper")
        check("inner blob: \"DXE Heap Upper\" descriptor copies present (MemoryMapLib linked into DXE modules)",
              n >= 1, f"count={n}")
        check("inner blob: exact Failed DXE Heap string absent (owner is outer-FV Sec only)",
              blob.count(b'Failed to Locate "DXE Heap"') == 0,
              f"count={blob.count(b'Failed to Locate \"DXE Heap\"')}")
    if args.fd_pristine_witness:
        pp = resolve(args.fd_pristine_witness)
        if pp.is_file():
            phit = sec_ffs(pp.read_bytes())
            if phit:
                pexact = phit[2].count(b"DXE Heap\x00")
                check("witness FD (pre-memmap): Sec has lookup + descriptor \"DXE Heap\\x00\" == 2",
                      pexact == 2, f"count={pexact} (descriptor present, lookup would succeed)")
                check("witness FD: no \"DXE Heap Upper\" in Sec image",
                      phit[2].count(b"DXE Heap Upper") == 0)
            else:
                block("witness FD Sec FFS not located")
        else:
            print(f"note: witness FD absent ({pp}), skipping discrimination asserts")


def extract_heap_names(mu_src):
    """Heap lookup literals from owner source Sec.c (fallback: known pair)."""
    src = mu_src / SEC_C_REL
    if not src.is_file():
        block(f"owner source missing: {SEC_C_REL} under MU source")
        return None
    text = src.read_text(errors="ignore")
    lits = re.findall(r'LocateMemoryRegionByName\s*\(\s*"([^"]+)"', text)
    heap = [x for x in lits if "heap" in x.lower()]
    if not heap:
        block("no Heap LocateMemoryRegionByName literals extracted from Sec.c")
        return None
    return heap


def check_sec_inf(mu_src):
    inf = mu_src / SEC_INF_REL
    if not inf.is_file():
        block(f"Sec.inf missing under MU source")
        return
    t = inf.read_text(errors="ignore")
    check("Sec.inf BASE_NAME Sec / MODULE_TYPE SEC / GUID matches FD scan GUID",
          "BASE_NAME                      = Sec" in t or "BASE_NAME" in t and "= Sec" in t,
          "")
    check("Sec.inf MODULE_TYPE == SEC", bool(re.search(r"MODULE_TYPE\s*=\s*SEC\b", t)))
    check("Sec.inf FILE_GUID == 9AFFB503-E643-4141-8B90-17E8588B1D35",
          "9AFFB503-E643-4141-8B90-17E8588B1D35" in t.upper())


# ---------------- Part (b): descriptor stages ----------------

def get_patch_bytes(name, work):
    """Disk patch, else git-show recovery into work, else None (BLOCKED)."""
    p = ROOT / "patches" / name
    if p.is_file():
        return p.read_bytes()
    r = subprocess.run(["git", "show", f"HEAD:patches/{name}"], cwd=str(ROOT),
                       capture_output=True)
    if r.returncode == 0 and r.stdout:
        dest = work / "recovered" / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(r.stdout)
        print(f"note: {name} absent on disk, recovered via git show into tmp")
        return r.stdout
    return None


def apply_patch(work, pf_bytes, pf_name):
    pf = work / "recovered" / pf_name
    pf.parent.mkdir(parents=True, exist_ok=True)
    pf.write_bytes(pf_bytes)
    r = subprocess.run(["patch", "--batch", "-p1", "-i", str(pf)], cwd=str(work),
                       capture_output=True, text=True, timeout=60)
    print(f"PATCH-STEP {pf_name} exit={r.returncode} out={r.stdout.strip()!r}")
    return r.returncode == 0


def build_stages(args, mu_src, work):
    """Yield (label, descs) per stage, or None on BLOCKED."""
    src_c = mu_src / MEMMAP_REL
    if not src_c.is_file():
        block(f"pristine MemoryMapLib.c not locatable under MU source")
        return None
    if work.exists():
        shutil.rmtree(work)
    tree = work / "tree"
    dest = tree / MEMMAP_REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_c, dest)
    patches = {}
    for name in [PATCH_WIN] + STACK:
        b = get_patch_bytes(name, work)
        if b is None:
            block(f"patch unavailable (disk+git): {name}")
            return None
        patches[name] = b
    # windows-acpi descriptor-negative proof: no MemoryMapLib.c in its file list.
    win_files = [l[4:] for l in patches[PATCH_WIN].decode(errors="ignore").splitlines()
                 if l.startswith("--- a/")]
    check("windows-acpi patch touches no MemoryMapLib.c (heap descriptors unchanged)",
          all("MemoryMapLib.c" not in f for f in win_files), f"files={win_files}")
    stages = []
    stages.append(("0-pristine", parse_descriptors(dest.read_text(errors="ignore"))))
    for pf in STACK:
        if not apply_patch(tree, patches[pf], pf):
            block(f"applying {pf} failed")
            return None
        stages.append((pf.replace("a71pkg-memmap-", "").replace(".patch", ""),
                       parse_descriptors(dest.read_text(errors="ignore"))))
    return stages, dest


def check_stage(label, descs, heap_names, expect_found, expect_hit=None):
    hit = lookup(descs, heap_names)
    found = hit is not None
    ok = (found == expect_found)
    detail = (f"hit={hit['name']!r} {hit['base']:#x}+{hit['size']:#x} {hit['mtype']}"
              if hit else "NOT-FOUND (Sec output descriptor untouched/uninitialized)")
    check(f"stage {label}: Sec DXE-Heap lookup {'FOUND' if expect_found else 'NOT-FOUND'}",
          ok, detail + f" count={len(descs)}")
    if expect_hit and hit:
        check(f"stage {label}: hit exact {expect_hit}",
              f"{hit['name']!r} {hit['base']:#x}+{hit['size']:#x}".lower()
              .startswith(expect_hit.lower()) or expect_hit in
              f"{hit['base']:#x}+{hit['size']:#x}",
              f"{hit['name']!r} {hit['base']:#x}+{hit['size']:#x}")
    bad = validate_overlaps(descs)
    check(f"stage {label}: no ValidateMemoryMap overlaps >=0x80000000", not bad,
          f"bad={bad}" if bad else "")
    return hit


def check_final_table(label, descs, heap_names):
    """Patched/final-table invariants (heap-fix applied or --memmap-c)."""
    hit = lookup(descs, heap_names)
    check(f"{label}: Sec lookup FOUND exactly one \"DXE Heap\" descriptor",
          hit is not None and hit["name"] == "DXE Heap"
          and sum(1 for d in descs if d["name"] == "DXE Heap") == 1,
          f"hit={hit and (hit['name'], hex(hit['base']), hex(hit['size']), hit['mtype'])}")
    if hit:
        check(f"{label}: renamed Conv tail exact (0x9A917000+0x12E9000 AddMem/SYS_MEM/Conv)",
              hit["base"] == 0x9A917000 and hit["size"] == 0x012E9000
              and hit["hob"] == "AddMem" and hit["rtype"] == "SYS_MEM" and hit["mtype"] == "Conv",
              f"{hit['base']:#x}+{hit['size']:#x} {hit['hob']}/{hit['rtype']}/{hit['mtype']}")
    check(f"{label}: no \"DXE Heap Upper\" descriptor remains",
          all(d["name"] != "DXE Heap Upper" for d in descs))
    ok, why = heap_partition_ok(descs)
    check(f"{label}: heap window partition exact 0x97700000+0x4500000", ok, why)
    bad = validate_overlaps(descs)
    check(f"{label}: no ValidateMemoryMap overlaps >=0x80000000", not bad,
          f"bad={bad}" if bad else "")
    return hit


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows9.fd"))
    ap.add_argument("--fd-pristine-witness", default=str(ROOT / "out/SILICIUM_UEFI-windows2.fd"))
    ap.add_argument("--mu-src", default="")
    ap.add_argument("--memmap-c", default="", help="explicit final MemoryMapLib.c (patched invariants only)")
    ap.add_argument("--workdir", default=str(ROOT / "tmp/phase-hang/harness-work"))
    ap.add_argument("--seed", action="store_true",
                    help="rename patched DXE Heap descriptor in tmp table (must FAIL)")
    ap.add_argument("--keep-work", action="store_true")
    args = ap.parse_args()

    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (locatable: {'yes' if (mu_src / MEMMAP_REL).is_file() else 'no'})")
    heap_names = extract_heap_names(mu_src)
    if heap_names is None:
        print("RESULT: BLOCKED")
        return 2
    print(f"owner lookup literals extracted from Sec.c: {heap_names}")
    check("extracted Heap lookup names == [DXE Heap, DXE_Heap] (order, Sec.c InitializeMemory)",
          heap_names == ["DXE Heap", "DXE_Heap"], f"got={heap_names}")
    check_sec_inf(mu_src)
    check_owner(args, heap_names)

    work = Path(args.workdir)
    if not work.is_absolute():
        work = ROOT / work
    try:
        if args.memmap_c:
            src = resolve(args.memmap_c)
            if not src.is_file():
                block(f"explicit MemoryMapLib.c missing: {src}")
            else:
                descs = parse_descriptors(src.read_text(errors="ignore"))
                check_final_table("explicit-C", descs, heap_names)
        else:
            built = build_stages(args, mu_src, work)
            if built is not None:
                stages, dest = built
                by = dict(stages)
                check_stage("0-pristine(hakios)", by["0-pristine"], heap_names, True)
                p0 = lookup(by["0-pristine"], heap_names)
                check("stage 0: single DXE Heap descriptor 0x97700000+0x4500000 Conv, no Upper",
                      p0 is not None and p0["base"] == HEAP_BASE and p0["size"] == HEAP_SIZE
                      and p0["mtype"] == "Conv"
                      and all(d["name"] != "DXE Heap Upper" for d in by["0-pristine"]),
                      f"{p0 and (hex(p0['base']), hex(p0['size']))}")
                check_stage("msa", by["msa"], heap_names, True)
                pm = lookup(by["msa"], heap_names)
                check("stage msa: hit shrunk to 0x97700000+0x3000000 (lookup still succeeds)",
                      pm is not None and pm["size"] == 0x03000000,
                      f"{pm and hex(pm['size'])}")
                check_stage("fwregions(FIRST-DIVERGENCE)", by["fwregions"], heap_names, False)
                check("stage fwregions: only Conv heap seg is \"DXE Heap Upper\" (exact-name miss cause)",
                      [d["name"] for d in heap_segs(by["fwregions"]) if d["mtype"] == "Conv"]
                      == ["DXE Heap Upper"],
                      f"conv={[d['name'] for d in heap_segs(by['fwregions']) if d['mtype'] == 'Conv']}")
                check_stage("reserved", by["reserved"], heap_names, False)
                check_stage("reserved2(FD9)", by["reserved2"], heap_names, False)
                # heap-fix on top of the full FD9 stack
                fb = get_patch_bytes(PATCH_FIX, work)
                if fb is None:
                    block(f"heap-fix patch unavailable: {PATCH_FIX}")
                else:
                    if not apply_patch(work / "tree", fb, PATCH_FIX):
                        block("applying memmap-heap-fix.patch failed (rc != 0)")
                    else:
                        text = dest.read_text(errors="ignore")
                        if args.seed:
                            old, new = '"DXE Heap", 0x9A917000', '"DXE Heap Renamed", 0x9A917000'
                            if text.count(old) != 1:
                                block(f"seed target found {text.count(old)}x, want 1")
                            else:
                                dest.write_text(text.replace(old, new))
                                text = dest.read_text(errors="ignore")
                                print("SEED applied: patched DXE Heap descriptor renamed (must FAIL below)")
                        descs = parse_descriptors(text)
                        check("patched table descriptor count == 89 (rename only)",
                              len(descs) == 89, f"count={len(descs)}")
                        check_final_table("patched(+heap-fix)", descs, heap_names)
    finally:
        if not args.keep_work and work.exists():
            shutil.rmtree(work, ignore_errors=True)
            print(f"cleanup: removed tmp workdir {work}")

    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED (no assert failures, but a stage could not be built)")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
