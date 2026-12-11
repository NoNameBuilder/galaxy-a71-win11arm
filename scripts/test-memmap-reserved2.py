#!/usr/bin/env python3
"""gMemoryDescriptor vs DT reserved-memory audit harness 2 (lane AZ).

Extends lane AH harness (scripts/test-memmap-reserved.py, unchanged)
by one stack step. Rebuilds, from sources only (stdlib):
  * final descriptor stack: stock MemoryMapLib.c -> memmap-msa ->
    memmap-fwregions -> memmap-reserved -> memmap-reserved2, in
    tmp/phase-memmapres2/harness-stack-{pre,post}/ (pre = after
    memmap-reserved, 78 descriptors; post = after memmap-reserved2,
    89). windows-acpi patch verified not to touch this file (STACK-
    NOTE printed by build_stack; touches only a71.dsc/a71.fdf/
    AcpiTables.inf), so it is not applied. memmap-modem is comment-
    only/neutral and omitted per the reserved2 stack order (it may
    sit anywhere; descriptor rows are identical with or without it).
  * DT reserved-memory ground truth: mainline sm7150.dtsi reserved
    block, Samsung a71 (SM-A715F) dts (no reserved block; inherits
    sm7150.dtsi), stock sdmmagpie.dtsi reserved block, and overlay
    r07 (frag@50/@97 additions under the reserved_memory target,
    frag@52-@64 reg overrides via __symbols__). Runtime value =
    overlay override > overlay addition > stock base > mainline;
    stock>mainline conflicts flagged per node. No-reg shared-dma-pool
    nodes are excluded placeholders (listed with reason).
  * classification of every runtime node vs the FINAL descriptor
    table: RESERV-OK (fully Reserv-covered), SPLIT-NEEDED (intersects
    AddMem Conv descriptors; Conv bytes listed), OUTSIDE-DRAM,
    NO-CONV-SAFE (zero Conv bytes; rest unlisted-gap or allocated
    BsData/RtData descriptors, so the allocator cannot hand it out),
    plus DESCRIPTOR-ONLY Reserv descriptors with no DT overlap.

Boot-critical set (explicit; machine-verified driver references in
the DT parse evidence files: sm7150.dtsi, sm7150-samsung-a71.dts,
sdmmagpie.dtsi, overlay r07, sdmmagpie-ion.dtsi,
sdmmagpie-camera.dtsi, sdmmagpie-gpu.dtsi): a node is boot-critical
iff one of its labels is the target of memory-region (or
qcom,wlan-msa-fixed-region) in a remoteproc/pil/qseecom/wlan/gpu
device, per BOOT_CRITICAL below. Fingerprint has no dedicated
reserved-memory node in the parse (overlay only sets
samsung,support-optical-fingerprint); its TZ-app memory rides the
qseecom/removed regions, already covered. One documented exception:
pil_ipa_gsi_mem has no direct memory-region reference in the primary
parse; it is the pil_ IPA GSI region grouped with pil_ipa_fw_mem in
acpi/MEMMAP-FW-AUDIT.md section 5 (carve before enabling IPA/GPU).

Asserts known-good classifications unchanged (MSA/ADSP/CDSP/NPU/
modem Reserv, zero Conv), the reserved2 patch eliminates exactly its
6 targeted Conv overlaps (cdsp_sec_mem, tima_region, rkp_region,
modem_shared_mem_region, camera_mem_region, sec_debug_rdx_bootdev:
full-Conv pre, full-Reserv post), no node of any class is
SPLIT-NEEDED post-patch, heap 8-segment partition (5 FW segments +
patch1 IPA/GPU carves) intact, DRAM Above Kernel/Payload partition
exact, descriptor counts exact (78 -> 89 = 78+11), DT/runtime/
classification counts exact (31 nodes: 21 RESERV-OK, 9 NO-CONV-SAFE,
0 SPLIT-NEEDED, 1 OUTSIDE-DRAM), descriptor-only set exact.
Seed (--seed / MEMMAP_RESERVED2_SEED=1): shift modem_shared_mem_region
runtime base +0x1000 in the DT parse copy -> SPLIT-NEEDED reappears
(tail spills into following Conv) -> FAIL.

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
SRC_C = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
PATCHES = ["a71pkg-memmap-msa.patch", "a71pkg-memmap-fwregions.patch",
           "a71pkg-memmap-reserved.patch", "a71pkg-memmap-reserved2.patch"]
STACK_PRE = ROOT / "tmp" / "phase-memmapres2" / "harness-stack-pre"
STACK_POST = ROOT / "tmp" / "phase-memmapres2" / "harness-stack-post"
# reserved2 delta: DRAM Above Kernel 1 Conv -> 10 segs (+9),
# DRAM Above Payload 1 Conv -> 3 segs (+2); total +11 => 78+11 = 89.
EXPECTED_PRE_COUNT, EXPECTED_POST_COUNT = 78, 89

QCOM = "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom"
SAMSUNG = "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung"
STOCKDIR = "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom"
DT_MAINLINE = Path(QCOM) / "sm7150.dtsi"
DT_A71 = Path(QCOM) / "sm7150-samsung-a71.dts"
DT_STOCK = Path(STOCKDIR) / "sdmmagpie.dtsi"
DT_OVERLAY = Path(SAMSUNG) / "sm7150-sec-a71-eur-overlay-r07.dts"
EVIDENCE = [DT_MAINLINE, DT_A71, DT_STOCK, DT_OVERLAY,
            Path(STOCKDIR) / "sdmmagpie-ion.dtsi",
            Path(STOCKDIR) / "sdmmagpie-camera.dtsi",
            Path(STOCKDIR) / "sdmmagpie-gpu.dtsi"]

DRAM_BASE = 0x80000000
DRAM_TOP = 0x1FCB00000  # end of last DRAM descriptor (DRAM Above Payload)
HEAP_BASE, HEAP_SIZE = 0x97700000, 0x04500000
MAX_DESCRIPTORS = 128  # MemoryMapLib.h:11
KNOWN_MMIO_OVERLAPS = {
    frozenset(("GPU_CC", "GPU_CPR")), frozenset(("MDSS", "DISP_CC")),
    frozenset(("IMEM Base", "IMEM Cookie Base")),
    frozenset(("QTIMER", "APSS_WDT_TMR1")),
}
# Boot-critical canonical label -> driver-reference category (see docstring).
BOOT_CRITICAL = {
    "pil_modem_mem": "remoteproc",
    "pil_adsp_mem": "remoteproc",
    "pil_cdsp_mem": "remoteproc",
    "pil_video_mem": "remoteproc/venus",
    "pil_camera_mem": "pil",
    "pil_ipa_fw_mem": "pil",
    "pil_ipa_gsi_mem": "pil (documented exception, see docstring)",
    "pil_gpu_mem": "gpu",
    "wlan_msa_mem": "wlan",
    "npu_mem": "pil",
    "qseecom_mem": "qseecom",
}
TARGETED = ["pil_ipa_fw_mem", "pil_ipa_gsi_mem", "pil_gpu_mem"]
TARGETED2 = ["cdsp_sec_mem", "tima_region", "rkp_region",
             "modem_shared_mem_region", "camera_mem_region",
             "sec_debug_rdx_bootdev"]
ABOVE_KERNEL_SEGS_POST = [
    ("DRAM Above Kernel", 0xA2B00000, 0x01500000, "SYS_MEM", "Conv"),
    ("CDSP SEC",          0xA4000000, 0x00C00000, "MEM_RES", "Reserv"),
    ("DRAM Above Kernel", 0xA4C00000, 0x0B500000, "SYS_MEM", "Conv"),
    ("TIMA Region",       0xB0100000, 0x00100000, "MEM_RES", "Reserv"),
    ("RKP Region",        0xB0200000, 0x00200000, "MEM_RES", "Reserv"),
    ("DRAM Above Kernel", 0xB0400000, 0x09C00000, "SYS_MEM", "Conv"),
    ("Modem Shared",      0xBA000000, 0x06000000, "MEM_RES", "Reserv"),
    ("DRAM Above Kernel", 0xC0000000, 0x02000000, "SYS_MEM", "Conv"),
    ("Camera Mem",        0xC2000000, 0x25800000, "MEM_RES", "Reserv"),
    ("DRAM Above Kernel", 0xE7800000, 0x08800000, "SYS_MEM", "Conv"),
]
ABOVE_KERNEL_BASE, ABOVE_KERNEL_SIZE = 0xA2B00000, 0x4D500000
ABOVE_PAYLOAD_SEGS_POST = [
    ("DRAM Above Payload", 0xF4000000, 0x0C000000, "SYS_MEM", "Conv"),
    ("SEC DEBUG RDX",      0x100000000, 0x05900000, "MEM_RES", "Reserv"),
    ("DRAM Above Payload", 0x105900000, 0xF7200000, "SYS_MEM", "Conv"),
]
ABOVE_PAYLOAD_BASE, ABOVE_PAYLOAD_SIZE = 0xF4000000, 0x108B00000
PAYLOAD_SEG = ("Payload", 0xF0000000, 0x04000000, "MEM_RES", "Reserv")
KNOWN_GOOD_RESERV = {  # node -> exact Reserv-covered bytes (post and pre)
    "wlan_msa_mem": 0x00180000, "pil_adsp_mem": 0x02800000,
    "npu_mem": 0x00080000, "pil_modem_mem": 0x08C00000,
    "pil_cdsp_mem": 0x01D00000,  # tail 0x100000 sits in the unlisted PIL gap
}
HEAP_SEGS_POST = [
    ("PIL CDSP Heap Tail", 0x97700000, 0x00800000, "MEM_RES", "Reserv"),
    ("PIL ADSP",           0x97F00000, 0x02800000, "MEM_RES", "Reserv"),
    ("WLAN MSA",           0x9A700000, 0x00180000, "MEM_RES", "Reserv"),
    ("PIL NPU",            0x9A880000, 0x00080000, "MEM_RES", "Reserv"),
    ("PIL IPA FW",         0x9A900000, 0x00010000, "MEM_RES", "Reserv"),
    ("PIL IPA GSI",        0x9A910000, 0x00005000, "MEM_RES", "Reserv"),
    ("PIL GPU",            0x9A915000, 0x00002000, "MEM_RES", "Reserv"),
    ("DXE Heap Upper",     0x9A917000, 0x012E9000, "SYS_MEM", "Conv"),
]
EXPECTED_RUNTIME_NODES = 31
EXPECTED_EXCLUDED_POOLS = 7
EXPECTED_CLASS_COUNTS_POST = {"RESERV-OK": 21, "NO-CONV-SAFE": 9,
                              "SPLIT-NEEDED": 0, "OUTSIDE-DRAM": 1}
EXPECTED_DESCRIPTOR_ONLY = {"Kernel Top", "Payload"}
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


def union_bytes(spans, base, size):
    total, cur = 0, None
    for s, e in sorted(spans):
        if cur is None or s > cur:
            total += e - s
            cur = e
        elif e > cur:
            total += e - cur
            cur = e
    return total


# ---------------- descriptor stack ----------------

def parse_descriptors(text, source):
    out = []
    for lineno, line in enumerate(text.splitlines(), 1):
        m = DESC_RE.search(line)
        if m:
            name, addr, size, hob, rtype, rattr, mtype, arm = m.groups()
            out.append({"name": name, "base": int(addr, 16),
                        "size": int(size, 16), "hob": hob, "rtype": rtype,
                        "rattr": rattr, "mtype": mtype, "arm": arm,
                        "line": lineno, "source": source})
    return out


def run_patch(patch_path, cwd):
    r = subprocess.run(["patch", "--batch", "-p1", "-i", str(patch_path)],
                       cwd=str(cwd), capture_output=True, text=True, timeout=60)
    print(f"PATCH-STEP {patch_path.name} exit={r.returncode} "
          f"out={r.stdout.strip()!r} err={r.stderr.strip()!r}")
    return r.returncode == 0


def build_stack(stackdir, n_patches):
    win = ROOT / "patches" / "a71pkg-windows-acpi.patch"
    if win.exists():
        touched = re.findall(r"^\+\+\+ b/(.+)$", win.read_text(errors="ignore"), re.M)
        print(f"STACK-NOTE windows-acpi touches {touched}; "
              f"MemoryMapLib.c touched={'MemoryMapLib.c' in ' '.join(touched)}")
    for name in PATCHES[:n_patches]:
        if not (ROOT / "patches" / name).exists():
            raise FileNotFoundError(f"patch missing: {name}")
    if not SRC_C.exists():
        raise FileNotFoundError(f"source MemoryMapLib.c missing: {SRC_C}")
    if stackdir.exists():
        shutil.rmtree(stackdir)
    dest = stackdir / REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_C, dest)
    for name in PATCHES[:n_patches]:
        if not run_patch(ROOT / "patches" / name, stackdir):
            raise RuntimeError(f"applying {name} failed")
    text = dest.read_text(errors="ignore")
    return parse_descriptors(text, str(dest)), dest, text


# ---------------- DT parse ----------------

def strip_comments(text):
    """Blank /* */ and // comments (same length, newlines kept)."""
    out, i, n = [], 0, len(text)
    while i < n:
        if text.startswith("/*", i):
            j = text.find("*/", i)
            j = n if j < 0 else j + 2
            out.append("".join("\n" if c == "\n" else " " for c in text[i:j]))
            i = j
        elif text.startswith("//", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i))
            i = j
        elif text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 1
            out.append(text[i:j + 1])
            i = j + 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def brace_match(text, open_idx):
    depth, i = 0, open_idx
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("unbalanced braces")


def parse_ints(s):
    return [int(t, 0) for t in re.split(r"[,\s]+", s.strip()) if t]


def reg_of(body):
    m = re.search(r"(?<![\w-])reg\s*=\s*<([^>]*)>", body)
    if not m:
        return None
    vals = parse_ints(m.group(1))
    if len(vals) >= 4:
        return (vals[0] << 32) | vals[1], (vals[2] << 32) | vals[3]
    if len(vals) == 2:
        return vals[0], vals[1]
    return None


def children_of(inner, inner_off, full):
    """Direct child nodes of a block body. inner_off = offset in full."""
    out, pos = [], 0
    while True:
        idx = inner.find("{", pos)
        if idx < 0:
            break
        raw = inner[pos:idx]
        header = raw.strip().strip(";").strip()
        end = brace_match(inner, idx)
        body = inner[idx + 1:end]
        if header:
            labels = re.findall(r"([A-Za-z_][\w-]*)\s*:", header)
            name = header.split(":")[-1].strip().split()[0].rstrip(";")
            lm = re.search(r"[A-Za-z_][\w-]*\s*:", raw)
            tok = lm.start() if lm else len(raw) - len(raw.lstrip(" \t\r\n;"))
            # props (#address-cells etc.) precede only the first child;
            # a label search lands on the node header in that case.
            if not lm:
                tok = len(raw) - len(raw.lstrip(" \t\r\n;"))
            line = full.count("\n", 0, inner_off + pos + tok) + 1
            reg = reg_of(body)
            sm = re.search(r"(?:^|[;\s])size\s*=\s*<([^>]*)>", body)
            out.append({"labels": labels, "name": name,
                        "base": reg[0] if reg else None,
                        "size": reg[1] if reg else None,
                        "size_prop": parse_ints(sm.group(1))[1] if sm and len(parse_ints(sm.group(1))) >= 2 else None,
                        "line": line, "body": body})
        pos = end + 1
    return out


def block_children(path, marker):
    text = path.read_text(errors="ignore")
    clean = strip_comments(text)
    m = re.search(marker, clean)
    if not m:
        return [], text, clean
    open_idx = clean.find("{", m.start())
    close_idx = brace_match(clean, open_idx)
    kids = children_of(clean[open_idx + 1:close_idx], open_idx + 1, clean)
    return kids, text, clean


def overlay_fragment(clean, frag_no):
    m = re.search(rf"fragment@{frag_no}\s*\{{", clean)
    if not m:
        return None
    open_idx = clean.find("{", m.start())
    close_idx = brace_match(clean, open_idx)
    block = clean[open_idx + 1:close_idx]
    om = re.search(r"__overlay__\s*\{", block)
    if not om:
        return None
    o_open = block.find("{", om.start())
    o_close = brace_match(block, o_open)
    line = clean.count("\n", 0, open_idx + 1 + om.start()) + 1
    return {"name": "__overlay__", "labels": [], "body": block[o_open + 1:o_close],
            "line": line}


def parse_dt(seed):
    for p in [DT_MAINLINE, DT_A71, DT_STOCK, DT_OVERLAY]:
        if not p.exists():
            raise FileNotFoundError(f"DT source missing: {p}")
    entries, excluded = [], []

    def add(kids, origin, srcpath, tag=""):
        for k in kids:
            e = {"labels": k["labels"], "name": k["name"], "base": k["base"],
                 "size": k["size"], "line": k["line"], "origin": origin,
                 "path": srcpath, "tag": tag}
            if k["base"] is None or (k["size"] or 0) == 0:
                reason = ("no-reg shared-dma-pool (size/alloc-ranges only, "
                          "no fixed base; allocator-chosen, not a fixed "
                          "firmware load address)"
                          if k["base"] is None else "zero-size placeholder")
                excluded.append({**e, "reason": reason})
            else:
                entries.append(e)

    ml, _, _ = block_children(DT_MAINLINE, r"reserved-memory\s*\{")
    add(ml, "mainline", str(DT_MAINLINE))
    print(f"DT mainline sm7150.dtsi reserved nodes={len(ml)}")
    a71_text = DT_A71.read_text(errors="ignore")
    n_a71_res = a71_text.count("reserved-memory")
    print(f"DT a71 sm7150-samsung-a71.dts reserved-memory hits={n_a71_res} "
          f"(0 = inherits sm7150.dtsi; chosen/framebuffer@9c000000 duplicates "
          f"cont_splash reg, not a reserved-memory node, excluded as duplicate)")
    st, _, _ = block_children(DT_STOCK, r"reserved-memory\s*\{")
    add(st, "stock", str(DT_STOCK))
    print(f"DT stock sdmmagpie.dtsi reserved nodes={len(st)}")

    ov_text = DT_OVERLAY.read_text(errors="ignore")
    ov_clean = strip_comments(ov_text)
    sym = {}
    for m in re.finditer(r'^\s*(\w+)\s*=\s*"/fragment@(\d+):target:0"', ov_text, re.M):
        sym[int(m.group(2))] = m.group(1)
    rm = re.search(r'reserved_memory\s*=\s*(.+);', ov_text)
    print(f"DT overlay reserved_memory symbols={rm.group(1).strip() if rm else '?'} "
          f"(frag@50/@97 additions land under reserved-memory)")
    for frag_no in (50, 97):
        ov = overlay_fragment(ov_clean, frag_no)
        if ov is None:
            raise RuntimeError(f"overlay fragment@{frag_no} not found")
        # children of __overlay__ body live at offsets within ov body string;
        # lines recomputed from body search in original text below.
        kids = children_of(ov["body"], 0, ov_text)
        frag_off = ov_text.find(f"fragment@{frag_no}")
        for k in kids:
            hit = re.search(rf"{re.escape(k['name'].split('@')[0])}[@\s{{]",
                            ov_text[frag_off:])
            k["line"] = ov_text.count("\n", 0, frag_off + hit.start()) + 1 if hit else ov["line"]
        add(kids, "overlay-add", str(DT_OVERLAY), tag=f"frag@{frag_no}")
        print(f"DT overlay frag@{frag_no} additions={len(kids)}")
    for frag_no in range(52, 65):
        ov = overlay_fragment(ov_clean, frag_no)
        if ov is None:
            raise RuntimeError(f"overlay fragment@{frag_no} not found")
        reg = reg_of(ov["body"])
        label = sym.get(frag_no, f"frag{frag_no}")
        hit = re.search(rf"fragment@{frag_no}\s*\{{.*?reg\s*=", ov_clean, re.S)
        line = ov_clean.count("\n", 0, hit.end()) + 1 if hit else ov["line"]
        entries.append({"labels": [label], "name": label,
                        "base": reg[0] if reg else None,
                        "size": reg[1] if reg else None, "line": line,
                        "origin": "overlay-override", "path": str(DT_OVERLAY),
                        "tag": f"frag@{frag_no}"})
    print(f"DT overlay frag@52-64 overrides={len([e for e in entries if e['origin']=='overlay-override'])}")
    frag51 = overlay_fragment(ov_clean, 51)
    print(f"DT overlay frag@51 qseecom_ta_mem size-only override "
          f"present={frag51 is not None} (modifies excluded no-reg pool, "
          f"no fixed base added)")

    # merge fixed entries: shared label, or cross-origin exact reg match
    parent = list(range(len(entries)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i in range(len(entries)):
        for j in range(i + 1, len(entries)):
            a, b = entries[i], entries[j]
            if set(a["labels"]) & set(b["labels"]):
                union(i, j)
            elif (a["origin"] != b["origin"] and a["base"] == b["base"]
                  and a["size"] == b["size"]):
                union(i, j)
    clusters = {}
    for i, e in enumerate(entries):
        clusters.setdefault(find(i), []).append(e)
    prio = {"overlay-override": 0, "overlay-add": 1, "stock": 2, "mainline": 3}
    nodes = []
    for cl in clusters.values():
        cl_sorted = sorted(cl, key=lambda e: prio[e["origin"]])
        rt = cl_sorted[0]
        labels = sorted({lab for e in cl for lab in e["labels"]})
        canon = rt["labels"][0] if rt["labels"] else rt["name"].split("@")[0]
        variants = [e for e in cl if e is not rt]
        nodes.append({"canon": canon, "labels": labels, "base": rt["base"],
                      "size": rt["size"], "rt": rt, "variants": variants})
    nodes.sort(key=lambda nd: nd["base"])
    if seed:
        tgt = [nd for nd in nodes if nd["canon"] == "modem_shared_mem_region"]
        if len(tgt) != 1:
            raise RuntimeError("seed target modem_shared_mem_region not unique in DT parse")
        old = tgt[0]["base"]
        tgt[0]["base"] += 0x1000
        print(f"SEED applied to DT parse copy: modem_shared_mem_region base "
              f"0x{old:08X} -> 0x{tgt[0]['base']:08X} (+0x1000)")
    fp_hits = [i + 1 for i, l in enumerate(ov_text.splitlines())
               if "fingerprint" in l.lower()]
    print(f"DT fingerprint mentions in overlay={fp_hits} (flag only; no "
          f"fingerprint reserved-memory node in any parsed source)")
    return nodes, excluded, entries


# ---------------- classification ----------------

def classify(base, size, descs):
    def spans(pred):
        return [(max(d["base"], base), min(d["base"] + d["size"], base + size))
                for d in descs if pred(d) and overlap(d["base"], d["size"], base, size)]

    conv_sp = spans(lambda d: d["mtype"] == "Conv" and d["hob"] == "AddMem")
    res_sp = spans(lambda d: d["mtype"] == "Reserv" and d["hob"] == "AddMem")
    any_sp = spans(lambda d: d["hob"] == "AddMem")
    conv = union_bytes(conv_sp, base, size)
    reserv = union_bytes(res_sp, base, size)
    covered = union_bytes(any_sp, base, size)
    conv_segs = [(d["name"], overlap(d["base"], d["size"], base, size))
                 for d in descs if d["mtype"] == "Conv" and d["hob"] == "AddMem"
                 and overlap(d["base"], d["size"], base, size)]
    res_segs = [(d["name"], overlap(d["base"], d["size"], base, size))
                for d in descs if d["mtype"] == "Reserv" and d["hob"] == "AddMem"
                and overlap(d["base"], d["size"], base, size)]
    outside = base + size <= DRAM_BASE or base >= DRAM_TOP
    if outside:
        cls = "OUTSIDE-DRAM"
    elif conv > 0:
        cls = "SPLIT-NEEDED"
    elif reserv == size:
        cls = "RESERV-OK"
    else:
        cls = "NO-CONV-SAFE"
    return {"class": cls, "conv": conv, "reserv": reserv,
            "covered": covered, "gap": size - covered,
            "conv_segs": conv_segs, "res_segs": res_segs}


def bc_ref_counts(nodes):
    texts = {}
    for p in EVIDENCE:
        texts[str(p)] = p.read_text(errors="ignore") if p.exists() else ""
    out = {}
    for nd in nodes:
        hits = []
        for lab in nd["labels"]:
            pat = re.compile(rf"(memory-region|qcom,wlan-msa-fixed-region)\s*=\s*<&{re.escape(lab)}>")
            for path, text in texts.items():
                for m in pat.finditer(text):
                    line = text.count("\n", 0, m.start()) + 1
                    hits.append(f"{Path(path).name}:{line} <&{lab}>")
        out[nd["canon"]] = hits
    return out


def main():
    seed = ("--seed" in sys.argv[1:]) or os.environ.get("MEMMAP_RESERVED2_SEED") == "1" \
        or os.environ.get("MEMMAP_RESERVED_SEED") == "1"
    try:
        pre, pre_path, _ = build_stack(STACK_PRE, 3)
        post, post_path, _ = build_stack(STACK_POST, 4)
        nodes, excluded, raw_entries = parse_dt(seed)
    except Exception as e:
        print(f"BUILD/PARSE-FAIL {e}")
        return 2
    if not post or not nodes:
        print("PARSE-FAIL empty descriptors or DT nodes")
        return 2
    print(f"MODE stack seed={seed} pre={pre_path} post={post_path}")
    print(f"DESCRIPTORS pre={len(pre)} post={len(post)}")

    srt = sorted(post, key=lambda d: (d["base"], d["size"]))
    print("SORTED-TABLE post-patch (base order)")
    for d in srt:
        print(f"SORTED line={d['line']:3d} 0x{d['base']:08X}+0x{d['size']:07X}.."
              f"0x{d['base'] + d['size']:08X} {d['rtype']:8s} {d['mtype']:7s} "
              f"{d['hob']:6s} {d['name']}")

    check("descriptor-counts", len(pre) == EXPECTED_PRE_COUNT
          and len(post) == EXPECTED_POST_COUNT
          and len(post) <= MAX_DESCRIPTORS,
          f"pre={len(pre)} want {EXPECTED_PRE_COUNT} (stock 71 +msa 2 "
          f"+fwregions 2 +reserved 3, modem comment 0 omitted); "
          f"post={len(post)} want {EXPECTED_POST_COUNT} "
          f"(78+11 reserved2: AboveKernel +9, AbovePayload +2); "
          f"limit={MAX_DESCRIPTORS}")

    pairs = set()
    for i, a in enumerate(post):
        for b in post[i + 1:]:
            if overlap(a["base"], a["size"], b["base"], b["size"]):
                pairs.add(frozenset((a["name"], b["name"])))
    check("whole-table-overlaps-exactly-known-stock-mmio",
          pairs == KNOWN_MMIO_OVERLAPS, f"pairs={sorted(' x '.join(sorted(p)) for p in pairs)}")

    dram = [d for d in srt if d["base"] >= DRAM_BASE]
    dram_ov, max_end = [], None
    for d in dram:
        if max_end is not None and d["base"] < max_end:
            dram_ov.append(d["name"])
        max_end = max(max_end or 0, d["base"] + d["size"])
    check("dram-entries-sorted-no-overlap", not dram_ov,
          f"dram_entries={len(dram)} overlaps={dram_ov or 'none'}")

    # heap partition post
    heap_segs = sorted([d for d in post
                        if overlap(d["base"], d["size"], HEAP_BASE, HEAP_SIZE)],
                       key=lambda d: d["base"])
    got = [(d["name"], d["base"], d["size"], d["rtype"], d["mtype"]) for d in heap_segs]
    tot = sum(d["size"] for d in heap_segs)
    check("heap-partition-post-exact", got == HEAP_SEGS_POST and tot == HEAP_SIZE,
          f"segments={len(got)} sum=0x{tot:X} want 0x{HEAP_SIZE:X} "
          f"(5 FW segs + patch1 IPA/GPU carves intact); "
          f"got={[(n, hex(b), hex(s)) for n, b, s, _, _ in got]}")

    def partition(base, size, names):
        segs = sorted([d for d in post
                       if d["name"] in names
                       and overlap(d["base"], d["size"], base, size)],
                      key=lambda d: d["base"])
        return [(d["name"], d["base"], d["size"], d["rtype"], d["mtype"])
                for d in segs]

    ak = partition(ABOVE_KERNEL_BASE, ABOVE_KERNEL_SIZE,
                   {"DRAM Above Kernel", "CDSP SEC", "TIMA Region",
                    "RKP Region", "Modem Shared", "Camera Mem"})
    ak_tot = sum(s for _, _, s, _, _ in ak)
    check("above-kernel-partition-post-exact",
          ak == ABOVE_KERNEL_SEGS_POST and ak_tot == ABOVE_KERNEL_SIZE,
          f"segments={len(ak)} sum=0x{ak_tot:X} want 0x{ABOVE_KERNEL_SIZE:X}; "
          f"got={[(n, hex(b), hex(s)) for n, b, s, _, _ in ak]}")

    ap = partition(ABOVE_PAYLOAD_BASE, ABOVE_PAYLOAD_SIZE,
                   {"DRAM Above Payload", "SEC DEBUG RDX"})
    ap_tot = sum(s for _, _, s, _, _ in ap)
    payload_got = [(d["name"], d["base"], d["size"], d["rtype"], d["mtype"])
                   for d in post if d["name"] == "Payload"]
    check("above-payload-and-payload-partition-post-exact",
          ap == ABOVE_PAYLOAD_SEGS_POST and ap_tot == ABOVE_PAYLOAD_SIZE
          and payload_got == [PAYLOAD_SEG],
          f"above_payload_segments={len(ap)} sum=0x{ap_tot:X} "
          f"want 0x{ABOVE_PAYLOAD_SIZE:X}; payload={payload_got}")

    # classification, post and pre
    by_canon = {nd["canon"]: nd for nd in nodes}
    cls_post = {nd["canon"]: classify(nd["base"], nd["size"], post) for nd in nodes}
    cls_pre = {nd["canon"]: classify(nd["base"], nd["size"], pre) for nd in nodes}
    refs = bc_ref_counts(nodes)

    print("DT-CLASSIFICATION runtime nodes vs FINAL (post) descriptor table")
    for nd in nodes:
        c = cls_post[nd["canon"]]
        bc = BOOT_CRITICAL.get(nd["canon"], "")
        conv_detail = ",".join(f"{n} 0x{v:X}" for n, v in c["conv_segs"]) or "-"
        res_detail = ",".join(f"{n} 0x{v:X}" for n, v in c["res_segs"]) or "-"
        var = []
        for v in nd["variants"]:
            if (v["base"], v["size"]) != (nd["base"], nd["size"]):
                vc = classify(v["base"], v["size"], post)
                var.append(f"{v['origin']} 0x{v['base']:08X}+0x{v['size']:X} "
                           f"{vc['class']} conv=0x{vc['conv']:X} ({Path(v['path']).name}:{v['line']})")
        print(f"NODE {nd['canon']:24s} 0x{nd['base']:08X}+0x{nd['size']:07X} "
              f"{c['class']:13s} conv=0x{c['conv']:X} reserv=0x{c['reserv']:X} "
              f"gap=0x{c['gap']:X} bc={'Y:'+bc if bc else 'N'} "
              f"src={Path(nd['rt']['path']).name}:{nd['rt']['line']} "
              f"labels={','.join(nd['labels'])} conv_segs=[{conv_detail}] "
              f"res_segs=[{res_detail}] conflict=[{'; '.join(var) or '-'}]")

    counts = {}
    for c in cls_post.values():
        counts[c["class"]] = counts.get(c["class"], 0) + 1
    for k in ("RESERV-OK", "NO-CONV-SAFE", "SPLIT-NEEDED", "OUTSIDE-DRAM"):
        counts.setdefault(k, 0)
    print(f"CLASS-COUNTS post={counts}")
    pre_split = [n for n, c in cls_pre.items() if c["class"] == "SPLIT-NEEDED"]
    print(f"CLASS-COUNTS pre split-needed={sorted(pre_split)}")

    split_post = sorted([n for n, c in cls_post.items()
                         if c["class"] == "SPLIT-NEEDED"],
                        key=lambda n: -by_canon[n]["size"])
    bc_split_post = [n for n in split_post if n in BOOT_CRITICAL]
    print(f"SPLIT-NEEDED post (ranked by size)={split_post}")
    print(f"SPLIT-NEEDED boot-critical post={bc_split_post}")

    # descriptor-only: DRAM Reserv descriptors with zero overlap vs runtime nodes
    desc_only = []
    for d in post:
        if d["mtype"] == "Reserv" and d["hob"] == "AddMem" and d["base"] >= DRAM_BASE:
            if all(overlap(d["base"], d["size"], nd["base"], nd["size"]) == 0
                   for nd in nodes):
                desc_only.append(d["name"])
    print(f"DESCRIPTOR-ONLY post={desc_only}")

    print("EXCLUDED placeholders (no fixed reg):")
    for e in excluded:
        print(f"EXCLUDED {','.join(e['labels']) or e['name']} "
              f"src={Path(e['path']).name}:{e['line']} reason={e['reason']}")

    print("BOOT-CRITICAL driver-reference evidence:")
    for canon in sorted(BOOT_CRITICAL):
        print(f"BC {canon} [{BOOT_CRITICAL[canon]}] refs={refs.get(canon, []) or 'NONE'}")

    # ---- asserts ----
    ok_kg = True
    kg_detail = []
    for canon, want_res in KNOWN_GOOD_RESERV.items():
        nd = by_canon.get(canon)
        if nd is None:
            ok_kg = False
            kg_detail.append(f"{canon} MISSING")
            continue
        for tag, cc in (("pre", cls_pre[canon]), ("post", cls_post[canon])):
            good = cc["conv"] == 0 and cc["reserv"] == want_res
            ok_kg = ok_kg and good
            kg_detail.append(f"{canon}/{tag} conv=0x{cc['conv']:X} reserv=0x{cc['reserv']:X} want=0x{want_res:X}")
    check("known-good-msa-adsp-cdsp-npu-modem-reserv", ok_kg, "; ".join(kg_detail))

    # patch1 carves: pre here is already after memmap-reserved, so both
    # pre and post must be full-Reserv (carves intact through reserved2).
    ok_tg = True
    tg_detail = []
    for canon in TARGETED:
        nd = by_canon.get(canon)
        if nd is None:
            ok_tg = False
            tg_detail.append(f"{canon} MISSING")
            continue
        a, b = cls_pre[canon], cls_post[canon]
        good = a["conv"] == 0 and a["reserv"] == nd["size"] \
            and b["conv"] == 0 and b["reserv"] == nd["size"]
        ok_tg = ok_tg and good
        tg_detail.append(f"{canon} pre_conv=0x{a['conv']:X} post_conv=0x{b['conv']:X} "
                         f"pre_reserv=0x{a['reserv']:X} post_reserv=0x{b['reserv']:X} "
                         f"size=0x{nd['size']:X}")
    check("patch1-ipa-gpu-carves-intact", ok_tg, "; ".join(tg_detail))

    ok_tg2 = True
    tg2_detail = []
    for canon in TARGETED2:
        nd = by_canon.get(canon)
        if nd is None:
            ok_tg2 = False
            tg2_detail.append(f"{canon} MISSING")
            continue
        a, b = cls_pre[canon], cls_post[canon]
        good = a["conv"] == nd["size"] and b["conv"] == 0 and b["reserv"] == nd["size"]
        # seeded run shifts modem_shared base +0x1000: post conv tail
        # 0x1000 remains, so this check (and split-zero/counts) fail.
        ok_tg2 = ok_tg2 and good
        tg2_detail.append(f"{canon} pre_conv=0x{a['conv']:X} post_conv=0x{b['conv']:X} "
                          f"post_reserv=0x{b['reserv']:X} size=0x{nd['size']:X}")
    check("targeted2-six-conv-eliminated-by-patch2", ok_tg2, "; ".join(tg2_detail))

    bc_bad = [n for n in BOOT_CRITICAL
              if n in cls_post and cls_post[n]["conv"] > 0]
    check("boot-critical-split-needed-post-zero", not bc_bad,
          f"bc_conv_offenders={bc_bad} (seed={seed})")

    check("split-needed-post-zero-all-nodes",
          counts["SPLIT-NEEDED"] == 0 and not split_post,
          f"split_needed_post={split_post} count={counts['SPLIT-NEEDED']}")

    check("dt-runtime-node-count", len(nodes) == EXPECTED_RUNTIME_NODES,
          f"runtime_fixed_nodes={len(nodes)} want {EXPECTED_RUNTIME_NODES}")

    check("classification-counts-post", counts == EXPECTED_CLASS_COUNTS_POST,
          f"got={counts} want={EXPECTED_CLASS_COUNTS_POST}")

    check("descriptor-only-exact", set(desc_only) == EXPECTED_DESCRIPTOR_ONLY,
          f"got={sorted(desc_only)} want={sorted(EXPECTED_DESCRIPTOR_ONLY)}")

    check("excluded-placeholders", len(excluded) == EXPECTED_EXCLUDED_POOLS
          and all(e["base"] is None or (e["size"] or 0) == 0 for e in excluded),
          f"excluded={len(excluded)} want {EXPECTED_EXCLUDED_POOLS} stock pools "
          f"({','.join(sorted({e['labels'][0] for e in excluded if e['labels']}))})")

    bc_ref_ok = all(refs.get(c) for c in BOOT_CRITICAL if c != "pil_ipa_gsi_mem")
    check("boot-critical-refs-verified", bc_ref_ok and not refs.get("pil_ipa_gsi_mem"),
          "all BC except documented pil_ipa_gsi_mem exception have a "
          "memory-region/wlan-msa-fixed-region reference in evidence files; "
          f"ipa_gsi refs={refs.get('pil_ipa_gsi_mem')}")

    fp_ok = not any("fingerprint" in " ".join(nd["labels"] + [nd["canon"]]).lower()
                    for nd in nodes)
    check("fingerprint-no-dedicated-node", fp_ok,
          "no fingerprint reserved-memory node in DT parse; banner-only flag")

    passed = all(results)
    print(f"RESULT {'PASS' if passed else 'FAIL'} seed={seed} asserts={len(results)} "
          f"failed={results.count(False)} nodes={len(nodes)} "
          f"class_counts={counts} split_post={split_post} desc_only={desc_only}")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
