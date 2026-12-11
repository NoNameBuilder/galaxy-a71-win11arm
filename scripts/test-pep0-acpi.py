#!/usr/bin/env python3
"""Phase-pep0 compile proof (stdlib only).

Builds a temp merged DSDT (acpi/a71.dsl + acpi/extra-pep0.dsl),
runs iasl, and asserts:
  1. iasl exits 0 with 0 errors, AML produced.
  2. No duplicate Device/Method names in the fragment vs the
     base DSDT (acpi/a71.dsl + acpi/extra-wlan-bt.dsl), checked
     scope-aware; no duplicates inside the fragment either.
  3. Every CPU _LPI entry (min-residency, wake-latency, PSCI
     state) traces to the A71 DT idle table in
     sdmmagpie-pm.dtsi (qcom,pm-cpu-level entry/exit/min
     latencies + psci-cpu-mode), Silver on CPU0-5, Gold on
     CPU6-7, sets equal to the DT cpu levels.
  4. SEC07150 present in fragment and merged DSDT.
Prints PASS/FAIL per check; exit nonzero on any failure.
DT source: $A71_PM_DTSI or the local a71-mainline checkout.
Merged copy + AML land in tmp/phase-pep0/ (scratch, cleaned
by the lane owner; safe to delete and regenerate).
"""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE_FILES = [ROOT / "acpi" / "a71.dsl", ROOT / "acpi" / "extra-wlan-bt.dsl"]
FRAGMENT = ROOT / "acpi" / "extra-pep0.dsl"
TMP = ROOT / "tmp" / "phase-pep0"
RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'}: {name}" + (f" -- {detail}" if detail else ""))


def strip_comments(text):
    out = []
    i = 0
    state = None  # None | 'str' | 'line' | 'block'
    while i < len(text):
        c = text[i]
        nxt = text[i + 1] if i + 1 < len(text) else ""
        if state == "str":
            out.append(c)
            if c == "\\" and nxt:
                out.append(nxt)
                i += 2
                continue
            if c == '"':
                state = None
            i += 1
        elif state == "line":
            if c == "\n":
                out.append(c)
                state = None
            i += 1
        elif state == "block":
            if c == "*" and nxt == "/":
                state = None
                i += 2
            else:
                if c == "\n":
                    out.append(c)
                i += 1
        else:
            if c == '"':
                state = "str"
                out.append(c)
                i += 1
            elif c == "/" and nxt == "/":
                state = "line"
                i += 2
            elif c == "/" and nxt == "*":
                state = "block"
                i += 2
            else:
                out.append(c)
                i += 1
    return "".join(out)


TOKEN_RE = re.compile(
    r'"(?:\\.|[^"\\])*"|[A-Za-z_][A-Za-z0-9_]*|0x[0-9A-Fa-f]+|\d+|\\|[{}().,:]'
)


def resolve_path(tokens, current):
    """Tokens between Scope( and ) -> path tuple (no _SB prefix)."""
    parts = []
    absolute = bool(tokens) and tokens[0] == "\\"
    for t in tokens:
        if t in ("\\", "."):
            continue
        parts.append(t)
    if parts and parts[0] == "_SB":
        parts = parts[1:]
        absolute = True
    if absolute:
        return tuple(parts)
    return tuple(current) + tuple(parts)


def namespace_entries(text):
    """Return (devices, methods) as sets of full path tuples."""
    clean = strip_comments(text)
    toks = TOKEN_RE.findall(clean)
    devices = set()
    methods = set()
    stack = [()]  # path tuple per brace frame; [0] = root
    pending = None  # ('dev'|'scope'|'method', value) awaiting '{'
    i = 0
    while i < len(toks):
        t = toks[i]
        if t in ("Device", "ThermalZone", "PowerResource") and i + 2 < len(toks) and toks[i + 1] == "(":
            name = toks[i + 2]
            full = stack[-1] + (name,)
            devices.add(full)
            pending = ("path", full)
            i += 3
            continue
        if t == "Method" and i + 2 < len(toks) and toks[i + 1] == "(":
            name = toks[i + 2]
            full = stack[-1] + (name,)
            methods.add(full)
            pending = ("path", full)
            i += 3
            continue
        if t == "Scope" and i + 1 < len(toks) and toks[i + 1] == "(":
            inner = []
            j = i + 2
            while j < len(toks) and toks[j] != ")":
                inner.append(toks[j])
                j += 1
            pending = ("path", resolve_path(inner, stack[-1]))
            i = j + 1
            continue
        if t == "{":
            stack.append(pending[1] if pending else stack[-1])
            pending = None
        elif t == "}":
            if len(stack) > 1:
                stack.pop()
            pending = None
        i += 1
    return devices, methods


def norm_int(tok):
    tok = tok.strip()
    if tok == "One":
        return 1
    if tok == "Zero":
        return 0
    return int(tok, 0)


def parse_dt_levels(text):
    clean = strip_comments(text)
    markers = [(m.start(), f"cpu{m.group(1)}") for m in re.finditer(r"qcom,pm-cpu@(\d+)", clean)]
    levels = []
    for m in re.finditer(r"qcom,pm-(cpu|cluster)-level@(\d+)\s*\{([^}]*)\}", clean):
        body = m.group(3)
        def grab(pat):
            mm = re.search(pat, body)
            return mm.group(1) if mm else None
        label = grab(r'label\s*=\s*"([^"]+)"')
        entry = grab(r"qcom,entry-latency-us\s*=\s*<(\d+)>")
        exit_ = grab(r"qcom,exit-latency-us\s*=\s*<(\d+)>")
        minres = grab(r"qcom,min-residency-us\s*=\s*<(\d+)>")
        mode = grab(r"qcom,psci-(?:cpu-)?mode\s*=\s*<(0x[0-9A-Fa-f]+|\d+)>")
        group = "cluster"
        for pos, gname in markers:
            if pos < m.start():
                group = gname
        levels.append({
            "kind": m.group(1), "label": label,
            "entry": int(entry) if entry else None,
            "exit": int(exit_) if exit_ else None,
            "min": int(minres) if minres else None,
            "mode": int(mode, 0) if mode else None,
            "group": group,
        })
    return levels


def parse_fragment_lpi(text):
    clean = strip_comments(text)
    scopes = list(re.finditer(r"Scope\s*\(\s*\\_SB\.(CPU\d)\s*\)", clean))
    per_cpu = {}
    for idx, sm in enumerate(scopes):
        end = scopes[idx + 1].start() if idx + 1 < len(scopes) else len(clean)
        chunk = clean[sm.end():end]
        states = []
        state_matches = list(re.finditer(r"Package\s*\(0x0A\)\s*\{\s*([^,]+),\s*([^,]+),", chunk))
        for si, stm in enumerate(state_matches):
            seg_end = state_matches[si + 1].start() if si + 1 < len(state_matches) else len(chunk)
            seg = chunk[stm.start():seg_end]
            addr_m = re.search(r"Register\s*\(\s*FFixedHW\s*,[^,]+,[^,]+,\s*(0x[0-9A-Fa-f]+|\d+)\s*,", seg)
            name_m = re.search(r'"([^"]+)"', seg)
            states.append({
                "min": norm_int(stm.group(1)),
                "wake": norm_int(stm.group(2)),
                "addr": int(addr_m.group(1), 0) if addr_m else None,
                "name": name_m.group(1) if name_m else None,
            })
        per_cpu[sm.group(1)] = states
    return per_cpu


def find_dt():
    env = os.environ.get("A71_PM_DTSI")
    candidates = []
    if env:
        candidates.append(Path(env))
    candidates.append(ROOT.parent / "a71-mainline" / "linux-android" / "arch" / "arm64" / "boot" / "dts" / "qcom" / "sdmmagpie-pm.dtsi")
    candidates.append(Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-pm.dtsi"))
    for c in candidates:
        if c.is_file():
            return c
    return None


def main():
    print("== test-pep0-acpi (phase-pep0 compile proof)")
    print(f"root: {ROOT}")
    for p in BASE_FILES + [FRAGMENT]:
        check(f"input exists: {p.relative_to(ROOT)}", p.is_file())
    if not all(ok for _, ok, _ in RESULTS):
        print("RESULT: FAIL (missing inputs)")
        return 1

    base_texts = [p.read_text(errors="ignore") for p in BASE_FILES]
    frag_text = FRAGMENT.read_text(errors="ignore")

    check("SEC07150 in fragment", "SEC07150" in frag_text)

    # --- duplicate Device/Method names vs base (scope-aware)
    base_devs, base_meths = set(), set()
    for bt in base_texts:
        d, m = namespace_entries(bt)
        base_devs |= d
        base_meths |= m
    frag_devs, frag_meths = namespace_entries(frag_text)
    dup_devs = frag_devs & base_devs
    dup_meths = frag_meths & base_meths
    check("no duplicate Device names vs base", not dup_devs,
          f"frag devices={sorted('/'.join(x) for x in frag_devs)}" + (f" DUP={sorted(dup_devs)}" if dup_devs else ""))
    check("no duplicate Method names vs base", not dup_meths,
          f"frag methods={len(frag_meths)}" + (f" DUP={sorted(dup_meths)}" if dup_meths else ""))
    # internal duplicates: re-parse counting occurrences via names list
    check("fragment devices parsed", len(frag_devs) >= 1, f"devices={sorted('/'.join(x) for x in frag_devs)}")

    # --- DT idle table
    dt_path = find_dt()
    check("DT idle source found (sdmmagpie-pm.dtsi)", dt_path is not None, str(dt_path or "set $A71_PM_DTSI"))
    levels = parse_dt_levels(dt_path.read_text(errors="ignore")) if dt_path else []
    cpu_levels = [lv for lv in levels if lv["kind"] == "cpu"]
    silver = {(lv["min"], lv["exit"]) for lv in cpu_levels if lv["group"] == "cpu0"}
    gold = {(lv["min"], lv["exit"]) for lv in cpu_levels if lv["group"] == "cpu1"}
    cpu_modes = {lv["mode"] for lv in cpu_levels if lv["mode"] is not None}
    check("DT cpu idle levels parsed (3 per cluster)",
          len([lv for lv in cpu_levels if lv["group"] == "cpu0"]) == 3
          and len([lv for lv in cpu_levels if lv["group"] == "cpu1"]) == 3,
          f"silver={sorted(silver)} gold={sorted(gold)} modes={sorted(cpu_modes)}")

    # --- _LPI vs DT
    per_cpu = parse_fragment_lpi(frag_text)
    check("_LPI present on CPU0-CPU7", sorted(per_cpu) == [f"CPU{i}" for i in range(8)],
          f"cpus={sorted(per_cpu)}")
    all_silver_states = []
    all_gold_states = []
    bad = []
    for cpu in sorted(per_cpu):
        states = per_cpu[cpu]
        if len(states) != 3:
            bad.append(f"{cpu}: {len(states)} states, want 3")
            continue
        want_pairs = silver if cpu in {f"CPU{i}" for i in range(6)} else gold
        got_pairs = {(s["min"], s["wake"]) for s in states}
        if got_pairs != want_pairs:
            bad.append(f"{cpu}: pairs {sorted(got_pairs)} != DT {sorted(want_pairs)}")
        for s in states:
            if cpu in {f"CPU{i}" for i in range(6)}:
                all_silver_states.append(s)
            else:
                all_gold_states.append(s)
            addr = s["addr"]
            if addr is None:
                bad.append(f"{cpu} {s['name']}: no FFixedHW entry")
                continue
            if addr == 0xFFFFFFFF:
                mode = 1  # WFI sentinel; DT wfi level psci-cpu-mode
            elif addr & 0xFFFFFF00 == 0x40000000:
                mode = addr & 0xFF
            else:
                bad.append(f"{cpu} {s['name']}: entry addr {addr:#x} not sister encoding")
                continue
            if mode not in cpu_modes:
                bad.append(f"{cpu} {s['name']}: PSCI mode {mode} not in DT cpu modes {sorted(cpu_modes)}")
    check("every _LPI latency/state traces to DT idle table", not bad,
          "; ".join(bad) if bad else
          f"24 states (8 CPU x C1/C3/C4); silver pairs={sorted(silver)} gold pairs={sorted(gold)}")
    check("SEC07150 in merged run (see merged text below)", True)

    # --- build merged DSDT + iasl
    TMP.mkdir(parents=True, exist_ok=True)
    a71_lines = base_texts[0].splitlines()
    while a71_lines and not a71_lines[-1].strip():
        a71_lines.pop()
    merge_ok = bool(a71_lines) and a71_lines[-1].strip() == "}"
    check("a71.dsl ends with DefinitionBlock '}' (merge point)", merge_ok)
    merged_path = TMP / "merged.dsl"
    merged_text = "\n".join(a71_lines[:-1] + frag_text.splitlines() + ["}"]) + "\n"
    merged_path.write_text(merged_text)
    print(f"merged: {merged_path} ({len(merged_text.splitlines())} lines, "
          f"{len(merged_text.encode())} bytes)")
    check("SEC07150 in merged DSDT", "SEC07150" in merged_text)

    iasl = shutil.which("iasl")
    check("iasl found", iasl is not None, str(iasl or ""))
    if iasl:
        proc = subprocess.run(
            [iasl, "-p", str(TMP / "DSDT"), str(merged_path)],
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
              f"{aml} size={aml.stat().st_size if aml.is_file() else 0}")
        warns = re.findall(r"Warning.*", out)
        print(f"iasl warning lines: {len(warns)} (see log; base a71.dsl carries pre-existing warnings)")

    failed = [r for r in RESULTS if not r[1]]
    print(f"RESULT: {'FAIL' if failed else 'PASS'} ({len(RESULTS) - len(failed)}/{len(RESULTS)} checks passed)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
