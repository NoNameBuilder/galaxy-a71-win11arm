#!/usr/bin/env python3
"""ACPIDTSFIX68 harness (permanent ACPI-CHECK lane, round 68). Stdlib only.
Reuse quoted: test-acpidtsfix67.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix67.py stdout method quoted (lane23-67): captured
splitlines, 1-based indices, total-lines count; substring counts via
str.count; first-token = split()[0]; INFO-input positions = lines
startswith 'INFO' with 'input' whitespace token (lane35 method quoted).
test-acpidtsfix67.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC62), --moorea variants, <=3 cases, timeout 30s/case
  (task cap; lane67 first run hit 10s flake rc124, rerun passed).
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
total vs314; line68 FULL + first-token/INFO; line69 FULL + first-token/
INFO; line67 recheck MON0-line30090/addr-unmatched; line66 recheck
MON0-line30086/first-token; fuzz. --seed flips INFO-input expectation
7->6 -> FAIL rc1. Scratch tmp/phase-acpidtsfix68/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix68"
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
    # lane67 basis verbatim shape (test-acpidtsfix67.py run_checker)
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

        # --- surya --moorea rerun (lane67 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (vs314 plainly numbers only; 1-based lane23-67 quoted)")
        chk("stdout total lines==314 vs314", len(outlines) == 314)

        # --- line68 FULL + first-token/INFO count ---
        l68 = outlines[67] if len(outlines) >= 68 else ""
        ft68 = l68.split()[0] if l68.split() else None
        print(f"line68_full len={len(l68)} first_token={ft68} INFO_count={l68.count('INFO')}: {l68}")
        chk("line68 first-token PASS INFO==0", ft68 == "PASS" and l68.count("INFO") == 0)

        # --- line69 FULL + first-token/INFO count ---
        l69 = outlines[68] if len(outlines) >= 69 else ""
        ft69 = l69.split()[0] if l69.split() else None
        print(f"line69_full len={len(l69)} first_token={ft69} INFO_count={l69.count('INFO')}: {l69}")
        chk("line69 first-token WARN INFO==0", ft69 == "WARN" and l69.count("INFO") == 0)

        # --- line67 recheck MON0 line30090/addr-unmatched (lane67 reconcile) ---
        l67 = outlines[66] if len(outlines) >= 67 else ""
        print(f"line67_recheck len={len(l67)} MON0line30090_count={l67.count('MON0 line30090')} addr-unmatched_count={l67.count('addr-unmatched')}: {l67}")
        chk("line67 MON0line30090==1 addr-unmatched==1 agree lane67", l67.count("MON0 line30090") == 1 and l67.count("addr-unmatched") == 1)

        # --- line66 recheck MON0 line30086/first-token (lane67 reconcile) ---
        l66 = outlines[65] if len(outlines) >= 66 else ""
        ft66 = l66.split()[0] if l66.split() else None
        print(f"line66_recheck len={len(l66)} first_token={ft66} MON0line30086_count={l66.count('MON0 line30086')}: {l66}")
        chk("line66 MON0line30086==1 first-token WARN agree lane67", l66.count("MON0 line30086") == 1 and ft66 == "WARN")

        # --- FUZZ Random(0xAC62): --moorea variants <=3, timeout30s/case (task cap) ---
        pos = [i for i, l in enumerate(outlines, 1) if l.startswith("INFO") and "input" in l.split()]
        exp_pos = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(pos)} expected {exp_pos} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(pos) == exp_pos)
        rng = random.Random(0xAC62)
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
                rr = subprocess.run(["nice", "-n", "10", "timeout", "30", "python3", str(patched_checker), *args],
                                    cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=35)
                rc, out, err = rr.returncode, rr.stdout, rr.stderr
            except subprocess.TimeoutExpired:
                rc, out, err = None, "", "timeout>30s"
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
