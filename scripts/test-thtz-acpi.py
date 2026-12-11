#!/usr/bin/env python3
"""Phase-thtz harness (stdlib only).

Parses DT ground truth (mainline sm7150-samsung-a71.dts thermal-zones,
sm7150.dtsi tsens0/tsens1 nodes, android sdmmagpie-thermal.dtsi,
stock overlay r07), applies patches/pep0-thtz-table.patch to a TEMP
copy of acpi/extra-pep0.dsl, and asserts:
  1. every (controller,channel) sensor ID in the patched S2ZN package
     exists in DT ground truth and matches its DTZONE sensor exactly;
  2. every DT zone sensor of the 7 extra-thermal.dsl fragment zones
     appears in S2ZN (the other 25 DT zones are printed listed-missing);
  3. THTZ Arg0 cases are exactly the TZ numbers of those 7 zones, a
     subset of the sister (surya/a52q) Arg0 case set, each with the
     sister TPSV-set + Notify(0x81) + Return(_PSV()) shape;
  4. temp merged compile (a71.dsl + patched extra-pep0 +
     extra-thermal.dsl -- the TZ devices the dispatch references)
     under iasl: 0 errors, AML produced.
Duplicate PEP0/THTZ vs acpi/a71-perfect.dsl is printed as a
KNOWN-COLLISION line only (merge agent picks one PEP0 lane).

Seed test: copy the patched extra-pep0.dsl, add 999 to one S2ZN
channel, rerun with --patched-pep0 <copy> -> must FAIL exit 1.
DT sources: --dt-* args, else $A71_* env, else local a71-mainline.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PEP0_SRC = ROOT / "acpi" / "extra-pep0.dsl"
PATCH_DEFAULT = ROOT / "patches" / "pep0-thtz-table.patch"
BASE = ROOT / "acpi" / "a71.dsl"
PERFECT = ROOT / "acpi" / "a71-perfect.dsl"
THERMAL_FRAG = ROOT / "acpi" / "extra-thermal.dsl"
TMP = ROOT / "tmp" / "phase-thtz" / "harness"
# Sister THTZ Arg0 cases, surya DSDT.dsl:563-1534 / a52q:830-1801
# (identical sets; only HID prefix differs). Cross-checked against a
# local Silicium-ACPI clone when one is present in tmp/phase-thtz/.
SISTER_ARG0 = {1, 3, 5, 7, 9, 15, 16, 17, 18, 19, 20, 21, 22, 38, 40, 41, 99}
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


def parse_int(tok):
    tok = tok.strip()
    if tok == "One":
        return 1
    if tok == "Zero":
        return 0
    return int(tok, 0)


def line_of(text, offset):
    return text[:offset].count("\n") + 1


def parse_dt_zones(text):
    """thermal-zones block -> {zone: {label, chan, sensor_line, trips}}."""
    clean = strip_comments(text)
    m = re.search(r"thermal-zones\s*\{", clean)
    if not m:
        return {}
    zones_text, _ = block_at(clean, m.end() - 1)
    base_off = m.end()  # zones_text starts just after '{'
    zones = {}
    pos = 0
    while pos < len(zones_text):
        mm = re.search(r"([A-Za-z0-9\-]+)\s*\{", zones_text[pos:])
        if not mm:
            break
        name = mm.group(1)
        body, end = block_at(zones_text, pos + mm.end() - 1)
        sm = re.search(r"thermal-sensors\s*=\s*<([^>]*)>", body)
        label = chan = None
        sline = None
        if sm:
            toks = sm.group(1).split()
            if toks:
                label = toks[0].lstrip("&")
            if len(toks) > 1:
                chan = int(toks[1], 0) if re.fullmatch(r"(0x[0-9A-Fa-f]+|\d+)", toks[1]) else toks[1]
            sline = line_of(clean, base_off + pos + mm.end() - 1 + 1 + sm.start()) if False else \
                line_of(clean, clean.find("thermal-sensors", base_off + pos))
        zones[name] = {"label": label, "chan": chan, "line": sline}
        pos = end + 1
    return zones


def parse_tsens(text):
    """tsens0/tsens1 nodes in sm7150.dtsi -> {label: {line, reg, sensors, cells}}."""
    clean = strip_comments(text)
    out = {}
    for label in ("tsens0", "tsens1"):
        m = re.search(rf"\b{label}\s*:\s*thermal-sensor@[0-9A-Fa-fx]+\s*\{{", clean)
        if not m:
            continue
        body, _ = block_at(clean, m.end() - 1)
        def grab(pat):
            mm = re.search(pat, body)
            return mm.group(1).strip() if mm else None
        out[label] = {
            "line": line_of(clean, m.start()),
            "reg": grab(r"reg\s*=\s*((?:<[^>]*>\s*,?\s*)+);"),
            "sensors": grab(r"#qcom,sensors\s*=\s*<(\d+)>"),
            "cells": grab(r"#thermal-sensor-cells\s*=\s*<(\d+)>"),
        }
    return out


def parse_android(text):
    """&thermal_zones children at depth 0 -> {zone: {}} (trips consumed)."""
    clean = strip_comments(text)
    m = re.search(r"&thermal_zones\s*\{", clean)
    if not m:
        return {}
    ztext, _ = block_at(clean, m.end() - 1)
    zones = {}
    pos = 0
    while pos < len(ztext):
        mm = re.search(r"([a-z0-9\-]+)\s*\{", ztext[pos:])
        if not mm:
            break
        _, end = block_at(ztext, pos + mm.end() - 1)
        zones[mm.group(1)] = {}
        pos = end + 1
    return zones


def parse_overlay(text):
    sensors = re.findall(r"thermal-sensors\s*=\s*<([^>]*)>", text)
    temps = []
    for m in re.finditer(r"temperature\s*=\s*<(0x[0-9A-Fa-f]+|\d+)>", text):
        temps.append((line_of(text, m.start()), int(m.group(1), 0)))
    tzline = None
    m = re.search(r"thermal_zones\s*=", text)
    if m:
        tzline = line_of(text, m.start())
    return {"sensors": sensors, "temps": temps, "tzline": tzline}


def parse_thermal_frag(text):
    """ThermalZone(TZn) + preceding DTZONE comment -> {n: dtzone}."""
    markers = [(m.start(), m.group(1)) for m in re.finditer(r"DTZONE\s+([A-Za-z0-9\-]+)", text)]
    out = {}
    for m in re.finditer(r"ThermalZone\s*\(\s*TZ(\d+)\s*\)", text):
        dz = None
        for pos, name in markers:
            if pos < m.start():
                dz = name
        out[int(m.group(1))] = dz
    return out


def parse_s2zn(text):
    clean = strip_comments(text)
    m = re.search(r"Name\s*\(\s*S2ZN\s*,\s*Package\s*\([^)]*\)\s*\{", clean)
    if not m:
        return None
    body, _ = block_at(clean, m.end() - 1)
    triples = []
    for tm in re.finditer(r"Package\s*\([^)]*\)\s*\{\s*([^,{}]+),\s*([^,{}]+),\s*([^,{}]+)\s*\}", body):
        triples.append(tuple(parse_int(tm.group(i)) for i in (1, 2, 3)))
    return triples


def parse_thtz(text):
    clean = strip_comments(text)
    m = re.search(r"Method\s*\(\s*THTZ\s*,\s*4\s*,", clean)
    if not m:
        return None
    brace = clean.find("{", m.end())
    body, _ = block_at(clean, brace)
    cases = [parse_int(x) for x in re.findall(r"Arg0\s*==\s*(One|Zero|0x[0-9A-Fa-f]+|\d+)", body)]
    return {
        "cases": cases,
        "tpsv": re.findall(r"\\_SB\.(TZ\d+)\.TPSV\s*=\s*Arg1", body),
        "notify": len(re.findall(r"Notify\s*\(\s*\\_SB\.TZ\d+\s*,\s*0x81\s*\)", body)),
        "psv": re.findall(r"Return\s*\(\s*\\_SB\.(TZ\d+)\._PSV\s*\(\s*\)\s*\)", body),
        "sentinel": len(re.findall(r"Return\s*\(\s*0xFFFF\s*\)", body)),
        "bad_refs": re.findall(r"\\_SB\.TZ\d+\.(TTSP|TTC1|TTC2|TCRT)", body),
    }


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


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--patch", default=str(PATCH_DEFAULT))
    ap.add_argument("--patched-pep0", default=None,
                    help="already-patched extra-pep0.dsl copy (seed test); skips patch apply")
    ap.add_argument("--pep0-src", default=str(PEP0_SRC))
    ap.add_argument("--dt-main", default=None)
    ap.add_argument("--dt-dtsi", default=None)
    ap.add_argument("--dt-android", default=None)
    ap.add_argument("--dt-overlay", default=None)
    ap.add_argument("--skip-iasl", action="store_true")
    args = ap.parse_args()

    print("== test-thtz-acpi (phase-thtz proof)")
    dt_main = find_file(args.dt_main, "A71_THTZ_DTS",
                        ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"])
    dt_dtsi = find_file(args.dt_dtsi, "A71_THTZ_DTSI",
                        ["linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi"])
    dt_and = find_file(args.dt_android, "A71_THTZ_ANDROID",
                       ["linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-thermal.dtsi"])
    dt_ovr = find_file(args.dt_overlay, "A71_THTZ_OVERLAY",
                       ["linux-android/arch/arm64/boot/dts/samsung/sm7150-sec-a71-eur-overlay-r07.dts"])
    patch_path = Path(args.patch)
    pep0_src = Path(args.pep0_src)
    for p in [BASE, PERFECT, THERMAL_FRAG, pep0_src, dt_main, dt_dtsi, dt_and, dt_ovr]:
        check(f"input exists: {p}", p.is_file())
    check("patch exists (or --patched-pep0 supplied)", patch_path.is_file() or bool(args.patched_pep0),
          str(patch_path))
    if not all(ok for _, ok, _ in RESULTS):
        print("RESULT: FAIL (missing inputs)")
        return 1

    # --- DT ground truth
    zones = parse_dt_zones(dt_main.read_text(errors="ignore"))
    check("DT mainline thermal-zones parsed ==32", len(zones) == 32, f"zones={len(zones)}")
    tsens = parse_tsens(dt_dtsi.read_text(errors="ignore"))
    t_ok = (set(tsens) == {"tsens0", "tsens1"}
            and tsens["tsens0"]["sensors"] == "15" and tsens["tsens0"]["cells"] == "1"
            and tsens["tsens1"]["sensors"] == "10" and tsens["tsens1"]["cells"] == "1"
            and all(tsens[k]["reg"] for k in tsens))
    check("tsens0/tsens1 nodes parsed (15/10 sensors, cells=1, reg present)", t_ok,
          "; ".join(f"{k}@line{v['line']} sensors={v['sensors']} cells={v['cells']} reg={v['reg']}"
                    for k, v in sorted(tsens.items())))
    ctrl_count = {"tsens0": int(tsens["tsens0"]["sensors"]) if tsens.get("tsens0") else 0,
                  "tsens1": int(tsens["tsens1"]["sensors"]) if tsens.get("tsens1") else 0}
    gt = {(z["label"], z["chan"]) for z in zones.values() if z["label"] and isinstance(z["chan"], int)}
    info(f"DT ground-truth (label,chan) set: {len(gt)} sensors from {len(zones)} zones")

    and_zones = parse_android(dt_and.read_text(errors="ignore"))
    check("android sdmmagpie-thermal zones parsed ==52 (THERMAL-AUDIT conflict source)",
          len(and_zones) == 52, f"android_zones={len(and_zones)}")
    ovr = parse_overlay(dt_ovr.read_text(errors="ignore"))
    check("overlay r07 parsed: 0 thermal-sensors refs, 2 lmh temps",
          len(ovr["sensors"]) == 0 and len(ovr["temps"]) == 2,
          f"sensors={len(ovr['sensors'])} temps={ovr['temps']} thermal_zones_line={ovr['tzline']}")
    info("KNOWN-CONFLICT (reused from THERMAL-AUDIT, not re-decided): android 52 zones "
         "vs mainline 32; quiet-therm-step skin trips 43000-58000 have no mainline "
         "counterpart; lmh-dcvs-00/01 stock 95000 overridden by overlay r07 to "
         "0x14c08=85000; overlay fragment@0 adds cooling-maps/BCL zones absent in "
         "mainline. None encoded in the 7-zone THTZ patch.")

    # --- apply patch to temp copy
    TMP.mkdir(parents=True, exist_ok=True)
    if args.patched_pep0:
        patched = Path(args.patched_pep0)
        check("patched pep0 supplied (--patched-pep0)", patched.is_file(), str(patched))
        info("patch apply skipped: using supplied patched copy (seed-test mode)")
    else:
        apply_dir = TMP / "apply"
        (apply_dir / "acpi").mkdir(parents=True, exist_ok=True)
        shutil.copyfile(pep0_src, apply_dir / "acpi" / "extra-pep0.dsl")
        patch_bin = shutil.which("patch")
        check("patch binary found", patch_bin is not None, str(patch_bin or ""))
        if patch_bin:
            with open(patch_path, "rb") as fh:
                proc = subprocess.run([patch_bin, "-p1", "--batch", "-d", str(apply_dir)],
                                      stdin=fh, capture_output=True, text=True, timeout=60)
            check("patch applies cleanly to temp extra-pep0.dsl copy",
                  proc.returncode == 0, (proc.stdout + proc.stderr).strip()[:300])
        patched = apply_dir / "acpi" / "extra-pep0.dsl"
    patched_text = patched.read_text(errors="ignore") if patched.is_file() else ""
    check("patched copy differs from pristine extra-pep0.dsl",
          patched_text != pep0_src.read_text(errors="ignore"))

    # --- S2ZN triples vs DT ground truth
    triples = parse_s2zn(patched_text)
    check("S2ZN package parsed (7 triples)", triples is not None and len(triples) == 7,
          f"triples={triples}")
    triples = triples or []
    ctrl_label = {0: "tsens0", 1: "tsens1"}
    bad = []
    for arg0, ctrl, chan in triples:
        lab = ctrl_label.get(ctrl)
        if lab is None or not isinstance(chan, int) or chan < 0 or chan >= ctrl_count.get(lab, 0) \
                or (lab, chan) not in gt:
            bad.append(f"S2ZN arg0={arg0} ctrl={ctrl} chan={chan}: not in DT ground truth "
                       f"(ctrl_count={ctrl_count})")
    check("every S2ZN sensor ID exists in DT ground truth", not bad,
          "; ".join(bad) if bad else f"{len(triples)} sensors verified: "
          + ", ".join(f"arg0={a}->{ctrl_label.get(c)}/{h}" for a, c, h in triples))

    frag_map = parse_thermal_frag(THERMAL_FRAG.read_text(errors="ignore"))
    check("extra-thermal fragment zones parsed ==7", len(frag_map) == 7,
          f"TZ->DTZONE={frag_map}")
    bad2 = []
    for arg0, ctrl, chan in triples:
        dz = frag_map.get(arg0)
        if dz is None:
            bad2.append(f"arg0={arg0}: no TZ{arg0} in extra-thermal.dsl")
            continue
        z = zones.get(dz)
        if not z:
            bad2.append(f"arg0={arg0}: DTZONE {dz} not in DT zones")
            continue
        want = (ctrl_label.get(ctrl), chan)
        if (z["label"], z["chan"]) != want:
            bad2.append(f"TZ{arg0} {dz}: S2ZN {want} != DT {(z['label'], z['chan'])}")
    check("every S2ZN triple matches its DTZONE sensor exactly (Arg0<->TZ, not channel)",
          not bad2, "; ".join(bad2) if bad2 else "7/7 triples match DTZONE sensors")

    in_table = {frag_map.get(a) for a, _, _ in triples}
    frag_dzs = set(frag_map.values())
    missing7 = sorted(frag_dzs - in_table)
    check("every fragment-zone DT sensor appears in S2ZN", not missing7,
          f"missing={missing7}" if missing7 else "7/7 fragment zones in table")
    listed_missing = sorted(set(zones) - frag_dzs)
    info(f"LISTED-MISSING (no TZ device, THTZ stubs 0xFFFF): {len(listed_missing)} DT zones: "
         + ", ".join(f"{z}({zones[z]['label']}/{zones[z]['chan']})" for z in listed_missing))

    # --- THTZ dispatch shape
    thtz = parse_thtz(patched_text)
    check("THTZ method parsed", thtz is not None)
    thtz = thtz or {"cases": [], "tpsv": [], "notify": 0, "psv": [], "sentinel": 0, "bad_refs": []}
    want_cases = sorted(frag_map)
    check("THTZ Arg0 cases == fragment TZ numbers {1,3,5,9,15,18,40}",
          sorted(thtz["cases"]) == want_cases,
          f"cases={sorted(thtz['cases'])} want={want_cases}")
    check("THTZ Arg0 cases subset of sister set (surya/a52q)",
          set(thtz["cases"]) <= SISTER_ARG0,
          f"sister-only stubbed: {sorted(SISTER_ARG0 - set(thtz['cases']))}")
    check("THTZ sister shape per zone: TPSV set + Notify(0x81) + Return(_PSV())",
          sorted(int(t[2:]) for t in thtz["tpsv"]) == want_cases
          and thtz["notify"] == len(want_cases)
          and sorted(int(t[2:]) for t in thtz["psv"]) == want_cases,
          f"tpsv={thtz['tpsv']} notify={thtz['notify']} psv={thtz['psv']}")
    check("THTZ Arg3!=0 / unknown Arg0 -> 0xFFFF sentinel, no TTSP/TTC1/TTC2/TCRT refs",
          thtz["sentinel"] >= len(want_cases) + 1 and not thtz["bad_refs"],
          f"sentinel_returns={thtz['sentinel']} bad_refs={thtz['bad_refs']}")

    # optional sister-clone cross-check (absent after scratch cleanup)
    surya = ROOT / "tmp" / "phase-thtz" / "Silicium-ACPI" / "Platforms" / "Xiaomi" / "surya" / "Decompiled" / "DSDT.dsl"
    if surya.is_file():
        stext = surya.read_text(errors="ignore")
        m = re.search(r"Method \(THTZ, 4, NotSerialized\)", stext)
        scases = set()
        if m:
            brace = stext.find("{", m.end())
            body, _ = block_at(strip_comments(stext), brace) if False else (stext[brace:], 0)
            scases = {parse_int(x) for x in re.findall(r"_T_0 == (One|Zero|0x[0-9A-Fa-f]+|\d+)", stext[m.start():m.start() + 45000])}
        check("sister clone THTZ Arg0 set == hardcoded sister set", scases == SISTER_ARG0,
              f"clone={sorted(scases)}")
    else:
        info("sister clone absent (scratch cleaned); hardcoded surya/a52q Arg0 set used")

    # --- perfect-dedupe collision (reported, not a failure)
    perf_text = PERFECT.read_text(errors="ignore")
    perf_clean = strip_comments(perf_text)
    perf_pep0 = len(re.findall(r"Device\s*\(\s*PEP0\s*\)", perf_clean))
    perf_thtz = len(re.findall(r"Method\s*\(\s*THTZ\s*,", perf_clean))
    info(f"KNOWN-COLLISION: acpi/a71-perfect.dsl defines Device(PEP0) x{perf_pep0} with "
         f"THTZ method definitions x{perf_thtz} (comment mention only); patched "
         "extra-pep0.dsl completes _SB.PEP0 via Scope and would duplicate perfect's "
         "_SUB/_CRS/GEPT/ROST if both PEP0 lanes merge into one DSDT -- merge agent "
         "must pick ONE PEP0 lane (perfect Device block vs a71.dsl stub + extra-pep0 "
         "Scope), then apply this patch to that lane's PEP0 THTZ stub. Not a failure.")
    check("perfect PEP0 collision reported (known-collision, not failure)", perf_pep0 >= 1,
          f"perfect Device(PEP0)={perf_pep0} perfect THTZ methods={perf_thtz}")

    # --- merged compile
    if not args.skip_iasl:
        base_lines = BASE.read_text(errors="ignore").splitlines()
        while base_lines and not base_lines[-1].strip():
            base_lines.pop()
        merge_ok = bool(base_lines) and base_lines[-1].strip() == "}"
        check("a71.dsl ends with DefinitionBlock '}' (merge point)", merge_ok)
        merged = "\n".join(base_lines[:-1] + patched_text.splitlines()
                           + THERMAL_FRAG.read_text(errors="ignore").splitlines() + ["}"]) + "\n"
        merged_path = TMP / "merged.dsl"
        merged_path.write_text(merged)
        print(f"merged: {merged_path} ({len(merged.splitlines())} lines) "
              "[a71.dsl + patched extra-pep0 + extra-thermal.dsl; thermal fragment "
              "required: THTZ references _SB.TZ1/3/5/9/15/18/40 devices]")
        iasl = shutil.which("iasl")
        check("iasl found", iasl is not None, str(iasl or ""))
        if iasl:
            proc = subprocess.run([iasl, "-p", str(TMP / "DSDT"), str(merged_path)],
                                  capture_output=True, text=True, timeout=180)
            out = proc.stdout + proc.stderr
            print("--- iasl output ---")
            print(out.rstrip())
            print("--- end iasl output ---")
            m = re.search(r"(\d+)\s+Errors", out)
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
