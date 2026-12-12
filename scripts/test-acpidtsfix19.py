#!/usr/bin/env python3
"""ACPIDTSFIX19 harness (permanent ACPI-CHECK lane, round 19). Stdlib only.
Reuse quoted: test-acpidtsfix18.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix18.py reserved parse quoted (lane14-17): first bracket
[0xBASE+0xSIZE) match, dec=int(token,16), hex token verbatim from match.
Basename method quoted (lane17/18): substring after last '/'.
test-acpidtsfix18.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC19), --moorea variants, <=3 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
QSM/VFE0 base dec+hex tokens; end reconciles base+size==end x3; INFO
basenames #3/#5/#6; base ascending order; fuzz. --seed flips INFO-input
expectation 7->6 -> FAIL rc1. Scratch tmp/phase-acpidtsfix19/ removed."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix19"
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
    # lane18 basis verbatim shape (test-acpidtsfix18.py run_checker)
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

        # --- surya --moorea rerun (lane18 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- reserved rows: base dec+hex, size, end reconcile (quoted parse) ---
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        rows = {}  # dev -> (basetok, basedec, sizetok, sizedec, enddec)
        mismatches = 0
        exp_ends = {"QWLN": 2540175360, "QSM": 2555379712, "VFE0": 2332033024}
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            m = re.search(r"\[(0x[0-9a-fA-F]+)\+(0x[0-9a-fA-F]+)\)", l)
            if not m:
                mismatches += 1; print(f"reserved_row[{i}] dev={dev} UNPARSED: {l[:160]}"); continue
            btok, stok = m.group(1), m.group(2)
            bdec, sdec = int(btok, 16), int(stok, 16)
            end = bdec + sdec
            rows[dev] = (btok, bdec, stok, sdec, end)
            ok = (exp_ends.get(dev) == end)
            if not ok:
                mismatches += 1
            print(f"reserved_row[{i}] dev={dev} basetok={btok} base_dec={bdec} sizetok={stok} size_dec={sdec} end_dec={end} reconcile={'OK' if ok else 'MISMATCH'}: {l[:200]}")
        print(f"reserved rows={rows} mismatch_count={mismatches} (expect0 candidate)")
        qsm = rows.get("QSM"); vfe = rows.get("VFE0")
        print(f"QSM base token verbatim={qsm[0] if qsm else None} dec={qsm[1] if qsm else None} hex(2549088256)={hex(qsm[1]) if qsm else None} (candidate 0x97F00000 uppercase; actual token case as printed)")
        print(f"VFE0 base token verbatim={vfe[0] if vfe else None} dec={vfe[1] if vfe else None} (candidate 0x8ab00000)")
        chk("QSM base token 0x97f00000 dec2549088256", qsm is not None and qsm[0] == "0x97f00000" and qsm[1] == 2549088256)
        chk("VFE0 base token 0x8ab00000 dec2326790144 recheck", vfe is not None and vfe[0] == "0x8ab00000" and vfe[1] == 2326790144)
        chk("end reconciles x3 mismatch==0 (QWLN 2538602496+1572864=2540175360)", mismatches == 0 and rows.get("QWLN") == ("0x97500000", 2538602496, "0x180000", 1572864, 2540175360))

        # --- INFO basenames #3/#5/#6 (lane17/18 method quoted) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        basenames = [l.rsplit("/", 1)[-1] for l in iinput]
        for i, bn in enumerate(basenames, 1):
            print(f"info_basename[{i}]={bn}")
        b3 = basenames[2] if len(basenames) >= 3 else None
        b5 = basenames[4] if len(basenames) >= 5 else None
        b6 = basenames[5] if len(basenames) >= 6 else None
        print(f"INFO #3={b3} #5={b5} #6={b6} (candidates sm7150-samsung-a71.dts / sdmmagpie.dtsi; #6 recheck vs lane16 sdmmagpie-usb.dtsi: {'YES agree' if b6 == 'sdmmagpie-usb.dtsi' else 'NO differ'})")
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        chk(f"INFO-input count=={exp_iinput} (expect7)", len(iinput) == exp_iinput)
        chk("INFO #3 sm7150-samsung-a71.dts #5 sdmmagpie.dtsi #6 sdmmagpie-usb.dtsi",
            b3 == "sm7150-samsung-a71.dts" and b5 == "sdmmagpie.dtsi" and b6 == "sdmmagpie-usb.dtsi" if not seed else len(iinput) == 6)

        # --- base ascending order ---
        bases = {d: v[1] for d, v in rows.items()}
        order = sorted(bases, key=lambda d: bases[d])
        print(f"base ascending order={order} values={[bases[d] for d in order]} (candidate VFE0<QWLN<QSM)")
        chk("base order ascending VFE0<QWLN<QSM", order == ["VFE0", "QWLN", "QSM"] and bases.get("VFE0", 9) < bases.get("QWLN", 8) < bases.get("QSM", 7))

        # --- FUZZ Random(0xAC19): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC19)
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
