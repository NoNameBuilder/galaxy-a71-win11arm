#!/usr/bin/env python3
"""Phase-thermal harness (stdlib only).

Parses DT thermal-zones (mainline sm7150-samsung-a71.dts by
default, --dt to override), parses acpi/extra-thermal.dsl TZ
devices, asserts:
  1. every fragment zone (DTZONE marker) exists in the DT set;
  2. every TPSV trip constant equals the converted DT value,
     recomputed here: tenthsK = millicelsius//100 + 2730
     (sister integer rule, see acpi/THERMAL-AUDIT.md);
  3. zero duplicate Device/ThermalZone names vs
     acpi/a71-perfect.dsl + acpi/extra-pep0.dsl (scope-aware);
  4. temp merged compile (a71.dsl + extra-pep0 + fragment)
     under iasl: 0 errors, AML produced (warnings listed).
Prints PASS/FAIL per check; exit 1 on any failure.
DT source: --dt files, else $A71_THERMAL_DTS, else the local
a71-mainline checkout. Merged copy lands in tmp/phase-thermal/.
Seed test: alter one TPSV in a tmp copy of the fragment, rerun
with --fragment <copy> -> must FAIL (see logs/phase-thermal-*.log).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FRAGMENT_DEFAULT = ROOT / "acpi" / "extra-thermal.dsl"
PERFECT = ROOT / "acpi" / "a71-perfect.dsl"
EXTRA_PEP0 = ROOT / "acpi" / "extra-pep0.dsl"
BASE = ROOT / "acpi" / "a71.dsl"
TMP = ROOT / "tmp" / "phase-thermal" / "harness"
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'}: {name}" + (f" -- {detail}" if detail else ""))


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
    """Text inside braces starting at text[open_idx]=='{'; also end index."""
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
    return {"One": 1, "Zero": 0}.get(tok, None) if tok in ("One", "Zero") else int(tok, 0)


def parse_dt_zones(text):
    """thermal-zones block -> {zone: {sensors, polling, trips[(mc,hyst,type)]}}."""
    clean = strip_comments(text)
    m = re.search(r"thermal-zones\s*\{", clean)
    if not m:
        return {}
    zones_text, _ = block_at(clean, m.end() - 1)
    zones = {}
    # children at depth 0 of zones_text: `name { ... };`
    pos = 0
    while pos < len(zones_text):
        mm = re.search(r"([A-Za-z0-9\-]+)\s*\{", zones_text[pos:])
        if not mm:
            break
        name = mm.group(1)
        body, end = block_at(zones_text, pos + mm.end() - 1)
        sensor_m = re.search(r"thermal-sensors\s*=\s*<([^>]*)>", body)
        poll_m = re.search(r"polling-delay(?:-passive)?\s*=\s*<(\d+)>", body)
        trips = []
        tm = re.search(r"\btrips\s*\{", body)
        if tm:
            trips_text, _ = block_at(body, tm.end() - 1)
            temps = re.findall(r"temperature\s*=\s*<(0x[0-9A-Fa-f]+|\d+)>", trips_text)
            hysts = re.findall(r"hysteresis\s*=\s*<(0x[0-9A-Fa-f]+|\d+)>", trips_text)
            types = re.findall(r'type\s*=\s*"([^"]+)"', trips_text)
            for k, t in enumerate(temps):
                trips.append((int(t, 0),
                              int(hysts[k], 0) if k < len(hysts) else None,
                              types[k] if k < len(types) else None))
        zones[name] = {
            "sensors": sensor_m.group(1).strip() if sensor_m else "",
            "polling": int(poll_m.group(1)) if poll_m else None,
            "trips": trips,
        }
        pos = end + 1
    return zones


def to_tenths_k(millicelsius):
    """Sister integer rule: tenthsK = mc//100 + 2730 (whole degC)."""
    if millicelsius % 100 != 0:
        raise ValueError(f"trip {millicelsius} mC not convertible by sister rule")
    return millicelsius // 100 + 2730


def parse_fragment(text):
    """Return [{tz, dtzone, tpsv}] using DTZONE comment markers."""
    markers = [(m.start(), m.group(1)) for m in re.finditer(r"DTZONE\s+([A-Za-z0-9\-]+)", text)]
    zones = []
    for m in re.finditer(r"ThermalZone\s*\(\s*([A-Za-z0-9_]+)\s*\)", text):
        dtzone = None
        for pos, name in markers:
            if pos < m.start():
                dtzone = name
        seg = text[m.start():]
        depth, idx = 0, seg.find("{")
        start = idx
        while idx < len(seg):
            if seg[idx] == "{":
                depth += 1
            elif seg[idx] == "}":
                depth -= 1
                if depth == 0:
                    break
            idx += 1
        clean_body = strip_comments(seg[start:idx + 1])
        tpsv_m = re.search(r"Name\s*\(\s*TPSV\s*,\s*(0x[0-9A-Fa-f]+|\d+|One|Zero)\s*\)", clean_body)
        zones.append({
            "tz": m.group(1),
            "dtzone": dtzone,
            "tpsv": parse_int(tpsv_m.group(1)) if tpsv_m else None,
        })
    return zones


TOKEN_RE = re.compile(r'"(?:\\.|[^"\\])*"|[A-Za-z_][A-Za-z0-9_]*|0x[0-9A-Fa-f]+|\d+|\\|[{}().,:]')


def resolve_path(tokens, current):
    parts, absolute = [], bool(tokens) and tokens[0] == "\\"
    for t in tokens:
        if t in ("\\", "."):
            continue
        parts.append(t)
    if parts and parts[0] == "_SB":
        parts = parts[1:]; absolute = True
    return tuple(parts) if absolute else tuple(current) + tuple(parts)


def namespace_entries(text):
    toks = TOKEN_RE.findall(strip_comments(text))
    devices, methods = {}, []
    stack, pending = [()], None
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in ("Device", "ThermalZone", "PowerResource") and i + 2 < len(toks) and toks[i + 1] == "(":
            full = stack[-1] + (toks[i + 2],)
            devices.setdefault(full, [])
            pending = ("path", full); i += 3; continue
        if t == "Method" and i + 2 < len(toks) and toks[i + 1] == "(":
            pending = ("path", stack[-1] + (toks[i + 2],))
            methods.append(pending[1]); i += 3; continue
        if t == "Scope" and i + 1 < len(toks) and toks[i + 1] == "(":
            inner, j = [], i + 2
            while j < len(toks) and toks[j] != ")":
                inner.append(toks[j]); j += 1
            pending = ("path", resolve_path(inner, stack[-1])); i = j + 1; continue
        if t == "{":
            stack.append(pending[1] if pending else stack[-1]); pending = None
        elif t == "}":
            if len(stack) > 1:
                stack.pop()
            pending = None
        i += 1
    return devices, methods


def find_dt(args_dt):
    if args_dt:
        return [Path(p) for p in args_dt]
    env = os.environ.get("A71_THERMAL_DTS")
    cands = []
    if env:
        cands.append(Path(env))
    cands.append(ROOT.parent / "a71-mainline" / "linux-mainline" / "arch" / "arm64" / "boot" / "dts" / "qcom" / "sm7150-samsung-a71.dts")
    cands.append(Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts"))
    return [c for c in cands if c.is_file()][:1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--fragment", default=str(FRAGMENT_DEFAULT))
    ap.add_argument("--dt", action="append", default=None)
    ap.add_argument("--skip-iasl", action="store_true")
    args = ap.parse_args()
    fragment = Path(args.fragment)
    print("== test-thermal-acpi (phase-thermal proof)")
    print(f"root: {ROOT}\nfragment: {fragment}")
    for p in [BASE, PERFECT, EXTRA_PEP0, fragment]:
        check(f"input exists: {p}", p.is_file())
    if not all(ok for _, ok, _ in RESULTS):
        print("RESULT: FAIL (missing inputs)")
        return 1

    dt_paths = find_dt(args.dt)
    check("DT source found", bool(dt_paths), ", ".join(str(p) for p in dt_paths))
    dt_zones = {}
    for p in dt_paths:
        dt_zones.update(parse_dt_zones(p.read_text(errors="ignore")))
    check("DT thermal-zones parsed", len(dt_zones) >= 32,
          f"zones={len(dt_zones)} first-trip sample=" +
          ", ".join(f"{k}:{v['trips'][0][0] if v['trips'] else '-'}" for k, v in list(dt_zones.items())[:3]))

    frag_text = fragment.read_text(errors="ignore")
    frag_zones = parse_fragment(frag_text)
    check("fragment TZ zones parsed", len(frag_zones) > 0,
          f"zones={[z['tz'] + '->' + str(z['dtzone']) for z in frag_zones]}")

    missing = [z for z in frag_zones if not z["dtzone"] or z["dtzone"] not in dt_zones]
    check("every fragment zone exists in DT set", not missing,
          f"missing={[z['tz'] for z in missing]}" if missing else
          f"{len(frag_zones)}/{len(frag_zones)} linked")

    bad_trips = []
    for z in frag_zones:
        if z["dtzone"] not in dt_zones:
            continue
        trips = dt_zones[z["dtzone"]]["trips"]
        if z["tpsv"] is None:
            bad_trips.append(f"{z['tz']}: no TPSV")
            continue
        if not trips:
            bad_trips.append(f"{z['tz']}: DT zone has no trips")
            continue
        want = to_tenths_k(trips[0][0])
        if z["tpsv"] != want:
            bad_trips.append(f"{z['tz']}: TPSV={z['tpsv']} want {want} (DT first trip {trips[0][0]} mC)")
    check("every TPSV equals converted DT first trip", not bad_trips,
          "; ".join(bad_trips) if bad_trips else f"{len(frag_zones)} zones verified")

    dup_bad = []
    frag_devs, _ = namespace_entries(frag_text)
    for other in (PERFECT, EXTRA_PEP0):
        other_devs, _ = namespace_entries(other.read_text(errors="ignore"))
        inter = set(frag_devs) & set(other_devs)
        if inter:
            dup_bad.append(f"{other.name}: {sorted('/'.join(x) for x in inter)}")
    # internal duplicates: ThermalZone names unique
    names = [z["tz"] for z in frag_zones]
    if len(names) != len(set(names)):
        dup_bad.append(f"internal TZ duplicates: {names}")
    check("duplicate Device/ThermalZone names vs perfect+pep0 = 0", not dup_bad,
          "; ".join(dup_bad) if dup_bad else f"fragment devices={sorted('/'.join(x) for x in frag_devs)}")

    if not args.skip_iasl:
        TMP.mkdir(parents=True, exist_ok=True)
        base_lines = BASE.read_text(errors="ignore").splitlines()
        while base_lines and not base_lines[-1].strip():
            base_lines.pop()
        merge_ok = bool(base_lines) and base_lines[-1].strip() == "}"
        check("a71.dsl ends with DefinitionBlock '}' (merge point)", merge_ok)
        merged = "\n".join(base_lines[:-1] +
                           EXTRA_PEP0.read_text(errors="ignore").splitlines() +
                           frag_text.splitlines() + ["}"]) + "\n"
        merged_path = TMP / "merged.dsl"
        merged_path.write_text(merged)
        print(f"merged: {merged_path} ({len(merged.splitlines())} lines)")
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
            warns = re.findall(r".*Warning.*", out)
            print(f"iasl warnings ({len(warns)}):")
            for w in warns:
                print(f"  WARNLINE: {w.strip()}")

    failed = [r for r in RESULTS if not r[1]]
    print(f"RESULT: {'FAIL' if failed else 'PASS'} ({len(RESULTS) - len(failed)}/{len(RESULTS)} checks passed)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
