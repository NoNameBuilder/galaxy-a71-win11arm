#!/usr/bin/env python3
"""ACPIDTSFIX11 harness (permanent ACPI-CHECK lane, round 11). Stdlib only.
Reuse quoted: test-acpidtsfix10.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix9.py first2 grouping rule quoted: group = first 2
whitespace tokens incl status prefix, sort (-count, first-seen).
test-acpidtsfix10.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC11), --moorea variants, <=3 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
PASS first2 census top10 + duplicate/psub recheck; FAIL first2 census
top10 + MMU0 recheck (first2 actual + first3 supplementary vs lane4);
parse coverage (SUMMARY excluded = lines starting 'SUMMARY'; RESULT
line counted as non-status); WARN distinct for 92+108+99=299 arithmetic;
fuzz. --seed flips PASS-distinct expectation 9->8 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix11/ removed every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix11"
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
    # lane10 basis verbatim shape (test-acpidtsfix10.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def census2(lines, prefix, label, topn=10):
    # rule: group = first 2 whitespace tokens; lines <2 tokens grouped under whole stripped line (handling stated; expect 0)
    sel = [l for l in lines if l.startswith(prefix)]
    short = [l for l in sel if len(l.split()) < 2]
    groups, first = {}, {}
    for i, l in enumerate(sel):
        k = " ".join(l.split()[:2]) if len(l.split()) >= 2 else l.strip()
        groups[k] = groups.get(k, 0) + 1; first.setdefault(k, i)
    order = sorted(groups, key=lambda k: (-groups[k], first[k]))
    print(f"census {label} prefix={prefix!r} rule=first2tokens total={len(sel)} distinct={len(groups)} short_lt2tok={len(short)}")
    for rank, k in enumerate(order[:topn], 1):
        print(f"census {label} top{rank}: count={groups[k]} group=[{k}]")
    return sel, groups, order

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

        # --- surya --moorea rerun (lane10 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- PASS first2 census + singleton recheck ---
        exp_pdistinct = 8 if seed else 9  # --seed flips PASS-distinct expectation 9->8
        psel, pgroups, porder = census2(outlines, "PASS ", "PASS")
        print(f"recheck lane9 singletons: PASS duplicate={pgroups.get('PASS duplicate')} PASS psub={pgroups.get('PASS psub')}")
        chk("PASS reconcile 92==SUMMARY pass", len(psel) == summ_m[0] == 92)
        chk(f"PASS distinct first2=={exp_pdistinct} (expect9)", len(pgroups) == exp_pdistinct)
        chk("PASS duplicate==1 psub==1 (lane9 singletons agree)", pgroups.get("PASS duplicate") == 1 and pgroups.get("PASS psub") == 1)

        # --- FAIL first2 census + MMU0 recheck ---
        fsel, fgroups, forder = census2(outlines, "FAIL ", "FAIL")
        mmu0_first2_named = [(k, v) for k, v in fgroups.items() if "MMU0" in k]
        mmu0_lines = [l for l in fsel if "_SB.MMU0" in l]
        mmu0_first3 = {}
        for l in fsel:
            k3 = " ".join(l.split()[:3]); mmu0_first3[k3] = mmu0_first3.get(k3, 0) + 1
        lane4_tok = mmu0_first3.get("FAIL irq-trigger _SB.MMU0", 0)
        print(f"MMU0 recheck: first2 groups named with MMU0={mmu0_first2_named} (none expected: first2 truncates object token); containing first2 group=[FAIL irq-trigger] count={fgroups.get('FAIL irq-trigger')}; lines with _SB.MMU0={len(mmu0_lines)}; supplementary first3 group 'FAIL irq-trigger _SB.MMU0'={lane4_tok} vs lane4 token 58")
        chk("FAIL reconcile 108==SUMMARY fail", len(fsel) == summ_m[1] == 108)
        chk("FAIL distinct first2==7", len(fgroups) == 7)
        chk("MMU0 first2 containing group FAIL irq-trigger==73, no MMU0-named first2 group", fgroups.get("FAIL irq-trigger") == 73 and mmu0_first2_named == [])
        chk("MMU0 supplementary first3==58 agrees lane4 token", lane4_tok == 58)

        # --- parse coverage + WARN distinct + 299 arithmetic ---
        # method: SUMMARY line excluded = exactly lines starting 'SUMMARY'; all other lines tested vs ^(PASS|FAIL|WARN) 
        summ_lines = [l for l in outlines if l.startswith("SUMMARY")]
        status_lines = [l for l in outlines if re.match(r"^(PASS|FAIL|WARN) ", l)]
        nonstatus = [l for l in outlines if not l.startswith("SUMMARY") and not re.match(r"^(PASS|FAIL|WARN) ", l)]
        kinds = {}
        for l in nonstatus:
            k0 = l.split()[0] if l.split() else "EMPTY"; kinds[k0] = kinds.get(k0, 0) + 1
        print(f"parse_coverage: total_lines={len(outlines)} summary_lines_excluded={len(summ_lines)} status_lines={len(status_lines)} nonstatus_excl_summary={len(nonstatus)} kinds={kinds} (expect0 candidate: DIFFERS, actual INFO13+RESULT1)")
        for l in nonstatus:
            print(f"nonstatus_line first80: {l[:80]}")
        wsel, wgroups, worder = census2(outlines, "WARN ", "WARN")
        print(f"arithmetic: PASS92+FAIL108+WARN99={92+108+99} status_lines_counted={len(status_lines)} SUMMARY_sum={sum(summ_m) if summ_m else None}")
        chk("nonstatus excl SUMMARY==14 (INFO13+RESULT1), expect0 differs", len(nonstatus) == 14 and kinds.get("INFO") == 13 and kinds.get("RESULT") == 1)
        chk("WARN distinct first2==9 and WARN reconcile 99", len(wgroups) == 9 and len(wsel) == summ_m[2] == 99)
        chk("arithmetic 92+108+99=299==status lines==SUMMARY sum", len(status_lines) == 299 and sum(summ_m) == 299)

        # --- FUZZ Random(0xAC11): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = PASS92 distinct-groups count verbatim {len(pgroups)} (task2 number) expected {exp_pdistinct} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline PASS-distinct verbatim", len(pgroups) == exp_pdistinct)
        rng = random.Random(0xAC11)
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
