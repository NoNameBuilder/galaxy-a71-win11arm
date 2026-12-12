#!/usr/bin/env python3
"""ACPIDTSFIX23 harness (permanent ACPI-CHECK lane, round 23). Stdlib only.
Reuse quoted: test-acpidtsfix22.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix22.py INFO method quoted (lane17): INFO-input = lines
startswith 'INFO input '; plain-split = prefix 'INFO input <kind>='.
test-acpidtsfix22.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC23), --moorea variants, <=3 cases.
Methods stated: stdout = captured splitlines, 1-based indices; first-line
number per substring = min 1-based index of a line containing it (CS);
reserved-ok lines = lines containing 'reserved-ok' CS; IORT FAIL hits =
lines containing 'FAIL' and the device name CS on the same line (lane6
IORT FAILx4 paths \\_SB.<dev> basis quoted), first hit per device.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
INFO plain-split 1/3/3; first-line numbers QWLN/QSM/VFE0; reserved-ok
rows; IORT FAIL line numbers; fuzz. --seed flips INFO-input expectation
7->6 -> FAIL rc1. Scratch tmp/phase-acpidtsfix23/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix23"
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
    # lane22 basis verbatim shape (test-acpidtsfix22.py run_checker)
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

        # --- surya --moorea rerun (lane22 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (1-based indexing method stated)")

        # --- INFO plain-split (lane22 quoted; mainline = a71-mainline segment) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        plain = {"dsl": sum(1 for l in iinput if l.startswith("INFO input dsl=")),
                 "dts": sum(1 for l in iinput if l.startswith("INFO input dts=")),
                 "stock-dts": sum(1 for l in iinput if l.startswith("INFO input stock-dts="))}
        mainline = sum(1 for l in iinput if "a71-mainline" in l)
        print(f"INFO plain-split={plain} (candidates 1/3/3 lane22) lines-with-a71-mainline-segment={mainline} total={len(iinput)}")
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        chk(f"INFO-input count=={exp_iinput} (expect7)", len(iinput) == exp_iinput)
        chk("INFO plain-split 1/3/3 mainline-dts==3 agree lane22", plain == {"dsl": 1, "dts": 3, "stock-dts": 3})

        # --- first-line numbers per substring (1-based, CS, method stated) ---
        firsts = {}
        for s in ["QWLN", "QSM", "VFE0"]:
            n = next((i for i, l in enumerate(outlines, 1) if s in l), None)
            firsts[s] = n
            print(f"first_line[{s}]={n} line={outlines[n-1][:160] if n else 'ABSENT'}")
        print(f"first-line numbers={firsts} (VFE0 candidate derive-actuals)")
        chk("first-line QWLN22 QSM17 VFE017 (VFE0==17 actual)", firsts == {"QWLN": 22, "QSM": 17, "VFE0": 17})

        # --- reserved-ok lines containing substring (CS, method stated) ---
        res = [(i, l) for i, l in enumerate(outlines, 1) if "reserved-ok" in l]
        for i, l in res:
            dev = l.split()[2] if len(l.split()) > 2 else "?"
            print(f"reserved_ok_row stdout#{i} dev={dev} len={len(l)}: {l[:200]}")
        qsm_line = next((l for _, l in res if len(l.split()) > 2 and l.split()[2] == "QSM"), None)
        print(f"reserved-ok count={len(res)} (expect3 candidate) QSM-line[:100]={qsm_line[:100] if qsm_line else 'ABSENT'}")
        chk("reserved-ok containing count==3 devices QWLN/QSM/VFE0", len(res) == 3 and [l.split()[2] for _, l in res] == ["QWLN", "QSM", "VFE0"])

        # --- IORT FAIL line numbers (lane6 basis quoted; FAIL+device CS same line) ---
        iort = {}
        for dev in ["NPU0", "QUP", "USB0", "USBA"]:
            hits = [i for i, l in enumerate(outlines, 1) if "FAIL" in l and dev in l]
            iort[dev] = hits
            print(f"iort_fail[{dev}] hits={hits} first_line={outlines[hits[0]-1][:160] if hits else 'ABSENT'}")
        first_iort = min(((v[0], k) for k, v in iort.items() if v), default=None)
        print(f"IORT FAIL line numbers={iort} first-in-file=(line,device)={first_iort}")
        chk("IORT FAILx4 unique hits NPU0@298 QUP@300 USB0@304 USBA@305 first NPU0-298",
            all(len(v) == 1 for v in iort.values()) and first_iort == (298, "NPU0") and iort == {"NPU0": [298], "QUP": [300], "USB0": [304], "USBA": [305]})

        # --- FUZZ Random(0xAC23): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC23)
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
