#!/usr/bin/env python3
"""Windows FD memory-map firmware-region heap split harness (lane AB).

Mechanism (acpi/MEMMAP-AUDIT.md): DXE Heap 0x97700000+0x4500000 Conv is the
runtime C table entry gMemoryDescriptor[] in
Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:48 (stock).
patches/a71pkg-memmap-msa.patch splits WLAN MSA out; this lane's
patches/a71pkg-memmap-fwregions.patch stacks after it and splits the
verified firmware regions ADSP (full), CDSP (heap tail only), NPU (full):

  0x97700000+0x00800000 Reserv  PIL CDSP Heap Tail (CDSP heap intersection)
  0x97F00000+0x02800000 Reserv  PIL ADSP
  0x9A700000+0x00180000 Reserv  WLAN MSA (still present, from msa patch)
  0x9A880000+0x00080000 Reserv  PIL NPU
  0x9A900000+0x01300000 Conv    DXE Heap Upper (tail)

Default mode builds a temp stack under tmp/phase-memmapfw/harness-stack/:
copies MemoryMapLib.c from the source tree, applies the msa patch then the
fwregions patch via subprocess `patch -p1`, parses the patched C. The
windows-acpi patch touches a71.dsc/a71.fdf/AcpiTables.inf only (checked
below), so on this file the stack is msa -> fwregions.
Explicit file: arg path or MEMMAP_C env -> parse that file, skip build.
Seed: --seed or MEMMAP_FW_SEED=1 -> after patching, shift PIL ADSP base
+0x1000 in the tmp copy; partition/coverage asserts must FAIL.

Hard asserts (exit 1): heap segments partition 0x97700000+0x4500000 exactly
(no gap/overlap, fully inside heap); every verified firmware region's heap
intersection is exactly Reserv/MEM_RES/AddMem covered with zero Conv
overlap; no heap segment overlaps FD 0x9FC00000+0x300000 or Display Reserve
0x9C000000+0x1800000; WLAN MSA segment still present; FD/display/PIL
Reserved descriptors unchanged; descriptor count <= 128.
Printed-only: modem variants (pending PIL lane) and IPA/GPU small regions
inside the remaining Conv tail (OPEN, out of this lane's scope).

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
PATCH_WIN = ROOT / "patches" / "a71pkg-windows-acpi.patch"
SRC_C = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
STACK = ROOT / "tmp" / "phase-memmapfw" / "harness-stack"

HEAP_BASE, HEAP_SIZE = 0x97700000, 0x04500000
HEAP_END = HEAP_BASE + HEAP_SIZE
FD_BASE, FD_SIZE = 0x9FC00000, 0x00300000
DISP_BASE, DISP_SIZE = 0x9C000000, 0x01800000
PILRES_BASE, PILRES_SIZE = 0x8AB00000, 0x0CB00000
MAX_DESCRIPTORS = 128  # MemoryMapLib.h:11

# Verified firmware regions (runtime DT; see acpi/MEMMAP-FW-AUDIT.md).
# (name, base, size, source) -- heap intersection is computed, not assumed.
VERIFIED = [
    ("PIL CDSP (runtime)", 0x96100000, 0x01E00000,
     "sm7150.dtsi:371-374; overlay frag@56 r07:4151-4157; uefipil.cfg:71-72"),
    ("PIL ADSP (runtime)", 0x97F00000, 0x02800000,
     "sm7150.dtsi:304-307; overlay frag@57 r07:4159-4165; uefipil.cfg:61-62"),
    ("WLAN MSA",           0x9A700000, 0x00180000,
     "sm7150.dtsi:309-312; overlay frag@58 r07:4167-4173 (msa patch)"),
    ("PIL NPU (runtime)",  0x9A880000, 0x00080000,
     "sm7150.dtsi:314-317; overlay frag@59 r07:4175-4181; stock npu sdmmagpie.dtsi:2702-2710"),
]
MSA_BASE, MSA_SIZE = 0x9A700000, 0x00180000
ADSP_BASE = 0x97F00000

# Printed-only rows: pending / out-of-scope (never affect exit).
PENDING = [
    ("modem runtime (pending PIL lane)", 0x8D000000, 0x08C00000,
     "sm7150.dtsi:376-379; uefipil.cfg:81-82; overlay frag@54 r07:4135-4141"),
    ("modem stock-base (pending PIL lane)", 0x8B000000, 0x08400000,
     "sdmmagpie.dtsi:532-536 (pre-overlay, conflict preserved)"),
    ("pil_ipa_fw (OPEN, in Conv tail)", 0x9A900000, 0x00010000,
     "sm7150.dtsi:319-322; overlay frag@60 r07:4183-4189"),
    ("pil_ipa_gsi (OPEN, in Conv tail)", 0x9A910000, 0x00005000,
     "sm7150.dtsi:324-327; overlay frag@61 r07:4191-4197"),
    ("pil_gpu (OPEN, in Conv tail)", 0x9A915000, 0x00002000,
     "sm7150.dtsi:329-332; overlay frag@62 r07:4199-4205"),
]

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


def build_stack(seed):
    """Copy SRC_C into tmp stack, apply msa then fwregions. Return C path."""
    if PATCH_WIN.exists():
        touched = re.findall(r"^\+\+\+ b/(.+)$", PATCH_WIN.read_text(errors="ignore"), re.M)
        print(f"STACK-NOTE windows-acpi touches {touched}; "
              f"MemoryMapLib.c touched={'MemoryMapLib.c' in ' '.join(touched)} "
              f"-> stack on this file is memmap-msa -> memmap-fwregions")
    if not SRC_C.exists():
        raise FileNotFoundError(f"source MemoryMapLib.c missing: {SRC_C}")
    for p in (PATCH_MSA, PATCH_FW):
        if not p.exists():
            raise FileNotFoundError(f"patch missing: {p}")
    if STACK.exists():
        shutil.rmtree(STACK)
    dest = STACK / REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_C, dest)
    print(f"STACK-COPY {SRC_C} -> {dest} sha256={hashlib.sha256(dest.read_bytes()).hexdigest()}")
    if not run_patch(PATCH_MSA, STACK):
        raise RuntimeError(f"applying {PATCH_MSA.name} failed (see PATCH-STEP above)")
    if not run_patch(PATCH_FW, STACK):
        raise RuntimeError(f"applying {PATCH_FW.name} failed (see PATCH-STEP above)")
    if seed:
        text = dest.read_text(errors="ignore")
        old = '"PIL ADSP", 0x97F00000'
        new = '"PIL ADSP", 0x97F01000'
        if text.count(old) != 1:
            raise RuntimeError(f"seed target found {text.count(old)}x, want 1")
        dest.write_text(text.replace(old, new))
        print(f"SEED applied: PIL ADSP base 0x{ADSP_BASE:08X} -> 0x{ADSP_BASE + 0x1000:08X} in tmp copy")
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
            old, new = '"PIL ADSP", 0x97F00000', '"PIL ADSP", 0x97F01000'
            if text.count(old) != 1:
                raise RuntimeError(f"seed target found {text.count(old)}x, want 1")
            text = text.replace(old, new)
            print("SEED applied to explicit file text (in memory)")
        return parse_descriptors(text, str(p)), "C-FILE", \
            f"{p} sha256={hashlib.sha256(text.encode()).hexdigest()}"
    c_path = build_stack(seed)
    text = c_path.read_text(errors="ignore")
    return parse_descriptors(text, str(c_path)), "TMP-STACK", \
        f"{c_path} sha256={hashlib.sha256(text.encode()).hexdigest()}"


def main():
    seed = ("--seed" in sys.argv[1:]) or os.environ.get("MEMMAP_FW_SEED") == "1" \
        or os.environ.get("SEED_ADSP") == "1"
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
    for d in descs:
        if overlap(d["base"], d["size"], HEAP_BASE, HEAP_SIZE) or d["name"] in (
                "UEFI FD", "Display Reserved", "PIL Reserved"):
            print(f"DESC {d['name']!r} 0x{d['base']:08X}+0x{d['size']:08X}.."
                  f"0x{d['base'] + d['size']:08X} hob={d['hob']} rtype={d['rtype']}"
                  f" mtype={d['mtype']} line={d['line']}")

    check("descriptor-count<=128", len(descs) <= MAX_DESCRIPTORS,
          f"count={len(descs)} limit={MAX_DESCRIPTORS} (MemoryMapLib.h:11)")

    # --- heap partition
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
        for d in heap_segs:
            if d["base"] < HEAP_BASE or d["base"] + d["size"] > HEAP_END:
                part_ok = False
                why.append(f"{d['name']} extends outside heap")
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
    check("heap-segment-count", len(heap_segs) == 5,
          f"count={len(heap_segs)} want 5 (CDSP-tail, ADSP, MSA, NPU, ConvUpper)")

    conv_segs = [(d["base"], d["size"]) for d in heap_segs if d["mtype"] == "Conv"]
    reserv_segs = [(d["base"], d["size"]) for d in heap_segs if d["mtype"] == "Reserv"]

    # --- every verified region: heap intersection Reserv-covered, no Conv
    for name, base, size, src in VERIFIED:
        ibase = max(base, HEAP_BASE)
        iend = min(base + size, HEAP_END)
        isize = max(0, iend - ibase)
        exact = [d for d in heap_segs if d["base"] == ibase and d["size"] == isize
                 and d["mtype"] == "Reserv" and d["rtype"] == "MEM_RES"
                 and d["hob"] == "AddMem"]
        conv_ov = sum(overlap(ibase, isize, b, s) for b, s in conv_segs)
        reserv_ov = sum(overlap(ibase, isize, b, s) for b, s in reserv_segs)
        tag = re.sub(r"[^A-Z0-9]+", "-", name.upper()).strip("-")
        check(f"{tag}-heap-intersection-reserv-covered",
              len(exact) == 1 and conv_ov == 0 and reserv_ov == isize and isize > 0,
              f"region 0x{base:08X}+0x{size:08X} intersection 0x{ibase:08X}+0x{isize:08X} "
              f"exact_reserv={[(d['name'], d['mtype'], d['rtype']) for d in exact]} "
              f"conv_overlap=0x{conv_ov:X} reserv_overlap=0x{reserv_ov:X} src={src}")

    # --- MSA still present (explicit, from msa patch)
    msa = [d for d in descs if d["name"] == "WLAN MSA" and d["base"] == MSA_BASE
           and d["size"] == MSA_SIZE and d["mtype"] == "Reserv"
           and d["rtype"] == "MEM_RES" and d["hob"] == "AddMem"]
    check("msa-segment-still-present", len(msa) == 1,
          f"found={[(d['name'], hex(d['base']), hex(d['size']), d['mtype']) for d in msa]}")

    # --- no heap segment overlaps FD / display reserve
    fd_ov = sum(overlap(d["base"], d["size"], FD_BASE, FD_SIZE) for d in heap_segs)
    disp_ov = sum(overlap(d["base"], d["size"], DISP_BASE, DISP_SIZE) for d in heap_segs)
    check("no-heap-segment-overlaps-fd-display", fd_ov == 0 and disp_ov == 0,
          f"fd_overlap=0x{fd_ov:X} display_overlap=0x{disp_ov:X} "
          f"FD 0x{FD_BASE:08X}+0x{FD_SIZE:X} DISP 0x{DISP_BASE:08X}+0x{DISP_SIZE:X}")

    # --- FD / display / PIL Reserved descriptors unchanged
    def exact(name, base, size, mtype=None):
        got = [d for d in descs if d["name"] == name]
        ok = (len(got) == 1 and got[0]["base"] == base and got[0]["size"] == size
              and (mtype is None or got[0]["mtype"] == mtype))
        return ok, got

    ok_fd, got_fd = exact("UEFI FD", FD_BASE, FD_SIZE, "BsData")
    check("fd-descriptor-unchanged", ok_fd,
          f"want 0x{FD_BASE:08X}+0x{FD_SIZE:08X} BsData got={[(d['name'], hex(d['base']), hex(d['size'])) for d in got_fd]}")
    ok_disp, got_disp = exact("Display Reserved", DISP_BASE, DISP_SIZE, "Reserv")
    check("display-descriptor-unchanged", ok_disp,
          f"want 0x{DISP_BASE:08X}+0x{DISP_SIZE:08X} Reserv got={[(d['name'], hex(d['base']), hex(d['size'])) for d in got_disp]}")
    ok_pil, got_pil = exact("PIL Reserved", PILRES_BASE, PILRES_SIZE, "Reserv")
    check("pil-reserved-descriptor-unchanged", ok_pil,
          f"want 0x{PILRES_BASE:08X}+0x{PILRES_SIZE:08X} Reserv got={[(d['name'], hex(d['base']), hex(d['size'])) for d in got_pil]}")

    # --- printed-only pending rows
    print("PENDINGROW (printed-only, conflict/scope preserved)")
    for name, base, size, src in PENDING:
        ov_heap = overlap(base, size, HEAP_BASE, HEAP_SIZE)
        ov_conv = sum(overlap(base, size, b, s) for b, s in conv_segs)
        cls = "OPEN-inside-conv-tail" if ov_conv else "outside-heap-ok"
        print(f"PENDINGROW {name} 0x{base:08X}+0x{size:08X}..0x{base+size:08X} "
              f"heap=0x{ov_heap:08X} conv=0x{ov_conv:08X} class={cls} src={src}")

    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'} mode={mode} seed={seed} "
          f"asserts={len(results)} failed={results.count(False)} heap_segments={len(heap_segs)}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
