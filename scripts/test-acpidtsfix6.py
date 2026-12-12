#!/usr/bin/env python3
"""ACPIDTSFIX6 harness (permanent ACPI-CHECK lane, round 6). Stdlib only.
Reuse quoted: test-acpidtsfix5.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix5.py grouping(out, prefix, label, topn): lines starting
  with prefix, group = first 3 whitespace tokens, sort (-count,
  first-seen), example verbatim <=160 chars, vs SUMMARY status count.
test-acpidtsfix1-fuzz.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC6), --moorea variants, <=4 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya baseline +
--moorea reruns; FAIL moorea-namepath IORT lines verbatim + \\_SB.* paths
(regex \\\\S? method: re.findall(r"\\\\_[A-Za-z0-9_.\\\\]+")); WARN moorea*
full lines + groups + 0x addresses; PASS-delta groups only-in-moorea;
fuzz. --seed flips FAIL4 expectation 4->3 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix6/ removed every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix6"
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
    # lane5 basis verbatim shape (test-acpidtsfix5.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def pass_groups(out):
    sel = [l for l in out.splitlines() if l.startswith("PASS ")]
    groups, first = {}, {}
    for i, l in enumerate(sel):
        k = " ".join(l.split()[:3]); groups[k] = groups.get(k, 0) + 1; first.setdefault(k, i)
    return sel, groups, first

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

        # --- both surya configs (baseline needed for PASS delta) ---
        rc_b, summ_b, out_b, err_b = run_checker(patched_checker, SURYA_DSL, timeout_s=60)
        (cap / "surya-baseline.stdout.txt").write_text(out_b)
        print(f"surya-no-moorea: rc={rc_b} SUMMARY {summ_b} (expect (70, 104, 90))")
        chk("baseline rc1 (70,104,90) no-drift", rc_b == 1 and summ_b == (70, 104, 90))
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect (92, 108, 99))")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == (92, 108, 99))

        # --- IORT x4 verbatim + extracted paths ---
        exp_fail4 = 3 if seed else 4  # --seed flips FAIL4 expectation 4->3
        iort = [l for l in out_m.splitlines() if l.startswith("FAIL ") and "moorea-namepath" in l]
        all_paths = []
        for i, l in enumerate(iort):
            paths = re.findall(r"\\_[A-Za-z0-9_.\\]+", l)  # method: \_SB.* token regex per line
            all_paths += paths
            print(f"iort_fail_full[{i}] len={len(l)}: {l[:200]}")
            print(f"iort_fail_paths[{i}]={paths}")
        print(f"iort paths all={all_paths}")
        chk(f"IORT FAIL moorea-namepath count=={exp_fail4} (expect4)", len(iort) == exp_fail4)
        chk("IORT paths NPU0/QUP/USB0/USBA", all_paths == [r"\_SB.NPU0", r"\_SB.QUP", r"\_SB.USB0", r"\_SB.USBA"] if not seed else len(iort) == 3)

        # --- WARN moorea* full + groups + addresses ---
        wm = [l for l in out_m.splitlines() if l.startswith("WARN moorea")]
        for i, l in enumerate(wm):
            print(f"warn_moorea_full[{i}] len={len(l)}: {l[:200]}")
        wgroups, wfirst = {}, {}
        for i, l in enumerate(wm):
            k = " ".join(l.split()[:3]); wgroups[k] = wgroups.get(k, 0) + 1; wfirst.setdefault(k, i)
        worder = sorted(wgroups, key=lambda k: (-wgroups[k], wfirst[k]))
        print(f"warn_moorea groups(first3)={[(k, wgroups[k]) for k in worder]}")
        addrs = []
        for l in wm:
            for a in re.findall(r"0x[0-9a-fA-F]+", l):
                if a not in addrs:
                    addrs.append(a)
        print(f"warn_moorea addrs distinct(first-seen)={addrs} n={len(addrs)}")
        chk("WARN moorea* count==10", len(wm) == 10)
        chk("WARN moorea groups unmatched MCFG4 CSRT2 FACP1 checksum CSRT/DBG2/FACP1ea",
            wgroups.get("WARN moorea-unmatched MCFG") == 4 and wgroups.get("WARN moorea-unmatched CSRT") == 2
            and wgroups.get("WARN moorea-unmatched FACP") == 1 and wgroups.get("WARN moorea-checksum CSRT") == 1
            and wgroups.get("WARN moorea-checksum DBG2") == 1 and wgroups.get("WARN moorea-checksum FACP") == 1)
        chk("WARN moorea distinct addrs==7", len(addrs) == 7)

        # --- PASS delta: groups only in moorea run (first3 method) ---
        bsel, bpg, bfirst = pass_groups(out_b); msel, mpg, mfirst = pass_groups(out_m)
        only_m = sorted(set(mpg) - set(bpg), key=lambda k: (-mpg[k], mfirst[k]))
        only_b = sorted(set(bpg) - set(mpg))
        print(f"pass-delta: baseline_pass_lines={len(bsel)} moorea_pass_lines={len(msel)} (SUMMARY pass 70->92)")
        print(f"pass-delta only_moorea_groups={len(only_m)} only_baseline_groups={len(only_b)}{only_b} only_moorea_lines_sum={sum(mpg[k] for k in only_m)}")
        for k in only_m:
            print(f"pass-delta only-moorea: count={mpg[k]} group=[{k}]")
        chk("PASS reconcile moorea lines==92 baseline==70", len(msel) == 92 and len(bsel) == 70)
        chk("PASS delta only-moorea groups==11 sum==22 only-baseline==0",
            len(only_m) == 11 and sum(mpg[k] for k in only_m) == 22 and only_b == [])

        # --- FUZZ Random(0xAC6): --moorea variants <=4, <=10s/case ---
        print(f"fuzz baseline = task2 FAIL4 count verbatim {len(iort)} expected {exp_fail4} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline FAIL4 count verbatim", len(iort) == exp_fail4)
        rng = random.Random(0xAC6)
        draws = [rng.randint(1000, 9999) for _ in range(2)]
        print(f"fuzz rng draws={draws}")
        emptydir = SCRATCH / f"empty-moorea-{draws[0]}"; emptydir.mkdir(parents=True)
        fcases = [
            ("moorea-decompiled-subdir", ["--moorea", str(MOOREA / "Decompiled"), str(SURYA_DSL)]),
            ("moorea-asl-file-as-dir", ["--moorea", str(MOOREA / "DSDT_Minimal.asl"), str(SURYA_DSL)]),
            ("moorea-empty-scratch-dir", ["--moorea", str(emptydir), str(SURYA_DSL)]),
            ("moorea-trailing-slash", ["--moorea", str(MOOREA) + "/", str(SURYA_DSL)]),
        ]
        chk("fuzz case count 4 (<=4)", len(fcases) == 4)
        t0 = time.monotonic(); tally = {}
        for name, args in fcases:
            ts = time.monotonic()
            try:
                rr = subprocess.run(["nice", "-n", "10", "timeout", "10", "python3", str(patched_checker), *args],
                                    cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=12)
                rc, out, err = rr.returncode, rr.stdout, rr.stderr
            except subprocess.TimeoutExpired:
                rc, out, err = None, "", "timeout>10s"
            m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
            summ = tuple(int(x) for x in m.groups()) if m else None
            tb = [x for x in err.splitlines() if "Traceback (most recent call last)" in x]
            if tb:
                print(f"FINDING traceback {name}: {tb[0]}")
            tally[rc] = tally.get(rc, 0) + 1
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} summary={'present' if summ else 'ABSENT'} dt={time.monotonic()-ts:.1f}s traceback={'YES' if tb else 'no'}")
            chk(f"fuzz {name} rc_in{{0,1}} no-traceback summary-parseable-or-absent-stated", rc in (0, 1) and not tb)
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=4 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
