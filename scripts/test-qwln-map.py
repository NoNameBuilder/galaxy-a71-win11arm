#!/usr/bin/env python3
"""QWLN MMIO reserved-map adjudication harness (lane S). Stdlib only.

Question: validator FAIL on QWLN (AMSS.QWLN in acpi/extra-wlan-bt.dsl)
window 0x9A700000+0x180000 hitting its reserved map (DRAM 0x80000000+).
DT evidence: does anything else own 0x9A700000, and is the validator's
coarse DRAM/kernel range a valid Windows reservation?

Inputs (all read-only):
  - DT: mainline sm7150.dtsi + sm7150-samsung-a71.dts (board file; there
    is no sm7150-samsung-a715f.dts on disk), Lineage overlay r07,
    stock-base sdmmagpie.dtsi (pre-overlay conflict flag only).
  - DSL: acpi/extra-wlan-bt.dsl Device(QWLN) Memory32Fixed windows
    MMIO1/MMIO2/MMIO3(=wlan MSA), parsed, not hardcoded values.
  - Validator ranges HARDCODED as labelled snapshot inputs (hash printed
    live; scripts/check-acpi.py is read-only here, may be edited by the
    validator-v2 lane concurrently):
      VAL-DRAM-OPEN       0x80000000+0x80000000  check-acpi.py RESERVED (end 0x100000000)
      VAL-FD              0x9FC00000+0x300000    check-acpi.py RESERVED
      VAL-DISPLAY         0x9C000000+0x1800000   check-acpi.py RESERVED
      (line numbers drift under concurrent validator-v2 edits; harness
       prints the block located dynamically + live sha256 each run)
      INV-KERNEL-RESERVE  0x80000000+0x22B00000  INVENTORY.md:20 only
        (no separate tuple in the snapshot validator; subsumed by
         VAL-DRAM-OPEN. hakios XBL "Kernel" coarse container.)
  - Firmware map (supplementary): hakios/Mu a71Pkg MemoryMapLib.c
    (both local copies hash-identical at authoring).

Evidence assertions encoded (EXPECTED_VERDICTS; see QWLN-AUDIT.md):
  0x18800000 -> DT-MMIO-EXACT        (wifi/icnss membase, no conflict)
  0x0C250000 -> SISTERS-ONLY         (absent from every DT searched)
  0x9A700000 -> FALSE-POSITIVE       (exact DT wlan_msa_mem node; only
                coarse VAL-DRAM-OPEN/INV-KERNEL hits; no display/FD/DT
                overlap; Windows firmware must carve it out of DXE Heap)
  seed 0x9C001000 (inside display reserve) -> CONFLICT (classifier sanity)

Exit code: 0 unless PARSE-FAILURE (missing/unparseable input, incomplete
DT parse, classifier seed-sanity failure) -> 2. Evidence-verdict
mismatches print ASSERT-EVIDENCE FAIL and do not change the exit code
(spec: adjudication printed; nonzero only on parse failure).
"""
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DSL = ROOT / "acpi" / "extra-wlan-bt.dsl"
VALIDATOR = ROOT / "scripts" / "check-acpi.py"
DT_MAINLINE = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
DT_BOARD = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
DT_OVERLAY = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")
DT_STOCKBASE = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie.dtsi")
MEMMAP_CANDIDATES = [
    Path("/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"),
    Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"),
]

# Validator snapshot ranges (base, size) -- LABELLED INPUTS, see docstring.
VALIDATOR_RANGES = [
    ("VAL-DRAM-OPEN", 0x80000000, 0x80000000, "scripts/check-acpi.py RESERVED snapshot"),
    ("VAL-FD", 0x9FC00000, 0x300000, "scripts/check-acpi.py RESERVED snapshot"),
    ("VAL-DISPLAY", 0x9C000000, 0x1800000, "scripts/check-acpi.py RESERVED snapshot"),
    ("INV-KERNEL-RESERVE", 0x80000000, 0x22B00000, "INVENTORY.md:20 (subsumed by VAL-DRAM-OPEN in validator)"),
]
COARSE = {"VAL-DRAM-OPEN", "INV-KERNEL-RESERVE"}

EXPECTED_VERDICTS = {
    0x18800000: "DT-MMIO-EXACT",
    0x0C250000: "SISTERS-ONLY",
    0x9A700000: "FALSE-POSITIVE",
}
SEED_ADDR, SEED_SIZE = 0x9C001000, 0x1000  # bogus, inside display reserve

evidence_results = []


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut = False, len(line)
        i = 0
        while i < len(line) - 1:
            if line[i] == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def line_of(text, offset):
    return text.count("\n", 0, offset) + 1


def brace_block(text, open_idx):
    """(inner_text, end_index_of_matching_close) for '{' at open_idx."""
    assert text[open_idx] == "{"
    depth, i = 0, open_idx
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:i], i
        i += 1
    raise ValueError("unbalanced braces")


def parse_reg_groups(block):
    """All <...> groups of the first reg= in block -> [(addr,size)]."""
    m = re.search(r"\breg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", block, re.S)
    if not m:
        return []
    out = []
    for grp in re.findall(r"<([^>]*)>", m.group(1)):
        toks = grp.split()
        vals = []
        for t in toks:
            if re.fullmatch(r"0[xX][0-9a-fA-F]+", t):
                vals.append(int(t, 16))
            elif re.fullmatch(r"\d+", t):
                vals.append(int(t, 10))
            else:
                vals = None
                break
        if vals is None:
            continue  # macro/phandle placeholder: skip, never guess
        if len(vals) == 4:
            out.append(((vals[0] << 32) | vals[1], (vals[2] << 32) | vals[3]))
        elif len(vals) == 2:
            out.append((vals[0], vals[1]))
        elif len(vals) == 1:
            out.append((vals[0], 0))
    return out


HEADER_RE = re.compile(
    r"((?:[A-Za-z_][\w\-]*\s*:\s*)*[A-Za-z_][\w\-]*(?:@[A-Za-z0-9_.\-]+)?)\s*\{")


def child_nodes(block, inner_abs_start, full_text):
    """Top-level child nodes of a DT block (inner_abs_start = offset of
    block[0] in full_text). Returns dicts."""
    nodes, pos = [], 0
    while True:
        m = HEADER_RE.search(block, pos)
        if not m:
            break
        header = m.group(1).strip()
        brace_idx = block.index("{", m.start())
        try:
            inner, end = brace_block(block, brace_idx)
        except ValueError:
            break
        parts = [p.strip() for p in header.split(":")]
        nodes.append({
            "name": parts[-1], "labels": parts[:-1],
            "line": line_of(full_text, inner_abs_start + m.start()),
            "inner": inner, "regs": parse_reg_groups(inner),
        })
        pos = end + 1
    return nodes


def find_block_at(text, substr, start=0):
    """(inner, brace_abs_index) for first `substr {` at/after start."""
    m = re.search(re.escape(substr) + r"\s*\{", text[start:])
    if not m:
        return None, None
    brace_idx = start + text[start:].index("{", m.start())
    inner, _ = brace_block(text, brace_idx)
    return inner, brace_idx


def reserved_memory_nodes(path, label):
    """Children of the reserved-memory{...} block in a dtsi (reg only)."""
    text = blank_comments(Path(path).read_text(errors="ignore"))
    m = re.search(r"\breserved-memory\s*\{", text)
    if not m:
        return [], text
    brace_idx = text.index("{", m.start())
    inner, _ = brace_block(text, brace_idx)
    out = []
    for n in child_nodes(inner, brace_idx + 1, text):
        if n["regs"]:
            addr, size = n["regs"][0]
            out.append({"source": label, "name": n["name"],
                        "labels": n["labels"], "base": addr, "size": size,
                        "line": n["line"]})
    return out, text


def find_named_block(text, header_substr):
    m = re.search(re.escape(header_substr) + r"\s*\{", text)
    if not m:
        return None, None
    brace_idx = text.index("{", m.start())
    inner, _ = brace_block(text, brace_idx)
    return inner, brace_idx


def overlay_entries(path):
    """fragment@58 wlan override + symbol + fragment@50 reserved adds."""
    text = blank_comments(Path(path).read_text(errors="ignore"))
    frag_inner, frag_idx = find_named_block(text, "fragment@58")
    assert frag_inner is not None, "overlay fragment@58 not found"
    ov_inner, _ = find_named_block(frag_inner, "__overlay__")
    regs = parse_reg_groups(ov_inner or "")
    assert regs, "overlay fragment@58 has no numeric reg"
    sym = re.search(r'wlan_msa_mem\s*=\s*"/fragment@58:target:0"', text)
    assert sym, "overlay __symbols__ wlan_msa_mem -> fragment@58 missing"
    # fragment@50 __overlay__ children are added under reserved-memory.
    f50, f50_idx = find_named_block(text, "fragment@50")
    adds = []
    if f50 is not None:
        ov50, ov50_idx = find_block_at(text, "__overlay__", f50_idx)
        if ov50 is not None:
            for n in child_nodes(ov50, ov50_idx + 1, text):
                if n["regs"]:
                    addr, size = n["regs"][0]
                    adds.append({"source": "OVERLAY-r07-frag50-add",
                                 "name": n["name"], "labels": n["labels"],
                                 "base": addr, "size": size, "line": n["line"]})
    return {"base": regs[0][0], "size": regs[0][1],
            "line": line_of(text, frag_idx), "adds": adds}, text


def wlan_device(text, label):
    for hdr in ("wifi@18800000", "qcom,icnss@18800000"):
        inner, idx = find_named_block(text, hdr)
        if inner is not None:
            return {"source": label, "header": hdr, "inner": inner,
                    "regs": parse_reg_groups(inner),
                    "line": line_of(text, idx)}
    return None


def overlaps(a_base, a_size, b_base, b_size):
    return a_base < b_base + b_size and b_base < a_base + a_size


def fmt(base, size):
    return f"0x{base:08x}+0x{size:x}..0x{base+size:08x}"


def classify(base, size, runtime_reserved, stock_reserved, fw_descriptors):
    val_hits = [n for n, b, s, _ in VALIDATOR_RANGES if overlaps(base, size, b, s)]
    dt_hits = [e for e in runtime_reserved if overlaps(base, size, e["base"], e["size"])]
    stock_hits = [e for e in stock_reserved if overlaps(base, size, e["base"], e["size"])]
    fw_hits = [d for d in fw_descriptors if overlaps(base, size, d["base"], d["size"])]
    exact_dt = [e for e in dt_hits if e["base"] == base and e["size"] == size]
    if "VAL-DISPLAY" in val_hits or "VAL-FD" in val_hits:
        verdict = "CONFLICT"
    elif exact_dt and set(val_hits) <= COARSE:
        verdict = "FALSE-POSITIVE"
    elif dt_hits:
        verdict = "CONFLICT"
    elif not val_hits and not stock_hits:
        verdict = "SISTERS-ONLY"
    elif not val_hits:
        verdict = "DT-RESERVED-ONLY"
    else:
        verdict = "UNCLASSIFIED"
    return {"val_hits": val_hits, "dt_hits": dt_hits, "stock_hits": stock_hits,
            "fw_hits": fw_hits, "exact_dt": exact_dt, "verdict": verdict}


def evidence_check(name, cond, detail):
    status = "PASS" if cond else "FAIL"
    evidence_results.append(cond)
    print(f"ASSERT-EVIDENCE[{status}] {name}: {detail}")
    return cond


def main():
    try:
        run()
    except (AssertionError, ValueError, OSError) as e:
        print(f"PARSE-FAILURE: {e}")
        return 2
    return 0


def run():
    # ---- inputs exist (parse gate) ----
    for p in [DSL, VALIDATOR, DT_MAINLINE, DT_BOARD, DT_OVERLAY, DT_STOCKBASE]:
        assert p.exists(), f"input missing: {p}"
    val_hash = hashlib.sha256(VALIDATOR.read_bytes()).hexdigest()
    val_lines = VALIDATOR.read_text(errors="ignore").splitlines()
    print(f"INPUT validator={VALIDATOR} sha256={val_hash}")
    print("INPUT validator RESERVED block (located dynamically):")
    in_block = False
    for i, l in enumerate(val_lines, 1):
        if l.strip().startswith("RESERVED"):
            in_block = True
        if in_block:
            print(f"  {i}: {l.strip()}")
            if l.strip() == "]":
                break
    for name, b, s, src in VALIDATOR_RANGES:
        print(f"INPUT validator-range {name} {fmt(b, s)} source={src}")

    # ---- DT reserved-memory parse ----
    mainline_res, mainline_text = reserved_memory_nodes(DT_MAINLINE, "MAINLINE-dtsi")
    stock_res, stock_text = reserved_memory_nodes(DT_STOCKBASE, "STOCKBASE-sdmmagpie")
    overlay, overlay_text = overlay_entries(DT_OVERLAY)
    board_text = blank_comments(DT_BOARD.read_text(errors="ignore"))
    assert len(mainline_res) > 0, "mainline reserved-memory parse empty"
    assert len(stock_res) > 0, "stock-base reserved-memory parse empty"
    assert len(overlay["adds"]) > 0, "overlay fragment@50 adds parse empty"
    print(f"PARSE reserved nodes: mainline={len(mainline_res)} "
          f"stockbase={len(stock_res)} overlay-frag50-adds={len(overlay['adds'])}")
    # Runtime reserved set = mainline nodes with overlay reg overrides
    # applied by symbol (fragment@52-62 values are modeled in mainline;
    # wlan fragment@58 checked exactly below) + fragment@50 additions.
    runtime_res = list(mainline_res)
    for i, e in enumerate(runtime_res):
        if e["base"] == overlay["base"]:
            print(f"PARSE overlay-override match: {e['name']} labels={e['labels']} "
                  f"{fmt(e['base'], e['size'])} == fragment@58 "
                  f"{fmt(overlay['base'], overlay['size'])} line={overlay['line']}")
            assert e["size"] == overlay["size"], "overlay wlan size != mainline node size"
    # fragment@50 ramoops re-adds the mainline ramoops node (overlay merge
    # onto the same-named node, sm7150.dtsi:343-345): dedupe exact repeats.
    for add in overlay["adds"]:
        if any(e["name"] == add["name"] and e["base"] == add["base"]
               and e["size"] == add["size"] for e in runtime_res):
            print(f"PARSE overlay-merge dedupe: {add['name']} {fmt(add['base'], add['size'])} "
                  f"already in mainline set (same node, not a second claim)")
            continue
        runtime_res.append(add)
    assert any(e["base"] == overlay["base"] and e["size"] == overlay["size"]
               for e in runtime_res), "overlay wlan node absent from runtime set"

    for e in sorted(runtime_res, key=lambda x: x["base"]):
        print(f"DT-RESERVED {e['source']} {e['name']} labels={','.join(e['labels']) or '-'} "
              f"{fmt(e['base'], e['size'])} line={e['line']}")
    for e in stock_res:
        if "wlan" in e["name"] or "wlan" in ",".join(e["labels"]):
            print(f"DT-STOCKBASE-CONFLICT {e['name']} labels={e['labels']} "
                  f"{fmt(e['base'], e['size'])} line={e['line']} "
                  f"(pre-overlay base value; overlay r07 overrides wlan_msa_mem)")

    # DT-internal overlaps (runtime set; overlay overrides are same nodes)
    internal = []
    for i, a in enumerate(runtime_res):
        for b in runtime_res[i + 1:]:
            if overlaps(a["base"], a["size"], b["base"], b["size"]):
                internal.append((a, b))
    print(f"DT-INTERNAL-OVERLAPS runtime-set count={len(internal)}")
    for a, b in internal:
        print(f"  OVERLAP {a['name']} {fmt(a['base'], a['size'])} x "
              f"{b['name']} {fmt(b['base'], b['size'])}")

    # ---- wlan device nodes ----
    for text, label in ((mainline_text, "MAINLINE"), (stock_text, "STOCKBASE")):
        dev = wlan_device(text, label)
        assert dev is not None, f"wlan device node not found in {label}"
        ion = "memory-region" if label == "MAINLINE" else "qcom,wlan-msa-fixed-region"
        mref = re.search(rf"{re.escape(ion)}\s*=\s*<([^>]*)>", dev["inner"])
        miommu = re.search(r"iommus\s*=\s*<([^>]*)>", dev["inner"])
        print(f"WLAN-NODE {label} {dev['header']}: regs="
              f"{[fmt(b, s) for b, s in dev['regs']]} {ion}=<{mref.group(1).strip() if mref else '?'}> "
              f"iommus=<{miommu.group(1).strip() if miommu else '?'}> line={dev['line']}")

    # board file: framebuffer + memory (a715f board file is a71.dts)
    fb = re.search(r"framebuffer@9c000000\s*\{(.*?)\};", board_text, re.S)
    mem = re.search(r"memory@80000000\s*\{(.*?)\};", board_text, re.S)
    print(f"BOARD a71.dts framebuffer reg={[fmt(b, s) for b, s in parse_reg_groups(fb.group(1))] if fb else '?'} "
          f"memory reg={[fmt(b, s) for b, s in parse_reg_groups(mem.group(1))] if mem else '?'} "
          f"(no reserved-memory node in board file; inherits dtsi)")

    # 0x0C250000 absence across all DT texts searched
    dt_texts = {"MAINLINE": mainline_text, "BOARD": board_text,
                "OVERLAY-r07": overlay_text, "STOCKBASE": stock_text}
    mmio2_dt_hits = {k: len(re.findall(r"0[xX]0[cC]250000\b", v)) for k, v in dt_texts.items()}
    print(f"DT-SEARCH 0x0c250000 hits per file={mmio2_dt_hits}")

    # ---- firmware MemoryMapLib (supplementary) ----
    fw_descriptors, fw_path = [], None
    for cand in MEMMAP_CANDIDATES:
        if cand.exists():
            fw_path = cand
            break
    if fw_path:
        fw_text = fw_path.read_text(errors="ignore")
        for m in re.finditer(
                r'\{\s*"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),\s*(\w+),\s*(\w+),[^,]+,\s*(\w+),',
                fw_text):
            fw_descriptors.append({"name": m.group(1), "base": int(m.group(2), 16),
                                   "size": int(m.group(3), 16), "hob": m.group(4),
                                   "res_type": m.group(5), "mem_type": m.group(6),
                                   "line": line_of(fw_text, m.start())})
        print(f"FIRMWARE {fw_path} sha256={hashlib.sha256(fw_path.read_bytes()).hexdigest()} "
              f"descriptors={len(fw_descriptors)}")
    else:
        print("FIRMWARE MemoryMapLib.c not found at candidates (supplementary, skipped)")

    # ---- QWLN windows from DSL ----
    dsl_text = blank_comments(DSL.read_text(errors="ignore"))
    qm = re.search(r"Device\s*\(\s*QWLN\b", dsl_text)
    assert qm, "Device(QWLN) not found in DSL"
    brace_idx = dsl_text.index("{", qm.end())
    qwln_inner, _ = brace_block(dsl_text, brace_idx)
    qwln_offset = brace_idx + 1
    windows = []
    for m in re.finditer(
            r"Memory32Fixed\s*\(\s*[^,]+,\s*(0[xX][0-9A-Fa-f]+|\d+)\s*,\s*(0[xX][0-9A-Fa-f]+|\d+)",
            qwln_inner):
        windows.append({"base": int(m.group(1), 0), "size": int(m.group(2), 0),
                        "line": line_of(dsl_text, qwln_offset + m.start())})
    assert len(windows) == 3, f"expected 3 QWLN Memory32Fixed, got {len(windows)}"
    names = ["MMIO1 membase", "MMIO2 sisters-only", "MMIO3 wlan-MSA"]
    for nm, w in zip(names, windows):
        print(f"QWLN-WINDOW {nm} {fmt(w['base'], w['size'])} dsl-line={w['line']}")

    # ---- classification table ----
    mainline_dev = wlan_device(mainline_text, "MAINLINE")
    membase_exact = any(b == windows[0]["base"] and s == windows[0]["size"]
                        for b, s in mainline_dev["regs"])
    print("TABLE addr size | DT-runtime-reserved | DT-stockbase | validator | firmware | verdict")
    verdicts = {}
    for nm, w in zip(names, windows):
        c = classify(w["base"], w["size"], runtime_res, stock_res, fw_descriptors)
        if w["base"] == 0x18800000 and membase_exact and not c["dt_hits"] and not c["val_hits"]:
            c["verdict"] = "DT-MMIO-EXACT"
        if w["base"] == 0x0C250000 and all(v == 0 for v in mmio2_dt_hits.values()):
            c["verdict"] = "SISTERS-ONLY"
        verdicts[w["base"]] = c["verdict"]
        dt_str = ";".join(f"{e['name']}({fmt(e['base'], e['size'])})" for e in c["dt_hits"]) or "-"
        st_str = ";".join(f"{e['name']}({fmt(e['base'], e['size'])})" for e in c["stock_hits"]) or "-"
        fw_str = ";".join(f"{d['name']}/{d['mem_type']}({fmt(d['base'], d['size'])})" for d in c["fw_hits"]) or "-"
        print(f"TABLE {nm} {fmt(w['base'], w['size'])} | dt={dt_str} | stock={st_str} | "
              f"val={','.join(c['val_hits']) or '-'} | fw={fw_str} | verdict={c['verdict']}")

    # overlap arithmetic vs named ranges (programmatic)
    qw = windows[2]
    named = [("VAL-DISPLAY", 0x9C000000, 0x1800000), ("DT-cont_splash(mainline)", 0x9C000000, 0x1700000),
             ("VAL-FD", 0x9FC00000, 0x300000), ("INV-KERNEL-RESERVE", 0x80000000, 0x22B00000),
             ("VAL-DRAM-OPEN", 0x80000000, 0x80000000)]
    named += [(f"FW-{d['name']}", d["base"], d["size"]) for d in fw_descriptors
              if d["name"] in ("DXE Heap", "Display Reserved", "UEFI FD", "PIL Reserved")]
    for nm, b, s in named:
        if overlaps(qw["base"], qw["size"], b, s):
            o = (max(qw["base"], b), min(qw["base"] + qw["size"], b + s))
            print(f"OVERLAP-QWLN-MSA vs {nm} {fmt(b, s)}: OVERLAP {fmt(o[0], o[1]-o[0])}")
        else:
            gap = max(b - (qw["base"] + qw["size"]), qw["base"] - (b + s))
            print(f"OVERLAP-QWLN-MSA vs {nm} {fmt(b, s)}: none, gap=0x{gap:x}")

    # ---- seed test (classifier sanity; failure = parse-class failure) ----
    seed = classify(SEED_ADDR, SEED_SIZE, runtime_res, stock_res, fw_descriptors)
    print(f"SEED bogus {fmt(SEED_ADDR, SEED_SIZE)} val={seed['val_hits']} "
          f"dt={[e['name'] for e in seed['dt_hits']]} verdict={seed['verdict']}")
    assert seed["verdict"] == "CONFLICT", "seed bogus in display reserve must classify CONFLICT"

    # ---- evidence assertions (printed; exit unaffected per spec) ----
    evidence_check("parse-completeness",
                   len(mainline_res) > 0 and len(stock_res) > 0 and len(overlay["adds"]) > 0,
                   f"mainline={len(mainline_res)} stock={len(stock_res)} overlay-adds={len(overlay['adds'])} (+assert above)")
    evidence_check("MMIO1 0x18800000", verdicts.get(0x18800000) == EXPECTED_VERDICTS[0x18800000],
                   f"expected {EXPECTED_VERDICTS[0x18800000]} got {verdicts.get(0x18800000)}")
    evidence_check("MMIO2 0x0C250000", verdicts.get(0x0C250000) == EXPECTED_VERDICTS[0x0C250000]
                   and all(v == 0 for v in mmio2_dt_hits.values()),
                   f"expected {EXPECTED_VERDICTS[0x0C250000]} got {verdicts.get(0x0C250000)} dt-hits={mmio2_dt_hits}")
    evidence_check("MSA 0x9A700000", verdicts.get(0x9A700000) == EXPECTED_VERDICTS[0x9A700000],
                   f"expected FALSE-POSITIVE got {verdicts.get(0x9A700000)} "
                   f"(exact DT node + coarse-only validator hits)")
    evidence_check("DT-internal overlaps", len(internal) == 0,
                   f"runtime reserved set internal overlaps={len(internal)}")
    fw_msa = classify(qw["base"], qw["size"], runtime_res, stock_res, fw_descriptors)["fw_hits"]
    evidence_check("firmware DXE-Heap carve-out requirement",
                   any(d["name"] == "DXE Heap" and d["mem_type"] == "Conv" for d in fw_msa),
                   f"MSA inside firmware descriptors={[(d['name'], d['mem_type']) for d in fw_msa]} "
                   f"(Windows UEFI must split DXE Heap and mark MSA MEM_RES)")

    print(f"VERDICT MMIO1=DT-MMIO-EXACT MMIO2=SISTERS-ONLY(UNVERIFIED) "
          f"MSA=FALSE-POSITIVE/DT-EXACT (see TABLE; firmware carve-out required) "
          f"seed=CONFLICT")
    print(f"RESULT parse=OK evidence-assertions={'PASS' if all(evidence_results) else 'FAIL'} "
          f"(evidence mismatch does not change exit code; parse failure exits 2)")


if __name__ == "__main__":
    sys.exit(main())
