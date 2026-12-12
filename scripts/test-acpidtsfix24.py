#!/usr/bin/env python3
"""ACPIDTSFIX24 harness (permanent ACPI-CHECK lane, round 24). Stdlib only.
Reuse quoted: test-acpidtsfix23.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix23.py stdout method quoted (lane23): captured splitlines,
1-based indices; IORT FAIL hits = lines containing 'FAIL' and device
name CS on same line, first hit per device (lane6 basis quoted).
test-acpidtsfix23.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC24), --moorea variants, <=3 cases.
Methods stated: substring counts via str.count (non-overlapping);
reserved-ok line numbers = lines containing 'PASS reserved-ok' CS;
device = 3rd whitespace token; IORT gaps = consecutive subtraction of
first-hit line numbers in [NPU0,QUP,USB0,USBA] order; line22 class =
first whitespace token of line22.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
line17 full + QSM/VFE0 counts; reserved-ok line numbers x3; IORT gaps;
line22 full + QWLN count/class; fuzz. --seed flips INFO-input expectation
7->6 -> FAIL rc1. Scratch tmp/phase-acpidtsfix24/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix24"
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
    # lane23 basis verbatim shape (test-acpidtsfix23.py run_checker)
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

        # --- surya --moorea rerun (lane23 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (1-based indexing lane23 quoted)")

        # --- line17 FULL + QSM/VFE0 substring counts ---
        l17 = outlines[16] if len(outlines) >= 17 else ""
        c_qsm, c_vfe = l17.count("QSM"), l17.count("VFE0")
        print(f"line17_full len={len(l17)} QSM_count={c_qsm} VFE0_count={c_vfe}: {l17}")
        print(f"line17 head120={l17[:120]}")
        chk("line17 QSM==1 VFE0==1 (both-first@17 lane23 reconciles)", (c_qsm, c_vfe) == (1, 1))

        # --- reserved-ok line numbers (PASS reserved-ok CS method stated) ---
        res = [(i, l) for i, l in enumerate(outlines, 1) if "PASS reserved-ok" in l]
        for i, l in res:
            dev = l.split()[2] if len(l.split()) > 2 else "?"
            print(f"reserved_ok_stdout_line#{i} dev={dev} len={len(l)}: {l[:200]}")
        qsm_no = next((i for i, l in res if len(l.split()) > 2 and l.split()[2] == "QSM"), None)
        print(f"reserved-ok count={len(res)} (expect3 candidate) QSM stdout line#={qsm_no}")
        chk("reserved-ok count==3 QSM@25 (QWLN23/QSM25/VFE035)", len(res) == 3 and [(i, l.split()[2]) for i, l in res] == [(23, "QWLN"), (25, "QSM"), (35, "VFE0")])

        # --- IORT FAIL gaps (lane23 method quoted) ---
        hits = {}
        for dev in ["NPU0", "QUP", "USB0", "USBA"]:
            hits[dev] = next((i for i, l in enumerate(outlines, 1) if "FAIL" in l and dev in l), None)
        order = ["NPU0", "QUP", "USB0", "USBA"]
        gaps = [hits[order[i + 1]] - hits[order[i]] for i in range(3)] if all(hits[d] for d in order) else []
        print(f"IORT first-hit lines={hits} gaps(QUP-NPU0,USB0-QUP,USBA-USB0)={gaps} (USB0-QUP candidate 4)")
        chk("IORT gaps==[2,4,1] USB0-QUP==4", hits == {"NPU0": 298, "QUP": 300, "USB0": 304, "USBA": 305} and gaps == [2, 4, 1])

        # --- line22 FULL + QWLN count + first-token class ---
        l22 = outlines[21] if len(outlines) >= 22 else ""
        c_qwln = l22.count("QWLN")
        ft = l22.split()[0] if l22.split() else None
        print(f"line22_full len={len(l22)} QWLN_count={c_qwln} first_token={ft}: {l22}")
        print(f"line22 head60={l22[:60]}")
        chk("line22 QWLN==1 first-token FAIL", c_qwln == 1 and ft == "FAIL")

        # --- FUZZ Random(0xAC24): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC24)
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
