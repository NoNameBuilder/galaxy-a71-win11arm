#!/usr/bin/env python3
"""ACPIDTSFIX36 harness (permanent ACPI-CHECK lane, round 36). Stdlib only.
Reuse quoted: test-acpidtsfix35.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix35.py stdout method quoted (lane23-34): captured
splitlines, 1-based indices, total-lines count; substring counts via
str.count; first-token = split()[0]; INFO-input positions = lines
startswith 'INFO' with 'input' whitespace token (lane35 method quoted).
test-acpidtsfix35.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC36), --moorea variants, <=3 cases.
Methods stated: kind census counts lines containing literal CS
substrings 'INFO input dsl=' / 'INFO input dts=' / 'INFO input
stock-dts=' over ALL stdout lines.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
total vs314; line3 FULL + first-token/dts=; line4 FULL + first-token/
INFO; kind census + line9 first-token; line2 recheck + sm7150.dtsi
count; fuzz. --seed flips INFO-input expectation 7->6 -> FAIL rc1.
Scratch tmp/phase-acpidtsfix36/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix36"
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
    # lane35 basis verbatim shape (test-acpidtsfix35.py run_checker)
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

        # --- surya --moorea rerun (lane35 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (vs314 plainly; 1-based lane23-35 quoted)")
        chk("stdout total lines==314 vs314", len(outlines) == 314)

        # --- line3 FULL + first-token/dts= count ---
        l3 = outlines[2] if len(outlines) >= 3 else ""
        ft3 = l3.split()[0] if l3.split() else None
        print(f"line3_full len={len(l3)} first_token={ft3} dts_eq_count={l3.count('dts=')}: {l3}")
        chk("line3 first-token INFO dts===1", ft3 == "INFO" and l3.count("dts=") == 1)

        # --- line4 FULL + first-token/INFO count ---
        l4 = outlines[3] if len(outlines) >= 4 else ""
        ft4 = l4.split()[0] if l4.split() else None
        print(f"line4_full len={len(l4)} first_token={ft4} INFO_count={l4.count('INFO')}: {l4}")
        chk("line4 first-token INFO INFO==1", ft4 == "INFO" and l4.count("INFO") == 1)

        # --- INFO-input kind census (CS substring method stated) ---
        c_dsl = sum(1 for l in outlines if "INFO input dsl=" in l)
        c_dts = sum(1 for l in outlines if "INFO input dts=" in l)
        c_stock = sum(1 for l in outlines if "INFO input stock-dts=" in l)
        l9 = outlines[8] if len(outlines) >= 9 else ""
        ft9 = l9.split()[0] if l9.split() else None
        print(f"kind_census INFO-input-dsl-CS={c_dsl} (expect1 candidate) INFO-input-dts-CS={c_dts} (expect6 candidate: {'AGREE' if c_dts == 6 else 'DIFFER actual plainly 3 under CS method; 6 was substring-dts=-anywhere-among-INFO-input-lines lane15'}) INFO-input-stock-dts-CS={c_stock}")
        print(f"line9 first_token={ft9} full: {l9}")
        pos = [i for i, l in enumerate(outlines, 1) if l.startswith("INFO") and "input" in l.split()]
        print(f"INFO-input token-method positions={pos} count={len(pos)}")
        chk("kind census dsl==1 dts-CS==3 stock==3 actuals plainly", c_dsl == 1 and c_dts == 3 and c_stock == 3)
        chk("line9 first-token INFO", ft9 == "INFO")

        # --- line2 recheck + sm7150.dtsi count (lane35 reconcile) ---
        l2 = outlines[1] if len(outlines) >= 2 else ""
        print(f"line2_recheck len={len(l2)} sm7150_dtsi_count={l2.count('sm7150.dtsi')}: {l2}")
        chk("line2 sm7150.dtsi==1 reconcile lane35", l2.count("sm7150.dtsi") == 1)

        # --- FUZZ Random(0xAC36): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        exp_pos = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(pos)} expected {exp_pos} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(pos) == exp_pos)
        rng = random.Random(0xAC36)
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
