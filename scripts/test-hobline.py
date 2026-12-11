#!/usr/bin/env python3
"""HOBLINE harness: reconcile Hob.c(169) binary vs Hob.c(170) HOBPOOL claim.

Stdlib only, host-only. Live-reads:
 - build-feed PrePiHobLib/Hob.c (mu_basecore-8f10084c feed, actual path;
   no MdePkg/Library/BaseHobLib/HobLib.c exists in any tree checked)
 - snapshot-first a71 Hob.c (tmp/phase-fd10/uefi, else live a71 tree)
 - DebugLib.h ASSERT/__LINE__ tokens (feed + snapshot)
 - out/SILICIUM_UEFI-windows10.fd SEC TE: string counts (whole FD + TE)
   and the compiled line immediate (MOVZ w1 at the DebugAssert site
   VA 0x9fc025b4, decoded by hand, no capstone), adrp/add file arg,
   bl DebugAssert target.
 - snapshot MemoryMapLib DXE Heap row (pool reachability arithmetic)

Seed: --seed copies feed Hob.c to tmp/phase-hobline/seed-Hob.c, inserts
one blank line before the line-169 ASSERT in the tmp copy (flips its
__LINE__ token 169 -> 170); source==binary assert must FAIL exit 1.
Seed copy removed by harness. Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib, re, struct, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FEED = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
FEED_HOB = FEED / "EmbeddedPkg/Library/PrePiHobLib/Hob.c"
FEED_DBG = FEED / "MdePkg/Include/Library/DebugLib.h"
SNAP_ROOTS = [ROOT / "tmp/phase-fd10/uefi", Path("/home/signalss/a71/uefi")]
FD = ROOT / "out/SILICIUM_UEFI-windows10.fd"
SCRATCH = ROOT / "tmp/phase-hobline"
FD10_SHA = "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"
# SECASSERT (capstone pairing, scripts/test-secassert.py ROWS75) Hob sites:
BIN_HOB_LINES = [169, 451, 503, 574, 609, 654, 713, 754, 838]  # Hob != NULL sites
SRC_LINE = 0x2454  # TE offset of MOVZ w1,#169 just before bl DebugAssert @VA 0x9fc025b4

fails = []
n = 0
def ck(cond, label):
    global n
    n += 1
    if not cond:
        fails.append(label)
    print(("PASS " if cond else "FAIL ") + label)
    return cond

def read_lines(p):
    return p.read_text(errors="replace").splitlines() if p.exists() else None

def first_assert_line(lines):
    for i, l in enumerate(lines, 1):
        if l.strip() == "ASSERT (Hob != NULL);":
            return i
    return None

def assert_lines(lines):
    return [i for i, l in enumerate(lines, 1) if l.strip() == "ASSERT (Hob != NULL);"]

def snap_first(rel):
    for base in SNAP_ROOTS:
        p = base / rel
        if p.exists():
            return p, "SNAP" if base == SNAP_ROOTS[0] else "LIVE"
    return SNAP_ROOTS[1] / rel, "ABSENT"

def a8(x):
    return (x + 7) & ~7

def extract_te(fd):
    hlen, = struct.unpack_from('<H', fd, 0x30)
    ext, = struct.unpack_from('<H', fd, 0x34)
    start = a8(ext and (ext + struct.unpack_from('<I', fd, ext + 16)[0]) or hlen)
    if fd[start:start+16] != uuid.UUID(SEC_GUID).bytes_le:
        return None
    size = fd[start+0x14] | fd[start+0x15] << 8 | fd[start+0x16] << 16
    ffs = fd[start:start+size]
    q = 24
    while q + 4 <= len(ffs):
        ss = int.from_bytes(ffs[q:q+3], 'little'); st = ffs[q+3]
        if ss < 4 or q + ss > len(ffs):
            break
        if st == 0x12:
            return ffs[q+4:q+ss]
        q = (q + ss + 3) & ~3
    return None

def sx(v, bits):
    return v - (1 << bits) if v & (1 << (bits - 1)) else v

def main():
    seed = "--seed" in sys.argv
    feed_lines = read_lines(FEED_HOB)
    feed_dbg = read_lines(FEED_DBG)
    snap_hob_path, snap_mode = snap_first("Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c")
    snap_lines = read_lines(snap_hob_path)
    snap_dbg_path, _ = snap_first("Mu_Basecore/MdePkg/Include/Library/DebugLib.h")
    snap_dbg = read_lines(snap_dbg_path)
    if feed_lines is None or feed_dbg is None or snap_lines is None or snap_dbg is None or not FD.exists():
        print(f"RESULT: BLOCKED (feed={FEED_HOB.exists()} snap={snap_hob_path.exists()} fd={FD.exists()})")
        return 2
    print(f"modes snapHob={snap_mode} {snap_hob_path}")

    # --- source truth: feed (build) vs snapshot (HOBPOOL's tree) ---
    fl = first_assert_line(feed_lines)
    sl = first_assert_line(snap_lines)
    ck(fl == 169, f"feed Hob.c first ASSERT(Hob!=NULL) line {fl}==169 (BuildResourceDescriptorHob)")
    ck(feed_lines[165].strip() == "EFI_HOB_RESOURCE_DESCRIPTOR  *Hob;" and
       feed_lines[167].strip().startswith("Hob = CreateHob (EFI_HOB_TYPE_RESOURCE_DESCRIPTOR,") and
       feed_lines[168].strip() == "ASSERT (Hob != NULL);" and feed_lines[169].strip() == "if (Hob == NULL) {",
       "feed lines 166-170 verbatim context (decl/CreateHob/ASSERT/if)")
    ck("BuildResourceDescriptorHob (" in feed_lines[158], "feed line 159 BuildResourceDescriptorHob header")
    ck(sl == 170, f"snapshot Hob.c same ASSERT line {sl}==170 (HOBPOOL claim source)")
    ck(snap_lines[168].strip().startswith("Hob = CreateHob (EFI_HOB_TYPE_RESOURCE_DESCRIPTOR,") and
       snap_lines[169].strip() == "ASSERT (Hob != NULL);",
       "snapshot lines 169-170 same CreateHob+ASSERT context (same site)")
    ck(not any("ZeroGuid" in l for l in feed_lines) and snap_lines[23].strip() == "#include <Guid/ZeroGuid.h>",
       "feed has no ZeroGuid include; snapshot line 24 adds it (+1 before site)")
    ck(assert_lines(feed_lines) == [169, 210, 451, 503, 574, 609, 654, 713, 754, 838],
       f"feed ASSERT(Hob) lines {assert_lines(feed_lines)}")
    ck(assert_lines(snap_lines) == [170, 210, 484, 536, 607, 642, 687, 746, 787, 867],
       f"snapshot ASSERT(Hob) lines {assert_lines(snap_lines)}")
    ck(all(b in assert_lines(feed_lines) for b in BIN_HOB_LINES),
       "all 9 SECASSERT binary Hob lines present verbatim in feed source")

    # --- ASSERT macro: __LINE__ at invocation site, not header line ---
    for label, dbg in (("feed", feed_dbg), ("snap", snap_dbg)):
        ck(dbg[95].strip() == "#define DEBUG_LINE_NUMBER  __LINE__",
           f"{label} DebugLib.h:96 DEBUG_LINE_NUMBER __LINE__")
        ck("DebugAssert (__FILE_NAME__, DEBUG_LINE_NUMBER, DEBUG_EXPRESSION_STRING (Expression))" in dbg[360],
           f"{label} DebugLib.h:361 _ASSERT passes DEBUG_LINE_NUMBER")
        ck(dbg[404].strip().startswith("#define ASSERT(Expression)"),
           f"{label} DebugLib.h:405 ASSERT macro definition")

    # --- binary truth ---
    fd = FD.read_bytes()
    ck(len(fd) == 3145728 and hashlib.sha256(fd).hexdigest() == FD10_SHA, "FD10 size+sha256 recorded")
    te = extract_te(fd)
    ck(te is not None and len(te) == 499368, f"SEC TE extracted len={len(te) if te else None}")
    if te is None:
        print("RESULT: BLOCKED (no SEC TE)"); return 2
    imgbase, = struct.unpack_from('<Q', te, 16)
    ck(imgbase == 0x9fc00000, "TE ImageBase 0x9fc00000")
    for pat, want in [(b"Hob.c(169)", 0), (b"Hob.c(170)", 0), (b"Hob.c", 1),
                      (b"Hob != ((void *) 0)", 1), (b"Hob != NULL", 0),
                      (b"ASSERT [%a] %a(%d): %a", 1)]:
        ck(fd.count(pat) == want and te.count(pat) == want,
           f"counts FD==TE {pat!r} x{want} (got FD {fd.count(pat)} TE {te.count(pat)})")
    # hand-decode site VA 0x9fc025b4 (TEoff 0x245c bl): adrp/add x0, MOVZ w1, bl
    def word(off):
        return struct.unpack_from('<I', te, off)[0]
    pc_adrp = imgbase + 0x158 + 0x244c
    adrp = word(0x244c)
    page = (pc_adrp & ~0xFFF) + (sx(((adrp >> 5) & 0x7FFFF) << 2 | ((adrp >> 29) & 3), 21) << 12)
    add_imm = (word(0x2450) >> 10) & 0xFFF
    file_va = page + add_imm
    file_teoff = file_va - (imgbase + 0x158)
    ck((adrp & 0x9F000000) == 0x90000000 and te[file_teoff:file_teoff+6] == b"Hob.c\x00",
       f"adrp+add x0 -> {file_va:#x} TE+{file_teoff:#x} 'Hob.c' literal")
    movz = word(SRC_LINE)
    bin_line = (movz >> 5) & 0xFFFF
    ck((movz & 0xFFE00000) == 0x52800000 and (movz & 0x1F) == 1,
       f"MOVZ w1,#imm word {movz:#010x} at TE+{SRC_LINE:#x}")
    ck(bin_line == 169, f"compiled line immediate {bin_line}==169 (not 170)")
    bl = word(0x245c)
    bl_target = (imgbase + 0x158 + 0x245c) + sx(bl & 0x3FFFFFF, 26) * 4
    ck((bl & 0xFC000000) == 0x94000000 and bl_target == 0x9fc03ff4,
       f"bl DebugAssert @0x9fc025b4 -> {bl_target:#x} (SECASSERT DebugAssert TE+0x3e9c)")

    # --- seed: flip __LINE__ token in tmp source copy ---
    src_line = fl
    if seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        dst = SCRATCH / "seed-Hob.c"
        txt = FEED_HOB.read_text(errors="replace")
        lines = txt.splitlines()
        lines.insert(fl - 1, "")  # blank line before ASSERT: 169 -> 170 in copy only
        dst.write_text("\n".join(lines) + "\n")
        try:
            seed_lines = dst.read_text(errors="replace").splitlines()
            src_line = first_assert_line(seed_lines)
            ck(src_line == 170, f"seed: tmp copy ASSERT line flipped to {src_line} (want 170)")
            ck(src_line == bin_line,
               f"seed: tmp-copy source line {src_line} == binary imm {bin_line} -- MUST FAIL")
        finally:
            dst.unlink(missing_ok=True)
    else:
        ck(src_line == bin_line, f"feed source line {src_line} == binary imm {bin_line} (same site)")

    # --- reachability: FD10 list demand vs DXE Heap segment (HOBPOOL) ---
    mm_path, mm_mode = snap_first("Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
    desc_re = re.compile(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)\}')
    pool = None
    if mm_path.exists() and mm_mode == "SNAP":
        rows = desc_re.findall(mm_path.read_text(errors="replace"))
        heap = [r for r in rows if r[0] == "DXE Heap"]
        res = sum(1 for r in rows if r[3] in ("AddMem", "AddDev", "HobOnlyNoCacheSetting"))
        alloc = sum(1 for r in rows if r[4] == "SYS_MEM" or r[6] == "RtData")
        ck(len(rows) == 89 and res == 87 and alloc == 19 and heap and int(heap[0][2], 16) == 0x12E9000,
           f"FD10 snapshot descriptors {len(rows)} res={res} alloc={alloc} DXE Heap len={heap[0][2] if heap else None}")
        pool = 0x12E9000
        demand = 64 + 504 + 48 * res + 48 * alloc
    else:
        print("FALLBACK FD10 aggregates: 89 desc 87 res 19 alloc pool 0x12E9000")
        pool, demand = 0x12E9000, 0x1618
    ck(demand == 0x1618, f"HOB list demand {demand:#x}==0x1618 (64+504+48*(87+19))")
    ck(pool - demand == 0x12E79E8, f"list-only margin {pool-demand:#x}==0x12E79E8")
    joint = pool - demand - 0x960 - 0x981000  # HOBPOOL modelled top-down bytes+HOBs
    ck(joint == 0x966088 and joint > 0, f"joint margin {joint:#x}==0x966088 >0 (dead on FD10)")

    # --- photo row (exact binary form; NULL macro-expanded) ---
    photo = f"ASSERT [Sec] Hob.c({bin_line}): Hob != ((void *) 0)"
    ck(photo == "ASSERT [Sec] Hob.c(169): Hob != ((void *) 0)", f"photo row exact: {photo}")
    print(f"RESULT asserts={n} fails={len(fails)} src_line={src_line} bin_line={bin_line} snap_line={sl} demand={demand:#x} pool={pool:#x}")
    if fails:
        print("RESULT: FAIL (" + ", ".join(fails) + ")")
        return 1
    print("RESULT: PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
