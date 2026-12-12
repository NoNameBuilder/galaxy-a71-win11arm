#!/usr/bin/env python3
"""ACPIDTSFIX37 harness (permanent ACPI-CHECK lane, round 37). Stdlib only.
Reuse quoted: test-acpidtsfix36.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix36.py stdout method quoted (lane23-35): captured
splitlines, 1-based indices, total-lines count; substring counts via
str.count; first-token = split()[0]; INFO-input positions = lines
startswith 'INFO' with 'input' whitespace token (lane35 method quoted);
kind census = lines containing literal CS substrings (lane36 quoted).
test-acpidtsfix36.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC37), --moorea variants, <=3 cases.
Methods stated: stock census = lines containing 'stock' CS anywhere;
supplementary narrower = lines containing 'INFO input stock-dts=' CS.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
total vs314; line5 FULL + first-token/INFO; line6 FULL + first-token/
INFO; stock census + line9 FULL; line4 recheck + r07.dts count; fuzz.
--seed flips INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix37/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix37"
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
    # lane36 basis verbatim shape (test-acpidtsfix36.py run_checker)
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

        # --- surya --moorea rerun (lane36 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (vs314 plainly numbers only; 1-based lane23-36 quoted)")
        chk("stdout total lines==314 vs314", len(outlines) == 314)

        # --- line5 FULL + first-token/INFO count ---
        l5 = outlines[4] if len(outlines) >= 5 else ""
        ft5 = l5.split()[0] if l5.split() else None
        print(f"line5_full len={len(l5)} first_token={ft5} INFO_count={l5.count('INFO')}: {l5}")
        chk("line5 first-token INFO INFO==1", ft5 == "INFO" and l5.count("INFO") == 1)

        # --- line6 FULL + first-token/INFO count ---
        l6 = outlines[5] if len(outlines) >= 6 else ""
        ft6 = l6.split()[0] if l6.split() else None
        print(f"line6_full len={len(l6)} first_token={ft6} INFO_count={l6.count('INFO')}: {l6}")
        chk("line6 first-token INFO INFO==1", ft6 == "INFO" and l6.count("INFO") == 1)

        # --- stock census (CS anywhere method stated; log first 12 numbers only) ---
        stock = [i for i, l in enumerate(outlines, 1) if "stock" in l]
        stock_in = [i for i, l in enumerate(outlines, 1) if "INFO input stock-dts=" in l]
        l9 = outlines[8] if len(outlines) >= 9 else ""
        print(f"stock_census CS-anywhere count={len(stock)} (expect3 candidate: {'AGREE' if len(stock) == 3 else 'DIFFER actual plainly 21 under CS-anywhere method'}) first12_line_numbers={stock[:12]}")
        print(f"stock_census INFO-input-stock-dts-CS count={len(stock_in)} line_numbers={stock_in} (narrower method agree-expect3)")
        print(f"line9_full len={len(l9)}: {l9}")
        chk("stock CS-anywhere==21 DIFFER-expect3 plainly; INFO-input-stock==3 agree", len(stock) == 21 and stock_in == [9, 10, 11])

        # --- line4 recheck + r07.dts count (lane36 reconcile) ---
        l4 = outlines[3] if len(outlines) >= 4 else ""
        print(f"line4_recheck len={len(l4)} r07_dts_count={l4.count('r07.dts')} INFO_count={l4.count('INFO')}: {l4}")
        chk("line4 r07.dts==1 INFO==1 reconcile lane36", l4.count("r07.dts") == 1 and l4.count("INFO") == 1)

        # --- FUZZ Random(0xAC37): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        pos = [i for i, l in enumerate(outlines, 1) if l.startswith("INFO") and "input" in l.split()]
        exp_pos = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(pos)} expected {exp_pos} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(pos) == exp_pos)
        rng = random.Random(0xAC37)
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
