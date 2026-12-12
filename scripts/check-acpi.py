#!/usr/bin/env python3
"""ACPI verification harness for Galaxy A71 DSDT. Stdlib only.

Checks vs mainline sm7150 DTS/DTSI (+ Lineage overlay if passed):
  1. iasl compile (errors+warnings are hard gates; remarks WARN)
  2. duplicate Device()/Name()/Method()/Alias() full paths in DSL
  3. _CRS Memory32Fixed overlaps (each other + reserved map)
  4. DSL base addresses present in DTS reg properties (UNMATCHED = WARN)
  5. DSL Interrupt() numbers vs DTS GIC_SPI/GIC_PPI (ACPI = SPI+32);
     pool extended (v2) with PDC-translated SPIs from <&pdc N> refs
  5b. PDC-routed wake IRQs: <&pdc hw> -> qcom,pdc-ranges -> SPI -> ACPI
  5c. (v3) Per-device IRQ trigger/polarity: DSL Interrupt() vs DT node
      interrupts/interrupts-extended (mapped by MMIO base; PDC subset via
      5b translation, GIC subset direct); unmapped devices = SKIP/WARN
  5d. (v3) _CLS format: Package of exactly 3 ints (integer form FAILs)
  5e. (v5; v7 stock-aware; v8 split-aware) Per-device GIC IRQ completeness
       (exact-set): expected = DT GIC_SPI entries (ACPI=SPI+32) of the
       MMIO-mapped DT node(s), preferring the stock set (--stock-dts) over
       mainline when a stock node at the same base carries direct-GIC
       entries; v8: when the DSL device's first window exactly matches one
       reg entry of a multi-reg node and covers only a proper subset of
       its reg-names, expected restricts to the interrupt-names paired
       with the covered reg-names (first '-'-token stem); actual = DSL
       Interrupt() numbers minus v2 PDC-routed numbers; missing/extra FAIL
  6. PSUB in DSL vs SUBSYS_<PSUB> in Moorea INF patch
  7. Moorea common tables (--moorea DIR): hardcoded addrs, reserved-map
     collisions, Namepath devices absent from DSDT, bad checksums.

Output: PASS/FAIL/WARN lines. Exit 1 on any FAIL (or any WARN with
--strict). Reserved map (v4, QWLN-AUDIT recipe): hard-reserved FD +
DISPLAY only, union DT reserved-memory set parsed from DTS inputs;
DRAM-open tuple removed, kernel reserve deliberately not added (see
RESERVED below).
"""
import argparse
import atexit
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

# v4 hard-reserved map (QWLN-AUDIT.md recipe): FD + DISPLAY only.
# DRAM-open tuple (0x80000000+) removed: DRAM base is memory existence,
# not a reservation. Kernel reserve 0x80000000+0x22B00000 deliberately
# NOT added: dropped XBL coarse container (hakios MemoryMapLib.c:3-9,
# QWLN-AUDIT.md Q2), already subsumed by its PIL/DXE/FD/DISPLAY parts.
# DT reserved-memory nodes (parse_dt_reserved) are DT-owned, not hits.
RESERVED = [
    ("FD", 0x9FC00000, 0x9FC00000 + 0x300000),
    ("DISPLAY_RESERVE", 0x9C000000, 0x9C000000 + 0x1800000),
]
EXPECTED_MOOREA_TABLES = ["FACP", "APIC", "IORT", "GTDT", "PPTT", "CSRT", "MCFG", "DBG2", "FACS"]

counts = {"PASS": 0, "FAIL": 0, "WARN": 0}


def emit(status, check, msg):
    counts[status] += 1
    print(f"{status} {check} {msg}".rstrip())


def parse_int(tok):
    tok = tok.strip()
    try:
        if re.fullmatch(r"0[xX][0-9a-fA-F]+", tok):
            digits = tok[2:].lstrip("0") or "0"
            if len(digits) > 16:  # >64-bit: invalid; never materialize (hex skips int limit)
                return None
            return int(digits, 16)
        if re.fullmatch(r"\d+", tok):
            digits = tok.lstrip("0") or "0"
            if len(digits) > 20:
                return None
            v = int(digits, 10)
            return v if v <= 0xFFFFFFFFFFFFFFFF else None
    except ValueError:  # >4300-digit decimal (CPython int limit): invalid, not a crash
        return None
    return None


def blank_comments(text):
    """Blank /* */ and // comments, preserving newlines (line numbers stay true)."""
    # ponytail: str.find scan, linear even on unterminated /* runs (regex was quadratic)
    parts = []
    i = 0
    while True:
        j = text.find("/*", i)
        if j < 0:
            parts.append(text[i:])
            break
        k = text.find("*/", j + 2)
        parts.append(text[i:j])
        if k < 0:  # unterminated: blank to EOF
            parts.append("\n" * text.count("\n", j))
            break
        parts.append("\n" * text.count("\n", j, k + 2))
        i = k + 2
    text = "".join(parts)
    out = []
    for line in text.splitlines():
        # cut // outside of a quoted string (find-scan, not per-char)
        in_str = False
        cut = len(line)
        i = 0
        while i < len(line):
            q = line.find('"', i)
            s = line.find("//", i)
            if s >= 0 and (q < 0 or s < q):
                if not in_str:
                    cut = s
                    break
                i = s + 2
                continue
            if q < 0:
                break
            in_str = not in_str
            i = q + 1
        out.append(line[:cut])
    return "\n".join(out)


def line_of(text, offset):
    return text.count("\n", 0, offset) + 1


# ---------------- DTS parsing ----------------

def parse_dts(files):
    bases = {}      # addr -> (file, line)
    ranges = []     # (start, end)
    spi, ppi = set(), set()
    for path in files:
        raw = Path(path).read_text(errors="ignore")
        text = blank_comments(raw)
        for m in re.finditer(r"\breg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", text, re.S):
            line = line_of(text, m.start())
            for entry in re.findall(r"<([^>]*)>", m.group(1)):
                toks = entry.split()
                vals = [parse_int(t) for t in toks]
                if not toks or any(v is None for v in vals):
                    continue  # macro / unparsed entry: skip, never guess
                if len(vals) >= 4:
                    addr = (vals[0] << 32) | vals[1]
                    size = (vals[2] << 32) | vals[3]
                elif len(vals) == 3:
                    addr = (vals[0] << 32) | vals[1]
                    size = vals[2]
                elif len(vals) == 2 and vals[0] == 0:
                    # #address-cells=2 #size-cells=0 child (e.g. SWR slaves): <hi lo>
                    addr, size = vals[1], 0
                elif len(vals) == 2:
                    addr, size = vals[0], vals[1]
                else:
                    addr, size = vals[0], 0
                bases.setdefault(addr, (str(path), line))
                ranges.append((addr, addr + max(size, 1)))
        for m in re.finditer(r"\binterrupts(?:-extended)?\s*=\s*((?:<[^>]*>\s*,?\s*)+);", text, re.S):
            body = m.group(1)
            for grp, dest in (("GIC_SPI", spi), ("GIC_PPI", ppi)):
                for n in re.findall(rf"\b{grp}\s+(\d+)", body):
                    v = parse_int(n)
                    if v is not None:
                        dest.add(v)
    return bases, ranges, spi, ppi


def parse_pdc(files):
    """Parse qcom,pdc-ranges triples + <&pdc_label N> refs (v2).

    Triple = (pin_base, parent_base, cnt). Driver semantics
    (qcom-pdc.c pin_to_hwirq): parent_hwirq = parent_base + (pin - pin_base).
    Returns (ranges, refs): ranges=[(pin,parent,cnt,file,line)],
    refs={hw: (file, line)} (first ref wins).
    """
    texts, labels, ranges = {}, set(), []
    for path in files:
        text = blank_comments(Path(path).read_text(errors="ignore"))
        texts[path] = text
        for m in re.finditer(r"qcom,pdc-ranges\s*=\s*((?:<[^>]*>\s*,?\s*)+);", text):
            vals = [parse_int(t) for e in re.findall(r"<([^>]*)>", m.group(1)) for t in e.split()]
            if len(vals) % 3 or any(v is None for v in vals):
                continue  # macro / unparsed entry: skip, never guess
            ranges += [(vals[i], vals[i + 1], vals[i + 2], str(path), line_of(text, m.start()))
                       for i in range(0, len(vals), 3)]
            headers = list(re.finditer(r"(?m)^\s*([A-Za-z_][\w]*)\s*:\s*[^\n{]*\{\s*$",
                                       text[:m.start()]))
            if headers:
                labels.add(headers[-1].group(1))
    if not labels:
        labels = {"pdc"}
    refs = {}
    pat = re.compile(r"<&(" + "|".join(sorted(map(re.escape, labels))) + r")\s+(\d+)\b")
    for path, text in texts.items():
        for m in pat.finditer(text):
            v = parse_int(m.group(2))
            if v is not None:
                refs.setdefault(v, (str(path), line_of(text, m.start())))
    return ranges, refs


def pdc_hw_to_spi(hw, ranges):
    for pin, parent, cnt, _, _ in ranges:
        if pin <= hw < pin + cnt:
            return parent + (hw - pin)
    return None


def in_ranges(addr, ranges):
    return any(s <= addr < e for s, e in ranges)


# ---------------- DT node parsing (v3) ----------------
# Flag values: include/dt-bindings/interrupt-controller/irq.h:13-18 (local
# mainline tree): NONE=0 EDGE_RISING=1 EDGE_FALLING=2 EDGE_BOTH=(1|2)=3
# LEVEL_HIGH=4 LEVEL_LOW=8.
DT_IRQ_TYPE = {"IRQ_TYPE_NONE": 0, "IRQ_TYPE_EDGE_RISING": 1,
               "IRQ_TYPE_EDGE_FALLING": 2, "IRQ_TYPE_EDGE_BOTH": 3,
               "IRQ_TYPE_LEVEL_HIGH": 4, "IRQ_TYPE_LEVEL_LOW": 8}


def dt_flags_value(raw):
    if not raw:
        return None
    hits = [v for k, v in DT_IRQ_TYPE.items() if k in raw]
    if hits:
        out = 0
        for v in hits:
            out |= v
        return out
    vals = [parse_int(t) for t in re.split(r"[()\s|]+", raw)]
    vals = [v for v in vals if v is not None]
    return vals[-1] if vals else None


def parse_dt_nodes(files):
    """Per-node reg bases + direct interrupts/interrupts-extended entries.

    Node spans by header regex + brace matching; a node's direct body is
    its span with direct-child spans blanked, so nested child props never
    leak into the parent. Entries: {kind,num,flags,ctrl} where kind is
    gic-spi/gic-ppi (ACPI=SPI+32 / PPI+16 per v1), pdc (hw pin, translated
    by caller via qcom,pdc-ranges), or other (not compared).
    """
    nodes = []
    for path in files:
        text = blank_comments(Path(path).read_text(errors="ignore"))
        heads = []
        for m in re.finditer(r"((?:[A-Za-z_][\w]*\s*:\s*)*)([A-Za-z_][\w\-.,]*|/)(?:@([0-9a-fA-Fx]+))?\s*\{", text):
            op = m.end() - 1
            depth, close = 0, None
            for j in range(op, len(text)):
                if text[j] == "{":
                    depth += 1
                elif text[j] == "}":
                    depth -= 1
                    if depth == 0:
                        close = j
                        break
            if close is None:
                continue
            heads.append({"start": m.start(), "open": op, "close": close,
                          "name": m.group(2),
                          "labels": re.findall(r"([A-Za-z_][\w]*)\s*:", m.group(1) or ""),
                          "unit": m.group(3), "file": str(path),
                          "line": line_of(text, m.start())})
        for i, h in enumerate(heads):
            parent, best = None, None
            for j, o in enumerate(heads):
                if j != i and o["open"] < h["open"] and h["close"] < o["close"]:
                    if best is None or o["close"] - o["open"] < best:
                        best, parent = o["close"] - o["open"], j
            h["parent"] = parent
        for i, h in enumerate(heads):
            body = list(text[h["open"] + 1:h["close"]])
            for c in heads:
                if c["parent"] == i:
                    lo, hi = c["start"] - h["open"] - 1, c["close"] - h["open"] - 1
                    for k in range(max(lo, 0), min(hi, len(body) - 1) + 1):
                        if body[k] != "\n":
                            body[k] = " "
            h["body"] = "".join(body)
        nodes += heads
    # ponytail: qcom PDC controller label is "pdc" tree-wide; also honour any
    # label on a node carrying qcom,pdc-ranges. Upgrade if a second PDC appears.
    pdc_labels = {"pdc"} | {lab for n in nodes if "qcom,pdc-ranges" in n.get("body", "") for lab in n["labels"]}
    for n in nodes:
        bases = set()
        if n["unit"]:
            v = parse_int(n["unit"])
            if v is not None:
                bases.add(v)
        for m in re.finditer(r"\breg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", n["body"], re.S):
            for entry in re.findall(r"<([^>]*)>", m.group(1)):
                toks = entry.split()
                vals = [parse_int(t) for t in toks]
                if not toks or any(v is None for v in vals):
                    continue
                if len(vals) >= 4:
                    bases.add((vals[0] << 32) | vals[1])
                elif len(vals) == 3:
                    bases.add((vals[0] << 32) | vals[1])
                elif len(vals) == 2 and vals[0] == 0:
                    bases.add(vals[1])
                elif vals:
                    bases.add(vals[0])
        n["bases"] = bases
        entries = []
        for prop in ("interrupts", "interrupts-extended"):
            for m in re.finditer(rf"\b{prop}\s*=\s*((?:<[^>]*>\s*,?\s*)+);", n["body"], re.S):
                for grp in re.findall(r"<([^>]*)>", m.group(1)):
                    toks = grp.split()
                    ctrl = None
                    if toks and toks[0].startswith("&"):
                        ctrl, toks = toks[0][1:], toks[1:]
                    if not toks:
                        continue
                    kind = num = None
                    rest = []
                    if "GIC_SPI" in toks or "GIC_PPI" in toks:
                        tag = "GIC_SPI" if "GIC_SPI" in toks else "GIC_PPI"
                        i = toks.index(tag)
                        kind = "gic-spi" if tag == "GIC_SPI" else "gic-ppi"
                        num = parse_int(toks[i + 1]) if i + 1 < len(toks) else None
                        rest = toks[i + 2:]
                    elif ctrl in pdc_labels:
                        kind, num, rest = "pdc", parse_int(toks[0]), toks[1:]
                    elif not ctrl and len(toks) >= 3 and toks[0] in ("0", "1") and parse_int(toks[1]) is not None:
                        kind = "gic-spi" if toks[0] == "0" else "gic-ppi"
                        num, rest = parse_int(toks[1]), toks[2:]
                    else:
                        kind, num, rest = "other", parse_int(toks[0]), toks[1:]
                    entries.append({"kind": kind, "num": num,
                                    "flags": dt_flags_value(" ".join(rest)),
                                    "flags_raw": " ".join(rest), "ctrl": ctrl})
        n["irq_entries"] = entries
        n["desc"] = f"{n['labels'][0] + ': ' if n['labels'] else ''}{n['name']}" + \
            (f"@{n['unit']}" if n["unit"] else "") + f" ({Path(n['file']).name}:{n['line']})"
    return nodes


# ---------------- DSL parsing ----------------

TOKEN_RE = re.compile(
    r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
    r"|\b(Device|ThermalZone|PowerResource|Processor|Name|Method|Scope)\s*\(\s*([^,\)]+)"
    r"|([{}])"
)


def scan_paths(text):
    """Scope-aware full-path registry. Returns (paths->lines, top_devices, dups)."""
    clean = blank_comments(text)
    registry, dups, top_devices = {}, [], set()
    stack = []       # frames: path string or None (anon brace block)
    pending = None   # path to push on next '{'

    def cur():
        parts = [p for p in stack if p]
        return parts[-1] if parts else ""

    def register(path, line):
        if path in registry:
            dups.append((path, registry[path], line))
        else:
            registry[path] = line

    for m in TOKEN_RE.finditer(clean):
        tok = m.group(0)
        line = line_of(clean, m.start())
        if tok in "{}":
            if tok == "{":
                stack.append(pending)
                pending = None
            elif stack:
                stack.pop()
            continue
        if m.group(1):  # Alias(target, NAME)
            name = m.group(1)
            base = cur()
            register(f"{base}.{name}" if base else name, line)
            continue
        kind, arg = m.group(2), m.group(3).strip()
        arg = arg.strip('<>\\').strip() if kind == "Scope" else re.sub(r"[^A-Za-z0-9_]", "", arg)
        if kind in ("Device", "ThermalZone", "PowerResource", "Processor"):
            base = cur()
            path = f"{base}.{arg}" if base else arg
            register(path, line)
            if kind == "Device" and base == "_SB":
                top_devices.add(arg)
            pending = path
        elif kind == "Method":
            base = cur()
            path = f"{base}.{arg}" if base else arg
            register(path, line)
            pending = path
        elif kind == "Name":
            base = cur()
            register(f"{base}.{arg}" if base else arg, line)
        elif kind == "Scope":
            full = arg if arg.startswith("_") or not cur() else f"{cur()}.{arg.lstrip('\\')}"
            pending = full.lstrip("\\")
            if pending.startswith("_SB"):
                pending = "_SB" + pending[3:]
    return registry, top_devices, dups


def device_contexts(text):
    """(offset, devname) for every Device( so a resource can be attributed."""
    return [(m.start(), m.group(1)) for m in re.finditer(r"\bDevice\s*\(\s*([A-Za-z0-9_]+)", text)]


def dev_at(ctx, offset):
    name = "?"
    for off, n in ctx:
        if off < offset:
            name = n
        else:
            break
    return name


# ---------------- DSL device tree / descriptors (v3) ----------------

def dsl_device_tree(clean):
    """Device spans with full paths + parent links (brace-stack scan)."""
    devs, stack, pending, pending_scope = [], [], None, None

    def cur_path():
        return stack[-1][0] if stack else ""

    for m in re.finditer(r"\bScope\s*\(\s*([^,\)]+)|\bDevice\s*\(\s*([A-Za-z0-9_]+)\s*\)|[{}]", clean):
        tok = m.group(0)
        if tok in "{}":
            if tok == "{":
                if pending is not None:
                    name, path, start, parent = pending
                    devs.append({"name": name, "path": path, "start": start,
                                 "open": m.start(), "close": len(clean), "parent": parent})
                    stack.append([path, len(devs) - 1])
                    pending = None
                elif pending_scope is not None:
                    stack.append([pending_scope, None])
                    pending_scope = None
                else:
                    stack.append([cur_path(), None])
            elif stack:
                _, idx = stack.pop()
                if idx is not None:
                    devs[idx]["close"] = m.start() + 1
            continue
        if m.group(1) is not None:  # Scope(arg)
            a = m.group(1).strip().strip("<>").strip().lstrip("\\")
            pending_scope = a if a.startswith("_SB") or not cur_path() else f"{cur_path()}.{a}"
            continue
        name, base = m.group(2), cur_path()
        parent = next((idx for _, idx in reversed(stack) if idx is not None), None)
        pending = (name, f"{base}.{name}" if base else name, m.start(), parent)
    return devs


def innermost_dev(devs, offset):
    best = None
    for i, d in enumerate(devs):
        if d["start"] <= offset < d["close"]:
            if best is None or d["close"] - d["start"] < devs[best]["close"] - devs[best]["start"]:
                best = i
    return best


def dsl_descriptors(clean):
    """Interrupt(...) descriptors: [{num,trigger,polarity,offset,line}]."""
    out = []
    for m in re.finditer(r"Interrupt\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*\{\s*([^}]*)\}", clean):
        args = [a.strip() for a in m.group(1).split(",")]
        trig = args[1] if len(args) > 1 else ""
        pol = args[2] if len(args) > 2 else ""
        for tok in re.findall(r"0[xX][0-9A-Fa-f]+|\d+", m.group(2)):
            v = parse_int(tok)
            if v is None:
                continue  # oversize int: FAIL already emitted by main() irq scan
            out.append({"num": v, "trigger": trig, "polarity": pol,
                        "offset": m.start(), "line": line_of(clean, m.start())})
    return out


def dt_expected(flags):
    """DT flags value -> (DSL trigger, DSL polarity|None=any). None=undecodable."""
    return {4: ("Level", "ActiveHigh"), 8: ("Level", "ActiveLow"),
            1: ("Edge", "ActiveHigh"), 2: ("Edge", "ActiveLow"),
            3: ("Edge", None)}.get(flags)  # EDGE_BOTH: polarity unspecified


def dt_source_tag(path):
    """Source-set tag for a DT input file (v5 completeness): which tree the
    expected set came from, printed per device. Defaults are the mainline
    tree (sm7150.dtsi + board dts) and the stock overlay r07 (linux-android)."""
    s = str(path)
    if "linux-android" in s:
        return "stock-overlay"
    if "linux-mainline" in s:
        return "mainline"
    return "input"


def _split_top(s):
    parts, depth, cur = [], 0, []
    for ch in s:
        if ch in "([{":
            depth += 1
        elif ch in ")]}":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    if "".join(cur).strip():
        parts.append("".join(cur))
    return parts


_BRACE_RE = re.compile(r"[{}]")


def _match_brace(text, op):
    depth = 0
    for m in _BRACE_RE.finditer(text, op):
        if m.group() == "{":
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                return m.start()
    return None


def parse_cls(clean):
    """All Name(_CLS,...) forms: [{offset,line,ok,detail}]. Package-of-3-ints only PASSes."""
    out = []
    for m in re.finditer(r"\bName\s*\(\s*_CLS\s*,\s*", clean):
        line, rest = line_of(clean, m.start()), clean[m.end():]
        pm = re.match(r"Package\s*\(\s*([^)]*)\)\s*\{", rest)
        if pm:
            hop = rest.find("{", pm.start())
            hclose = _match_brace(rest, hop)
            inner = rest[hop + 1:hclose] if hclose is not None else ""
            elems = [e.strip() for e in _split_top(inner)] if inner.strip() else []

            def as_int(t):
                return {"Zero": 0, "One": 1}.get(t, parse_int(t))

            dtok = pm.group(1).strip()
            declared = as_int(dtok) if dtok else None
            all_int = bool(elems) and all(as_int(e) is not None for e in elems)
            ok = all_int and len(elems) == 3 and (declared is None or declared == 3)
            detail = (f"Package declared={dtok or 'implicit'} elements={len(elems)} "
                      f"ints={all_int} {{{inner.strip()[:60]}}}")
            out.append({"offset": m.start(), "line": line, "ok": ok, "detail": detail})
        elif re.match(r"(0[xX][0-9A-Fa-f]+|\d+|Zero|One)\b", rest):
            out.append({"offset": m.start(), "line": line, "ok": False,
                        "detail": "integer form, Package required (iasl Error 6105 form)"})
        else:
            out.append({"offset": m.start(), "line": line, "ok": False,
                        "detail": f"non-Package form: {rest.strip()[:60]}"})
    return out


def _reg_ranges(body):
    """(addr,size) list from a DT node's direct-body reg= entries."""
    out = []
    for m in re.finditer(r"\breg\s*=\s*((?:<[^>]*>\s*,?\s*)+);", body, re.S):
        for entry in re.findall(r"<([^>]*)>", m.group(1)):
            toks = entry.split()
            vals = [parse_int(t) for t in toks]
            if not toks or any(v is None for v in vals):
                continue  # macro / unparsed entry: skip, never guess
            if len(vals) >= 4:
                addr, size = (vals[0] << 32) | vals[1], (vals[2] << 32) | vals[3]
            elif len(vals) == 3:
                addr, size = (vals[0] << 32) | vals[1], vals[2]
            elif len(vals) == 2 and vals[0] == 0:
                addr, size = vals[1], 0
            elif len(vals) == 2:
                addr, size = vals[0], vals[1]
            elif vals:
                addr, size = vals[0], 0
            else:
                continue
            if size:
                out.append((addr, size))
    return out


def parse_dt_reserved(files, dt_nodes=None):
    """DT reserved set (v4): direct children of reserved-memory{} nodes,
    plus overlay __overlay__ children of fragment(s) whose __symbols__
    entry is reserved_memory (overlay r07 fragment@50 adds). Reuses
    parse_dt_nodes spans/parents; reg sizes re-parsed from direct bodies.
    Deduped by (name,base,size): overlay re-adds of the same named node
    (e.g. ramoops) are one claim, not two. Returns [{name,base,size,
    file,line,desc}] sorted by base.
    ponytail: fragment reg overrides (@52-@64 in r07, e.g. wlan_msa_mem)
    are not applied -- mainline already models their runtime values
    (sm7150.dtsi:285-289, QWLN-AUDIT.md Q1). Upgrade if a runtime DT
    diverges from mainline modelling.
    """
    nodes = dt_nodes if dt_nodes is not None else parse_dt_nodes(files)
    sym_frags = {}
    for path in files:
        text = blank_comments(Path(path).read_text(errors="ignore"))
        frags = set()
        for m in re.finditer(r"\breserved_memory\s*=\s*((?:\"[^\"]*\"\s*,?\s*)+)", text):
            frags |= set(re.findall(r"/fragment@(\d+):target:0", m.group(1)))
        sym_frags[str(path)] = frags

    # parse_dt_nodes parent indices are file-local (heads list per file);
    # group by file before walking, else file 2+ parents point into file 1.
    groups = {}
    for n in nodes:
        groups.setdefault(n["file"], []).append(n)

    def ancestors(n):
        group = groups.get(n["file"], [])
        out, i = [], n.get("parent")
        seen = set()
        while i is not None and 0 <= i < len(group) and i not in seen:
            seen.add(i)
            out.append(group[i])
            i = group[i].get("parent")
        return out

    out, seen_keys = [], set()
    for n in nodes:
        anc = ancestors(n)
        direct = anc[0]["name"] if anc else None
        is_res_child = direct == "reserved-memory"
        is_overlay_add = (
            direct == "__overlay__" and len(anc) >= 2
            and anc[1]["name"] == "fragment"
            and (anc[1].get("unit") or "") in sym_frags.get(n["file"], set()))
        if not (is_res_child or is_overlay_add):
            continue
        for base, size in _reg_ranges(n.get("body", "")):
            key = (n["name"], base, size)
            if key in seen_keys:
                continue
            seen_keys.add(key)
            out.append({"name": n["name"], "labels": n["labels"], "base": base,
                        "size": size, "file": n["file"], "line": n["line"],
                        "desc": n.get("desc", n["name"])})
    return sorted(out, key=lambda e: (e["base"], e["size"], e["name"]))


def reserved_hit(start, end=None):
    """Hard-reserved hit only (v4): FD / DISPLAY_RESERVE from RESERVED."""
    end = start + 1 if end is None else end
    for name, s, e in RESERVED:
        if start < e and s < end:
            return name, s, e
    return None


def dt_reserved_classify(start, end, dt_reserved):
    """(hits, exact, inside, partial) vs DT reserved set for [start,end).
    exact: window == node; inside: window contained in node (incl. exact);
    partial: overlaps a node but extends outside it."""
    hits = [n for n in dt_reserved
            if start < n["base"] + n["size"] and n["base"] < end]
    exact = [n for n in hits if n["base"] == start and n["base"] + n["size"] == end]
    inside = [n for n in hits if n["base"] <= start and end <= n["base"] + n["size"]]
    partial = [n for n in hits if n not in inside]
    return hits, exact, inside, partial


# ---------------- Moorea ----------------

def moorea_tables(mdir, iasl):
    mdir = Path(mdir)
    dec = mdir / "Decompiled"
    if dec.is_dir() and list(dec.glob("*.dsl")):
        return {p.stem.upper(): p.read_text(errors="ignore") for p in sorted(dec.glob("*.dsl"))}
    amls = sorted(mdir.glob("*.aml"))
    if not amls or not iasl:
        return {}
    out = {}
    with tempfile.TemporaryDirectory() as td:
        for aml in amls:
            try:
                r = subprocess.run([iasl, "-d", "-p", td + "/" + aml.stem, str(aml)],
                                   capture_output=True, text=True, errors="replace", timeout=10)
            except (OSError, subprocess.TimeoutExpired):
                continue
            dsl = Path(td) / (aml.stem + ".dsl")
            if r.returncode == 0 and dsl.exists():
                out[aml.stem.upper()] = dsl.read_text(errors="ignore")
    return out


def moorea_addrs(text):
    addrs = set()
    for h in re.findall(r"(?m)^.*\bAddress\s*:\s*([0-9A-Fa-f]{8,16})\s*$", text):
        v = int(h, 16)
        if v and v != 0xFFFFFFFFFFFFFFFF:
            addrs.add(v)
    for lo, hi in re.findall(r"MMIO Base Address Low\s*:\s*([0-9A-Fa-f]+).*?MMIO Base Address High\s*:\s*([0-9A-Fa-f]+)", text, re.S):
        v = (int(hi, 16) << 32) | int(lo, 16)
        if v:
            addrs.add(v)
    return sorted(addrs)  # CSRT sentinels (>4G) kept: they classify as unmatched below


# ---------------- main ----------------

def default_dts(root):
    qcom = Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")
    cands = [qcom / "sm7150.dtsi", qcom / "sm7150-samsung-a71.dts", qcom / "sm7150-samsung-a715f.dts",
             Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts")]
    return [str(p) for p in cands if p.exists()]


def default_stock_dts(root):
    """Stock (downstream) DT files for 5e preference (v7), auto-located
    when present. SoC + USB + camera files: they carry the stock
    glue/dwc3 hierarchy the mainline USB node models and the stock
    camera nodes (CPAS at 0xAC40000 SPI459, CCI0/1) mainline lacks
    (CAMP-AUDIT; sdmmagpie.dtsi's #include of the camera file is not
    followed by the parser, so it must be listed explicitly). Absent
    at runtime => no stock preference, mainline tags/set apply."""
    qcom = Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom")
    cands = [qcom / "sdmmagpie.dtsi", qcom / "sdmmagpie-usb.dtsi",
             qcom / "sdmmagpie-camera.dtsi"]
    return [str(p) for p in cands if p.exists()]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("dsl", nargs="?", help="DSL or AML path (default: <root>/acpi/a71.dsl); .aml is disassembled via iasl -d then checked as DSL")
    ap.add_argument("--dts", action="append", metavar="PATH|DIR",
                    help="DTS/DTSI file or dir; repeatable (default: auto-located mainline + overlay r07)")
    ap.add_argument("--stock-dts", action="append", metavar="PATH|DIR|off",
                    help="Stock DTS/DTSI file or dir for 5e completeness preference; repeatable "
                         "(default: auto-located sdmmagpie.dtsi + sdmmagpie-usb.dtsi + "
                         "sdmmagpie-camera.dtsi in the linux-android tree if present; "
                         "'--stock-dts off' disables the auto-default)")
    ap.add_argument("--patch", help="Moorea SUBSYS patch (default: <root>/patches/moorea-a71-subsys.patch)")
    ap.add_argument("--moorea", metavar="DIR",
                    help="Silicium-ACPI Moorea dir (default: <root>/tmp/phase-acpi-check/Silicium-ACPI/Silicon/Qualcomm/Moorea if present)")
    ap.add_argument("--strict", action="store_true", help="exit 1 on WARN too")
    args = ap.parse_args(argv)

    root = Path(__file__).resolve().parent.parent
    if not (root / "acpi" / "a71.dsl").exists():
        root = Path.cwd()
    dsl_path = Path(args.dsl).resolve() if args.dsl else root / "acpi" / "a71.dsl"
    patch_path = Path(args.patch) if args.patch else root / "patches" / "moorea-a71-subsys.patch"
    moorea_explicit = args.moorea is not None
    moorea_dir = Path(args.moorea) if moorea_explicit else \
        root / "tmp/phase-acpi-check/Silicium-ACPI/Silicon/Qualcomm/Moorea"

    if not dsl_path.exists():
        emit("FAIL", "input", f"dsl not found: {dsl_path}")
        return 1
    compile_path = dsl_path
    aml_input = dsl_path.suffix.lower() == ".aml" or (args.dsl and Path(args.dsl).suffix.lower() == ".aml")
    if aml_input:
        iasl_bin = shutil.which("iasl")
        if not iasl_bin:
            emit("FAIL", "aml", "iasl not found on PATH; cannot disassemble .aml input (install acpica-tools)")
            return 1
        if not dsl_path.is_file():
            emit("FAIL", "aml", f"AML input not a regular file: {dsl_path}")
            return 1
        try:
            aml_size = dsl_path.stat().st_size
        except OSError as e:
            emit("FAIL", "aml", f"AML input cannot be stat'ed: {dsl_path}: {e}")
            return 1
        if aml_size > 4 * 1024 * 1024:
            emit("FAIL", "aml", f"AML input oversize ({aml_size} bytes > 4194304): {dsl_path}")
            return 1
        aml_td = tempfile.mkdtemp(prefix="check-acpi-aml-")
        atexit.register(shutil.rmtree, aml_td, ignore_errors=True)
        print(f"INFO input aml={dsl_path}")
        try:
            # ponytail: 2s (was 4s): legit disasm ~0.01s; BOMB-1 total >5s with 4s+§1.
            r = subprocess.run([iasl_bin, "-d", "-p", aml_td + "/out", str(dsl_path)],
                               capture_output=True, text=True, errors="replace", timeout=2)
        except (OSError, subprocess.TimeoutExpired) as e:
            emit("FAIL", "aml", f"iasl -d failed to run on {dsl_path}: {e}")
            return 1
        dis = Path(aml_td) / "out.dsl"
        if r.returncode == 0 and dis.exists() and dis.stat().st_size > 4 * 1024 * 1024:
            emit("FAIL", "aml", f"AML disassembly oversize ({dis.stat().st_size} bytes): {dsl_path}")
            return 1
        if r.returncode != 0 or not dis.exists():
            out = ((r.stdout or "") + (r.stderr or "")).strip().splitlines()
            tail = out[-1] if out else "no output"
            emit("FAIL", "aml", f"iasl -d could not disassemble AML input rc={r.returncode}: {tail}")
            return 1
        dsl_text = dis.read_text(errors="ignore")
        compile_path = dis
        print(f"INFO input aml-disassembled={dis} bytes={len(dsl_text)}")
    else:
        dsl_text = dsl_path.read_text(errors="ignore")
        print(f"INFO input dsl={dsl_path}")

    # DTS inputs
    dts_files = []
    if args.dts:
        for p in args.dts:
            pp = Path(p)
            if pp.is_dir():
                dts_files += [str(x) for x in sorted(pp.glob("*.dts")) + sorted(pp.glob("*.dtsi"))]
            elif pp.exists():
                dts_files.append(str(pp))
            else:
                emit("FAIL", "input", f"--dts not found: {p}")
    else:
        dts_files = default_dts(root)
    if not dts_files:
        emit("FAIL", "input", "no DTS reference files located (pass --dts)")
    for f in dts_files:
        print(f"INFO input dts={f}")
    dts_bases, dts_ranges, spi, ppi = parse_dts(dts_files) if dts_files else ({}, [], set(), set())
    print(f"INFO dts reg_bases={len(dts_bases)} spi={len(spi)} ppi={sorted(ppi)}")
    pdc_ranges, pdc_refs = parse_pdc(dts_files) if dts_files else ([], {})
    pdc_acpi = {}  # ACPI num -> (hw, spi, (file,line) ref, range tuple)
    for hw, ref in sorted(pdc_refs.items()):
        spi_no = pdc_hw_to_spi(hw, pdc_ranges)
        rng = next((r for r in pdc_ranges if r[0] <= hw < r[0] + r[2]), None)
        if spi_no is not None and rng:
            pdc_acpi[spi_no + 32] = (hw, spi_no, ref, rng)
    print(f"INFO dts pdc_ranges={[(r[0], r[1], r[2]) for r in pdc_ranges]} "
          f"pdc_refs={sorted(pdc_refs)} pdc_acpi={sorted(pdc_acpi)}")
    dt_nodes = parse_dt_nodes(dts_files) if dts_files else []
    print(f"INFO dts nodes={len(dt_nodes)} with_irqs={sum(1 for n in dt_nodes if n['irq_entries'])}")
    dt_reserved = parse_dt_reserved(dts_files, dt_nodes) if dts_files else []
    print(f"INFO dts reserved_nodes={len(dt_reserved)} "
          f"hard_reserved={[(n, hex(s), hex(e - s)) for n, s, e in RESERVED]} "
          f"dt_reserved={[(n['name'], hex(n['base']), hex(n['size'])) for n in dt_reserved]}")

    # Stock DT inputs (v7, 5e only): parsed separately, never unioned into
    # the mainline pools above. Explicit --stock-dts replaces the
    # auto-default; 'off' disables it. Files already in --dts are not
    # parsed twice (they keep their mainline tag in 5e).
    stock_files = []
    if args.stock_dts:
        if args.stock_dts != ["off"]:
            for p in args.stock_dts:
                pp = Path(p)
                if pp.is_dir():
                    stock_files += [str(x) for x in sorted(pp.glob("*.dts")) + sorted(pp.glob("*.dtsi"))]
                elif pp.exists():
                    stock_files.append(str(pp))
                else:
                    emit("FAIL", "input", f"--stock-dts not found: {p}")
    else:
        stock_files = default_stock_dts(root)
    stock_files = [f for f in dict.fromkeys(stock_files) if f not in dts_files]
    for f in stock_files:
        print(f"INFO input stock-dts={f}")
    stock_nodes = parse_dt_nodes(stock_files) if stock_files else []
    print(f"INFO stock-dts nodes={len(stock_nodes)} with_irqs={sum(1 for n in stock_nodes if n['irq_entries'])}")

    # 1. iasl
    iasl = shutil.which("iasl")
    if not iasl:
        emit("FAIL", "iasl", "iasl not found on PATH; install acpica-tools (no result is trustworthy without it)")
    else:
        try:
            with tempfile.TemporaryDirectory() as td:
                r = subprocess.run([iasl, "-vw", "6035", "-p", td + "/DSDT", str(compile_path)],
                                   capture_output=True, text=True, errors="replace", timeout=2)
                out = r.stdout + r.stderr
        except (OSError, subprocess.TimeoutExpired) as e:
            emit("FAIL", "iasl", f"iasl compile failed to run within 2s on {compile_path}: {e}")
        else:
            m = re.search(r"Compilation successful\.?\s*(\d+) Errors?, (\d+) Warnings?, (\d+) Remarks?", out)
            if m:
                errs, warns, remarks = (int(x) for x in m.groups())
            else:
                lines = out.splitlines()
                errs = sum(1 for l in lines if l.startswith("Error"))
                warns = sum(1 for l in lines if l.startswith("Warning"))
                remarks = sum(1 for l in lines if l.startswith("Remark"))
            codes = re.findall(r"^(?:Error|Warning|Remark)\s+(\d+)", out, re.M)
            if errs:
                emit("FAIL", "iasl", f"{errs} compile errors (codes {codes})")
            if warns:
                emit("FAIL", "iasl", f"{warns} compile warnings as hard gate (codes {codes}); first: " +
                     next((l.strip() for l in out.splitlines() if l.startswith("Warning")), "?"))
            if remarks:
                emit("WARN", "iasl", f"{remarks} remarks (gate is 0 for 'perfect'); codes {codes}")
            if not errs and not warns:
                emit("PASS", "iasl", f"0 errors 0 warnings ({out.strip().splitlines()[-1] if out.strip() else ''})")

    # 2. duplicate paths
    registry, top_devices, dups = scan_paths(dsl_text)
    for path, l1, l2 in dups:
        emit("FAIL", "duplicate", f"{path} defined at lines {l1} and {l2}")
    if not dups:
        emit("PASS", "duplicate", f"0 duplicate paths among {len(registry)} objects")

    # resources from DSL
    clean = blank_comments(dsl_text)
    ctx = device_contexts(clean)
    mem32 = []
    for m in re.finditer(r"Memory32Fixed\s*\(\s*[^,]+,\s*(0[xX][0-9A-Fa-f]+|\d+)\s*,\s*(0[xX][0-9A-Fa-f]+|\d+)", clean):
        b, s = parse_int(m.group(1)), parse_int(m.group(2))
        if b is None or s is None:
            emit("FAIL", "dsl-int", f"{dev_at(ctx, m.start())} line{line_of(clean, m.start())} Memory32Fixed oversize/invalid integer skipped")
            continue
        mem32.append((b, s, dev_at(ctx, m.start()), line_of(clean, m.start())))
    irqs = []
    for m in re.finditer(r"Interrupt\s*\((?:[^()]|\([^()]*\))*\)\s*\{\s*([^}]*)\}", clean):
        for tok in re.findall(r"0[xX][0-9A-Fa-f]+|\d+", m.group(1)):
            v = parse_int(tok)
            if v is None:
                emit("FAIL", "dsl-int", f"{dev_at(ctx, m.start())} line{line_of(clean, m.start())} Interrupt() oversize/invalid integer ({len(tok)} digits) skipped")
                continue
            irqs.append((v, dev_at(ctx, m.start()), line_of(clean, m.start())))
    print(f"INFO dsl devices_top={sorted(top_devices)} mem32={len(mem32)} irqs={len(irqs)}")

    # 3. overlaps (v4 reserved map, QWLN-AUDIT recipe): hard-reserved
    #    FD/DISPLAY = FAIL; exact/contained DT-reserved node = PASS
    #    reserved-ok (DT-owned, e.g. QWLN wlan_msa_mem); partial DT
    #    overlap = FAIL; elsewhere free (PASS via summary below).
    #    Kernel reserve 0x80000000+0x22B00000 is NOT a fail input (see
    #    RESERVED comment: dropped XBL coarse container, QWLN-AUDIT Q2).
    if not dt_reserved:
        emit("WARN", "reserved-dt", "no DT reserved-memory nodes parsed from DTS inputs; DT-exact reserved-ok unavailable")
    noverlap = 0
    for i, (b1, s1, d1, l1) in enumerate(mem32):
        hit = reserved_hit(b1, b1 + s1)
        if hit:
            noverlap += 1
            emit("FAIL", "overlap-reserved", f"{d1} line{l1} [{b1:#010x}+{s1:#x}) hits {hit[0]} [{hit[1]:#010x}+{hit[2]-hit[1]:#x}) hard-reserved")
        else:
            _hits, exact, inside, partial = dt_reserved_classify(b1, b1 + s1, dt_reserved)
            if exact:
                n = exact[0]
                emit("PASS", "reserved-ok", f"{d1} line{l1} [{b1:#010x}+{s1:#x}) exact DT reserved node {n['name']} [{n['base']:#010x}+{n['size']:#x}) ({n['desc']})")
            elif inside:
                n = inside[0]
                emit("PASS", "reserved-ok", f"{d1} line{l1} [{b1:#010x}+{s1:#x}) inside DT reserved node {n['name']} [{n['base']:#010x}+{n['size']:#x}) ({n['desc']})")
            elif partial:
                noverlap += 1
                n = partial[0]
                emit("FAIL", "overlap-reserved", f"{d1} line{l1} [{b1:#010x}+{s1:#x}) partially overlaps DT reserved node {n['name']} [{n['base']:#010x}+{n['size']:#x}) ({n['desc']}); not an exact DT node match")
        for b2, s2, d2, l2 in mem32[i + 1:]:
            if b1 < b2 + s2 and b2 < b1 + s1:
                noverlap += 1
                emit("FAIL", "overlap", f"{d1} line{l1} [{b1:#x}+{s1:#x}) overlaps {d2} line{l2} [{b2:#x}+{s2:#x})")
    if not noverlap:
        emit("PASS", "overlap", f"0 overlaps among {len(mem32)} Memory32Fixed (incl. reserved map; hard=FD/DISPLAY, DT-reserved exact/contained=PASS)")

    # 4. DSL addrs in DTS
    dsl_bases = {b for b, _, _, _ in mem32}
    for b, s, d, l in mem32:
        if b in dts_bases:
            emit("PASS", "addr-dts", f"{d} line{l} {b:#010x} in DTS reg (exact base)")
        elif in_ranges(b, dts_ranges):
            emit("WARN", "addr-dts", f"{d} line{l} {b:#010x} inside a DTS reg range but not a reg base")
        else:
            emit("WARN", "addr-unmatched", f"{d} line{l} {b:#010x}+{s:#x} NOT found in any DTS reg base")

    # 5. DSL IRQs in DTS (v2: pool extended with PDC-translated SPIs only;
    #    tags/format unchanged — 518/520/521 false-positive WARNs are the delta)
    pdc_spis = {v[1] for v in pdc_acpi.values()}
    unmatched_irq = 0
    for n, d, l in irqs:
        spi_no = n - 32
        if spi_no >= 0 and (spi_no in spi or spi_no in pdc_spis):
            pass
        elif n in spi or n in ppi or (n - 16) in ppi:
            pass
        else:
            unmatched_irq += 1
            emit("WARN", "irq-unmatched", f"{d} line{l} ACPI-{n} (SPI {spi_no}) not in any DTS interrupts/interrupts-extended")
    emit("PASS" if not unmatched_irq else "WARN", "irq-dts",
         f"{len(irqs) - unmatched_irq}/{len(irqs)} DSL Interrupt() numbers matched in DTS (ACPI=SPI+32)")

    # 5b. PDC-routed wake IRQs: every <&pdc hw> ref must appear in DSL as
    #     ACPI = (parent_base + (hw - pin_base)) + 32. Missing = FAIL.
    if not pdc_ranges or not pdc_refs:
        emit("WARN", "pdc-irq", "no qcom,pdc-ranges/<&pdc> refs parsed from DTS; PDC wake IRQs not validated")
    else:
        dsl_by_num = {}
        for n, d, l in irqs:
            dsl_by_num.setdefault(n, (d, l))
        for acpi in sorted(pdc_acpi):
            hw, spi_no, ref, rng = pdc_acpi[acpi]
            src = (f"PDC hw{hw} <&{Path(ref[0]).name}:{ref[1]}> via qcom,pdc-ranges "
                   f"<{rng[0]} {rng[1]} {rng[2]}> ({Path(rng[3]).name}:{rng[4]}) "
                   f"= SPI{spi_no}, ACPI=SPI+32")
            if acpi in dsl_by_num:
                d, l = dsl_by_num[acpi]
                emit("PASS", "pdc-irq", f"{d} line{l} ACPI-{acpi} (0x{acpi:X}): {src}")
            else:
                emit("FAIL", "pdc-irq", f"expected ACPI-{acpi} (0x{acpi:X}): {src}; absent from DSL Interrupt()")

    # 5c. (v3) Per-device IRQ trigger/polarity. DSL device -> DT node by
    #     MMIO base (own direct Memory32Fixed, else nearest ancestor's);
    #     merged same-base DT nodes. DSL->DT direction only: DT entries
    #     absent from DSL are reported in the summary text, never FAILed
    #     (completeness stays open, see ACPI-CHECK.md). PDC entries are
    #     compared via the 5b translation; GIC entries directly. ACPI=SPI+32,
    #     PPI+16 (v1 convention). Flags per irq.h:13-18 (DT_IRQ_TYPE above).
    devs = dsl_device_tree(clean)
    descs = dsl_descriptors(clean)
    dev_bases = [[] for _ in devs]
    for m in re.finditer(r"Memory32Fixed\s*\(\s*[^,]+,\s*(0[xX][0-9A-Fa-f]+|\d+)", clean):
        di = innermost_dev(devs, m.start())
        if di is not None:
            v = parse_int(m.group(1))
            if v is not None:  # oversize: FAIL already emitted in mem32 scan above
                dev_bases[di].append(v)
    by_addr = {}
    for n in dt_nodes:
        for b in n["bases"]:
            by_addr.setdefault(b, []).append(n)
    descs_by_dev = {}
    for d in descs:
        di = innermost_dev(devs, d["offset"])
        if di is not None:
            descs_by_dev.setdefault(di, []).append(d)
    for di, dlist in sorted(descs_by_dev.items(), key=lambda kv: devs[kv[0]]["start"]):
        dev = devs[di]
        nums = ", ".join(str(d["num"]) for d in dlist[:12]) + (",..." if len(dlist) > 12 else "")
        si, bases = di, []
        while si is not None and not bases:
            bases, si = dev_bases[si], devs[si]["parent"]
        if not bases:
            emit("WARN", "irq-trigger",
                 f"SKIP {dev['path']} ACPI=[{nums}] ({len(dlist)} IRQs): no MMIO base on device or ancestors; per-device trigger unverified")
            continue
        matched = []
        for b in bases:
            for n in by_addr.get(b, []):
                if n not in matched:
                    matched.append(n)
        if not matched:
            emit("WARN", "irq-trigger",
                 f"SKIP {dev['path']} ACPI=[{nums}]: MMIO {[hex(b) for b in bases]} matches no DT node base; per-device trigger unverified")
            continue
        table = {}
        for n in matched:
            for e in n["irq_entries"]:
                if e["num"] is None:
                    continue
                if e["kind"] == "gic-spi":
                    acpi, src = e["num"] + 32, f"GIC_SPI {e['num']} flags={e['flags_raw'] or '?'}"
                elif e["kind"] == "gic-ppi":
                    acpi, src = e["num"] + 16, f"GIC_PPI {e['num']} flags={e['flags_raw'] or '?'}"
                elif e["kind"] == "pdc":
                    sp = pdc_hw_to_spi(e["num"], pdc_ranges)
                    if sp is None:
                        continue
                    acpi, src = sp + 32, f"<&pdc {e['num']}>->SPI{sp} flags={e['flags_raw'] or '?'}"
                else:
                    continue
                table.setdefault(acpi, (e, src, n))
        npass, nfail, notfound, unver = 0, 0, [], []
        for d in dlist:
            hit = table.get(d["num"])
            if hit is None:
                notfound.append(d)
                continue
            e, src, n = hit
            exp = dt_expected(e["flags"])
            if exp is None or d["trigger"] not in ("Edge", "Level") or d["polarity"] not in ("ActiveHigh", "ActiveLow"):
                unver.append(d)
                continue
            if d["trigger"] == exp[0] and (exp[1] is None or d["polarity"] == exp[1]):
                npass += 1
            else:
                nfail += 1
                emit("FAIL", "irq-trigger",
                     f"{dev['path']} line{d['line']} ACPI-{d['num']} DSL={d['trigger']}/{d['polarity']} "
                     f"DT={src} (flags={e['flags']}) node={n['desc']}")
        extra = sorted(set(table) - {d['num'] for d in dlist})
        extra_txt = (f" dt-not-in-dsl={len(extra)} first={[x - 32 for x in extra[:6]]}" if extra else "")
        nodes_txt = "; ".join(n["desc"] for n in matched)
        if nfail:
            emit("FAIL", "irq-trigger",
                 f"{dev['path']} trigger mismatches={nfail} matched={npass}/{len(dlist)} nodes=[{nodes_txt}]{extra_txt}")
        elif npass and not notfound and not unver:
            emit("PASS", "irq-trigger",
                 f"{dev['path']} matched={npass}/{len(dlist)} trigger+polarity ok nodes=[{nodes_txt}]{extra_txt}")
        elif npass:
            emit("WARN", "irq-trigger",
                 f"SKIP {dev['path']} matched={npass}/{len(dlist)} ok; unverified={len(notfound) + len(unver)} "
                 f"ACPI={[d['num'] for d in (notfound + unver)][:12]} not comparable in DT node(s) [{nodes_txt}]{extra_txt}")
        else:
            emit("WARN", "irq-trigger",
                 f"SKIP {dev['path']} matched=0/{len(dlist)}; DT node(s) [{nodes_txt}] carry no comparable "
                 f"entry for ACPI={[d['num'] for d in dlist][:12]} (node interrupts absent/other-controller)")

    # 5d. (v3) _CLS format: Package of exactly 3 ints only PASSes.
    cls_list = parse_cls(clean)
    if not cls_list:
        emit("WARN", "cls-format", "no _CLS object in DSL; SKIP (nothing asserts a class code)")
    for c in cls_list:
        ci = innermost_dev(devs, c["offset"])
        cdev = devs[ci]["path"] if ci is not None else dev_at(ctx, c["offset"])
        emit("PASS" if c["ok"] else "FAIL", "cls-format", f"{cdev} line{c['line']} _CLS {c['detail']}")

    # 5e. (v5; v7 stock-aware) Per-device GIC IRQ completeness (exact-set).
    #     Same DSL->DT MMIO-base mapping as 5c. Source-set rule (v7): if a
    #     matched-base node in the stock set (--stock-dts / auto-default)
    #     yields any direct-GIC entries, the expected set comes from stock
    #     alone, tagged source-set=stock:<file>; otherwise the mainline
    #     (--dts) set is used, tagged as before. Stock parse must not union
    #     with mainline (that would re-add mainline-only entries). "Direct"
    #     excludes PDC-routed numbers on BOTH sides: actual already subtracts
    #     pdc_acpi, and expected does too -- mainline encodes wake IRQs as
    #     <&pdc hw> (kind=pdc, never enters the GIC set), while stock encodes
    #     the same wake SPIs numerically in the glue node (kind=gic-spi), so
    #     the symmetric subtraction is what makes the stock USB set
    #     {glue 130,486,488,489 + dwc3 child 133} minus PDC {518,520,521}
    #     = {162,165}. No numeral is special-cased: SPI131/ACPI163 is absent
    #     because no stock node lists it (glue dwc3/pwr names only), while
    #     mainline sm7150.dtsi lists it direct -- with stock absent/off the
    #     mainline missing-163 FAIL returns unchanged. Stock nodes whose
    #     interrupts use macro-first forms the v3 parser classes as other
    #     (e.g. stock SDC2 <IRQ_TYPE_NONE 204 ...>) yield an empty direct
    #     set and fall back to mainline rather than SKIP. Unmapped devices
    #     (no MMIO / no DT node in either set / no direct-GIC expected
    #     entries) are SKIP (WARN), never FAIL.
    #     v8 split-node refinement (IPA/GSI adjudication): a single DT node
    #     can carry several named reg windows + named interrupts for what
    #     Windows models as separate drivers/devices (mainline ipa@1e40000:
    #     regs ipa-reg/ipa-shared/gsi, interrupts "ipa"/"gsi"; stock
    #     ipa_hw@1e00000: ipa-base/gsi-base, "ipa-irq"/"gsi-irq"). The
    #     any-base whole-node set then demands both IRQs on each DSL
    #     device. Refinement, applied only when ALL hold: the DSL device's
    #     FIRST window base is a reg entry of the node; reg-names and
    #     interrupt-names both parse and interrupt-names count equals the
    #     parsed irq_entries count (index pairing sound); every direct-GIC
    #     entry's name stem (first '-'-token) is a reg-name stem; and the
    #     device covers a proper subset of the node's reg-name stems.
    #     Expected then = direct-GIC entries whose name stem is covered.
    #     Otherwise (incl. device covers all reg stems) the v7 whole-node
    #     union is unchanged. No device/IRQ numeral is special-cased.
    #     ponytail: stem pairing is first-token only; upgrade to exact
    #     reg-name==interrupt-name pairing if a node mis-pairs.
    #     Primary-window matching (CHECKFIX, CAMP-AUDIT spec step 2):
    #     a matched DT node counts only if one DSL base equals its
    #     first reg entry (unit-address fallback). Stock cam_vfe0/1
    #     share 0xAC42000 as a SECOND reg entry (cam_camnoc), so an
    #     any-reg pool drags their SPIs 465/467 into CAMP's expected
    #     set; primary filtering keeps CPAS (first 0xAC40000) + the
    #     CCI nodes only. Fallback: a device whose pool would empty
    #     keeps the any-reg pool (no new SKIP/FAIL there).
    def _prop_names(body, prop):
        mm = re.search(rf"\b{prop}\s*=\s*((?:\"[^\"]*\"\s*,?\s*)+);", body, re.S)
        return re.findall(r'"([^"]*)"', mm.group(1)) if mm else []

    def _name_stem(name):
        return name.split("-")[0].lower()

    def split_gic(n, dsl_bases):
        regs = _reg_ranges(n["body"])
        reg_names = _prop_names(n["body"], "reg-names")
        int_names = _prop_names(n["body"], "interrupt-names")
        if not regs or len(reg_names) != len(regs):
            return None
        if not int_names or len(int_names) != len(n["irq_entries"]):
            return None
        if dsl_bases[0] not in {a for a, _ in regs}:
            return None
        reg_stems = {_name_stem(r) for r in reg_names}
        covered = {_name_stem(reg_names[i]) for i, (a, _) in enumerate(regs)
                   if a in dsl_bases}
        if not covered:
            return None
        if covered == reg_stems:
            return direct_gic([n])
        out = {}
        for e, nm in zip(n["irq_entries"], int_names):
            if e["kind"] != "gic-spi" or e["num"] is None:
                continue
            if _name_stem(nm) not in reg_stems:
                return None  # unattributable GIC entry: keep whole-node union
            if _name_stem(nm) in covered:
                acpi = e["num"] + 32
                if acpi not in pdc_acpi:
                    out.setdefault(acpi, n)
        return out or None

    def direct_gic(nodes):
        exp = {}
        for n in nodes:
            for e in n["irq_entries"]:
                if e["kind"] == "gic-spi" and e["num"] is not None:
                    acpi = e["num"] + 32
                    if acpi in pdc_acpi:
                        continue  # PDC-routed wake IRQ: owned by 5b, either encoding
                    exp.setdefault(acpi, n)
        return exp

    def primary_addr(n):
        regs = _reg_ranges(n["body"])
        if regs:
            return regs[0][0]
        return parse_int(n.get("unit") or "")

    def primary_filter(pool, bases):
        filt = [n for n in pool
                if primary_addr(n) is None or primary_addr(n) in bases]
        return filt or pool  # fallback: keep any-reg pool if filter empties it

    stock_by_addr = {}
    for n in stock_nodes:
        for b in n["bases"]:
            stock_by_addr.setdefault(b, []).append(n)
    for di, dlist in sorted(descs_by_dev.items(), key=lambda kv: devs[kv[0]]["start"]):
        dev = devs[di]
        si, bases = di, []
        while si is not None and not bases:
            bases, si = dev_bases[si], devs[si]["parent"]
        actual_nums = sorted({d["num"] for d in dlist})
        if not bases:
            emit("WARN", "irq-complete",
                 f"SKIP {dev['path']} ACPI={actual_nums}: no MMIO base on device or ancestors; completeness unverified source-set=none")
            continue
        matched, stock_matched = [], []
        for b in bases:
            for n in by_addr.get(b, []):
                if n not in matched:
                    matched.append(n)
            for n in stock_by_addr.get(b, []):
                if n not in stock_matched:
                    stock_matched.append(n)
        matched = primary_filter(matched, bases)
        stock_matched = primary_filter(stock_matched, bases)
        if not matched and not stock_matched:
            emit("WARN", "irq-complete",
                 f"SKIP {dev['path']} ACPI={actual_nums}: MMIO {[hex(b) for b in bases]} matches no DT node base; completeness unverified source-set=none")
            continue
        stock_expected = direct_gic(stock_matched)
        if stock_expected:
            expected = stock_expected
            src_files = sorted({f"stock:{Path(n['file']).name}" for n in expected.values()})
        else:
            expected = direct_gic(matched)
            src_files = sorted({f"{dt_source_tag(n['file'])}:{Path(n['file']).name}"
                                for n in expected.values()})
        # v8: split-node refinement over the chosen source pool (see above).
        pool = stock_matched if stock_expected else matched
        refined, split_stems = {}, set()
        for n in pool:
            sub = split_gic(n, bases)
            if sub is None:
                refined = None
                break
            refined.update(sub)
            regs_n = _reg_ranges(n["body"])
            names_n = _prop_names(n["body"], "reg-names")
            split_stems |= {_name_stem(names_n[i]) for i, (a, _) in enumerate(regs_n)
                            if a in bases}
        split_txt = ""
        if refined and set(refined) != set(expected):
            expected = refined
            split_txt = f" v8-split={','.join(sorted(split_stems))}"
        actual_gic = sorted(set(actual_nums) - set(pdc_acpi))
        if not expected:
            nodes_txt = "; ".join(n["desc"] for n in (matched or stock_matched))
            emit("WARN", "irq-complete",
                 f"SKIP {dev['path']} ACPI-gic={actual_gic}: DT node(s) [{nodes_txt}] carry no GIC_SPI expected set; completeness unverified source-set=none")
            continue
        source_txt = f"source-set={','.join(src_files)}{split_txt}"
        exp_nodes = []
        for n in expected.values():
            if n not in exp_nodes:
                exp_nodes.append(n)
        nodes_txt = "; ".join(n["desc"] for n in sorted(exp_nodes, key=lambda n: n["desc"]))
        missing = sorted(set(expected) - set(actual_gic))
        extra = sorted(set(actual_gic) - set(expected))
        if missing:
            emit("FAIL", "irq-complete",
                 f"missing-{dev['path']} ACPI={missing} SPI={[x - 32 for x in missing]} "
                 f"expected-n={len(expected)} actual-gic-n={len(actual_gic)} {source_txt} nodes=[{nodes_txt}]")
        if extra:
            emit("FAIL", "irq-complete",
                 f"extra-{dev['path']} ACPI={extra} SPI={[x - 32 for x in extra]} "
                 f"expected-n={len(expected)} actual-gic-n={len(actual_gic)} {source_txt} nodes=[{nodes_txt}]")
        if not missing and not extra:
            emit("PASS", "irq-complete",
                 f"{dev['path']} exact gic-n={len(expected)} expected=actual {source_txt} nodes=[{nodes_txt}]")

    # 6. PSUB vs patch
    m = re.search(r'Name\s*\(\s*PSUB\s*,\s*"([^"]+)"', dsl_text)
    if not m:
        emit("FAIL", "psub", "no Name(PSUB,...) found in DSL")
    elif not patch_path.exists():
        emit("FAIL", "psub", f"PSUB={m.group(1)} but patch not found: {patch_path}")
    else:
        needle = f"SUBSYS_{m.group(1)}"
        n = patch_path.read_text(errors="ignore").count(needle)
        if n:
            emit("PASS", "psub", f"PSUB={m.group(1)}; {needle} appears {n}x in {patch_path.name}")
        else:
            emit("FAIL", "psub", f"PSUB={m.group(1)}; {needle} absent from {patch_path}")

    # 7. Moorea common tables
    if moorea_explicit and not moorea_dir.exists():
        emit("FAIL", "moorea", f"--moorea dir not found: {moorea_dir}")
    elif moorea_dir.exists():
        tables = moorea_tables(moorea_dir, iasl)
        if not tables and moorea_explicit:
            emit("FAIL", "moorea-parsed-0", f"no .dsl/.aml tables parsed in {moorea_dir} (--moorea explicit)")
        elif not tables:
            emit("WARN", "moorea", f"no .dsl/.aml tables parsed in {moorea_dir}")
        dsl_paths = set(registry)
        for sig in EXPECTED_MOOREA_TABLES:
            if sig not in tables:
                emit("WARN", "moorea-table", f"{sig} missing from Moorea dir {moorea_dir}")
        for sig, text in sorted(tables.items()):
            addrs = moorea_addrs(text)
            n_dsl = n_dts = n_un = n_res = 0
            infra = sig in ("APIC", "GTDT")  # GIC/timer: DTS-owned, no DSDT node expected
            for a in addrs:
                if a >= 0x100000000:
                    n_un += 1
                    emit("WARN", "moorea-unmatched", f"{sig} addr {a:#x} >=4G sentinel/garbage value, not a physical MMIO base")
                elif reserved_hit(a):
                    n_res += 1
                    emit("FAIL", "moorea-reserved", f"{sig} addr {a:#010x} collides with {reserved_hit(a)[0]} hard-reserved map")
                elif a in dsl_bases:
                    n_dsl += 1
                elif a in dts_bases or in_ranges(a, dts_ranges):
                    n_dts += 1
                    if not infra:
                        emit("WARN", "moorea-absent-dsdt", f"{sig} addr {a:#010x} in DTS reg but no A71 DSDT Memory32Fixed node")
                else:
                    n_un += 1
                    emit("WARN", "moorea-unmatched", f"{sig} addr {a:#010x} not in DTS reg and not in A71 DSDT")
            if "Incorrect checksum" in text:
                emit("WARN", "moorea-checksum", f"{sig} decompile header reports incorrect checksum")
            # DBG2 Namepath + IORT named-component Device Name refs. Full-path match required.
            refs = sorted(set(re.findall(r'"(\\_[A-Za-z0-9_.\\]+)"', text)))
            for npth in refs:
                norm = npth.lstrip("\\")
                if norm in dsl_paths:
                    emit("PASS", "moorea-namepath", f"{sig} {npth} present in A71 DSDT")
                else:
                    emit("FAIL", "moorea-namepath", f"{sig} {npth} ABSENT from A71 DSDT")
            emit("PASS", "moorea-table", f"{sig} addrs={len(addrs)} dsl={n_dsl} dts={n_dts} unmatched={n_un} reserved_hits={n_res}")
    else:
        emit("WARN", "moorea", f"Moorea dir absent ({moorea_dir}); clone Silicium-ACPI@d95abf4 there or pass --moorea")

    print(f"SUMMARY pass={counts['PASS']} fail={counts['FAIL']} warn={counts['WARN']}")
    bad = counts["FAIL"] > 0 or (args.strict and counts["WARN"] > 0)
    print("RESULT " + ("FAIL" if bad else "PASS"))
    return 1 if bad else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RecursionError as e:  # defense-in-depth: deep nesting must FAIL clean, never traceback
        print(f"FAIL recursion unhandled RecursionError: {e}")
        print("SUMMARY pass=0 fail=1 warn=0")
        print("RESULT FAIL")
        sys.exit(1)
