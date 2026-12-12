#!/usr/bin/env python3
"""ACPIDTSFIX9 harness (permanent ACPI-CHECK lane, round 9). Stdlib only.
Reuse quoted: test-acpidtsfix8.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix8.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC9), --moorea variants, <=3 cases.
Grouping rule for this round (task2, plainly): PASS group = first 2
whitespace tokens of the PASS line including the PASS prefix, e.g.
'PASS moorea-table'; sort (-count, first-seen). Lane6 used first 3
tokens (e.g. 'PASS moorea-table APIC') -- method difference matters for
singleton counting (see task4 section).
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
first2 PASS grouping top15; PASS moorea-table lines verbatim (lane6
shorthand 'table'); PASS lines containing 'DBG2'; first2 singleton
groups; fuzz. --seed flips table-PASS expectation 9->8 -> FAIL rc1.
Scratch tmp/phase-acpidtsfix9/ removed every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix9"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
SURYA_DSL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
MOOREA = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Moorea")
LIVE_SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
PATCHED_SHA = "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7"
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}")
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def run_checker(checker, dsl, timeout_s=60, extra=()):
    # lane8 basis verbatim shape (test-acpidtsfix8.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def groups_firstn(plines, n):
    groups, first = {}, {}
    for i, l in enumerate(plines):
        k = " ".join(l.split()[:n]); groups[k] = groups.get(k, 0) + 1; first.setdefault(k, i)
    order = sorted(groups, key=lambda k: (-groups[k], first[k]))
    return groups, order, first

def run(seed=False):
    global fails
    fails = []
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    work = SCRATCH / "work"; cap = SCRATCH / "capture"
    (work / "scripts").mkdir(parents=True); cap.mkdir(parents=True)
    try:
        chk("live checker sha", sha(LIVE) == LIVE_SHA)
        chk("moorea dir exists", MOOREA.is_dir())
        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        patched_checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        print(r.stdout.strip())
        chk("patch fuzz0 rc0 + patched sha vs token", r.returncode == 0 and sha(patched_checker) == PATCHED_SHA)

        # --- surya --moorea rerun (lane8 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        plines = [l for l in outlines if l.startswith("PASS ")]
        chk("PASS reconcile lines==SUMMARY pass==92", len(plines) == summ_m[0] == 92)

        # --- task2: first2 grouping top15 + table lines verbatim ---
        print("grouping rule: group = first 2 whitespace tokens incl PASS prefix, sort (-count, first-seen)")
        g2, order2, first2 = groups_firstn(plines, 2)
        print(f"pass_first2 total={len(plines)} groups={len(g2)}")
        for rank, k in enumerate(order2[:15], 1):
            print(f"pass_first2 top{rank}: count={g2[k]} group=[{k}]")
        # matched actual group names: second token == moorea-table (lane6 shorthand 'table')
        table_groups = [k for k in order2 if k.split()[1] == "moorea-table"]
        table_lines = [l for l in plines if len(l.split()) >= 2 and l.split()[1] == "moorea-table"]
        g3, order3, first3 = groups_firstn(plines, 3)
        table_first3 = [k for k in order3 if len(k.split()) >= 2 and k.split()[1] == "moorea-table"]
        print(f"table matched first2 group names={table_groups} first3 subnames={table_first3}")
        for i, l in enumerate(table_lines):
            print(f"table_pass_full[{i}] len={len(l)}: {l[:200]}")
        exp_table = 8 if seed else 9  # --seed flips table-PASS expectation 9->8
        chk(f"table PASS count=={exp_table} (expect9) first2 group PASS moorea-table", len(table_lines) == exp_table and table_groups == ["PASS moorea-table"] if not seed else len(table_lines) == 8)

        # --- task3: DBG2 PASS lines (substring method) ---
        # method: PASS lines containing substring 'DBG2'
        dbg = [l for l in plines if "DBG2" in l]
        dbg_namepath = [l for l in dbg if "moorea-namepath DBG2" in l]
        for i, l in enumerate(dbg):
            print(f"dbg2_pass_full[{i}] len={len(l)}: {l[:200]}")
        print(f"dbg2 containing={len(dbg)} namepath_subset={len(dbg_namepath)}")
        print("dbg2 reconcile: lane6 DBG2x2 was first3 group PASS moorea-namepath DBG2 (subset agrees=2); substring-all differs (+1 = the moorea-table DBG2 line, total3)")
        chk("DBG2 substring PASS==3, namepath subset==2 (lane6 agrees on subset)", len(dbg) == 3 and len(dbg_namepath) == 2)

        # --- task4: singleton PASS groups under first2 rule ---
        singles2 = [k for k in order2 if g2[k] == 1]
        singles3 = [k for k in order3 if g3[k] == 1]
        table_singles3 = [k for k in singles3 if len(k.split()) >= 2 and k.split()[1] == "moorea-table"]
        table_singles2 = [k for k in singles2 if k.split()[1] == "moorea-table"]
        print(f"singleton first2 count={len(singles2)} names={singles2}")
        print(f"singleton first3 total={len(singles3)} table_singletons_first3={len(table_singles3)}{table_singles3}")
        print(f"lane6 table singletons appearing as first2 singletons: {len(table_singles2)} of 9 (method difference: lane6 first3 split moorea-table into 9 singleton groups; lane9 first2 merges them into 1 group count9, so 0 are first2-singletons)")
        for k in singles2[:15]:
            ex = next(l for l in plines if " ".join(l.split()[:2]) == k)
            print(f"singleton_first2 group=[{k}] ex: {ex[:160]}")
        chk("singleton first2 groups==2 (PASS duplicate, PASS psub)", singles2 == ["PASS duplicate", "PASS psub"] if order2.index("PASS duplicate") < order2.index("PASS psub") else set(singles2) == {"PASS duplicate", "PASS psub"})
        chk("table singletons: first2==0 of 9, first3 supplementary==9", len(table_singles2) == 0 and len(table_singles3) == 9)

        # --- FUZZ Random(0xAC9): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = task2 table-PASS count verbatim {len(table_lines)} expected {exp_table} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline table-PASS count verbatim", len(table_lines) == exp_table)
        rng = random.Random(0xAC9)
        draws = [rng.randint(1000, 9999) for _ in range(2)]
        print(f"fuzz rng draws={draws}")
        fcases = [
            ("moorea-trailing-slash", ["--moorea", str(MOOREA) + "/", str(SURYA_DSL)]),
            ("moorea-decompiled-subdir", ["--moorea", str(MOOREA / "Decompiled"), str(SURYA_DSL)]),
            ("moorea-nested-nonexistent", ["--moorea", str(SCRATCH / f"no/such/{draws[1]}"), str(SURYA_DSL)]),
        ]
        chk("fuzz case count 3 (<=3)", len(fcases) == 3)
        t0 = time.monotonic(); tally = {}
        for name, args in fcases:
            ts = time.monotonic()
            try:
                rr = subprocess.run(["nice", "-n", "10", "timeout", "10", "python3", str(patched_checker), *args],
                                    cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=15)
                rc, out, err = rr.returncode, rr.stdout, rr.stderr
            except subprocess.TimeoutExpired:
                rc, out, err = None, "", "timeout>10s"
            m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
            summ = tuple(int(x) for x in m.groups()) if m else None
            tb = [x for x in err.splitlines() if "Traceback (most recent call last)" in x]
            if tb:
                print(f"FINDING traceback {name}: {tb[0]}")
            tally[rc] = tally.get(rc, 0) + 1
            rel = f"vs-main-delta={tuple(summ[i]-summ_m[i] for i in range(3)) if summ and summ_m else 'n/a'}"
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} {rel} summary={'present' if summ else 'ABSENT'} dt={time.monotonic()-ts:.1f}s traceback={'YES' if tb else 'no'}")
            chk(f"fuzz {name} rc_in{{0,1}} no-traceback summary-parseable-or-absent-stated", rc in (0, 1) and not tb)
            if name == "moorea-trailing-slash":
                chk("fuzz trailing-slash == main (92,108,99)", summ == summ_m == exp_moorea)
            if name == "moorea-decompiled-subdir":
                chk("fuzz decompiled-subdir == lane7/8 known (70,105,98)", summ == (70, 105, 98))
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=3 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
