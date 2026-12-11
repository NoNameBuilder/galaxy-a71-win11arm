#!/usr/bin/env python3
"""Windows FD memory-map MSA split harness (lane X). Stdlib only.

Mechanism (traced, AUDIT acpi/MEMMAP-AUDIT.md): heap range is NOT a PCD.
It is the runtime C table gMemoryDescriptor[] in
Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:48
{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, ...}
(picked up via a71.dsc:123 MemoryMapLib|...; descriptor struct/limits in
SiliciumPkg/Include/Library/MemoryMapLib.h:11,42-51,59,62,71,85,92).
Patch patches/a71pkg-memmap-msa.patch splits that one entry 3-way
following the same-file Payload split precedent (MemoryMapLib.c:37-43):
  0x97700000+0x03000000 Conv
  0x9A700000+0x00180000 Reserv/MEM_RES   <- WLAN MSA (QWLN-AUDIT.md:147-152)
  0x9A880000+0x01380000 Conv

Modes:
  explicit path/env MEMMAP_C  -> parse that MemoryMapLib.c
  auto (default)              -> first existing candidate C file; if none
                                 carries the split, fall back to parsing
                                 patches/a71pkg-memmap-msa.patch (+/context
                                 descriptor lines) so the harness still runs
                                 after tmp cleanup.

Hard asserts (exit 1): exact partition of 0x97700000+0x4500000 with no
gap/overlap; MSA subrange exactly Reserv/MEM_RES/AddMem and no Conv
descriptor overlapping it; FD + Display Reserved descriptors unchanged
and outside heap; PIL Reserved unchanged; descriptor count <= 128;
no primary firmware row classified overlap-FD-display-BAD; MSA row not
inside Conventional memory.
Printed-only (exit unaffected): other rows still inside a Conventional
heap segment are labelled inside-heap-split-needed = OPEN splits that a
future DSP/NPU lane must carve before enabling those subsystems (this
patch implements only the QWLN-traced MSA split; see MEMMAP-AUDIT.md).
Stock-base variant rows are likewise printed-only (conflict preserved).

Exit: 0 PASS, 1 FAIL, 2 PARSE-FAIL.
"""
import hashlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATCH = ROOT / "patches" / "a71pkg-memmap-msa.patch"
SRC_C = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
CANDIDATES = [
    ROOT / "tmp/phase-memmap/verify/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c",
    ROOT / "tmp/phase-memmap/pristine/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c",
    ROOT / "tmp/fdbuild/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c",
    SRC_C,
]

HEAP_BASE, HEAP_SIZE = 0x97700000, 0x04500000
HEAP_END = HEAP_BASE + HEAP_SIZE
MSA_BASE, MSA_SIZE = 0x9A700000, 0x00180000
FD_BASE, FD_SIZE = 0x9FC00000, 0x00300000
DISP_BASE, DISP_SIZE = 0x9C000000, 0x01800000
PILRES_BASE, PILRES_SIZE = 0x8AB00000, 0x0CB00000
MAX_DESCRIPTORS = 128  # MemoryMapLib.h:11

# Primary firmware-region table: (name, base, size, source).
# Runtime/hakios-cfg values (INVENTORY.md:77-80); stock-base variants are
# a separate printed-only table below (conflict preserved, PIL lane open).
FW_ROWS = [
    ("PIL modem (hakios cfg)",      0x8D000000, 0x08C00000, "uefipil.cfg:81-82; INVENTORY.md:78"),
    ("PIL video (DT)",              0x95C00000, 0x00500000, "sm7150.dtsi:299-302 via QWLN-AUDIT.md:91"),
    ("PIL CDSP (hakios cfg)",       0x96100000, 0x01E00000, "uefipil.cfg:71-72; INVENTORY.md:79"),
    ("PIL ADSP (hakios cfg)",       0x97F00000, 0x02800000, "uefipil.cfg:61-62; INVENTORY.md:78"),
    ("WLAN MSA",                    MSA_BASE,   MSA_SIZE,   "sm7150.dtsi:309-312; overlay frag@58 QWLN-AUDIT.md:94"),
    ("NPU (DT reserved)",           0x9A880000, 0x00080000, "sm7150.dtsi:314-317 via QWLN-AUDIT.md:95"),
    ("modem_shared (overlay)",      0xBA000000, 0x06000000, "overlay frag@50 via QWLN-AUDIT.md:101"),
    ("WLAN MMIO1 membase",          0x18800000, 0x00800000, "sm7150.dtsi:2306 via QWLN-AUDIT.md:21"),
    ("WLAN MMIO2 sisters-only",     0x0C250000, 0x00000010, "QWLN-AUDIT.md:22,154-166 (0 DT hits on A71)"),
]
# Reference ranges (classified REF, never BAD against themselves).
REF_ROWS = [
    ("Display Reserved (FW ref)", DISP_BASE, DISP_SIZE, "MemoryMapLib.c:50"),
    ("UEFI FD (FW ref)",          FD_BASE,   FD_SIZE,   "MemoryMapLib.c:53"),
]
# Stock pre-overlay variants (sdmmagpie.dtsi); printed only.
STOCK_ROWS = [
    ("stock PIL modem", 0x8B000000, 0x08400000, "sdmmagpie.dtsi:532-536"),
    ("stock PIL video", 0x93400000, 0x00500000, "sdmmagpie.dtsi:538-542"),
    ("stock PIL CDSP",  0x93900000, 0x01E00000, "sdmmagpie.dtsi:544-548"),
    ("stock PIL ADSP",  0x95700000, 0x01E00000, "sdmmagpie.dtsi:550-554"),
    ("stock WLAN MSA",  0x97500000, 0x00180000, "sdmmagpie.dtsi:556-560"),
    ("stock NPU",       0x97680000, 0x00080000, "sdmmagpie.dtsi:562-566"),
]

DESC_RE = re.compile(
    r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
    r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')

results = []


def check(name, ok, detail):
    results.append(ok)
    print(f"ASSERT {name} {'PASS' if ok else 'FAIL'} {detail}")
    return ok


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


def load():
    """Return (descriptors, mode_label, detail) or raise on parse fail."""
    explicit = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MEMMAP_C")
    if explicit:
        p = Path(explicit)
        if not p.exists():
            raise FileNotFoundError(f"explicit MemoryMapLib.c missing: {p}")
        text = p.read_text(errors="ignore")
        return parse_descriptors(text, str(p)), "C-FILE", \
            f"{p} sha256={hashlib.sha256(text.encode()).hexdigest()}"
    for cand in CANDIDATES:
        if cand.exists():
            text = cand.read_text(errors="ignore")
            descs = parse_descriptors(text, str(cand))
            if any(d["name"] == "WLAN MSA" for d in descs):
                return descs, "C-FILE", \
                    f"{cand} sha256={hashlib.sha256(text.encode()).hexdigest()}"
            print(f"NOTE candidate without split, skipping: {cand}")
    if PATCH.exists():
        text = PATCH.read_text(errors="ignore")
        descs = []
        for line in text.splitlines():
            if line[:1] in "+ " and not line.startswith("+++"):
                body = line[1:]
                m = DESC_RE.search(body)
                if m:
                    name, addr, size, hob, rtype, rattr, mtype, arm = m.groups()
                    descs.append({
                        "name": name, "base": int(addr, 16), "size": int(size, 16),
                        "hob": hob, "rtype": rtype, "rattr": rattr, "mtype": mtype,
                        "arm": arm, "line": 0, "source": f"patch:{line[:1]}",
                    })
        if descs:
            return descs, "PATCH-FALLBACK", \
                f"{PATCH} sha256={hashlib.sha256(text.encode()).hexdigest()} fd_touched={'0x9FC00000' in text}"
    raise FileNotFoundError("no MemoryMapLib.c candidate and no usable patch")


def overlap(a_base, a_size, b_base, b_size):
    return max(0, min(a_base + a_size, b_base + b_size) - max(a_base, b_base))


def classify(name, base, size, conv_segs, is_msa):
    ov_heap = overlap(base, size, HEAP_BASE, HEAP_SIZE)
    ov_conv = sum(overlap(base, size, b, s) for b, s in conv_segs)
    ov_fd = overlap(base, size, FD_BASE, FD_SIZE)
    ov_disp = overlap(base, size, DISP_BASE, DISP_SIZE)
    if ov_fd or ov_disp:
        cls = "overlap-FD-display-BAD"
    elif ov_conv:
        cls = "inside-heap-split-needed"
    elif is_msa and ov_heap:
        cls = "outside-ok"  # inside Reserv split, not Conventional
    else:
        cls = "outside-ok"
    return cls, ov_heap, ov_conv, ov_fd + ov_disp


def main():
    try:
        descs, mode, detail = load()
    except Exception as e:
        print(f"PARSE-FAIL {e}")
        return 2
    if not descs:
        print("PARSE-FAIL no descriptors parsed")
        return 2
    print(f"MODE {mode} {detail}")
    print(f"DESCRIPTORS parsed={len(descs)}")
    for d in descs:
        if HEAP_BASE <= d["base"] < HEAP_END or d["name"] in (
                "WLAN MSA", "UEFI FD", "Display Reserved", "PIL Reserved"):
            print(f"DESC {d['name']!r} 0x{d['base']:08X}+0x{d['size']:08X}.."
                  f"0x{d['base'] + d['size']:08X} hob={d['hob']} rtype={d['rtype']} "
                  f"mtype={d['mtype']} line={d['line']}")

    check("descriptor-count<=128", len(descs) <= MAX_DESCRIPTORS,
          f"count={len(descs)} limit={MAX_DESCRIPTORS} (MemoryMapLib.h:11)")

    # --- heap partition: descriptors overlapping the original heap range
    heap_segs = sorted(
        [d for d in descs if overlap(d["base"], d["size"], HEAP_BASE, HEAP_SIZE)],
        key=lambda d: d["base"])
    part_ok, why = True, []
    if not heap_segs:
        part_ok, why = False, ["no descriptors overlap heap"]
    else:
        if heap_segs[0]["base"] != HEAP_BASE:
            part_ok = False
            why.append(f"first base 0x{heap_segs[0]['base']:08X} != 0x{HEAP_BASE:08X}")
        if heap_segs[-1]["base"] + heap_segs[-1]["size"] != HEAP_END:
            part_ok = False
            why.append(f"last end 0x{heap_segs[-1]['base'] + heap_segs[-1]['size']:08X} != 0x{HEAP_END:08X}")
        total = 0
        for prev, cur in zip(heap_segs, heap_segs[1:]):
            pend = prev["base"] + prev["size"]
            if cur["base"] > pend:
                part_ok = False
                why.append(f"gap 0x{pend:08X}..0x{cur['base']:08X} ({prev['name']} -> {cur['name']})")
            elif cur["base"] < pend:
                part_ok = False
                why.append(f"overlap at 0x{cur['base']:08X} ({prev['name']} -> {cur['name']})")
        total = sum(overlap(d["base"], d["size"], HEAP_BASE, HEAP_SIZE) for d in heap_segs)
        if total != HEAP_SIZE:
            part_ok = False
            why.append(f"covered 0x{total:08X} != heap 0x{HEAP_SIZE:08X}")
    seg_str = " ".join(f"{d['name']}[0x{d['base']:08X}+0x{d['size']:08X} {d['mtype']}]"
                       for d in heap_segs)
    check("heap-partition-exact", part_ok,
          ("; ".join(why) if why else "contiguous cover") + f" :: {seg_str}")

    # --- MSA subrange
    msa = [d for d in descs if d["base"] == MSA_BASE and d["size"] == MSA_SIZE]
    msa_ok = (len(msa) == 1 and msa[0]["mtype"] == "Reserv"
              and msa[0]["rtype"] == "MEM_RES" and msa[0]["hob"] == "AddMem")
    check("msa-reserv-split", msa_ok,
          (f"found={[(d['name'], d['mtype'], d['rtype'], d['hob']) for d in msa]} "
           f"want exactly 0x{MSA_BASE:08X}+0x{MSA_SIZE:08X} Reserv/MEM_RES/AddMem"))
    conv_segs = [(d["base"], d["size"]) for d in heap_segs if d["mtype"] == "Conv"]
    conv_on_msa = sum(overlap(MSA_BASE, MSA_SIZE, b, s) for b, s in conv_segs)
    check("msa-not-in-conventional", conv_on_msa == 0,
          f"conv overlap on MSA = 0x{conv_on_msa:X}")

    # --- FD / display / PIL Reserved untouched
    def exact(name, base, size, mtype=None):
        got = [d for d in descs if d["name"] == name]
        ok = (len(got) == 1 and got[0]["base"] == base and got[0]["size"] == size
              and (mtype is None or got[0]["mtype"] == mtype))
        return ok, got

    ok_fd, got_fd = exact("UEFI FD", FD_BASE, FD_SIZE, "BsData")
    if mode == "PATCH-FALLBACK" and not got_fd:
        patch_text = PATCH.read_text(errors="ignore")
        ok_fd = "9FC00000" not in patch_text and "+" not in "".join(
            l for l in patch_text.splitlines() if "UEFI FD" in l)
        print(f"NOTE patch-mode FD: not in patch hunks -> untouched by construction patch_ok={ok_fd}")
    check("fd-untouched-outside-heap", ok_fd and overlap(FD_BASE, FD_SIZE, HEAP_BASE, HEAP_SIZE) == 0,
          f"want 0x{FD_BASE:08X}+0x{FD_SIZE:08X} BsData got={[(d['name'], hex(d['base']), hex(d['size'])) for d in got_fd]}")
    ok_disp, got_disp = exact("Display Reserved", DISP_BASE, DISP_SIZE, "Reserv")
    check("display-untouched-outside-heap", ok_disp and overlap(DISP_BASE, DISP_SIZE, HEAP_BASE, HEAP_SIZE) == 0,
          f"want 0x{DISP_BASE:08X}+0x{DISP_SIZE:08X} Reserv got={[(d['name'], hex(d['base']), hex(d['size'])) for d in got_disp]}")
    ok_pil, got_pil = exact("PIL Reserved", PILRES_BASE, PILRES_SIZE, "Reserv")
    check("pil-reserved-unchanged", ok_pil,
          f"want 0x{PILRES_BASE:08X}+0x{PILRES_SIZE:08X} Reserv got={[(d['name'], hex(d['base']), hex(d['size'])) for d in got_pil]}")

    # --- firmware-region classification table
    print("FWROW name base+size..end heap_overlap conv_overlap fddisp_overlap class source")
    bad = split_open = 0
    msa_cls = None
    for name, base, size, src in FW_ROWS:
        is_msa = (base == MSA_BASE and size == MSA_SIZE)
        cls, ov_heap, ov_conv, ov_fdd = classify(name, base, size, conv_segs, is_msa)
        if cls == "overlap-FD-display-BAD":
            bad += 1
        if cls == "inside-heap-split-needed":
            split_open += 1
        if is_msa:
            msa_cls = cls
        extra = " (exact Reserv split)" if is_msa and cls == "outside-ok" else ""
        print(f"FWROW {name} 0x{base:08X}+0x{size:08X}..0x{base+size:08X} "
              f"heap=0x{ov_heap:08X} conv=0x{ov_conv:08X} fddisp=0x{ov_fdd:08X} "
              f"class={cls}{extra} src={src}")
    for name, base, size, src in REF_ROWS:
        print(f"FWROW {name} 0x{base:08X}+0x{size:08X}..0x{base+size:08X} class=REF src={src}")
    print(f"FW-SUMMARY inside-heap-split-needed={split_open} (OPEN, printed-only) "
          f"overlap-FD-display-BAD={bad} msa_class={msa_cls}")
    print("STOCKROW (pre-overlay variants, printed-only, conflict preserved)")
    for name, base, size, src in STOCK_ROWS:
        cls, ov_heap, ov_conv, ov_fdd = classify(name, base, size, conv_segs, False)
        print(f"STOCKROW {name} 0x{base:08X}+0x{size:08X}..0x{base+size:08X} "
              f"heap=0x{ov_heap:08X} conv=0x{ov_conv:08X} fddisp=0x{ov_fdd:08X} class={cls} src={src}")

    check("no-firmware-row-overlaps-fd-display", bad == 0, f"BAD count={bad}")
    check("msa-row-classified-outside-ok", msa_cls == "outside-ok",
          f"msa_class={msa_cls} (Reserv split, not Conventional)")

    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'} mode={mode} asserts={len(results)} "
          f"failed={results.count(False)} split_open_remaining={split_open}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
