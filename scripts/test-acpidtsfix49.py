#!/usr/bin/env python3
"""ACPIDTSFIX49 harness (permanent ACPI-CHECK lane, round 49). Stdlib only.
Reuse quoted: test-acpidtsfix48.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix48.py stdout method quoted (lane23-47): captured
splitlines, 1-based indices, total-lines count; substring counts via
str.count; first-token = split()[0]; INFO-input positions = lines
startswith 'INFO' with 'input' whitespace token (lane35 method quoted).
test-acpidtsfix48.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC49), --moorea variants, <=3 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
total vs314; line30 FULL + first-token/INFO; line31 FULL + first-token/
INFO; line29 recheck MON0-line30086/first-token; line28 recheck
MON0-line30082/INFO; fuzz. --seed flips INFO-input expectation 7->6 ->
FAIL rc1. Scratch tmp/phase-acpidtsfix49/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix49"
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
    # lane48 basis verbatim shape (test-acpidtsfix48.py run_checker)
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

        # --- surya --moorea rerun (lane48 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (vs314 plainly numbers only; 1-based lane23-48 quoted)")
        chk("stdout total lines==314 vs314", len(outlines) == 314)

        # --- line30 FULL + first-token/INFO count (len228; FULL log, brief trunc160) ---
        l30 = outlines[29] if len(outlines) >= 30 else ""
        ft30 = l30.split()[0] if l30.split() else None
        print(f"line30_full len={len(l30)} first_token={ft30} INFO_count={l30.count('INFO')} first160: {l30[:160]}")
        print(f"line30_FULL_ENTIRE: {l30}")
        chk("line30 first-token FAIL INFO==0 len228", ft30 == "FAIL" and l30.count("INFO") == 0 and len(l30) == 228)

        # --- line31 FULL + first-token/INFO count ---
        l31 = outlines[30] if len(outlines) >= 31 else ""
        ft31 = l31.split()[0] if l31.split() else None
        print(f"line31_full len={len(l31)} first_token={ft31} INFO_count={l31.count('INFO')}: {l31}")
        chk("line31 first-token FAIL INFO==0", ft31 == "FAIL" and l31.count("INFO") == 0)

        # --- line29 recheck MON0 line30086/first-token (lane48 reconcile) ---
        l29 = outlines[28] if len(outlines) >= 29 else ""
        ft29 = l29.split()[0] if l29.split() else None
        print(f"line29_recheck len={len(l29)} first_token={ft29} MON0line30086_count={l29.count('MON0 line30086')}: {l29}")
        chk("line29 MON0line30086==1 first-token FAIL agree lane48", l29.count("MON0 line30086") == 1 and ft29 == "FAIL")

        # --- line28 recheck MON0 line30082/INFO (lane48 reconcile) ---
        l28 = outlines[27] if len(outlines) >= 28 else ""
        print(f"line28_recheck len={len(l28)} MON0line30082_count={l28.count('MON0 line30082')} INFO_count={l28.count('INFO')}: {l28}")
        chk("line28 MON0line30082==1 INFO==0 agree lane48", l28.count("MON0 line30082") == 1 and l28.count("INFO") == 0)

        # --- FUZZ Random(0xAC49): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        pos = [i for i, l in enumerate(outlines, 1) if l.startswith("INFO") and "input" in l.split()]
        exp_pos = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(pos)} expected {exp_pos} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(pos) == exp_pos)
        rng = random.Random(0xAC49)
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
