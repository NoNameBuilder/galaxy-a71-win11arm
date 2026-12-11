#!/usr/bin/env python3
"""Windows FD memory-map modem (below-heap) harness (lane AE).

Mechanism (acpi/MEMMAP-AUDIT.md): gMemoryDescriptor[] in
Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c. Stack:
windows-acpi (a71.dsc/a71.fdf/AcpiTables.inf only, not this file) ->
patches/a71pkg-memmap-msa.patch -> patches/a71pkg-memmap-fwregions.patch
(5-segment heap partition) -> patches/a71pkg-memmap-modem.patch.

Finding under test (acpi/MEMMAP-MODEM-AUDIT.md): modem winner
0x8D000000+0x08C00000 (..0x95C00000, acpi/PIL-AUDIT.md) already lies
entirely inside stock "PIL Reserved" 0x8AB00000+0x0CB00000
(AddMem/MEM_RES/UNCACHEABLE/Reserv, ..0x97600000). No Conv segment
covers it, so the modem patch is NEGATIVE (header comment only, no
descriptor change). Hard gate: modem range fully Reserv-covered by
that exact descriptor; heap 5-segment partition intact; FD/display
untouched; no DRAM-table overlaps; DRAM-base..heap gaps exactly the
4 known unlisted holes.

Default mode builds a temp stack under tmp/phase-memmapmodem/
harness-stack/: copies MemoryMapLib.c from the source tree, applies
msa -> fwregions -> modem via subprocess `patch -p1`, parses the C.
Explicit file: arg path or MEMMAP_C env -> parse that file, skip build.
Seed: --seed or MEMMAP_MODEM_SEED=1 -> after patching, shift the modem-
containing segment ("PIL Reserved") base +0x1000 in the tmp copy.
The negative patch has no modem entry to shift (that absence is the
finding); shifting the containing descriptor breaks the exact-
descriptor and exact-gap asserts -> FAIL.

Whole-table overlaps: stock MMIO entries have 4 pre-existing nested
pairs (GPU_CC/GPU_CPR, MDSS/DISP_CC, IMEM Base/Cookie, QTIMER/WDT),
untouched by every patch. Asserted exactly-equal to that known set,
none in the DRAM/modem/heap ranges. File order is grouped (DDR/MMIO),
not address-sorted; traversal runs on the sorted-by-base view.

Exit: 0 PASS, 1 FAIL, 2 BUILD/PARSE-FAIL.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATCH_MSA = ROOT / "patches" / "a71pkg-memmap-msa.patch"
PATCH_FW = ROOT / "patches" / "a71pkg-memmap-fwregions.patch"
PATCH_MODEM = ROOT / "patches" / "a71pkg-memmap-modem.patch"
PATCH_WIN = ROOT / "patches" / "a71pkg-windows-acpi.patch"
SRC_C = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
STACK = ROOT / "tmp" / "phase-memmapmodem" / "harness-stack"

DRAM_BASE = 0x80000000
HEAP_BASE, HEAP_SIZE = 0x97700000, 0x04500000
HEAP_END = HEAP_BASE + HEAP_SIZE
FD_BASE, FD_SIZE = 0x9FC00000, 0x00300000
DISP_BASE, DISP_SIZE = 0x9C000000, 0x01800000
PILRES_BASE, PILRES_SIZE = 0x8AB00000, 0x0CB00000
MODEM_BASE, MODEM_SIZE = 0x8D000000, 0x08C00000
MODEM_END = MODEM_BASE + MODEM_SIZE
LOSER_BASE, LOSER_SIZE = 0x8B000000, 0x08400000
MAX_DESCRIPTORS = 128  # MemoryMapLib.h:11

HEAP_SEGS = [
    ("PIL CDSP Heap Tail", 0x97700000, 0x00800000, "MEM_RES", "Reserv"),
    ("PIL ADSP",           0x97F00000, 0x02800000, "MEM_RES", "Reserv"),
    ("WLAN MSA",           0x9A700000, 0x00180000, "MEM_RES", "Reserv"),
    ("PIL NPU",            0x9A880000, 0x00080000, "MEM_RES", "Reserv"),
    ("DXE Heap Upper",     0x9A900000, 0x01300000, "SYS_MEM", "Conv"),
]
EXPECTED_GAPS = [
    (DRAM_BASE, 0x85F20000), (0x85F40000, 0x86000000),
    (0x88F00000, PILRES_BASE), (0x97600000, HEAP_BASE),
]
KNOWN_MMIO_OVERLAPS = {
    frozenset(("GPU_CC", "GPU_CPR")), frozenset(("MDSS", "DISP_CC")),
    frozenset(("IMEM Base", "IMEM Cookie Base")),
    frozenset(("QTIMER", "APSS_WDT_TMR1")),
}

DESC_RE = re.compile(
    r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
    r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')

results = []


def check(name, ok, detail):
    results.append(ok)
    print(f"ASSERT {name} {'PASS' if ok else 'FAIL'} {detail}")
    return ok


def overlap(a_base, a_size, b_base, b_size):
    return max(0, min(a_base + a_size, b_base + b_size) - max(a_base, b_base))


def parse_descriptors(text, source):
    out = []
    for lineno, line in enumerate(text.splitlines(), 1):
        m = DESC_RE.search(line)
        if m:
            name, addr, size, hob, rtype, rattr, mtype, arm = m.groups()
            out.append({
                "name": name, "base": int(addr, 16), "size": int(size, 16),
                "hob": hob, "rtype": rtype, "rattr": rattr, "mtype": mtype,
                "arm": arm, "line": lineno, "source": source,
            })
    return out


def run_patch(patch_path, cwd):
    r = subprocess.run(["patch", "--batch", "-p1", "-i", str(patch_path)],
                       cwd=str(cwd), capture_output=True, text=True, timeout=60)
    print(f"PATCH-STEP {patch_path.name} exit={r.returncode} "
          f"out={r.stdout.strip()!r} err={r.stderr.strip()!r}")
    return r.returncode == 0


def apply_seed_to_text(text):
    old = '"PIL Reserved", 0x8AB00000'
    new = '"PIL Reserved", 0x8AB01000'
    if text.count(old) != 1:
        raise RuntimeError(f"seed target found {text.count(old)}x, want 1")
    return text.replace(old, new)


def build_stack(seed):
    """Copy SRC_C into tmp stack, apply msa -> fwregions -> modem."""
    if PATCH_WIN.exists():
        touched = re.findall(r"^\+\+\+ b/(.+)$",
                             PATCH_WIN.read_text(errors="ignore"), re.M)
        print(f"STACK-NOTE windows-acpi touches {touched}; "
              f"MemoryMapLib.c touched={'MemoryMapLib.c' in ' '.join(touched)} "
              f"-> stack on this file is memmap-msa -> memmap-fwregions "
              f"-> memmap-modem")
    for p in (PATCH_MSA, PATCH_FW, PATCH_MODEM):
        if not p.exists():
            raise FileNotFoundError(f"patch missing: {p}")
    if not SRC_C.exists():
        raise FileNotFoundError(f"source MemoryMapLib.c missing: {SRC_C}")
    if STACK.exists():
        shutil.rmtree(STACK)
    dest = STACK / REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_C, dest)
    print(f"STACK-COPY {SRC_C} -> {dest} "
          f"sha256={hashlib.sha256(dest.read_bytes()).hexdigest()}")
    for p in (PATCH_MSA, PATCH_FW, PATCH_MODEM):
        if not run_patch(p, STACK):
            raise RuntimeError(f"applying {p.name} failed (see PATCH-STEP above)")
    if seed:
        dest.write_text(apply_seed_to_text(dest.read_text(errors="ignore")))
        print(f"SEED applied: PIL Reserved (modem-containing segment) base "
              f"0x{PILRES_BASE:08X} -> 0x{PILRES_BASE + 0x1000:08X} in tmp copy "
              f"(negative patch has no modem entry to shift)")
    return dest


def load(seed):
    explicit = os.environ.get("MEMMAP_C")
    for a in sys.argv[1:]:
        if not a.startswith("-"):
            explicit = a
    if explicit:
        p = Path(explicit)
        if not p.exists():
            raise FileNotFoundError(f"explicit MemoryMapLib.c missing: {p}")
        text = p.read_text(errors="ignore")
        if seed:
            text = apply_seed_to_text(text)
            print("SEED applied to explicit file text (in memory)")
        return parse_descriptors(text, str(p)), "C-FILE", \
            f"{p} sha256={hashlib.sha256(text.encode()).hexdigest()}"
    c_path = build_stack(seed)
    text = c_path.read_text(errors="ignore")
    return parse_descriptors(text, str(c_path)), "TMP-STACK", \
        f"{c_path} sha256={hashlib.sha256(text.encode()).hexdigest()}"


def coverage(descs, base, size, mtype=None):
    """Bytes of [base,base+size) covered by descs (optionally one mtype)."""
    spans = sorted((max(d["base"], base),
                    min(d["base"] + d["size"], base + size))
                   for d in descs
                   if (mtype is None or d["mtype"] == mtype)
                   and overlap(d["base"], d["size"], base, size))
    total, cur = 0, None
    for s, e in spans:
        if cur is None or s > cur:
            total += e - s
            cur = e
        elif e > cur:
            total += e - cur
            cur = e
    return total


def main():
    seed = ("--seed" in sys.argv[1:]) or os.environ.get("MEMMAP_MODEM_SEED") == "1"
    try:
        descs, mode, detail = load(seed)
    except Exception as e:
        print(f"BUILD/PARSE-FAIL {e}")
        return 2
    if not descs:
        print("PARSE-FAIL no descriptors parsed")
        return 2
    print(f"MODE {mode} seed={seed} {detail}")
    print(f"DESCRIPTORS parsed={len(descs)}")

    srt = sorted(descs, key=lambda d: (d["base"], d["size"]))
    print("SORTED-TABLE (base order)")
    for d in srt:
        print(f"SORTED line={d['line']:3d} 0x{d['base']:08X}+0x{d['size']:07X}.."
              f"0x{d['base'] + d['size']:08X} {d['rtype']:8s} {d['mtype']:7s} "
              f"{d['hob']:6s} {d['name']}")

    check("descriptor-count", len(descs) == 75 and len(descs) <= MAX_DESCRIPTORS,
          f"count={len(descs)} want 75 (71 stock +2 msa +2 fwregions +0 modem) "
          f"limit={MAX_DESCRIPTORS} (MemoryMapLib.h:11)")

    # --- DRAM entries (>= DRAM_BASE), sorted traversal: no overlaps
    dram = [d for d in srt if d["base"] >= DRAM_BASE]
    dram_ov, max_end, max_name = [], None, None
    for d in dram:
        if max_end is not None and d["base"] < max_end:
            dram_ov.append(f"{max_name} ..0x{max_end:08X} overlaps {d['name']} "
                           f"@0x{d['base']:08X}")
        if max_end is None or d["base"] + d["size"] > max_end:
            max_end, max_name = d["base"] + d["size"], d["name"]
    check("dram-entries-sorted-no-overlap", not dram_ov,
          f"dram_entries={len(dram)} overlaps={dram_ov or 'none'}")

    # --- whole-table overlaps: exactly the 4 known stock MMIO pairs
    pairs = set()
    pair_detail = []
    for i, a in enumerate(descs):
        for b in descs[i + 1:]:
            ov = overlap(a["base"], a["size"], b["base"], b["size"])
            if ov:
                pairs.add(frozenset((a["name"], b["name"])))
                pair_detail.append(f"{a['name']} x {b['name']} 0x{ov:X}")
    check("whole-table-overlaps-exactly-known-stock-mmio",
          pairs == KNOWN_MMIO_OVERLAPS,
          f"pairs={sorted(pair_detail)} want={sorted(' x '.join(sorted(p)) for p in KNOWN_MMIO_OVERLAPS)}")

    # --- modem hard gate: fully Reserv-covered, zero Conv, inside PIL Reserved
    reserv_cov = coverage(descs, MODEM_BASE, MODEM_SIZE, "Reserv")
    conv_cov = coverage(descs, MODEM_BASE, MODEM_SIZE, "Conv")
    containing = [d for d in descs if d["base"] <= MODEM_BASE
                  and d["base"] + d["size"] >= MODEM_END]
    check("modem-fully-reserv-covered", reserv_cov == MODEM_SIZE and conv_cov == 0,
          f"modem 0x{MODEM_BASE:08X}+0x{MODEM_SIZE:08X}..0x{MODEM_END:08X} "
          f"reserv_cov=0x{reserv_cov:X} conv_cov=0x{conv_cov:X}")
    check("modem-inside-exact-pil-reserved",
          len(containing) == 1 and containing[0]["name"] == "PIL Reserved"
          and containing[0]["base"] == PILRES_BASE
          and containing[0]["size"] == PILRES_SIZE
          and containing[0]["mtype"] == "Reserv"
          and containing[0]["rtype"] == "MEM_RES"
          and containing[0]["hob"] == "AddMem",
          f"containing={[(d['name'], hex(d['base']), hex(d['size']), d['mtype'], d['rtype'], d['line']) for d in containing]} "
          f"want PIL Reserved 0x{PILRES_BASE:08X}+0x{PILRES_SIZE:08X} Reserv/MEM_RES/AddMem")

    # --- neighbors of the modem range in the sorted table
    below = [d for d in srt if d["base"] + d["size"] <= MODEM_BASE]
    above = [d for d in srt if d["base"] >= MODEM_END]
    pilres = [d for d in descs if d["name"] == "PIL Reserved"]
    print(f"NEIGHBOR below-modem-range {[(d['name'], hex(d['base']), hex(d['size'])) for d in below[-1:]]} "
          f"(containing segment starts 0x8AB00000, file line "
          f"{pilres[0]['line'] if pilres else '?'})")
    print(f"NEIGHBOR above-modem-range {[(d['name'], hex(d['base']), hex(d['size'])) for d in above[:1]]} "
          f"(modem end 0x{MODEM_END:08X} still inside PIL Reserved ..0x97600000)")

    # --- loser variant coverage (printed + asserted informationally)
    loser_reserv = coverage(descs, LOSER_BASE, LOSER_SIZE, "Reserv")
    loser_conv = coverage(descs, LOSER_BASE, LOSER_SIZE, "Conv")
    print(f"LOSERROW modem base-map 0x{LOSER_BASE:08X}+0x{LOSER_SIZE:08X}.."
          f"0x{LOSER_BASE + LOSER_SIZE:08X} reserv_cov=0x{loser_reserv:X} "
          f"conv_cov=0x{loser_conv:X} (sdmmagpie.dtsi:532-536; PIL-AUDIT.md loser)")
    check("loser-variant-also-reserv-covered", loser_reserv == LOSER_SIZE and loser_conv == 0,
          f"loser inside PIL Reserved too: reserv=0x{loser_reserv:X} conv=0x{loser_conv:X}")

    # --- heap 5-segment partition intact (AB)
    heap_segs = sorted(
        [d for d in descs if overlap(d["base"], d["size"], HEAP_BASE, HEAP_SIZE)],
        key=lambda d: d["base"])
    got = [(d["name"], d["base"], d["size"], d["rtype"], d["mtype"]) for d in heap_segs]
    check("heap-5segment-partition-intact", got == HEAP_SEGS,
          f"got={[(n, hex(b), hex(s), rt, mt) for n, b, s, rt, mt in got]}")

    # --- FD / display untouched, no overlap with modem or heap segs
    def exact(name, base, size, mtype=None):
        got_d = [d for d in descs if d["name"] == name]
        ok = (len(got_d) == 1 and got_d[0]["base"] == base
              and got_d[0]["size"] == size
              and (mtype is None or got_d[0]["mtype"] == mtype))
        return ok, got_d

    ok_fd, got_fd = exact("UEFI FD", FD_BASE, FD_SIZE, "BsData")
    check("fd-descriptor-unchanged", ok_fd,
          f"want 0x{FD_BASE:08X}+0x{FD_SIZE:08X} BsData got={[(d['name'], hex(d['base']), hex(d['size']), d['mtype']) for d in got_fd]}")
    ok_disp, got_disp = exact("Display Reserved", DISP_BASE, DISP_SIZE, "Reserv")
    check("display-descriptor-unchanged", ok_disp,
          f"want 0x{DISP_BASE:08X}+0x{DISP_SIZE:08X} Reserv got={[(d['name'], hex(d['base']), hex(d['size']), d['mtype']) for d in got_disp]}")
    fd_disp_ov = sum(overlap(d["base"], d["size"], MODEM_BASE, MODEM_SIZE)
                     for d in descs if d["name"] in ("UEFI FD", "Display Reserved"))
    heap_ov = sum(overlap(d["base"], d["size"], MODEM_BASE, MODEM_SIZE) for d in heap_segs)
    check("fd-display-no-modem-overlap", fd_disp_ov == 0 and heap_ov == 0,
          f"fd_disp_modem_overlap=0x{fd_disp_ov:X} heap_modem_overlap=0x{heap_ov:X}")
    ok_pil, got_pil = exact("PIL Reserved", PILRES_BASE, PILRES_SIZE, "Reserv")
    check("pil-reserved-descriptor-unchanged", ok_pil,
          f"want 0x{PILRES_BASE:08X}+0x{PILRES_SIZE:08X} Reserv got={[(d['name'], hex(d['base']), hex(d['size']), d['mtype'], d['rtype']) for d in got_pil]}")

    # --- DRAM-base..heap gaps, explicitly listed and exact
    gaps, cur = [], DRAM_BASE
    for d in dram:
        if d["base"] + d["size"] <= cur:
            continue
        if d["base"] > cur:
            gaps.append((cur, min(d["base"], HEAP_BASE)))
        cur = max(cur, d["base"] + d["size"])
        if cur >= HEAP_BASE:
            break
    check("dram-to-heap-gaps-exact", gaps == EXPECTED_GAPS and cur >= HEAP_BASE,
          f"gaps={[(hex(a), hex(b)) for a, b in gaps]} "
          f"want={[(hex(a), hex(b)) for a, b in EXPECTED_GAPS]} "
          f"(unlisted = no HOB, stays out of DXE; MemoryMapLib.c:8-15)")

    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'} mode={mode} seed={seed} "
          f"asserts={len(results)} failed={results.count(False)} "
          f"descriptors={len(descs)} heap_segments={len(heap_segs)}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
