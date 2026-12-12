#!/usr/bin/env python3
"""ACPIDTSFIX1-FUZZ harness: stdlib only. Applies
patches/check-acpi-dts-discovery.patch (fuzz0) on a scratch pristine copy of
scripts/check-acpi.py, reconstructs patched-tree DSL (merged10 gpu-v2) in
scratch, runs PATCHED checker vs unmutated baseline (must reproduce round-1
patched-checker/patched-tree counts SUMMARY pass=77 fail=0 warn=42 rc0) and
11 seeded mutations of DSDT.dsl copies (line deletions/duplications, token
swaps, truncated tail, empty). Deterministic random.Random(20261212).
Invariants/case: subprocess timeout 10s, rc in {0,1}, no timeout/hang, no
Python traceback in stderr (traceback = FINDING, first line verbatim),
SUMMARY PASS/FAIL/WARN counts parseable ints. --seed flips baseline warn
expectation 42->41 -> FAIL rc1. Scratch tmp/phase-acpidtsfix1-fuzz/ removed
by every run. Live checker untouched."""
import hashlib, pathlib, random, re, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix1-fuzz"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
GPU_PATCH = ROOT / "patches/merged10-gpu0-crs-v2.patch"
BASE_DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
LIVE_SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
PATCHED_SHA = "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7"
PATCHED_DSL_SHA = "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4"
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}")
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def run_case(checker, path):
    ts = time.monotonic()
    try:
        r = subprocess.run(["nice", "-n", "10", "timeout", "10", "python3", str(checker), str(path)],
                           cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=12)
    except subprocess.TimeoutExpired:
        return None, None, "", "timeout>10s", time.monotonic() - ts
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr, time.monotonic() - ts

def run(seed=False):
    global fails
    fails = []
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    work = SCRATCH / "work"; tree = SCRATCH / "tree"
    (work / "scripts").mkdir(parents=True)
    (tree / "acpi/merged9").mkdir(parents=True)
    findings = []
    try:
        chk("live checker sha256", sha(LIVE) == LIVE_SHA)
        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        chk("patch -p1 fuzz0 rc0 + patched sha", r.returncode == 0 and sha(checker) == PATCHED_SHA)
        shutil.copy2(BASE_DSL, tree / "acpi/merged9/a71-merged9.dsl")
        base_dsl = tree / "acpi/merged9/a71-merged9.dsl"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(tree), "-i", str(GPU_PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        chk("gpu-v2 patch rc0 + patched DSL sha", r.returncode == 0 and sha(base_dsl) == PATCHED_DSL_SHA)
        base_lines = base_dsl.read_text(errors="ignore").splitlines()

        rng = random.Random(20261212)
        def dele(n):
            l = list(base_lines)
            for i in sorted(rng.sample(range(len(l)), n), reverse=True):
                del l[i]
            return l
        def dupe(n):
            l = list(base_lines)
            for i in sorted(rng.sample(range(len(l)), n), reverse=True):
                l.insert(i + 1, l[i])
            return l
        def tokswap(n):
            l = list(base_lines)
            cand = [i for i, x in enumerate(l) if len(x.split()) >= 2]
            for i in rng.sample(cand, min(n, len(cand))):
                t = l[i].split(); a, b = rng.sample(range(len(t)), 2)
                t[a], t[b] = t[b], t[a]; l[i] = " ".join(t)
            return l
        def dupblock():
            s = rng.randrange(0, len(base_lines) - 40)
            return base_lines[:s + 40] + base_lines[s:s + 40] + base_lines[s + 40:]
        cases = [  # 11 mutated cases (<=12), deterministic generation order
            ("del20", dele(20)), ("dup20", dupe(20)), ("tokswap20", tokswap(20)),
            ("trunc50", base_lines[:len(base_lines) // 2]), ("empty", []),
            ("del5", dele(5)), ("dupblock40", dupblock()), ("tokswap2", tokswap(2)),
            ("del100", dele(100)), ("trunc10", base_lines[:len(base_lines) // 10]),
            ("tokswap50", tokswap(50)),
        ]
        chk("mutated case count 11 (<=12)", len(cases) == 11)

        t0 = time.monotonic()
        bdir = SCRATCH / "cases/baseline"; bdir.mkdir(parents=True)
        bpath = bdir / "DSDT.dsl"; bpath.write_text("\n".join(base_lines) + "\n")
        rc, summ, out, err, dt = run_case(checker, bpath)
        exp_base = (77, 0, 41) if seed else (77, 0, 42)  # --seed flips warn 42->41
        print(f"baseline: rc={rc} SUMMARY {summ} dt={dt:.1f}s")
        chk("baseline reproduces round-1 counts (77,0,42) rc0", rc == 0 and summ == exp_base)
        chk("baseline no traceback", "Traceback (most recent call last)" not in err + out)

        tally = {}
        for name, lines in cases:
            d = SCRATCH / "cases" / name; d.mkdir(parents=True)
            p = d / "DSDT.dsl"
            p.write_text(("\n".join(lines) + "\n") if lines else "")
            rc, summ, out, err, dt = run_case(checker, p)
            tally[rc] = tally.get(rc, 0) + 1
            tb = [x for x in (err + out).splitlines() if "Traceback (most recent call last)" in x]
            if tb:
                findings.append(tb[0]); print(f"FINDING traceback {name}: {tb[0]}")
            print(f"{name}: rc={rc} SUMMARY {summ} dt={dt:.1f}s traceback={'YES' if tb else 'no'}")
            chk(f"{name} no-timeout rc_in_{{0,1}}", rc in (0, 1))
            chk(f"{name} SUMMARY parseable ints", summ is not None and all(isinstance(x, int) for x in summ))
            chk(f"{name} no traceback in stderr", not tb and "Traceback (most recent call last)" not in err)
        wall = time.monotonic() - t0
        print(f"fuzz_wall={wall:.1f}s cases=11 rc_tally={tally} traceback_findings={len(findings)}")
        for f in findings:
            print(f"FINDING verbatim first line: {f}")
        chk("no traceback findings", not findings)
        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
