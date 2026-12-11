#!/usr/bin/env python3
"""SMMU/IORT stream-ID harness (stdlib only).

Decodes Moorea IORT (AML binary, or genuine ASL compiled with iasl),
parses DT iommus properties from sm7150.dtsi + A71 board DTS + Lineage
r07 overlay, and prints MATCH / MISMATCH (DT-ONLY) / IORT-ONLY per SID.

Exit codes:
  0  no mismatch
  1  mismatch (see --strict)
  2  parse / compile / resolve failure

Default semantics (stated plainly): exit 1 if any DT iommus SID in the
parsed SM7150/A71 DTS files has no IORT mapping for the same SMMU
("MISMATCH in SM7150 devices present on A71" = every DT tuple parsed).
IORT-ONLY SIDs are reported as INFO and do not fail by default.
--strict additionally fails on any IORT-ONLY SID (named or RC).

The Silicium Moorea Decompiled/IORT.dsl shipped upstream is an iasl
comment dump, NOT compilable ASL (measured: iasl Error 6126/6313).
So "IORT compiles" means: genuine ASL (DefinitionBlock...) compiles
with iasl, or an AML binary parses under `iasl -d`. Pass --iort-asl
for a Moorea-fixed ASL; pass --iort-aml for a binary.

Defaults (override with flags):
  --dts  /home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi
         /home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts
           (local name for task's sm7150-samsung-a715f.dts; model SM-A715F)
         /home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts
  --iort-aml  acpi/moorea-fixed/IORT.aml if present, else
              tmp/phase-smmu/Silicium-ACPI/Silicon/Qualcomm/Moorea/IORT.aml if present
  --acpi-dsl  acpi/a71-perfect.dsl (device-name presence only, heuristic)
  --scratch   tmp/phase-smmu/harness-scratch (iasl temp outputs)
"""
import argparse
import pathlib
import re
import struct
import subprocess
import sys

APPS = 0x15000000
ADRENO = 0x05040000


class Fail(Exception):
    pass


def parse_int(tok):
    try:
        return int(tok, 0)
    except ValueError:
        return None


def strip_comments(text):
    out = []
    i, n, in_str = 0, len(text), False
    while i < n:
        c = text[i]
        if in_str:
            out.append(c)
            if c == "\\" and i + 1 < n:
                out.append(text[i + 1])
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            out.append(c)
            i += 1
        elif text.startswith("//", i):
            while i < n and text[i] != "\n":
                out.append(" ")
                i += 1
        elif text.startswith("/*", i):
            out.append("  ")
            i += 2
            while i < n and not text.startswith("*/", i):
                out.append("\n" if text[i] == "\n" else " ")
                i += 1
            if i < n:
                out.append("  ")
                i += 2
        else:
            out.append(c)
            i += 1
    return "".join(out)


def parse_dts(path):
    """Return (iommus_tuples, smmu_nodes). Statement scan: '{' pushes a
    node, ';' ends a property, '}' pops. Strings/comments pre-stripped."""
    text = strip_comments(path.read_text(errors="ignore"))
    stack = []  # dicts: name, labels, line, id
    props = []  # name, value, line, stack-copy(list of ids), path
    buf, buf_line, line, in_str = "", None, 1, False
    nid = 0

    def flush_node(stmt, ln):
        nonlocal nid
        s = " ".join(stmt.split())
        labels = []
        while True:
            m = re.match(r"([A-Za-z_][\w\-]*)\s*:\s*(.*)$", s)
            if not m:
                break
            labels.append(m.group(1))
            s = m.group(2).strip()
        name = s.split()[-1] if s.split() else "?"
        nid += 1
        stack.append({"name": name, "labels": labels, "line": ln, "id": nid})

    def flush_prop(stmt, ln):
        if "=" not in stmt or not stack:
            return
        name, value = stmt.split("=", 1)
        props.append({
            "name": " ".join(name.split()).lstrip("/"),
            "value": " ".join(value.split()),
            "line": ln,
            "stack": [s["id"] for s in stack],
            "path": " > ".join(
                (":".join(s["labels"] + [s["name"]]) if s["labels"] else s["name"])
                for s in stack),
            "top": stack[-1],
        })

    i = 0
    while i < len(text):
        c = text[i]
        if c == "\n":
            line += 1
            buf += " "
            i += 1
            continue
        if in_str:
            buf += c
            if c == "\\" and i + 1 < len(text):
                buf += text[i + 1]
                i += 2
                continue
            if c == '"':
                in_str = False
            i += 1
            continue
        if c == '"':
            in_str = True
            if buf_line is None:
                buf_line = line
            buf += c
        elif c == "{":
            flush_node(buf, buf_line or line)
            buf, buf_line = "", None
        elif c == ";":
            flush_prop(buf, buf_line or line)
            buf, buf_line = "", None
        elif c == "}":
            if stack:
                stack.pop()
            buf, buf_line = "", None
        else:
            if buf_line is None and not c.isspace():
                buf_line = line
            buf += c
        i += 1

    tuples, smmus = [], {}
    for p in props:
        top = p["top"]
        is_smmu = (any(l in ("apps_smmu", "adreno_smmu") for l in top["labels"])
                   or top["name"].split("@")[0] == "iommu"
                   and any(x in top["name"] for x in ("15000000", "5040000")))
        if is_smmu:
            key = top["labels"][0] if top["labels"] else top["name"]
            smmus.setdefault(key, {"node": top["name"], "line": top["line"],
                                   "file": str(path), "path": p["path"]})
            smmus[key][p["name"]] = (p["value"], p["line"])
        if p["name"] != "iommus":
            continue
        for grp in re.findall(r"<([^<>]*)>", p["value"]):
            toks = [t.strip(",") for t in grp.split() if t.strip(",")]
            if not toks:
                continue
            if toks[0].startswith("&"):
                label, cells = toks[0][1:], toks[1:]
            else:
                label, cells = "phandle:" + toks[0], toks[1:]
            sid = parse_int(cells[0]) if cells else None
            tuples.append({
                "file": str(path), "line": p["line"], "path": p["path"],
                "node": top["name"], "labels": top["labels"],
                "smmu_label": label, "sid": sid,
                "sid_tok": cells[0] if cells else "?",
                "mask": parse_int(cells[1]) if len(cells) > 1 else None,
                "mask_tok": cells[1] if len(cells) > 1 else "-",
            })
    return tuples, smmus


def decode_iort(data):
    if len(data) < 48 or data[:4] != b"IORT":
        raise Fail("IORT signature/length bad")
    tlen = struct.unpack_from("<I", data, 4)[0]
    if tlen != len(data):
        raise Fail(f"IORT table length {tlen} != file size {len(data)}")
    nodecount, nodeoff = struct.unpack_from("<II", data, 36)
    nodes, smmu_by_off = [], {}
    off = nodeoff
    for _ in range(nodecount):
        if off + 16 > len(data):
            raise Fail(f"node at 0x{off:x} truncated")
        typ, length = data[off], struct.unpack_from("<H", data, off + 1)[0]
        mc, mo = struct.unpack_from("<II", data, off + 8)
        if length < 16 or off + length > len(data):
            raise Fail(f"node at 0x{off:x} length {length} out of bounds")
        node = {"off": off, "type": typ, "len": length, "maps": []}
        if typ == 3:
            base, span, model = struct.unpack_from("<QQI", data, off + 16)
            gio, cic, cio, pic, pio = struct.unpack_from("<IIIII", data, off + 40)
            node.update(base=base, span=span, model=model,
                        desc=f"SMMU@0x{base:x}")
            smmu_by_off[off] = base
            def ints(count, rel):
                return [struct.unpack_from("<I", data, off + rel + k * 8)[0]
                        for k in range(count)]
            if gio + 16 <= length and cic <= 256 and pic <= 64:
                node["global_ints"] = ints(2, gio)
                node["ctx_ints"] = ints(cic, cio)
                node["pmu_ints"] = ints(pic, pio)
        elif typ == 1:
            end = data.find(b"\x00", off + 29, off + length)
            if end < 0:
                raise Fail(f"named node at 0x{off:x}: no NUL device name")
            node.update(flags=struct.unpack_from("<I", data, off + 16)[0],
                        name=data[off + 29:end].decode(errors="replace"),
                        desc=data[off + 29:end].decode(errors="replace"))
        elif typ == 2:
            node["desc"] = "RC"
        elif typ == 0:
            cnt = struct.unpack_from("<I", data, off + 16)[0]
            node["desc"] = f"ITSx{cnt}"
            node["its_ids"] = [struct.unpack_from("<I", data, off + 20 + k * 4)[0]
                               for k in range(cnt)]
        else:
            node["desc"] = f"type{typ}"
        if mc:
            if mo + mc * 20 > length or mc > 4096:
                raise Fail(f"node 0x{off:x}: mappings out of bounds")
            for mi in range(mc):
                ib, ic, ob, oref, fl = struct.unpack_from(
                    "<IIIII", data, off + mo + mi * 20)
                node["maps"].append({"input": ib, "count": ic, "output": ob,
                                     "ref": oref, "flags": fl})
        nodes.append(node)
        off += length
    if off != tlen:
        raise Fail(f"nodes end 0x{off:x} != table length 0x{tlen:x}")
    for node in nodes:
        for m in node["maps"]:
            if m["ref"] not in {n["off"] for n in nodes}:
                raise Fail(f"output ref 0x{m['ref']:x} resolves to no node")
            if m["ref"] not in smmu_by_off:
                raise Fail(f"output ref 0x{m['ref']:x} is not an SMMU node")
            m["smmu_base"] = smmu_by_off[m["ref"]]
            if m["count"] > 65536:
                raise Fail("mapping count absurd")
    return nodes, smmu_by_off


def smmu_label_for_base(base, dt_smmus):
    for label, info in dt_smmus.items():
        reg = info.get("reg", ("", 0))[0]
        toks = [parse_int(t) for t in re.findall(r"<([^<>]*)>", reg)[0].split()] \
            if "<" in reg else []
        if len(toks) >= 2 and toks[1] == base:
            return label
    return {APPS: "apps_smmu", ADRENO: "adreno_smmu"}.get(base, f"0x{base:x}")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dts", action="append", dest="dts",
                    help="DTS file (repeatable)")
    ap.add_argument("--iort-aml")
    ap.add_argument("--iort-asl", help="genuine ASL DefinitionBlock IORT")
    ap.add_argument("--acpi-dsl", default="acpi/a71-perfect.dsl")
    ap.add_argument("--scratch", default="tmp/phase-smmu/harness-scratch")
    ap.add_argument("--strict", action="store_true",
                    help="also fail on any IORT-ONLY SID")
    args = ap.parse_args(argv)

    dts_files = args.dts or [
        "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
        "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts",
        "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts",
    ]
    try:
        all_tuples, dt_smmus = [], {}
        for f in dts_files:
            p = pathlib.Path(f)
            if not p.exists():
                raise Fail(f"DTS not found: {f}")
            t, s = parse_dts(p)
            all_tuples += t
            dt_smmus.update(s)
    except Fail as e:
        print(f"FAIL parse-dts {e}")
        return 2

    scratch = pathlib.Path(args.scratch)
    scratch.mkdir(parents=True, exist_ok=True)
    aml_path = None
    try:
        if args.iort_asl:
            src = pathlib.Path(args.iort_asl)
            if not src.exists():
                raise Fail(f"--iort-asl not found: {src}")
            if "DefinitionBlock" not in src.read_text(errors="ignore"):
                raise Fail(f"{src} is not genuine ASL (no DefinitionBlock); "
                           "Moorea Decompiled/*.dsl is an iasl comment dump")
            rc, out = run(["iasl", "-p", str(scratch / "IORT"), str(src)])
            aml_path = scratch / "IORT.aml"
            if rc != 0 or not aml_path.exists():
                raise Fail(f"iasl compile failed rc={rc}\n{out[-2000:]}")
            print(f"PASS compile iasl-asl {src} -> {aml_path}")
        else:
            cand = args.iort_aml
            if not cand:
                for c in ("acpi/moorea-fixed/IORT.aml",
                          "tmp/phase-smmu/Silicium-ACPI/Silicon/Qualcomm/Moorea/IORT.aml",
                          "acpi/moorea-fixed/IORT.asl"):
                    if pathlib.Path(c).exists():
                        cand = c
                        break
            if not cand or not pathlib.Path(cand).exists():
                raise Fail("no IORT AML/ASL found; pass --iort-aml/--iort-asl "
                           "or clone Silicium-ACPI@d95abf4 into tmp/phase-smmu/")
            if cand.endswith((".asl", ".dsl")):
                return _asl_via(args, cand, dts_files)
            aml_path = pathlib.Path(cand)
            rc, out = run(["iasl", "-d", "-p", str(scratch / "IORT_DIS"),
                           str(aml_path)])
            if rc != 0 or not (scratch / "IORT_DIS.dsl").exists():
                raise Fail(f"iasl -d parse failed rc={rc}\n{out[-2000:]}")
            print(f"PASS compile iasl-parse {aml_path} "
                  f"(iasl -d ok; AML in={aml_path.stat().st_size}B)")
        nodes, smmu_by_off = decode_iort(aml_path.read_bytes())
    except Fail as e:
        print(f"FAIL compile/parse {e}")
        return 2
    print(f"PASS decode nodes={len(nodes)} "
          f"smmu={ {hex(k): hex(v) for k, v in smmu_by_off.items()} }")

    acpi_names = set()
    acpi_path = pathlib.Path(args.acpi_dsl)
    if acpi_path.exists():
        acpi_names = set(re.findall(r"Device\s*\(\s*([A-Za-z0-9_]+)", acpi_path.read_text(errors="ignore")))
    else:
        print(f"INFO acpi-dsl absent, presence checks skipped: {acpi_path}")

    # Sets per SMMU label
    def dt_set(label):
        return {t["sid"] for t in all_tuples
                if t["smmu_label"] == label and t["sid"] is not None}

    def iort_set(base):
        s = set()
        for n in nodes:
            for m in n["maps"]:
                if m["smmu_base"] == base:
                    s.update(range(m["output"], m["output"] + m["count"] + 1))
        return s

    labels = {}
    for base in sorted(set(smmu_by_off.values())):
        labels[base] = smmu_label_for_base(base, dt_smmus)
    print(f"INFO dt-smmus={ {k: (v['node'], v.get('reg')) for k, v in dt_smmus.items()} }")
    print(f"INFO dt-iommus tuples={len(all_tuples)} "
          f"files={len(dts_files)} overlay-board-sids-none-expected-see-audit")

    mismatch = iort_only = 0
    print("== DT devices ==")
    for t in all_tuples:
        base = next((b for b, l in labels.items() if l == t["smmu_label"]), None)
        sid = t["sid"]
        status = "?"
        if sid is None:
            status = f"WARN unparsed-macro sid_tok={t['sid_tok']}"
        elif base is None:
            status = "WARN smmu-label-not-in-iort"
        elif sid in iort_set(base):
            status = "MATCH"
        else:
            status = "MISMATCH dt-only (no IORT mapping)"
            mismatch += 1
        print(f"{status} dt {t['smmu_label']} sid={t['sid_tok']} "
              f"mask={t['mask_tok']} node={t['node']} labels={t['labels']} "
              f"path={t['path']} {pathlib.Path(t['file']).name}:{t['line']}")

    print("== IORT named components ==")
    for n in nodes:
        if n["type"] != 1:
            continue
        last = n["name"].replace("\\_SB.", "").split(".")[-1]
        present = last in acpi_names
        for m in n["maps"]:
            lab = labels.get(m["smmu_base"], hex(m["smmu_base"]))
            outs = list(range(m["output"], m["output"] + m["count"] + 1))
            for o in outs:
                st = "MATCH" if o in dt_set(lab) else "IORT-ONLY"
                if st == "IORT-ONLY":
                    iort_only += 1
                print(f"{st} iort {n['name']} present_name={present} "
                      f"in=0x{m['input']:08x} cnt={m['count']} "
                      f"out=0x{o:x} smmu={lab}@0x{m['smmu_base']:x} "
                      f"ref=0x{m['ref']:x} flags={m['flags']}")
    print("== IORT RC / other ==")
    for n in nodes:
        if n["type"] in (1, 3):
            continue
        for m in n.get("maps", []):
            lab = labels.get(m["smmu_base"], hex(m["smmu_base"]))
            for o in range(m["output"], m["output"] + m["count"] + 1):
                st = "MATCH" if o in dt_set(lab) else "IORT-ONLY"
                if st == "IORT-ONLY":
                    iort_only += 1
                print(f"{st} iort {n['desc']} in=0x{m['input']:08x} "
                      f"cnt={m['count']} out=0x{o:x} smmu={lab} ref=0x{m['ref']:x}")

    print(f"SUMMARY dt_tuples={len(all_tuples)} mismatch_dt_only={mismatch} "
          f"iort_only_sids={iort_only} strict={args.strict}")
    if mismatch:
        print("RESULT FAIL (DT-ONLY mismatch in SM7150/A71 DT devices)")
        return 1
    if args.strict and iort_only:
        print("RESULT FAIL (--strict: IORT-ONLY present)")
        return 1
    print("RESULT PASS")
    return 0


def _asl_via(args, cand, dts_files):
    # Re-run with --iort-asl (strip any --iort-aml + its value).
    argv, skip = [], False
    for a in sys.argv[1:]:
        if skip:
            skip = False
            continue
        if a == "--iort-aml":
            skip = True
            continue
        if a.startswith("--iort-aml="):
            continue
        argv.append(a)
    return main(argv + ["--iort-asl", cand])


if __name__ == "__main__":
    sys.exit(main())
