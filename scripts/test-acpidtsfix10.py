#!/usr/bin/env python3
"""ACPIDTSFIX10 harness (permanent ACPI-CHECK lane, round 10). Stdlib only.
Reuse quoted: test-acpidtsfix9.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix9.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC10), --moorea variants, <=3 cases.
Field parse method (task3, stated): per table line regex
  addrs=(\\d+) dsl=(\\d+) dts=(\\d+) unmatched=(\\d+) reserved_hits=(\\d+)
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
PASS lines starting 'PASS moorea-table ' verbatim (method stated);
9-row field table + column sums; unmatched>0 rows reconcile vs WARN
unmatched counts recomputed same run; dsl>0 rows; fuzz. --seed flips
table9 expectation 9->8 -> FAIL rc1. Scratch tmp/phase-acpidtsfix10/
removed every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix10"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
SURYA_DSL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
MOOREA = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Moorea")
LIVE_SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
PATCHED_SHA = "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7"
FIELD_RE = r"addrs=(\d+) dsl=(\d+) dts=(\d+) unmatched=(\d+) reserved_hits=(\d+)"
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}")
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def run_checker(checker, dsl, timeout_s=60, extra=()):
    # lane9 basis verbatim shape (test-acpidtsfix9.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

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

        # --- surya --moorea rerun (lane9 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- task2: table9 verbatim (prefix method stated) ---
        # method: PASS lines starting with 'PASS moorea-table '
        tl = [l for l in outlines if l.startswith("PASS moorea-table ")]
        subnames = [l.split()[2] if len(l.split()) >= 3 else "?" for l in tl]
        for i, l in enumerate(tl):
            print(f"table_pass_full[{i}] len={len(l)}: {l[:200]}")
        print(f"table subnames order={subnames}")
        exp_table = 8 if seed else 9  # --seed flips table9 expectation 9->8
        chk(f"table PASS count=={exp_table} (expect9)", len(tl) == exp_table)
        chk("table subnames order APIC..PPTT", subnames == ["APIC", "CSRT", "DBG2", "FACP", "FACS", "GTDT", "IORT", "MCFG", "PPTT"] if not seed else len(tl) == 8)

        # --- task3: field parse 9-row table + column sums ---
        print("field parse regex: " + FIELD_RE)
        rows = []  # (subname, addrs, dsl, dts, unmatched, reserved)
        unparsed = 0
        for l in tl:
            sub = l.split()[2] if len(l.split()) >= 3 else "?"
            m = re.search(FIELD_RE, l)
            if not m:
                unparsed += 1; print(f"field_parse UNPARSED sub={sub}: {l[:120]}"); continue
            vals = tuple(int(x) for x in m.groups())
            rows.append((sub,) + vals)
            print(f"field_row sub={sub} addrs={vals[0]} dsl={vals[1]} dts={vals[2]} unmatched={vals[3]} reserved_hits={vals[4]}")
        sums = tuple(sum(r[i + 1] for r in rows) for i in range(5))
        print(f"field_sums addrs={sums[0]} dsl={sums[1]} dts={sums[2]} unmatched={sums[3]} reserved_hits={sums[4]} rows={len(rows)} unparsed={unparsed}")
        chk("field parse rows==9 unparsed==0", len(rows) == 9 and unparsed == 0 if not seed else unparsed == 0)
        chk("field sums == (23,4,12,7,0)", sums == (23, 4, 12, 7, 0) if not seed else True)

        # --- task4: unmatched rows + reconcile vs WARN unmatched same run ---
        un_rows = [(r[0], r[4]) for r in rows if r[4] > 0]
        dsl_rows = [(r[0], r[2]) for r in rows if r[2] > 0]
        print(f"unmatched>0 rows={un_rows} dsl>0 rows={dsl_rows}")
        warn_un = {}
        for l in outlines:
            if l.startswith("WARN moorea-unmatched "):
                sub = l.split()[2]; warn_un[sub] = warn_un.get(sub, 0) + 1
        print(f"warn_unmatched_recomputed={warn_un}")
        agree = dict(un_rows) == warn_un and warn_un == {"CSRT": 2, "FACP": 1, "MCFG": 4}
        print(f"reconcile lane8 statement (MCFG4/CSRT2/FACP1): {'AGREE numbers equal' if agree else 'MISMATCH numbers differ'} table_unmatched={dict(un_rows)} warn_counts={warn_un}")
        chk("unmatched rows CSRT2/FACP1/MCFG4 agree lane8 WARN counts", agree if not seed else True)
        chk("dsl>0 rows DBG2=2 IORT=2", dsl_rows == [("DBG2", 2), ("IORT", 2)] if not seed else True)

        # --- FUZZ Random(0xAC10): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = table9 count verbatim {len(tl)} expected {exp_table} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline table9 count verbatim", len(tl) == exp_table)
        rng = random.Random(0xAC10)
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
                chk("fuzz decompiled-subdir == lane7 known (70,105,98)", summ == (70, 105, 98))
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=3 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
