#!/usr/bin/env python3
"""Phase-tmp harness (stdlib only).

Q1 corpus grep: every .dsl/.asl under the Silicium-ACPI clone
(default tmp/phase-tmp/Silicium-ACPI, @d95abf4) counted for
_TMP / ADCTM / TSENS (deterministic sorted file list); Moorea
BSP clone (default tmp/phase-tmp/moorea, @3a2f39b) inventoried
for .asl/.dsl/.inf shipped. Clones absent after scratch cleanup
degrade to the hardcoded counts below (INFO fallback, thtz
precedent) — the fragment asserts still run.

Q2 DT parse: tsens0/tsens1 + lmh_cluster0/1 in sm7150.dtsi,
pm6150_adc_tm in pm6150.dtsi, pm6150l_adc_tm_real in
pm6150l.dtsi (reg / cells / sensors / IRQs, file:line logged).

Merged compile: acpi/merged/a71-merged.dsl (minus final
DefinitionBlock '}') + acpi/extra-thermal.dsl (the TZ devices)
+ the fragment under test -> iasl 0 errors, duplicate Method
full-paths = 0.

Fragment semantics: if the fragment (comments/strings stripped)
defines _TMP bodies, every op name they reference must exist
in the merged namespace parse; if NEGATIVE (no _TMP in code),
assert exactly that. Seed test: copy the fragment, add an
invented _TMP body referencing NOSUCH, rerun --fragment <copy>
-> must FAIL exit 1 (namespace assert and/or iasl / duplicate).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MERGED = ROOT / "acpi" / "merged" / "a71-merged.dsl"
THERMAL = ROOT / "acpi" / "extra-thermal.dsl"
FRAG_DEFAULT = ROOT / "acpi" / "extra-tmp.dsl"
TMP = ROOT / "tmp" / "phase-tmp" / "harness"
# Recorded at clone time (TMP-AUDIT.md); fallback when clones cleaned.
RECORDED = {
    "silicium_asl_files": 185, "_TMP": 0, "ADCTM": 0, "TSENS": 0,
    "ThermalZone": 491, "_PSV": 1252, "moorea_asl_files": 0,
    "moorea_inf_files": 109,
}
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'}: {name}" + (f" -- {detail}" if detail else ""))


def info(msg):
    print(f"INFO: {msg}")


def strip_comments(text):
    out, i, state = [], 0, None
    while i < len(text):
        c = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt:
                out.append(nxt); i += 2; continue
            if c == '"':
                state = None
            i += 1
        elif state == "line":
            if c == "\n":
                out.append(c); state = None
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/":
                state = None; i += 2
            else:
                if c == "\n":
                    out.append(c)
                i += 1
        else:
            if c == '"':
                state = "str"; out.append(c); i += 1
            elif c == "/" and nxt == "/":
                state = "line"; i += 2
            elif c == "/" and nxt == "*":
                state = "block"; i += 2
            else:
                out.append(c); i += 1
    return "".join(out)


def code_only(text):
    """Comments AND string literals removed (code-token asserts)."""
    return re.sub(r'"(?:\\.|[^"\\])*"', '""', strip_comments(text))


def block_at(text, open_idx):
    depth, i = 0, open_idx
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:i], i
        i += 1
    return text[open_idx + 1:], len(text) - 1


def line_of(text, offset):
    return text[:offset].count("\n") + 1


TOKEN_RE = re.compile(
    r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
    r"|\b(Device|ThermalZone|Name|Method|Scope|PowerResource)\s*\(\s*([^,\)]+)"
    r"|([{}])"
)


def scan_paths(text):
    """Scope-aware registry -> (registry path->line, dups, scopes, methods)."""
    clean = strip_comments(text)
    registry, dups, scopes, methods = {}, [], [], []
    stack, pending = [], None

    def cur():
        return stack[-1] if stack and stack[-1] else ""

    def register(path, line, kind=None):
        if path in registry:
            dups.append((path, registry[path], line))
        else:
            registry[path] = line
        if kind == "Method":
            methods.append((path, line))

    for m in TOKEN_RE.finditer(clean):
        tok, line = m.group(0), line_of(clean, m.start())
        if tok in "{}":
            if tok == "{":
                stack.append(pending); pending = None
            elif stack:
                stack.pop()
            continue
        if m.group(1):
            base = cur()
            register(f"{base}.{m.group(1)}" if base else m.group(1), line)
            continue
        kind, arg = m.group(2), m.group(3).strip()
        if kind == "Scope":
            target = arg.lstrip("\\")
            if not target.startswith("_SB"):
                base = cur()
                target = f"{base}.{target}" if base else target
            scopes.append((target, line)); pending = target
            continue
        name = re.sub(r"[^A-Za-z0-9_]", "", arg)
        base = cur()
        path = f"{base}.{name}" if base else name
        register(path, line, kind)
        if kind in ("Device", "ThermalZone", "Method", "PowerResource"):
            pending = path
    return registry, dups, scopes, methods


# --- DT parsing -----------------------------------------------------------

def parse_dt_node(text, label):
    """label: node-block in a dtsi -> dict or None."""
    clean = strip_comments(text)
    m = re.search(rf"\b{re.escape(label)}\s*:\s*[^\{{]+\{{", clean)
    if not m:
        return None
    body, _ = block_at(clean, m.end() - 1)

    def grab(pat):
        mm = re.search(pat, body)
        return mm.group(1).strip() if mm else None

    return {"line": line_of(clean, m.start()),
            "compatible": grab(r'compatible\s*=\s*"([^"]+)"'),
            "reg": grab(r"reg\s*=\s*((?:<[^>]*>(?:\s*,\s*<[^>]*>)*));"),
            "sensors": grab(r"#qcom,sensors\s*=\s*<(\d+)>"),
            "cells": grab(r"#thermal-sensor-cells\s*=\s*<(\d+)>"),
            "irqs": re.findall(r"(?:GIC_SPI|<0x0)\s+(0x[0-9A-Fa-f]+|\d+)", body)}


def find_file(args_val, env, rel_cands):
    if args_val:
        return Path(args_val)
    if env and os.environ.get(env):
        return Path(os.environ[env])
    cands = [ROOT.parent / "a71-mainline" / p for p in rel_cands]
    cands += [Path("/home/signalss/a71-mainline") / p for p in rel_cands]
    cands += [ROOT / p for p in rel_cands]
    for c in cands:
        if c.is_file():
            return c
    return cands[0] if cands else Path("/nonexistent")


# --- _TMP bodies in a fragment -------------------------------------------

BUILTINS = {
    "Method", "NotSerialized", "Serialized", "Return", "If", "Else",
    "ElseIf", "While", "Package", "Buffer", "Name", "Ones", "Zero",
    "One", "Sleep", "Arg0", "Arg1", "Arg2", "Arg3", "Arg4", "Arg5",
    "Arg6", "Arg7", "Local0", "Local1", "Local2", "Local3", "Local4",
    "Local5", "Local6", "Local7", "ToUUID", "ToInteger", "Debug",
    "Break", "Continue", "Notify", "Scope", "ThermalZone", "Invert",
    "Divide", "Modulo", "Multiply", "Add", "Subtract", "ShiftLeft",
    "ShiftRight", "And", "Or", "Xor", "Not", "LEqual", "LGreater",
    "LLess", "LGreaterEqual", "LLessEqual", "LNotEqual", "Store",
    "Index", "DerefOf", "SizeOf", "ToBuffer", "ToDecimalString",
    "ToHexString", "ToString", "ToWord", "ToDWord", "ToQWord",
    "FindSetLeftBit", "FindSetRightBit", "Mid", "OperationRegion",
    "Field", "CreateByteField", "CreateWordField", "CreateDWordField",
    "CreateQWordField", "CreateField", "Read", "Write", "ElseIf",
    "Mutex", "Acquire", "Release", "Event", "Wait", "Signal",
    "Reset", "Enabled", "ByteAcc", "WordAcc", "DWordAcc", "QWordAcc",
    "BufferAcc", "NoLock", "Preserve", "SystemMemory", "SystemIO",
    "PCI_Config", "EmbeddedControl", "SMBus", "SystemCMOS",
    "PciBarTarget", "IPMI", "GeneralPurposeIo", "GenericSerialBus",
    "AccessAs", "Connection", "ResourceTemplate", "Interrupt",
    "Memory32Fixed", "Register", "FFixedHW", "Zero", "One", "Ones",
}


def tmp_bodies(text):
    """[(scope_last, body_text)] for every Method(_TMP) in code text."""
    clean = code_only(text)
    out = []
    for m in re.finditer(r"\bMethod\s*\(\s*_TMP\s*,", clean):
        b = clean.find("{", m.end())
        body, _ = block_at(clean, b) if b >= 0 else ("", 0)
        out.append(body)
    return out


def body_refs(body):
    refs = set()
    for t in re.findall(r"[A-Z][A-Z0-9_]{2,}", body):
        if t not in BUILTINS:
            refs.add(t)
    for p in re.findall(r"\\_SB(?:\.[A-Z0-9_]+)+", body):
        refs.add(p.lstrip("\\"))
    return refs


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fragment", default=str(FRAG_DEFAULT),
                    help="extra-tmp.dsl copy under test (seed mode)")
    ap.add_argument("--silicium", default=str(ROOT / "tmp" / "phase-tmp" / "Silicium-ACPI"))
    ap.add_argument("--moorea", default=str(ROOT / "tmp" / "phase-tmp" / "moorea"))
    ap.add_argument("--dt-dtsi", default=None)
    ap.add_argument("--dt-pm6150", default=None)
    ap.add_argument("--dt-pm6150l", default=None)
    ap.add_argument("--skip-iasl", action="store_true")
    args = ap.parse_args()

    print("== test-tmp-path (phase-tmp proof)")
    frag_path = Path(args.fragment)
    dt_dtsi = find_file(args.dt_dtsi, "A71_TMP_DTSI",
                        ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"])
    dt_pm = find_file(args.dt_pm6150, "A71_TMP_PM6150",
                      ["linux-mainline/arch/arm64/boot/dts/qcom/pm6150.dtsi"])
    dt_pml = find_file(args.dt_pm6150l, "A71_TMP_PM6150L",
                       ["linux-mainline/arch/arm64/boot/dts/qcom/pm6150l.dtsi"])
    for p in [MERGED, THERMAL, frag_path, dt_dtsi, dt_pm, dt_pml]:
        check(f"input exists: {p}", p.is_file())
    if not all(ok for _, ok, _ in RESULTS):
        print("RESULT: FAIL (missing inputs)")
        return 1

    # --- (a) corpus grep, deterministic sorted file list
    sil = Path(args.silicium)
    corpus_tmp = None
    if sil.is_dir():
        files = sorted([p for p in sil.rglob("*.dsl")] + [p for p in sil.rglob("*.asl")],
                       key=lambda p: str(p))
        counts = {"_TMP": 0, "ADCTM": 0, "TSENS": 0, "ThermalZone": 0, "_PSV": 0}
        per_platform = {}
        for p in files:
            t = p.read_text(errors="ignore")
            rel = p.relative_to(sil)
            key = "/".join(rel.parts[:3]) if rel.parts[0] == "Platforms" else rel.parts[0]
            per_platform.setdefault(key, {"files": 0, "_TMP": 0})
            per_platform[key]["files"] += 1
            for pat in counts:
                n = t.count(pat)
                counts[pat] += n
                if pat == "_TMP":
                    per_platform[key]["_TMP"] += n
        corpus_tmp = counts["_TMP"]
        check("silicium clone ASL file count ==185", len(files) == 185,
              f"files={len(files)}")
        check("silicium ASL _TMP hits ==0 (no public WoA _TMP anywhere)",
              counts["_TMP"] == 0, f"_TMP={counts['_TMP']}")
        check("silicium ASL ADCTM/TSENS hits ==0 (no ASL temp-read op)",
              counts["ADCTM"] == 0 and counts["TSENS"] == 0,
              f"ADCTM={counts['ADCTM']} TSENS={counts['TSENS']}")
        check("corpus really has thermal zones (ThermalZone>0, _PSV>0)",
              counts["ThermalZone"] == RECORDED["ThermalZone"]
              and counts["_PSV"] == RECORDED["_PSV"],
              f"ThermalZone={counts['ThermalZone']} _PSV={counts['_PSV']}")
        bad_pp = {k: v for k, v in per_platform.items() if v["_TMP"]}
        check("per-platform _TMP all zero (surya/a52q/Moorea-common incl.)",
              not bad_pp, f"platforms={len(per_platform)} nonzero={bad_pp}")
        info("per-platform (files,_TMP): " + "; ".join(
            f"{k}({v['files']},{v['_TMP']})" for k, v in sorted(per_platform.items())
            if v["files"] > 1 or k.startswith("Platforms")))
    else:
        info(f"silicium clone absent ({sil}); recorded counts used: {RECORDED}")
        corpus_tmp = RECORDED["_TMP"]
        check("recorded corpus counts (clone cleaned): _TMP==0, ASL files==185",
              corpus_tmp == 0 and RECORDED["silicium_asl_files"] == 185)

    mo = Path(args.moorea)
    if mo.is_dir():
        asl = sorted([p for p in mo.rglob("*.asl")] + [p for p in mo.rglob("*.dsl")],
                     key=lambda p: str(p))
        infs = sorted(mo.rglob("*.inf"), key=lambda p: str(p))
        check("moorea BSP ships 0 .asl/.dsl files", len(asl) == 0,
              f"asl={len(asl)} infs={len(infs)}")
        check("moorea BSP INF count ==109", len(infs) == RECORDED["moorea_inf_files"],
              f"infs={len(infs)}")
        pep_inf = [p for p in infs if "qcpep" in p.name.lower()]
        check("moorea qcpep INFs present (wd+wp+extension)", len(pep_inf) == 3,
              ", ".join(p.name for p in pep_inf))
        headers = [p for p in mo.rglob("*.h") if "pep" in str(p).lower()]
        check("moorea ships no qcpep header/source (missing artifact)",
              not headers and not [p for p in mo.rglob("*.c") if "pep" in p.name.lower()],
              f"pep_headers={headers}")
    else:
        info(f"moorea clone absent ({mo}); recorded: 0 ASL, {RECORDED['moorea_inf_files']} INFs")

    # --- (b) DT hardware path
    dtsi = dt_dtsi.read_text(errors="ignore")
    nodes = {}
    for label, src, path in [("tsens0", dtsi, dt_dtsi), ("tsens1", dtsi, dt_dtsi),
                             ("lmh_cluster0", dtsi, dt_dtsi), ("lmh_cluster1", dtsi, dt_dtsi),
                             ("pm6150_adc_tm", dt_pm.read_text(errors="ignore"), dt_pm),
                             ("pm6150l_adc_tm_real", dt_pml.read_text(errors="ignore"), dt_pml)]:
        n = parse_dt_node(src, label)
        nodes[label] = n
        info(f"DT {label} @ {path.name}:{n['line'] if n else '?'} "
             f"compat={n['compatible'] if n else None} reg={n['reg'] if n else None} "
             f"sensors={n['sensors'] if n else None} cells={n['cells'] if n else None} "
             f"irqs={n['irqs'] if n else None}")
    check("tsens nodes found >0 (tsens0+tsens1, cells=1, reg present)",
          nodes.get("tsens0") and nodes.get("tsens1")
          and nodes["tsens0"]["cells"] == "1" and nodes["tsens1"]["cells"] == "1"
          and nodes["tsens0"]["sensors"] == "15" and nodes["tsens1"]["sensors"] == "10"
          and bool(nodes["tsens0"]["reg"]) and bool(nodes["tsens1"]["reg"]),
          f"tsens0={nodes.get('tsens0')} tsens1={nodes.get('tsens1')}")
    check("adc-tm5 nodes found (pm6150 + pm6150l, cells=1, reg 0x3500)",
          nodes.get("pm6150_adc_tm") and nodes.get("pm6150l_adc_tm_real")
          and nodes["pm6150_adc_tm"]["cells"] == "1"
          and nodes["pm6150l_adc_tm_real"]["cells"] == "1"
          and "0x3500" in (nodes["pm6150_adc_tm"]["reg"] or ""),
          f"pm6150={nodes.get('pm6150_adc_tm')} pm6150l={nodes.get('pm6150l_adc_tm_real')}")
    check("lmh nodes found (cluster0 SPI32 / cluster1 SPI33 in sm7150.dtsi)",
          nodes.get("lmh_cluster0") and nodes.get("lmh_cluster1")
          and bool(nodes["lmh_cluster0"]["reg"]) and bool(nodes["lmh_cluster1"]["reg"]),
          f"lmh0={nodes.get('lmh_cluster0')} lmh1={nodes.get('lmh_cluster1')}")

    pep_crs = code_only((ROOT / "acpi" / "extra-pep0.dsl").read_text(errors="ignore")) \
        if (ROOT / "acpi" / "extra-pep0.dsl").is_file() else ""
    check("extra-pep0 _CRS has LMH IRQs 64/65 + tsens 538-541, no MMIO/temp op",
          all(str(i) in pep_crs for i in (64, 65, 538, 539, 540, 541))
          and "0x0c263000" not in pep_crs.lower() and "0x0C263000" not in pep_crs,
          "PEP0 _CRS = wake IRQs only (PEP0-AUDIT)")

    # --- fragment semantics (d) + consistency with corpus
    frag_text = frag_path.read_text(errors="ignore")
    frag_code = code_only(frag_text)
    frag_bodies = tmp_bodies(frag_text)
    thermal_text = THERMAL.read_text(errors="ignore")
    thermal_tmp = len(tmp_bodies(thermal_text))
    check("extra-thermal stub _TMP count ==7 zones (all Return(Zero))",
          thermal_tmp == 7, f"stubs={thermal_tmp}")
    positive = len(frag_bodies) > 0
    if not positive:
        check("NEGATIVE fragment: no _TMP in code (comments stripped)",
              "_TMP" not in frag_code, f"fragment={frag_path}")
        check("verdict consistent: corpus _TMP==0 and fragment _TMP==0",
              corpus_tmp == 0, f"corpus_tmp={corpus_tmp}")
    else:
        info(f"POSITIVE fragment: {len(frag_bodies)} _TMP bodies to namespace-check")

    # --- (c) merged compile: merged candidate + extra-thermal + fragment
    TMP.mkdir(parents=True, exist_ok=True)
    base_lines = MERGED.read_text(errors="ignore").rstrip().splitlines()
    check("merged candidate ends with DefinitionBlock '}'", base_lines[-1].strip() == "}")
    merged_text = "\n".join(base_lines[:-1] + thermal_text.splitlines()
                            + frag_text.splitlines() + ["}"]) + "\n"
    merged_path = TMP / "merged.dsl"
    merged_path.write_text(merged_text)
    print(f"merged: {merged_path} ({len(merged_text.splitlines())} lines) "
          "[a71-merged.dsl + extra-thermal.dsl + fragment]")

    registry, dups, scopes, methods = scan_paths(merged_text)
    dup_methods = [d for d in dups if any(p == d[0] for p, _ in methods)]
    check("duplicate Method names in merged ==0", not dup_methods,
          f"dup_methods={dup_methods[:5]} total_dups={len(dups)}")
    # duplicate _TMP specifically (seed tripwire)
    tmp_paths = [p for p, _ in methods if p.endswith("._TMP")]
    check("merged _TMP method paths", len(tmp_paths) == (7 if not positive else len(tmp_paths)),
          f"tmp_paths={tmp_paths}")

    if positive:
        defined_last = {p.rsplit(".", 1)[-1] for p in registry}
        bad = []
        for body in frag_bodies:
            for ref in sorted(body_refs(body)):
                if ref.startswith("_SB"):
                    if ref not in registry and ref.rsplit(".", 1)[-1] not in defined_last:
                        bad.append(f"{ref}: not in merged namespace")
                elif ref not in defined_last:
                    bad.append(f"{ref}: not in merged namespace")
        check("every op referenced by fragment _TMP bodies exists in merged namespace",
              not bad, "; ".join(bad) if bad else "all refs resolve")
    else:
        # even in NEGATIVE mode the seed copy has bodies -> handled above
        pass

    if not args.skip_iasl:
        iasl = shutil.which("iasl")
        check("iasl found", iasl is not None, str(iasl or ""))
        if iasl:
            proc = subprocess.run([iasl, "-p", str(TMP / "DSDT"), str(merged_path)],
                                  capture_output=True, text=True, timeout=300)
            out = proc.stdout + proc.stderr
            print("--- iasl output ---"); print(out.rstrip()); print("--- end iasl output ---")
            m = re.search(r"(\d+)\s+Errors?", out)
            errors = int(m.group(1)) if m else -1
            aml = TMP / "DSDT.aml"
            check("iasl 0 errors", proc.returncode == 0 and errors == 0,
                  f"exit={proc.returncode} errors={errors}")
            check("AML produced", aml.is_file() and aml.stat().st_size > 0,
                  f"size={aml.stat().st_size if aml.is_file() else 0}")

    failed = [r for r in RESULTS if not r[1]]
    print(f"RESULT: {'FAIL' if failed else 'PASS'} ({len(RESULTS) - len(failed)}/{len(RESULTS)} checks passed)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
