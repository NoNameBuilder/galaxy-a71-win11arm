#!/usr/bin/env python3
r"""Phase-abd harness (stdlib only): ABD/FLD0 + SYSM/CLUS lane Q.

Asserts:
  (a) every Field unit in acpi/extra-abd.dsl is exactly the sister-traced
      PEP0.FLD0 (region/connect/attrib/width whitelist) whose target
      \_SB.ABD.ROP1 exists in acpi/a71-perfect.dsl; no invented
      resource strings (any PPP_/GDSC/supply token must be in the
      DT-derived resource set parsed from sm7150.dtsi + a71 board dts).
  (b) cluster containers: fragment ships none (NEGATIVE verdict); DT
      cpu-map parsed from sm7150.dtsi (2 clusters, MPIDR reg sets);
      PSCI parse proof (no idle-states/domain-ids in psci node);
      sister container _LPI pairs vs DT pm-cluster pairs (D2 absent).
  (c) temp merged compile: a71-perfect.dsl snapshot + fragment = iasl
      0 errors, AML produced, 0 duplicate paths; fragment must not
      redeclare PEP0/ABD/SYSM/CLUS/CPU devices (Scope only).
  (d) NEGATIVE seed: invented FLD0 field in a tmp copy must FAIL this
      harness (in-process whitelist check + subprocess CLI run, exit 1).
DT sources: $A71_DTSI / $A71_PM_DTSI / $A71_BOARD_DTS or the local
a71-mainline checkout. Scratch: tmp/phase-abd/ (cleaned by lane).
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAILURES = []

# The one sister-traced PEP0 Field (surya:1606-1616 == a52q:1873-1883).
FLD0_WHITELIST = [{
    "region": "_SB.ABD.ROP1", "speed": 0x0001, "attrib": 0x15,
    "name": "FLD0", "width": 168, "scope": "_SB.PEP0",
}]
# Sister container _LPI entry-register integers (surya/a52q identical).
SISTER_CONTAINER_INTEGERS = {0x20, 0x40, 0xB300}
# Expected DT cpu-map MPIDR (reg) sets, sm7150.dtsi:172-202.
EXPECTED_CLUSTERS = {
    "cluster0": {0x0, 0x100, 0x200, 0x300, 0x400, 0x500},
    "cluster1": {0x600, 0x700},
}
# Sister SYSM/CLUS _LPI (minResidency, wakeLatency), both sisters identical.
SISTER_CONTAINER_PAIRS = {(9826, 6562), (5900, 3000), (6118, 3048)}


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        FAILURES.append(name)


def blank_comments(text):
    text = re.sub(r"/\*.*?\*/", lambda m: "\n" * m.group(0).count("\n"), text, flags=re.S)
    out = []
    for line in text.splitlines():
        in_str, cut, i, esc = False, len(line), 0, False
        while i < len(line):
            c = line[i]
            if esc:
                esc = False
            elif in_str and c == "\\":
                esc = True
            elif c == '"':
                in_str = not in_str
            elif not in_str and line[i:i + 2] == "//":
                cut = i
                break
            i += 1
        out.append(line[:cut])
    return "\n".join(out)


def brace_block(text, open_idx):
    """(inner_text, end_idx) for brace pair at open_idx."""
    depth = 0
    for i in range(open_idx, len(text)):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return text[open_idx + 1:i], i
    return text[open_idx + 1:], len(text)


TOKEN_RE = re.compile(
    r"\bAlias\s*\(\s*[^,]+,\s*([A-Za-z0-9_]+)\s*\)"
    r"|\b(Device|Name|Method|Scope|PowerResource)\s*\(\s*([^,\)]+)"
    r"|([{}])")


def scan_paths(text):
    """Scope-aware registry -> (registry path->line, dups, scopes)."""
    clean = blank_comments(text)
    registry, dups, scopes, stack, pending = {}, [], [], [], None

    def cur():
        return stack[-1] if stack and stack[-1] else ""

    def register(path, line):
        if path in registry:
            dups.append((path, registry[path], line))
        else:
            registry[path] = line

    for m in TOKEN_RE.finditer(clean):
        tok, line = m.group(0), clean.count("\n", 0, m.start()) + 1
        if tok in "{}":
            if tok == "{":
                stack.append(pending)
                pending = None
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
            scopes.append((target, line))
            pending = target
            continue
        name = re.sub(r"[^A-Za-z0-9_]", "", arg)
        base = cur()
        path = f"{base}.{name}" if base else name
        register(path, line)
        if kind in ("Device", "Method", "PowerResource"):
            pending = path
    return registry, dups, scopes


FIELD_RE = re.compile(
    r"Field\s*\(\s*(\\[A-Za-z0-9_.]+)\s*,\s*BufferAcc\s*,\s*NoLock\s*,\s*Preserve\s*\)"
    r"\s*\{(.*?)AccessAs\s*\(\s*BufferAcc\s*,\s*AttribRawBytes\s*\(\s*(0x[0-9A-Fa-f]+|\d+)\s*\)\s*\)"
    r"\s*,\s*([A-Za-z0-9_]+)\s*,\s*(\d+)\s*\}",
    re.S)


def parse_fields(text, scope="_SB.PEP0"):
    """All BufferAcc Field units in comment-stripped text (any scope)."""
    clean = blank_comments(text)
    out = []
    for m in FIELD_RE.finditer(clean):
        body = m.group(2)
        spd = re.search(r"I2cSerialBusV2\s*\(\s*(0x[0-9A-Fa-f]+|\d+)", body)
        out.append({
            "region": m.group(1).lstrip("\\"),
            "speed": int(spd.group(1), 0) if spd else None,
            "attrib": int(m.group(3), 0),
            "name": m.group(4), "width": int(m.group(5)),
            "scope": scope,
        })
    return out


def field_violations(frag_text):
    """(a) whitelist check shared by real fragment and the seed test."""
    fields = parse_fields(frag_text)
    violations = []
    for f in fields:
        if f not in FLD0_WHITELIST:
            violations.append(f"field not in sister whitelist: {f}")
    clean = blank_comments(frag_text)
    # No episode writers / containers / writer prerequisites shipped.
    for pat, label in [(r"\bMethod\s*\(\s*(_PS0|_PS3)\b", "writer"),
                       (r"\bDevice\s*\(\s*(SYSM|CLUS|NFCD|CAMS|CAMF|TSC1)\b", "device"),
                       (r"\bName\s*\(\s*(ESNL|DBFL)\b", "writer-prereq"),
                       (r"\bDevice\s*\(\s*(PEP0|ABD)\b", "redeclare")]:
        if re.search(pat, clean):
            violations.append(f"untraced {label} present: {pat}")
    return fields, violations


def parse_cpu_map(dtsi_text):
    clean = blank_comments(dtsi_text)
    regs = {}
    for label, hexreg in re.findall(r"(\w+):\s*cpu@([0-9a-fA-F]+)\s*\{", clean):
        m = re.search(rf"{re.escape(label)}:\s*cpu@[0-9a-fA-F]+\s*\{{[^}}]*?"
                      r"reg\s*=\s*<(0x[0-9A-Fa-f]+)>", clean, re.S)
        if m:
            regs[label] = int(m.group(1), 0)
    clusters = {}
    cmap = clean.find("cpu-map")
    if cmap < 0:
        return clusters, regs
    open_idx = clean.find("{", cmap)
    body, _ = brace_block(clean, open_idx)
    for cm in re.finditer(r"(cluster\d+)\s*\{", body):
        inner, _ = brace_block(body, cm.end() - 1)
        refs = re.findall(r"cpu\s*=\s*<\s*&(\w+)\s*>", inner)
        clusters[cm.group(1)] = {regs[r] for r in refs if r in regs}
    return clusters, regs


def parse_pm_cluster(pm_text):
    clean = blank_comments(pm_text)
    pairs, modes = set(), set()
    for m in re.finditer(r"qcom,pm-cluster-level@\d+\s*\{(.*?)\n\t+\}", clean, re.S):
        body = m.group(1)
        mn = re.search(r"qcom,min-residency-us\s*=\s*<(\d+)>", body)
        ex = re.search(r"qcom,exit-latency-us\s*=\s*<(\d+)>", body)
        md = re.search(r"qcom,psci-mode\s*=\s*<(0x[0-9A-Fa-f]+|\d+)>", body)
        if mn and ex:
            pairs.add((int(mn.group(1)), int(ex.group(1))))
        if md:
            modes.add(int(md.group(1), 0))
    shift_m = re.search(r"qcom,pm-cluster@0\s*\{(.*?)qcom,psci-mode-shift\s*=\s*<(\d+)>",
                        clean, re.S)
    shift = int(shift_m.group(2)) if shift_m else None
    return pairs, modes, shift


def dt_resource_set(*texts):
    out = set()
    for t in texts:
        clean = blank_comments(t)
        out |= {x for grp in re.findall(r"power-domains\s*=\s*<([^>]*)>", clean)
                for x in grp.split() if x not in ("<", ">", ",")}
        out |= set(re.findall(r"&(\w+_(?:l\d+|bob))\b", clean))
        out |= set(re.findall(r"(\w+:?\s*(?:gdsc@|power-controller))", clean))
        out |= set(re.findall(r"(\w+_GDSC)\b", clean))
        out |= set(re.findall(r"(RPMHPD_\w+)\b", clean))
    return {x.strip("<>,") for x in out if x}


def iasl_counts(out):
    m = re.search(r"(\d+) Errors?, (\d+) Warnings?", out)
    return (int(m.group(1)), int(m.group(2))) if m else (-1, -1)


def find_dt(env, rel_candidates):
    if os.environ.get(env):
        p = Path(os.environ[env])
        if p.is_file():
            return p
    for c in rel_candidates:
        if c.is_file():
            return c
    return Path(rel_candidates[0]) if rel_candidates else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--base", default="acpi/a71-perfect.dsl")
    ap.add_argument("--fragment", default="acpi/extra-abd.dsl")
    ap.add_argument("--tmp", default="tmp/phase-abd/harness")
    ap.add_argument("--no-seed", action="store_true", help="internal: skip seed scan")
    args = ap.parse_args()

    def resolve(p):
        p = Path(p)
        return p if p.is_absolute() or p.exists() else ROOT / p

    base_path, frag_path, tmp = resolve(args.base), resolve(args.fragment), resolve(args.tmp)
    check("base exists", base_path.is_file(), str(base_path))
    check("fragment exists", frag_path.is_file(), str(frag_path))
    if FAILURES:
        return 1
    tmp.mkdir(parents=True, exist_ok=True)
    base_text = base_path.read_text(errors="ignore")
    frag_text = frag_path.read_text(errors="ignore")
    base_clean = blank_comments(base_text)
    base_reg, _, _ = scan_paths(base_text)

    dtsi = find_dt("A71_DTSI", [ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi",
                                Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")])
    pm = find_dt("A71_PM_DTSI", [ROOT.parent / "a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-pm.dtsi",
                                 Path("/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom/sdmmagpie-pm.dtsi")])
    board = find_dt("A71_BOARD_DTS", [ROOT.parent / "a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts",
                                      Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")])
    check("DT sm7150.dtsi found", dtsi is not None and dtsi.is_file(), str(dtsi or ""))
    check("DT sdmmagpie-pm.dtsi found", pm is not None and pm.is_file(), str(pm or ""))
    check("DT a71 board dts found", board is not None and board.is_file(), str(board or ""))
    if FAILURES:
        return 1

    # --- (b) DT cpu-map + PSCI proof + container pairs
    clusters, _regs = parse_cpu_map(dtsi.read_text(errors="ignore"))
    check("DT cpu-map clusters = traced MPIDR sets", clusters == EXPECTED_CLUSTERS,
          f"{ {k: sorted(hex(x) for x in v) for k, v in sorted(clusters.items())} }")
    dtsi_clean = blank_comments(dtsi.read_text(errors="ignore"))
    psci_m = re.search(r"\bpsci\s*\{", dtsi_clean)
    psci_body = brace_block(dtsi_clean, dtsi_clean.find("{", psci_m.start()))[0] if psci_m else ""
    check("DT psci node: no idle-states/domain-ids (NEGATIVE proof)",
          "idle-states" not in dtsi_clean and "domain-id" not in psci_body
          and "arm,psci-1.0" in psci_body,
          f"psci body={psci_body.strip()[:120]!r}")
    pairs, modes, shift = parse_pm_cluster(pm.read_text(errors="ignore"))
    check("DT pm-cluster levels parsed", len(pairs) >= 4,
          f"pairs={sorted(pairs)} modes={sorted(hex(m) for m in modes)} shift={shift}")
    untraced_pairs = SISTER_CONTAINER_PAIRS - pairs
    check("sister CLUS D2 pair untraced in A71 DT (NEGATIVE proof)",
          untraced_pairs == {(5900, 3000)},
          f"sister={sorted(SISTER_CONTAINER_PAIRS)} DT={sorted(pairs)}")
    shifted = {m << shift for m in modes} if shift is not None else set()
    check("sister container entry integers untraced vs DT psci-modes",
          not ((SISTER_CONTAINER_INTEGERS - shifted - modes) == set()),
          f"integers={sorted(hex(x) for x in SISTER_CONTAINER_INTEGERS)} "
          f"DT modes={sorted(hex(m) for m in modes)} shifted={sorted(hex(m) for m in shifted)}")

    # --- (a) FLD0 whitelist + region exists in perfect + DT resources
    fields, violations = field_violations(frag_text)
    check("(a) every Field = sister-traced PEP0.FLD0 only", not violations and len(fields) == 1,
          f"fields={fields} violations={violations}")
    check("(a) target region _SB.ABD.ROP1 GenericSerialBus in perfect base",
          bool(re.search(r"Device\s*\(\s*ABD\s*\)\s*\{.*?OperationRegion\s*\(\s*ROP1\s*,\s*GenericSerialBus",
                         base_clean, re.S)) and "_SB.ABD" in base_reg,
          "(perfect ABD L50-68)")
    check("(a) perfect has no PEP0.FLD0 yet (fragment adds it, no dup)",
          "PEP0.FLD0" not in base_clean and "_SB.PEP0.FLD0" not in base_reg)
    resources = dt_resource_set(dtsi.read_text(errors="ignore"), board.read_text(errors="ignore"))
    frag_res = set(re.findall(r'"([^"]*(?:PPP_RESOURCE|GDSC|_supply)[^"]*)"', blank_comments(frag_text))) \
        | set(re.findall(r"\b(PPP_\w+|\w+_GDSC|RPMHPD_\w+)\b", blank_comments(frag_text)))
    check("(a) fragment resource tokens subset of DT-derived set",
          frag_res <= resources,
          f"frag tokens={sorted(frag_res)} DT resources={len(resources)}")

    # --- (b) containers: none shipped; fragment adds no CPU devices
    _, _, frag_scopes = scan_paths(frag_text)
    check("(b) zero SYSM/CLUS containers in fragment (NEGATIVE)",
          not re.search(r"\bDevice\s*\(\s*(SYSM|CLUS)\b", blank_comments(frag_text)))
    check("(c) fragment does not redeclare PEP0/ABD", not re.search(r"\bDevice\s*\(\s*(PEP0|ABD)\b", blank_comments(frag_text)))

    # --- (c) merged compile + duplicates
    lines = base_text.rstrip().splitlines()
    check("base ends with DefinitionBlock close", lines[-1].strip() == "}", f"(last line {len(lines)})")
    if FAILURES:
        return 1
    merged = tmp / "merged.dsl"
    merged.write_text("\n".join(lines[:-1]) + "\n" + frag_text.rstrip() + "\n}\n")
    registry, dups, _ = scan_paths(merged.read_text(errors="ignore"))
    for path, l1, l2 in dups:
        check(f"duplicate {path}", False, f"(merged lines {l1} and {l2})")
    check("(c) no duplicate paths in merged", not dups, f"({len(registry)} objects)")
    for target, ln in frag_scopes:
        check(f"(c) scope target exists {target}", target == "_SB" or target in base_reg,
              f"(fragment:{ln})")

    iasl = shutil.which("iasl")
    check("iasl present", bool(iasl), str(iasl or ""))
    if not iasl:
        print(f"RESULT FAIL ({len(FAILURES)} failures)")
        return 1
    out = subprocess.run([iasl, "-p", str(tmp / "merged"), str(merged)],
                         capture_output=True, text=True, timeout=300)
    out_text = out.stdout + out.stderr
    errors, warnings = iasl_counts(out_text)
    check("(c) iasl merged 0 errors", errors == 0 and out.returncode == 0,
          f"(errors={errors} warnings={warnings} exit={out.returncode})")
    check("(c) AML produced", (tmp / "merged.aml").is_file())
    if errors:
        print(out_text)

    # --- (d) NEGATIVE seed: invented FLD0 field must FAIL the harness
    if not args.no_seed:
        seed_frag = frag_text.rstrip() + """
Scope (\\_SB.PEP0)
{
    Field (\\_SB.ABD.ROP1, BufferAcc, NoLock, Preserve)
    {
        Connection (
            I2cSerialBusV2 (0x0009, ControllerInitiated, 0x00000000,
                AddressingMode7Bit, "\\\\_SB.ABD",
                0x00, ResourceConsumer, , Exclusive,
                )
        ),
        AccessAs (BufferAcc, AttribRawBytes (0x09)),
        XXXX,   64
    }
}
"""
        _sf, sviol = field_violations(seed_frag)
        check("(d) seed: invented FLD0 field rejected in-process", bool(sviol),
              f"violations={sviol}")
        seed_dir = tmp / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        seed_path = seed_dir / "seed-fragment.dsl"
        seed_path.write_text(seed_frag)
        proc = subprocess.run([sys.executable, str(Path(__file__).resolve()),
                               "--base", str(base_path), "--fragment", str(seed_path),
                               "--tmp", str(seed_dir / "harness"), "--no-seed"],
                              capture_output=True, text=True, timeout=300)
        check("(d) seed: CLI harness exits 1 on invented field",
              proc.returncode == 1 and "FAIL" in (proc.stdout + proc.stderr),
              f"(exit={proc.returncode})")
        if proc.returncode != 1:
            print(proc.stdout + proc.stderr)

    print(f"RESULT {'FAIL' if FAILURES else 'PASS'} ({len(FAILURES)} failures)")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
