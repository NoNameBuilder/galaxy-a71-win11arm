#!/usr/bin/env python3
"""_DEP dependency-chain completeness harness for merged5 (DEP lane DA).

Stdlib only. Parses every `_DEP` (Name and Method forms) in
acpi/merged5/a71-merged5.dsl (scope-aware) and in the sister DSDTs
(Silicium-ACPI @d95abf48088db3ee186d9c218d924fdfecd0673d, live clone at
tmp/phase-dep/Silicium-ACPI when present, else embedded fixture constants
FIXTURE_SURYA/FIXTURE_A52Q below, extracted from that same commit; the
mode is printed in INFO lines and is decisive in the log).

Asserts:
  1. Baseline: every merged5 _DEP target resolves to a Device/
     ThermalZone path defined in merged5. Dangling list must equal
     BASELINE_DANGLING ([] per acpi/DEP-AUDIT.md).
  2. Patch: patches/dep-complete.patch temp-applies to a merged5 copy,
     iasl 0 errors / 0 warnings, 0 duplicate device paths, every
     patched _DEP target resolves, and patched sets equal the expected
     sister sets (AMSS/MMU0: sister + proven PEP0 entry cumulative,
     per AMSS-AUDIT/CR precedent; TZ15/TZ18/I2C8: exactly sister).
     Non-patched owners are byte-equal in _DEP targets to baseline.
  3. Sister targets of patched devices all exist in merged5 (pre-patch).
  4. GPU0 sister _DEP targets IMM0/IMM1 are absent in merged5
     (TARGET-ABSENT guard; patch must not invent them).

--seed: adds _DEP target \\_SB.NOSUCH0 to AMSS in the temp patched copy;
the resolve assert must then FAIL (exit 1, exactly that check failing).

Temp work under tmp/phase-dep/harness-work/, removed on exit.
"""
import argparse, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MERGED5 = ROOT / "acpi/merged5/a71-merged5.dsl"
PATCH = ROOT / "patches/dep-complete.patch"
SCRATCH = ROOT / "tmp/phase-dep"
SISTER_DEFAULT = SCRATCH / "Silicium-ACPI"
SURYA_REL = "Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
A52Q_REL = "Platforms/Samsung/a52q/Decompiled/DSDT.dsl"
WORK = SCRATCH / "harness-work"
BASELINE_DANGLING = []
PATCHED = {  # owner -> (sister_source, extra_cumulative_targets)
    "\\_SB.AMSS": ("surya", ["\\_SB.PEP0"]),
    "\\_SB.MMU0": ("surya", ["\\_SB.PEP0"]),
    "\\_SB.TZ15": ("surya", []),
    "\\_SB.TZ18": ("surya", []),
    "\\_SB.I2C8": ("a52q", []),
}
RESULTS = []
def check(name, ok, detail=""):
    RESULTS.append((name, ok))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
def info(msg): print(f"INFO {msg}")

# ---- fixture sister _DEP maps (see docstring) ----
# fixture sister _DEP maps (Silicium-ACPI@d95abf4) for merged5 device owners
FIXTURE_SURYA = {
    '\\_SB.ABD': ['\\_SB.PEP0'],
    '\\_SB.ADC1': ['\\_SB.SPMI', '\\_SB.PMIC'],
    '\\_SB.ADC2': ['\\_SB.SPMI', '\\_SB.PMIC'],
    '\\_SB.ADSP': ['\\_SB.PEP0', '\\_SB.PILC', '\\_SB.GLNK', '\\_SB.IPC0', '\\_SB.RPEN', '\\_SB.SSDD', '\\_SB.ARPC'],
    '\\_SB.AMSS': ['\\_SB.GLNK', '\\_SB.PILC', '\\_SB.RFS0', '\\_SB.RPEN', '\\_SB.SSDD'],
    '\\_SB.AMSS.QWLN': ['\\_SB.PEP0', '\\_SB.MMU0'],
    '\\_SB.ARPC': ['\\_SB.MMU0', '\\_SB.GLNK', '\\_SB.SCM0'],
    '\\_SB.BTH0': ['\\_SB.PEP0', '\\_SB.PMIC', '\\_SB.UAR4'],
    '\\_SB.CAMP': ['\\_SB.PEP0', '\\_SB.PMIC'],
    '\\_SB.CDSP': ['\\_SB.PEP0', '\\_SB.PILC', '\\_SB.GLNK', '\\_SB.IPC0', '\\_SB.RPEN', '\\_SB.SSDD', '\\_SB.ARPC'],
    '\\_SB.GLNK': ['\\_SB.RPEN'],
    '\\_SB.GPS': ['\\_SB.GLNK'],
    '\\_SB.GPU0': ['\\_SB.MMU0', '\\_SB.MMU1', '\\_SB.IMM0', '\\_SB.IMM1', '\\_SB.PEP0', '\\_SB.PMIC', '\\_SB.PILC', '\\_SB.RPEN', '\\_SB.TREE', '\\_SB.SCM0'],
    '\\_SB.GSI': ['\\_SB.PEP0'],
    '\\_SB.I2C1': None,
    '\\_SB.I2C3': ['\\_SB.PEP0'],
    '\\_SB.I2C8': None,
    '\\_SB.IC10': ['\\_SB.PEP0'],
    '\\_SB.IPA': ['\\_SB.PEP0', '\\_SB.RPEN', '\\_SB.TREE', '\\_SB.MMU0', '\\_SB.GSI', '\\_SB.GLNK', '\\_SB.IPC0'],
    '\\_SB.IPC0': ['\\_SB.GLNK'],
    '\\_SB.JPGE': ['\\_SB.CAMP', '\\_SB.MMU0'],
    '\\_SB.LLC': ['\\_SB.PEP0'],
    '\\_SB.MMU0': ['\\_SB.MMU1'],
    '\\_SB.MMU1': ['\\_SB.PEP0'],
    '\\_SB.MPCS': ['\\_SB.CAMP'],
    '\\_SB.MPTM': ['\\_SB.AMSS'],
    '\\_SB.PDSR': ['\\_SB.PEP0', '\\_SB.GLNK', '\\_SB.IPC0'],
    '\\_SB.PEP0': ['\\_SB.PMIC'],
    '\\_SB.PM01': ['\\_SB.PMIC'],
    '\\_SB.PMAP': ['\\_SB.PMIC', '\\_SB.ABD', '\\_SB.SCM0'],
    '\\_SB.PMIC': ['\\_SB.SPMI'],
    '\\_SB.PRTC': ['\\_SB.PMAP'],
    '\\_SB.QDCI': ['\\_SB.GLNK'],
    '\\_SB.QDIG': ['\\_SB.GLNK'],
    '\\_SB.QSM': ['\\_SB.GLNK', '\\_SB.IPC0', '\\_SB.PILC', '\\_SB.RPEN'],
    '\\_SB.RFS0': ['\\_SB.IPC0'],
    '\\_SB.SDC2': ['\\_SB.PEP0', '\\_SB.GIO0'],
    '\\_SB.SEN2': ['\\_SB.IPC0', '\\_SB.ADSP', '\\_SB.ARPC'],
    '\\_SB.SP07': None,
    '\\_SB.SPI2': None,
    '\\_SB.SSDD': ['\\_SB.GLNK', '\\_SB.PDSR', '\\_SB.TFTP'],
    '\\_SB.TFTP': ['\\_SB.IPC0'],
    '\\_SB.TZ1': ['\\_SB.PEP0'],
    '\\_SB.TZ15': ['\\_SB.PEP0', '\\_SB.ADC1', '\\_SB.ADC2'],
    '\\_SB.TZ18': ['\\_SB.PEP0', '\\_SB.ADC1', '\\_SB.ADC2'],
    '\\_SB.TZ3': ['\\_SB.PEP0'],
    '\\_SB.TZ40': ['\\_SB.PEP0'],
    '\\_SB.TZ5': ['\\_SB.PEP0'],
    '\\_SB.TZ9': ['\\_SB.PEP0'],
    '\\_SB.UAR4': ['\\_SB.PEP0', '\\_SB.MMU0'],
    '\\_SB.UARD': ['\\_SB.PEP0'],
    '\\_SB.UCS0': ['\\_SB.PEP0'],
    '\\_SB.UFS0': ['\\_SB.PEP0'],
    '\\_SB.URS0': ['\\_SB.PEP0', '\\_SB.UCS0'],
}
FIXTURE_A52Q = {
    '\\_SB.ABD': ['\\_SB.PEP0'],
    '\\_SB.ADC1': ['\\_SB.SPMI', '\\_SB.PMIC'],
    '\\_SB.ADC2': ['\\_SB.SPMI', '\\_SB.PMIC'],
    '\\_SB.ADSP': ['\\_SB.PEP0', '\\_SB.PILC', '\\_SB.GLNK', '\\_SB.IPC0', '\\_SB.RPEN', '\\_SB.SSDD', '\\_SB.ARPC'],
    '\\_SB.AMSS': ['\\_SB.GLNK', '\\_SB.PILC', '\\_SB.RFS0', '\\_SB.RPEN', '\\_SB.SSDD'],
    '\\_SB.AMSS.QWLN': ['\\_SB.PEP0', '\\_SB.MMU0'],
    '\\_SB.ARPC': ['\\_SB.MMU0', '\\_SB.GLNK', '\\_SB.SCM0'],
    '\\_SB.BTH0': ['\\_SB.PEP0', '\\_SB.PMIC', '\\_SB.UAR4'],
    '\\_SB.CAMP': ['\\_SB.PEP0', '\\_SB.PMIC', '\\_SB.PML0'],
    '\\_SB.CDSP': ['\\_SB.PEP0', '\\_SB.PILC', '\\_SB.GLNK', '\\_SB.IPC0', '\\_SB.RPEN', '\\_SB.SSDD', '\\_SB.ARPC'],
    '\\_SB.GLNK': ['\\_SB.RPEN'],
    '\\_SB.GPS': ['\\_SB.GLNK'],
    '\\_SB.GPU0': ['\\_SB.MMU0', '\\_SB.MMU1', '\\_SB.IMM0', '\\_SB.IMM1', '\\_SB.PEP0', '\\_SB.PMIC', '\\_SB.PILC', '\\_SB.RPEN', '\\_SB.TREE', '\\_SB.SCM0'],
    '\\_SB.GSI': ['\\_SB.PEP0'],
    '\\_SB.I2C1': ['\\_SB.PEP0'],
    '\\_SB.I2C3': None,
    '\\_SB.I2C8': ['\\_SB.PEP0', '\\_SB.QGP1'],
    '\\_SB.IC10': ['\\_SB.PEP0'],
    '\\_SB.IPA': ['\\_SB.PEP0', '\\_SB.RPEN', '\\_SB.TREE', '\\_SB.MMU0', '\\_SB.GSI', '\\_SB.GLNK', '\\_SB.IPC0'],
    '\\_SB.IPC0': ['\\_SB.GLNK'],
    '\\_SB.JPGE': ['\\_SB.CAMP', '\\_SB.MMU0'],
    '\\_SB.LLC': ['\\_SB.PEP0'],
    '\\_SB.MMU0': ['\\_SB.MMU1'],
    '\\_SB.MMU1': ['\\_SB.PEP0'],
    '\\_SB.MPCS': ['\\_SB.CAMP'],
    '\\_SB.MPTM': ['\\_SB.AMSS'],
    '\\_SB.PDSR': ['\\_SB.PEP0', '\\_SB.GLNK', '\\_SB.IPC0'],
    '\\_SB.PEP0': ['\\_SB.PMIC'],
    '\\_SB.PM01': ['\\_SB.PMIC'],
    '\\_SB.PMAP': ['\\_SB.PMIC', '\\_SB.ABD', '\\_SB.SCM0'],
    '\\_SB.PMIC': ['\\_SB.SPMI'],
    '\\_SB.PRTC': ['\\_SB.PMAP'],
    '\\_SB.QDCI': ['\\_SB.GLNK'],
    '\\_SB.QDIG': ['\\_SB.GLNK'],
    '\\_SB.QSM': ['\\_SB.GLNK', '\\_SB.IPC0', '\\_SB.PILC', '\\_SB.RPEN'],
    '\\_SB.RFS0': ['\\_SB.IPC0'],
    '\\_SB.SDC2': ['\\_SB.PEP0', '\\_SB.GIO0'],
    '\\_SB.SEN2': ['\\_SB.IPC0', '\\_SB.ADSP', '\\_SB.ARPC'],
    '\\_SB.SP07': None,
    '\\_SB.SPI2': None,
    '\\_SB.SSDD': ['\\_SB.GLNK', '\\_SB.PDSR', '\\_SB.TFTP'],
    '\\_SB.TFTP': ['\\_SB.IPC0'],
    '\\_SB.TZ1': ['\\_SB.PEP0'],
    '\\_SB.TZ15': ['\\_SB.PEP0', '\\_SB.ADC1', '\\_SB.ADC2'],
    '\\_SB.TZ18': ['\\_SB.PEP0', '\\_SB.ADC1', '\\_SB.ADC2'],
    '\\_SB.TZ3': ['\\_SB.PEP0'],
    '\\_SB.TZ40': ['\\_SB.PEP0'],
    '\\_SB.TZ5': ['\\_SB.PEP0'],
    '\\_SB.TZ9': ['\\_SB.PEP0'],
    '\\_SB.UAR4': ['\\_SB.PEP0', '\\_SB.MMU0'],
    '\\_SB.UARD': ['\\_SB.PEP0'],
    '\\_SB.UCS0': ['\\_SB.PEP0'],
    '\\_SB.UFS0': None,
    '\\_SB.URS0': ['\\_SB.PEP0', '\\_SB.UCS0'],
}

def strip_comments(t):
    out, i, n, instr = [], 0, len(t), False
    while i < n:
        c = t[i]
        if instr:
            if c == "\\" and i + 1 < n: out.append(t[i:i+2]); i += 2; continue
            if c == '"': instr = False
            out.append(c); i += 1; continue
        if c == '"': instr = True; out.append(c); i += 1; continue
        if c == "/" and i + 1 < n and t[i+1] == "/":
            while i < n and t[i] != "\n": out.append(" "); i += 1
            continue
        if c == "/" and i + 1 < n and t[i+1] == "*":
            out += [" ", " "]; i += 2
            while i + 1 < n and not (t[i] == "*" and t[i+1] == "/"):
                out.append("\n" if t[i] == "\n" else " "); i += 1
            if i + 1 < n: out += [" ", " "]; i += 2
            continue
        out.append(c); i += 1
    return "".join(out)

def blank_strings(t):
    out, i, n, instr = [], 0, len(t), False
    while i < n:
        c = t[i]
        if instr:
            if c == "\\" and i + 1 < n: out += [" ", " "]; i += 2; continue
            if c == '"': instr = False; out.append(c)
            else: out.append("\n" if c == "\n" else " ")
            i += 1; continue
        if c == '"': instr = True; out.append(c)
        else: out.append(c)
        i += 1
    return "".join(out)

def targets_of(raw):
    found = []
    for m in re.finditer(r'"((?:\\\\|\\_)\\[A-Za-z0-9_.]+)"|(\\[A-Za-z0-9_.]+)', raw):
        tok = m.group(1) or m.group(2)
        found.append(tok.replace("\\\\", "\\").replace("\\_", "\\_"))
    return [t if t.startswith("\\") else "\\" + t for t in found]

def parse(path):
    """Scope-aware parse. Returns (devices, deps): devices=[{path,line,kind}],
    deps=[{owner,targets,form,line}]. Device/ThermalZone/Processor only."""
    raw = Path(path).read_text(errors="replace")
    kept = strip_comments(raw)
    t = blank_strings(kept)
    method_deps = {}
    for m in re.finditer(r'Method\s*\(\s*_DEP\b.*?Return\s*\(\s*Package\s*\([^)]*\)\s*\{(?P<t>[^{}]*)\}\s*\)', t, re.S):
        a, b = m.span("t")
        method_deps[m.start()] = (t.count("\n", 0, m.start()) + 1, targets_of(kept[a:b]))
    stack, pending, devices, deps = [], None, [], []
    def current():
        for _k, p in reversed(stack):
            if p: return p
        return "\\"
    def resolve(cur, arg):
        arg = arg.strip()
        if arg.startswith("\\"): return arg
        ups = 0
        while arg.startswith("^"): ups += 1; arg = arg[1:].lstrip("\\")
        parts = cur.strip("\\").split(".") if cur.strip("\\") else []
        if ups: parts = parts[:-ups] if ups <= len(parts) else []
        if arg: parts.append(arg)
        return "\\" + ".".join(parts)
    pat = re.compile(r'(?P<depname>Name\s*\(\s*_DEP\s*,\s*Package\s*\([^)]*\)\s*\{(?P<dtargets>[^{}]*)\}\s*\))|(?P<depmethod>Method\s*\(\s*_DEP\b)|(?P<device>(?:Device|ThermalZone|Processor)\s*\(\s*(?P<dname>[A-Za-z0-9_]+)(?:\s*,[^)]*)?\))|(?P<scope>Scope\s*\(\s*(?P<sarg>[^)]+?)\s*\))|(?P<brace>[{}])')
    for m in pat.finditer(t):
        line = t.count("\n", 0, m.start()) + 1
        if m.group("depname"):
            a, b = m.span("dtargets")
            deps.append({"owner": current(), "targets": targets_of(kept[a:b]), "form": "Name", "line": line})
        elif m.group("depmethod"):
            if m.start() in method_deps:
                ln, tg = method_deps[m.start()]
                deps.append({"owner": current(), "targets": tg, "form": "Method", "line": ln})
            else:
                deps.append({"owner": current(), "targets": ["<unparsed-method>"], "form": "Method-unparsed", "line": line})
        elif m.group("device"):
            pending = ("device", m.group("dname"), m.group("device").split("(")[0].strip(), line)
        elif m.group("scope"):
            pending = ("scope", m.group("sarg").strip(), "Scope", line)
        elif m.group("brace") == "{":
            if pending:
                if pending[0] == "device":
                    parent = current()
                    p = parent.rstrip("\\") + "." + pending[1] if parent != "\\" else "\\" + pending[1]
                    stack.append(("device", p)); devices.append({"path": p, "line": pending[3], "kind": pending[2]})
                else:
                    p = resolve(current(), pending[1])
                    stack.append(("scope", p))
                pending = None
            else: stack.append(("anon", None))
        elif m.group("brace") == "}":
            if stack: stack.pop()
    return devices, deps

def depmap(deps):
    m = {}
    for d in deps: m[d["owner"]] = d["targets"]
    return m

def dangling(devices, deps):
    paths = {d["path"] for d in devices}
    return sorted({(d["owner"], tg) for d in deps for tg in d["targets"] if tg not in paths})

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true", help="inject \\_SB.NOSUCH0 into AMSS _DEP in temp patched copy; resolve assert must FAIL")
    ap.add_argument("--sister-dir", default=str(SISTER_DEFAULT))
    args = ap.parse_args()
    sister_dir = Path(args.sister_dir)
    surya_p, a52q_p = sister_dir / SURYA_REL, sister_dir / A52Q_REL
    live = surya_p.is_file() and a52q_p.is_file()
    if live:
        info(f"sister mode: live clone parse {sister_dir} (Silicium-ACPI@d95abf4)")
        _sd, sdeps = parse(surya_p); _ad, adeps = parse(a52q_p)
        smap_live, amap_live = depmap(sdeps), depmap(adeps)
    else:
        info(f"sister mode: fixture fallback (no clone at {sister_dir}); FIXTURE_* constants from Silicium-ACPI@d95abf4")
        smap_live = amap_live = None
    def sister(owner, which):
        if live: return (smap_live if which == "surya" else amap_live).get(owner)
        return (FIXTURE_SURYA if which == "surya" else FIXTURE_A52Q).get(owner)

    devices, deps = parse(MERGED5)
    paths = [d["path"] for d in devices]
    dmap = depmap(deps)
    info(f"merged5: {len(devices)} devices, {len(deps)} _DEP owners, {len(set(paths))} unique paths")
    base_dang = dangling(devices, deps)
    check("baseline-dangling-matches-audit", base_dang == [tuple(x) for x in BASELINE_DANGLING],
          f"dangling={base_dang} audit={BASELINE_DANGLING}")
    check("merged5-dep-owner-count", len(deps) == 53, f"owners={len(deps)}")
    check("merged5-no-unparsed-method-dep", all("<unparsed-method>" not in d["targets"] for d in deps))
    check("gpu0-has-no-dep-baseline", "\\_SB.GPU0" not in dmap)
    gpu_missing = [tg for tg in (sister("\\_SB.GPU0", "surya") or []) if tg not in set(paths)]
    check("gpu0-target-absent-imm", gpu_missing == ["\\_SB.IMM0", "\\_SB.IMM1"], f"absent={gpu_missing}")
    if live:
        drift = [o for o in PATCHED if sister(o, PATCHED[o][0]) != (FIXTURE_SURYA if PATCHED[o][0] == "surya" else FIXTURE_A52Q).get(o)]
        check("sister-live-matches-fixture-patched", not drift, f"drift={drift}")
    # patched-device sister targets must all exist in merged5 (pre-patch)
    for owner, (which, extra) in sorted(PATCHED.items()):
        stg = sister(owner, which) or []
        check(f"sister-targets-exist-{owner}", all(tg in set(paths) for tg in stg), f"sister[{which}]={stg}")
        check(f"baseline-trimmed-{owner}", set(dmap.get(owner, [])) < set(stg) | set(extra),
              f"baseline={dmap.get(owner)} sister={stg}")

    # temp-apply patch
    work_root = WORK
    if work_root.exists(): shutil.rmtree(work_root)
    dest = work_root / "acpi/merged5"
    dest.mkdir(parents=True)
    target = dest / "a71-merged5.dsl"
    shutil.copy2(MERGED5, target)
    applied = False
    r = subprocess.run(["git", "apply", str(PATCH)], cwd=work_root, capture_output=True, text=True)
    if r.returncode == 0: applied = True
    else:
        r2 = subprocess.run(["patch", "-p1", "-i", str(PATCH)], cwd=work_root, capture_output=True, text=True)
        applied = r2.returncode == 0
        if not applied: info(f"git apply: {r.stderr.strip()[:200]} | patch: {r2.stderr.strip()[:200]}")
    check("patch-applies", applied)
    if not applied:
        shutil.rmtree(WORK, ignore_errors=True)
        print(f"RESULT: FAIL ({sum(1 for _n, ok in RESULTS if not ok)} failing)"); return 1
    pdev, pdeps = parse(target)
    pdmap = depmap(pdeps)
    dups = sorted({p for p in [d["path"] for d in pdev] if [d["path"] for d in pdev].count(p) > 1})
    check("patched-no-dup-devices", not dups, f"dups={dups}")
    for owner, (which, extra) in sorted(PATCHED.items()):
        expected = set(sister(owner, which) or []) | set(extra)
        check(f"patched-set-{owner}", set(pdmap.get(owner, [])) == expected,
              f"got={sorted(pdmap.get(owner, []))} expected={sorted(expected)}")
    unchanged = all(set(pdmap.get(o, [])) == set(dmap.get(o, [])) for o in dmap if o not in PATCHED)
    check("nonpatched-deps-unchanged", unchanged)
    # iasl on patched copy (pre-seed)
    iasl_out = work_root / "patched"
    r = subprocess.run(["iasl", "-f", "-p", str(iasl_out), str(target)], capture_output=True, text=True)
    errline = next((ln.strip() for ln in (r.stdout + r.stderr).splitlines() if "Errors" in ln and "Warnings" in ln), "")
    check("patched-iasl-0-0", "0 Errors, 0 Warnings" in (r.stdout + r.stderr), errline)
    if args.seed:
        txt = target.read_text()
        old = "Name (_DEP, Package (0x06) { \\_SB.PEP0, \\_SB.GLNK, \\_SB.PILC, \\_SB.RFS0, \\_SB.RPEN, \\_SB.SSDD })"
        assert txt.count(old) == 1, "seed anchor missing in patched copy"
        target.write_text(txt.replace(old, "Name (_DEP, Package (0x07) { \\_SB.PEP0, \\_SB.GLNK, \\_SB.PILC, \\_SB.RFS0, \\_SB.RPEN, \\_SB.SSDD, \\_SB.NOSUCH0 })"))
        info("seed: injected \\_SB.NOSUCH0 into AMSS _DEP in temp patched copy")
        sdev, sdeps = parse(target)
        sdang = dangling(sdev, sdeps)
        check("patched-all-targets-resolve", not sdang, f"dangling={sdang}")
    else:
        pdang = dangling(pdev, pdeps)
        check("patched-all-targets-resolve", not pdang, f"dangling={pdang}")
    shutil.rmtree(WORK, ignore_errors=True)
    fails = [n for n, ok in RESULTS if not ok]
    print(f"RESULT: {'PASS' if not fails else 'FAIL'} ({len(RESULTS) - len(fails)}/{len(RESULTS)} pass, failing={fails})")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
