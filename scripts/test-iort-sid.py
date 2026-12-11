#!/usr/bin/env python3
"""IORT SMMU stream-ID adjudication harness (stdlib only).

Method (stated):
- Current IORT: STRUCTURAL decode of acpi/moorea-fixed/IORT.aml binary
  (header node count/offset, per-node type/len, 20-byte mappings
  {input,count,output,ref,flags}; output file offset recorded).
  Cross-checked against the IORT.asl readable record (Device Name ->
  Input/Output Base/Reference triples, in order). The .asl is a record
  only: its header still carries the pristine table length, and the
  shipped .aml must NOT be regenerated from it (moorea-fixed precedent).
- DT ground truth: first-cell SID of every `iommus` tuple, parsed with
  a statement scanner (mask second cells recorded, never expanded).
  Mainline: sm7150.dtsi + sm7150-samsung-a71.dts. Stock: downstream
  sdmmagpie*.dtsi set (clone in tmp/phase-iort/ if present, else the
  local /home/signalss/a71-mainline/linux-android tree).
- Sister constants EMBEDDED below (Moorea pristine == Rennell named
  maps, Silicium-ACPI@d95abf4; Cedros contrasts). If a sister AML is
  found (tmp clone, else Mu tree Silicium-ACPI copy), it is decoded
  structurally and compared to the embedded constants.
- Asserts the per-group counts/sets in acpi/IORT-AUDIT.md (8 groups),
  the NEGATIVE/positive form of patches/iort-sid-fix.patch, and (if a
  binary patch spec were present) that its offsets lie inside the AML.
Exit: 0 PASS, 1 FAIL (assert mismatch, or seed detected), 2 BLOCKED.
Seed: --seed corrupts UFS0 SID 0xa0->0xa1 in a tmp copy (checksum
re-fixed) and re-runs the checks: expected FAIL exit 1.
"""
import argparse, pathlib, re, struct, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
APPS, ADRENO = 0x15000000, 0x05040000
MAIN_DTS = ["/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
            "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"]
STOCK_NAMES = ["sdmmagpie.dtsi", "sdmmagpie-gpu.dtsi", "sdmmagpie-npu.dtsi",
               "sdmmagpie-qupv3.dtsi", "sdmmagpie-camera.dtsi", "sdmmagpie-sde.dtsi"]
STOCK_LOCAL = "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom"
STOCK_CLONE = "tmp/phase-iort/android_kernel_samsung_a71/arch/arm64/boot/dts/qcom"
SISTER_CANDS = ["tmp/phase-iort/Silicium-ACPI/Silicon/Qualcomm",
                "/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm"]
# Embedded sister constants: (input, count, output, smmu_base).
# Moorea pristine (surya binds it) == Rennell named maps (a52q binds it),
# Silicium-ACPI@d95abf48088db3ee186d9c218d924fdfecd0673d, verified by
# structural decode of both AMLs in tmp/phase-iort/ (lane log).
SISTER = {
 r"\_SB.GPU0": [(0x030a0000,0,0x2,ADRENO),(0x03030000,1,0x0,ADRENO),
   (0x03030002,0,0x4,ADRENO),(0x03030003,0,0x5,ADRENO),
   (0x00030000,0,0x800,APPS),(0x00030001,0,0x802,APPS),(0x000a0000,0,0x801,APPS),
   (0x06030000,0,0xc1c,APPS),(0x060a0000,0,0xc1d,APPS),
   (0x0c030000,1,0x434,APPS),(0x0c030002,1,0x424,APPS),(0x0c030004,0,0x43f,APPS),
   (0x0c030005,0,0x432,APPS),(0x0c030006,1,0x436,APPS),(0x0c030008,1,0x438,APPS),
   (0x0c03000a,1,0x426,APPS),(0x0c090000,0,0x43c,APPS),(0x0c090001,0,0x43d,APPS),
   (0x0c090002,0,0x43e,APPS),(0x0c090003,0,0x433,APPS),
   (0x04030000,0,0xc20,APPS),(0x04030001,0,0xc40,APPS),(0x04090000,0,0xc21,APPS),
   (0x04090001,0,0xc25,APPS),(0x040a0000,0,0xc23,APPS),(0x040b0000,0,0xc24,APPS),
   (0x040b0001,0,0xc44,APPS)],
 r"\_SB.ARPC": [(0x17030010,2,0x1003,APPS),(0x17030000,0,0x1421,APPS),
   (0x17030002,0,0x1422,APPS),(0x17030004,0,0x1423,APPS),(0x17030006,0,0x1424,APPS),
   (0x17030008,0,0x1425,APPS),(0x1703000a,0,0x1426,APPS),(0x1703000c,0,0x1427,APPS),
   (0x1703000e,0,0x1428,APPS),(0x17030001,0,0x1401,APPS),(0x17030003,0,0x1402,APPS),
   (0x17030005,0,0x1403,APPS),(0x17030007,0,0x1404,APPS),(0x17030009,0,0x1405,APPS),
   (0x1703000b,0,0x1406,APPS),(0x1703000d,0,0x1407,APPS),(0x1703000f,0,0x1408,APPS),
   (0x170a0000,0,0x1429,APPS),(0x170a0001,0,0x1409,APPS)],
 r"\_SB.NPU0": [(0x18030000,1,0x1441,APPS),(0x18030002,1,0x1461,APPS),
   (0x18030004,1,0x1481,APPS),(0x180a0000,0,0x1445,APPS),(0x180a0001,0,0x1465,APPS),
   (0x180a0002,0,0x1485,APPS)],
 r"\_SB.ADSP.ADCM": [(0x07030000,0,0x1001,APPS),(0x07030001,0,0x102f,APPS),
   (0x07030002,1,0x1030,APPS),(0x07030004,0,0x1026,APPS)],
 r"\_SB.USBA": [(0x07030005,0,0x100f,APPS)],
 r"\_SB.QUP": [(0x13030000,0,0x56,APPS),(0x13030001,0,0x43,APPS),
   (0x10030000,0,0x4d6,APPS),(0x10030001,0,0x4c3,APPS)],
 r"\_SB.SDC2": [(0x86030000,0,0x80,APPS),(0x86030001,0,0x60,APPS)],
 r"\_SB.UFS0": [(0x81030000,0,0xa0,APPS)],
}
CEDROS = {r"\_SB.SDC2": [(0x86030000,0,0x4a0,APPS)], r"\_SB.UFS0": [(0x81030000,0,0x80,APPS)]}
ADRENO_SIDS = {0, 1, 2, 4, 5}
GPU0_APPS_CONFIRMED = {0x800, 0x801, 0xc20}   # DT first-cells (see audit G2)
GPU0_APPS_UNCONFIRMED = {0x802,0xc1c,0xc1d,0x434,0x435,0x424,0x425,0x43f,0x432,
  0x436,0x437,0x438,0x439,0x426,0x427,0x43c,0x43d,0x43e,0x433,0xc40,0xc21,0xc25,
  0xc23,0xc24,0xc44}  # 25 expanded outputs
class Fail(Exception): pass

def p_int(s):
    try: return int(s, 0)
    except (ValueError, TypeError): return None

def strip_comments(text):
    out, i, n, in_str = [], 0, len(text), False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n: out.append(text[i+1]); i += 2; continue
            if c == '"': in_str = False
            i += 1; continue
        if c == '"': in_str = True; out.append(c); i += 1
        elif text.startswith("//", i):
            while i < n and text[i] != "\n": out.append(" "); i += 1
        elif text.startswith("/*", i):
            out.append("  "); i += 2
            while i < n and not text.startswith("*/", i):
                out.append("\n" if text[i] == "\n" else " "); i += 1
            if i < n: out.append("  "); i += 2
        else: out.append(c); i += 1
    return "".join(out)

def parse_dts(path):
    """(iommus_tuples, ) statement scan; SID = first cell of each tuple."""
    text = strip_comments(path.read_text(errors="ignore"))
    stack, props, buf, buf_line, line, in_str, nid = [], [], "", None, 1, False, 0
    def flush_node(stmt, ln):
        nonlocal nid
        s = " ".join(stmt.split()); labels = []
        while True:
            m = re.match(r"([A-Za-z_][\w\-]*)\s*:\s*(.*)$", s)
            if not m: break
            labels.append(m.group(1)); s = m.group(2).strip()
        nid += 1
        stack.append({"name": s.split()[-1] if s.split() else "?", "labels": labels, "line": ln, "id": nid})
    def flush_prop(stmt, ln):
        if "=" not in stmt or not stack: return
        name, value = stmt.split("=", 1)
        props.append({"name": " ".join(name.split()).lstrip("/"), "value": " ".join(value.split()),
                      "line": ln, "top": stack[-1]})
    i = 0
    while i < len(text):
        c = text[i]
        if c == "\n": line += 1; buf += " "; i += 1; continue
        if in_str:
            buf += c
            if c == "\\" and i + 1 < len(text): buf += text[i+1]; i += 2; continue
            if c == '"': in_str = False
            i += 1; continue
        if c == '"':
            in_str = True
            if buf_line is None: buf_line = line
            buf += c
        elif c == "{": flush_node(buf, buf_line or line); buf, buf_line = "", None
        elif c == ";": flush_prop(buf, buf_line or line); buf, buf_line = "", None
        elif c == "}":
            if stack: stack.pop()
            buf, buf_line = "", None
        else:
            if buf_line is None and not c.isspace(): buf_line = line
            buf += c
        i += 1
    tuples = []
    NORM = {"apps_smmu": "apps", "adreno_smmu": "adreno", "kgsl_smmu": "adreno"}
    for p in props:
        if p["name"] != "iommus": continue
        for grp in re.findall(r"<([^<>]*)>", p["value"]):
            toks = [t.strip(",") for t in grp.split() if t.strip(",")]
            if not toks: continue
            if toks[0].startswith("&"): label, cells = toks[0][1:], toks[1:]
            else: label, cells = "phandle:" + toks[0], toks[1:]
            tuples.append({"file": str(path), "line": p["line"], "node": p["top"]["name"],
                "labels": p["top"]["labels"], "smmu": NORM.get(label, label),
                "sid": p_int(cells[0]) if cells else None,
                "mask": p_int(cells[1]) if len(cells) > 1 else None})
    return tuples

def node_span_has(path, label, needle):
    """Brace-count span of `label: name@{...}` contains needle? (None if absent)"""
    lines = strip_comments(path.read_text(errors="ignore")).splitlines()
    for idx, ln in enumerate(lines):
        if re.search(rf"\b{re.escape(label)}\s*:", ln) and "{" in ln:
            depth, found = 0, False
            for j in range(idx, len(lines)):
                depth += lines[j].count("{") - lines[j].count("}")
                if j > idx and depth <= 0: break
                seg = "\n".join(lines[idx:j+1])
                if needle in seg: found = True
            return found
    return None

def decode_iort(data, require_checksum=True):
    if len(data) < 48 or data[:4] != b"IORT": raise Fail("IORT signature bad")
    tlen = struct.unpack_from("<I", data, 4)[0]
    if tlen != len(data): raise Fail(f"table length {tlen} != size {len(data)}")
    if require_checksum and sum(data) % 256: raise Fail("IORT checksum invalid")
    cnt, off0 = struct.unpack_from("<II", data, 36)
    nodes, smmu = [], {}
    off = off0
    for _ in range(cnt):
        typ, ln = data[off], struct.unpack_from("<H", data, off+1)[0]
        mc, mo = struct.unpack_from("<II", data, off+8)
        if ln < 16 or off + ln > len(data): raise Fail(f"node@0x{off:x} bad len")
        node = {"off": off, "type": typ, "len": ln, "maps": [], "name": None}
        if typ == 3:
            base, span, model = struct.unpack_from("<QQI", data, off+16)
            node.update(base=base, span=span, model=model); smmu[off] = base
        elif typ == 1:
            e = data.find(b"\x00", off+29, off+ln)
            if e < 0: raise Fail(f"named node@0x{off:x} no NUL name")
            node["name"] = data[off+29:e].decode(errors="replace")
        node["desc"] = node["name"] or (f"SMMU@0x{node['base']:x}" if typ == 3 else f"type{typ}")
        if mc:
            if mo + mc*20 > ln: raise Fail(f"node@0x{off:x} maps out of bounds")
            for mi in range(mc):
                ib, ic, ob, oref, fl = struct.unpack_from("<IIIII", data, off+mo+mi*20)
                node["maps"].append({"input": ib, "count": ic, "output": ob, "ref": oref,
                    "flags": fl, "out_off": off+mo+mi*20+8})
        nodes.append(node); off += ln
    if off != tlen: raise Fail(f"nodes end 0x{off:x} != len 0x{tlen:x}")
    for nd in nodes:
        for m in nd["maps"]:
            if m["ref"] not in smmu: raise Fail(f"ref 0x{m['ref']:x} not an SMMU node")
            m["smmu_base"] = smmu[m["ref"]]
    return nodes

def maps_of(nodes, name):
    for nd in nodes:
        if nd["name"] == name:
            return [(m["input"], m["count"], m["output"], m["smmu_base"]) for m in nd["maps"]]
    return None

def expanded(nodes, name=None, base=None):
    out = set()
    for nd in nodes:
        if name is not None and nd["name"] != name: continue
        for m in nd["maps"]:
            if base is not None and m["smmu_base"] != base: continue
            out.update(range(m["output"], m["output"] + m["count"] + 1))
    return out

def git_show(rel):
    """Tracked-file bytes from git object store (read-only), or None.
    Needed when a sparse-checkout (skip-worktree) has removed the
    working-tree copy: the HEAD blob is the pristine tracked file."""
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "show", f"HEAD:{rel}"],
                           capture_output=True, timeout=60)
        return r.stdout if r.returncode == 0 and r.stdout else None
    except Exception:
        return None

def parse_asl_record(text):
    """Device Name -> sequential (input,output,ref) triples from .asl record."""
    res, cur, pend = {}, None, {}
    for ln in text.splitlines():
        m = re.search(r'Device Name\s*:\s*"([^"]+)"', ln)
        if m: cur = m.group(1); res.setdefault(cur, []); continue
        m = re.search(r"Input base\s*:\s*([0-9A-Fa-f]+)", ln)
        if m and cur: pend["input"] = int(m.group(1), 16); continue
        m = re.search(r"Output Base\s*:\s*([0-9A-Fa-f]+)", ln)
        if m and cur: pend["output"] = int(m.group(1), 16); continue
        m = re.search(r"Output Reference\s*:\s*([0-9A-Fa-f]+)", ln)
        if m and cur and "input" in pend:
            res[cur].append((pend["input"], pend["output"], int(m.group(1), 16))); pend = {}
    return res

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--iort-aml", default=str(ROOT / "acpi/moorea-fixed/IORT.aml"))
    ap.add_argument("--iort-asl", default=str(ROOT / "acpi/moorea-fixed/IORT.asl"))
    ap.add_argument("--audit", default=str(ROOT / "acpi/IORT-AUDIT.md"))
    ap.add_argument("--patch", default=str(ROOT / "patches/iort-sid-fix.patch"))
    ap.add_argument("--dts", action="append", dest="dts")
    ap.add_argument("--stock-dts", action="append", dest="stock_dts")
    ap.add_argument("--seed", action="store_true", help="corrupt UFS0 SID +1 in tmp copy, expect FAIL")
    args = ap.parse_args(argv)
    fails = []
    def chk(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond: fails.append(msg)
        return cond
    # ---- DT ground truth
    main_files = args.dts or MAIN_DTS
    stock_files = args.stock_dts
    if not stock_files:
        clone = ROOT / STOCK_CLONE
        stock_base = str(clone) if (clone / STOCK_NAMES[0]).exists() else STOCK_LOCAL
        stock_files = [f"{stock_base}/{n}" for n in STOCK_NAMES]
        print(f"INFO stock source: {stock_base} ({'clone' if stock_base != STOCK_LOCAL else 'local fallback'})")
    try:
        mt = sum((parse_dts(pathlib.Path(f)) for f in main_files if pathlib.Path(f).exists()), [])
        st = sum((parse_dts(pathlib.Path(f)) for f in stock_files if pathlib.Path(f).exists()), [])
        for f in list(main_files) + list(stock_files):
            if not pathlib.Path(f).exists(): raise Fail(f"DT not found: {f}")
    except Fail as e:
        print(f"BLOCKED parse-dt {e}"); return 2
    print(f"INFO dt tuples main={len(mt)} stock={len(st)}")
    def sids(tups, smmu):
        return {t["sid"] for t in tups if t["smmu"] == smmu and t["sid"] is not None}
    def find(tups, sid, smmu=None):
        return [t for t in tups if t["sid"] == sid and (smmu is None or t["smmu"] == smmu)]
    def loc(t): return f"{pathlib.Path(t['file']).name}:{t['line']} {t['node']} labels={t['labels']}"
    m_apps, s_apps = sids(mt, "apps"), sids(st, "apps")
    # ---- IORT bytes (seed path); git-show fallback if sparse-removed
    raw = None
    if pathlib.Path(args.iort_aml).exists():
        raw = pathlib.Path(args.iort_aml).read_bytes()
    else:
        raw = git_show("acpi/moorea-fixed/IORT.aml")
        if raw: print("INFO iort-aml working-tree copy absent (sparse-checkout); using HEAD blob via git show")
    if not raw: print(f"BLOCKED read iort {args.iort_aml} (also absent from HEAD)"); return 2
    if args.seed:
        try: nodes0 = decode_iort(raw)
        except Fail as e: print(f"BLOCKED seed-base decode {e}"); return 2
        off = None
        for nd in nodes0:
            if nd["name"] == r"\_SB.UFS0":
                off = nd["maps"][0]["out_off"]
        if off is None: print("BLOCKED seed UFS0 map not found"); return 2
        ba = bytearray(raw); ba[off] = (ba[off] + 1) & 0xff
        ba[9] = 0; ba[9] = (-sum(ba)) & 0xff
        scratch = ROOT / "tmp/phase-iort/seed"; scratch.mkdir(parents=True, exist_ok=True)
        sp = scratch / "IORT-seed.aml"; sp.write_bytes(bytes(ba)); raw = bytes(ba)
        print(f"INFO seed: UFS0 output byte at fileoff 0x{off:x} 0xa0->0xa1, copy {sp}")
    try: nodes = decode_iort(raw)
    except Fail as e:
        print(f"FAIL decode {e}"); return 1 if args.seed else 2
    chk(sum(raw) % 256 == 0, f"checksum valid size={len(raw)}")
    named = [n for n in nodes if n["type"] == 1]
    chk(len(nodes) == 7 and len(named) == 5,
        f"current IORT nodes=7 named=5 (got nodes={len(nodes)} named={len(named)})")
    total_maps = sum(len(n["maps"]) for n in nodes)
    chk(total_maps == 32, f"current IORT mapping entries=32 (got {total_maps})")
    # ASL record cross-check (kept nodes only)
    asl = pathlib.Path(args.iort_asl)
    asl_text = asl.read_text(errors="ignore") if asl.exists() else None
    if asl_text is None and not args.seed:
        b = git_show("acpi/moorea-fixed/IORT.asl")
        if b: asl_text = b.decode(errors="ignore"); print("INFO iort-asl from HEAD blob via git show")
    if asl_text is not None and not args.seed:
        # output ref in ASL is a table offset; AML maps carry smmu_base.
        # Compare (input,output) sequences + refs resolved via node offsets.
        rec = parse_asl_record(asl_text)
        ref2base = {n["off"]: n.get("base") for n in nodes if n["type"] == 3}
        ok, why = True, ""
        for nd in named:
            want = [(m["input"], m["output"], ref2base.get(m["ref"])) for m in nd["maps"]]
            got = [(i, o, ref2base.get(r)) for i, o, r in rec.get(nd["name"], [])]
            if got != want: ok, why = False, nd["name"]
        chk(ok, f"ASL record triples == AML maps for all kept named nodes {why}")
    else:
        print("INFO asl-record cross-check skipped (seed/absent)" if args.seed else "INFO asl record absent, skipped")
    smmus = {n["base"] for n in nodes if n["type"] == 3}
    chk(smmus == {APPS, ADRENO}, f"SMMU bases apps=0x15000000 adreno=0x5040000 (got {[hex(x) for x in sorted(smmus)]})")
    # ---- G1 adreno SID1
    g1 = expanded(nodes, r"\_SB.GPU0", ADRENO)
    chk(g1 == ADRENO_SIDS, f"G1 current GPU0-adreno expanded={{0,1,2,4,5}} (got {sorted(g1)})")
    chk(sids(mt, "adreno") == {0, 5}, f"G1 mainline adreno SIDs={{0,5}} (got {sorted(sids(mt,'adreno'))})")
    chk(sids(st, "adreno") == {0, 2, 4, 5}, f"G1 stock kgsl CB SIDs={{0,2,4,5}} (got {sorted(sids(st,'adreno'))})")
    print("INFO G1 SID1 present in neither DT set; stock CBs: " +
          ", ".join(loc(find(st, s, "adreno")[0]) for s in (0, 2, 4, 5) if find(st, s, "adreno")))
    # ---- G2 GPU0-apps extras
    g2all = expanded(nodes, r"\_SB.GPU0", APPS)
    chk(len(g2all) == 28, f"G2 GPU0-apps expanded=28 (got {len(g2all)})")
    dt_first = m_apps | s_apps
    chk(g2all & dt_first == GPU0_APPS_CONFIRMED,
        f"G2 DT-confirmed among GPU0-apps == {{0x800,0x801,0xc20}} (got {[hex(x) for x in sorted(g2all & dt_first)]})")
    chk(g2all - dt_first == GPU0_APPS_UNCONFIRMED and len(GPU0_APPS_UNCONFIRMED) == 25,
        f"G2 unconfirmed extras=25 (got {len(g2all - dt_first)})")
    for s in (0x800, 0x801, 0xc20):
        print(f"INFO G2 confirm 0x{s:x}: main={[loc(t) for t in find(mt,s,'apps')]} stock={[loc(t) for t in find(st,s,'apps')]}")
    # ---- G3 UFS / G4 SDC2 (DT silent: sid absent + no iommus in node span)
    chk(maps_of(nodes, r"\_SB.UFS0") == [(0x81030000, 0, 0xa0, APPS)],
        f"G3 current UFS0 == 0x81030000->0xa0@apps (got {maps_of(nodes, r'\_SB.UFS0')})")
    chk(maps_of(nodes, r"\_SB.SDC2") == [(0x86030000, 0, 0x80, APPS), (0x86030001, 0, 0x60, APPS)],
        f"G4 current SDC2 == 0x86030000->0x80, 0x86030001->0x60 (got {maps_of(nodes, r'\_SB.SDC2')})")
    chk(0xa0 not in dt_first and 0x80 not in dt_first and 0x60 not in dt_first,
        "G3/G4 SIDs 0xa0/0x80/0x60 absent from all DT first-cells (main+stock)")
    for f, lab in [(main_files[0], "ufs_mem_hc"), (main_files[0], "sdhc2"),
                   (stock_files[0], "ufshc_mem"), (stock_files[0], "sdhc_2")]:
        has = node_span_has(pathlib.Path(f), lab, "iommus")
        chk(has is False, f"G3/G4 no iommus in span {lab} ({pathlib.Path(f).name}) -> {has}")
    # ---- G5 QUP
    chk(maps_of(nodes, r"\_SB.QUP") is None, "G5 current IORT has no \\_SB.QUP node (dropped)")
    chk(maps_of(nodes, r"\_SB.QUP") is None and SISTER[r"\_SB.QUP"] ==
        [(0x13030000,0,0x56,APPS),(0x13030001,0,0x43,APPS),(0x10030000,0,0x4d6,APPS),(0x10030001,0,0x4c3,APPS)],
        "G5 sister/pristine QUP == 0x56,0x43,0x4d6,0x4c3 (embedded)")
    for s in (0x203, 0x216, 0x4c3, 0x4d6):
        chk(s in m_apps and s in s_apps, f"G5 SID 0x{s:x} in BOTH DT sets main={[loc(t) for t in find(mt,s,'apps')]} stock={[loc(t) for t in find(st,s,'apps')]}")
    chk(0x56 not in dt_first and 0x43 not in dt_first, "G5 SID 0x56/0x43 absent from DT first-cells")
    # ---- G6 crypto-BAM
    mb = {t["sid"] for t in mt if "cryptobam" in t["labels"]} | {t["sid"] for t in mt if "crypto" in t["labels"]}
    chk({0x504, 0x514} <= mb, f"G6 mainline cryptobam+crypto SIDs superset 0x504/0x514 (got {[hex(x) for x in sorted(mb)]})")
    chk({t["sid"] for t in st if t["node"] == "qcrypto@1de0000"} == {0x504, 0x514},
        f"G6 stock qcrypto={{0x504,0x514}} (got {[hex(x) for x in sorted({t['sid'] for t in st if t['node']=='qcrypto@1de0000'})]})")
    chk({t["sid"] for t in st if t["node"] == "qcedev@1de0000"} == {0x506, 0x516},
        f"G6 stock qcedev/BAM={{0x506,0x516}} (got {[hex(x) for x in sorted({t['sid'] for t in st if t['node']=='qcedev@1de0000'})]})")
    chk(not (expanded(nodes) & {0x504, 0x506, 0x514, 0x516}),
        "G6 no crypto SID in current IORT (any node)")
    # ---- G7 CDSP gap
    for s in (0x1443, 0x1444):
        chk(s in m_apps and s in s_apps, f"G7 SID 0x{s:x} in BOTH DT sets main={[loc(t) for t in find(mt,s,'apps')]} stock={[loc(t) for t in find(st,s,'apps')]}")
    sis_out = set()
    for nm in (r"\_SB.ARPC", r"\_SB.NPU0"):
        for i, c, o, b in SISTER[nm]: sis_out.update(range(o, o + c + 1))
    chk({0x1441, 0x1442, 0x1445} <= sis_out < {0x1443, 0x1444}.union(sis_out) and 0x1443 not in sis_out and 0x1444 not in sis_out,
        "G7 sister ARPC+NPU0 has 0x1441/42/45, lacks 0x1443/0x1444")
    chk(maps_of(nodes, r"\_SB.ARPC") is None and maps_of(nodes, r"\_SB.NPU0") is None,
        "G7 current IORT has no ARPC/NPU0 node (dropped)")
    # ---- G8 grouping
    for nm in (r"\_SB.ARPC", r"\_SB.NPU0", r"\_SB.USBA", r"\_SB.ADSP.ADCM"):
        chk(maps_of(nodes, nm) is None, f"G8 current IORT has no {nm} node (dropped)")
    chk(0x1001 in m_apps and 0x1461 in s_apps and 0x1409 in s_apps,
        "G8 DT value overlaps: 0x1001 main(q6asmdai), 0x1461 stock(msm_npu), 0x1409 stock(cb9)")
    chk(all(s in m_apps and s in s_apps for s in range(0x1b23, 0x1b29)),
        "G8 ADSP CB SIDs 0x1b23-0x1b28 in both DT sets")
    all_sis = set()
    for nm, mp in SISTER.items():
        for i, c, o, b in mp: all_sis.update(range(o, o + c + 1))
    chk(not any(s in all_sis for s in range(0x1b23, 0x1b29)) and 0x100f in all_sis and 0x100f not in dt_first,
        "G8 sister outputs lack 0x1b23-28; USBA 0x100f sister-only, absent DT")
    # ---- sister constants vs current kept nodes + live sister AMLs
    for nm in (r"\_SB.GPU0", r"\_SB.SDC2", r"\_SB.UFS0"):
        chk(maps_of(nodes, nm) == SISTER[nm], f"sister embedded {nm} == current IORT maps")
    sis_dir = next((pathlib.Path(p) for p in SISTER_CANDS if (pathlib.Path(p) / "Rennell/IORT.aml").exists()), None)
    if sis_dir and not args.seed:
        for tree, want in (("Moorea", SISTER), ("Rennell", SISTER), ("Cedros", CEDROS)):
            p = sis_dir / tree / "IORT.aml"
            if not p.exists(): print(f"INFO sister {tree} AML absent, embedded-only"); continue
            sn = decode_iort(p.read_bytes(), require_checksum=False)
            ok = all(maps_of(sn, nm) == mp for nm, mp in want.items())
            chk(ok, f"sister live {tree}/IORT.aml matches embedded constants ({sis_dir})")
    else:
        print("INFO sister live-AML compare skipped (none found / seed); embedded constants asserted above")
    # ---- audit + patch form
    aud = pathlib.Path(args.audit)
    if aud.exists() and not args.seed:
        txt = aud.read_text(errors="ignore")
        for tok in ("UNRESOLVED-1", "UNRESOLVED-8", "25", "1921", "TRUST-IORT", "DT-CONFIRMS",
                    "CONFLICT", "UNRESOLVABLE", "0xa0", "0x1443", "iort-sid-fix"):
            chk(tok in txt, f"audit contains token {tok!r}")
    pat = pathlib.Path(args.patch)
    if pat.exists() and not args.seed:
        ptxt = pat.read_text(errors="ignore")
        hunks = [l for l in ptxt.splitlines() if l.startswith("@@")]
        if "BINARY-PATCH-SPEC" in ptxt:
            offs = [int(x, 16) for x in re.findall(r"offset[^0-9a-fA-F]*0x([0-9a-fA-F]+)", ptxt, re.I)]
            chk(all(o < len(raw) for o in offs), f"patch binary-spec offsets within AML size {len(raw)}: {offs}")
        else:
            chk(not hunks and "NO CHANGE" in ptxt and "0 hunks" in ptxt,
                f"patch is NEGATIVE comment-only, 0 hunks (hunks={len(hunks)})")
    elif not args.seed:
        chk(False, "patch file missing")
    print(f"SUMMARY fails={len(fails)}")
    if args.seed:
        if fails:
            print("RESULT FAIL (seed detected as expected)"); return 1
        print("RESULT FAIL (seed NOT detected - harness broken)"); return 1
    if fails:
        print("RESULT FAIL"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
