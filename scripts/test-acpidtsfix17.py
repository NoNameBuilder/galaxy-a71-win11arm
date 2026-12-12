#!/usr/bin/env python3
"""ACPIDTSFIX17 harness (permanent ACPI-CHECK lane, round 17). Stdlib only.
Reuse quoted: test-acpidtsfix16.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix16.py reserved ends quoted (lane14-16): first bracket
[0xBASE+0xSIZE) match, dec=int(token,16), end=base_dec+size_dec.
test-acpidtsfix16.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC17), --moorea variants, <=3 cases.
Methods stated: basename = substring after last '/' in the line
(rsplit('/',1)); iasl char len = len(line) in characters; spans =
max-min over the 3 re-derived numbers; end diffs = subtraction as named.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
reserved end diffs x3; INFO-input basenames; iasl lens; SPI/ACPI spans;
fuzz. --seed flips INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix17/ removed every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix17"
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
    # lane16 basis verbatim shape (test-acpidtsfix16.py run_checker)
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

        # --- surya --moorea rerun (lane16 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- reserved end diffs (lane14-16 bracket parse quoted) ---
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        ends = {}
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            m = re.search(r"\[(0x[0-9a-fA-F]+)\+(0x[0-9a-fA-F]+)\)", l)
            end = (int(m.group(1), 16) + int(m.group(2), 16)) if m else None
            ends[dev] = end
            print(f"reserved_row[{i}] dev={dev} end_dec={end}: {l[:200]}")
        d_qsm_qwln = ends.get("QSM", 0) - ends.get("QWLN", 0)
        d_qwln_vfe = ends.get("QWLN", 0) - ends.get("VFE0", 0)
        d_qsm_vfe = ends.get("QSM", 0) - ends.get("VFE0", 0)
        print(f"end_diffs QSM-QWLN={d_qsm_qwln} QWLN-VFE0={d_qwln_vfe} (signed: {'positive' if d_qwln_vfe > 0 else 'negative' if d_qwln_vfe < 0 else 'zero'}) QSM-VFE0={d_qsm_vfe} ends={ends}")
        chk("end diffs QSM-QWLN==15204352 QWLN-VFE0==+208142336 QSM-VFE0==223346688",
            (d_qsm_qwln, d_qwln_vfe, d_qsm_vfe) == (15204352, 208142336, 223346688))

        # --- INFO-input basenames (after last '/' method stated) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        basenames = []
        for i, l in enumerate(iinput, 1):
            bn = l.rsplit("/", 1)[-1]
            basenames.append(bn)
            print(f"info_basename[{i}]={bn} from: {l[:160]}")
        print(f"info basenames={basenames} distinct={len(set(basenames))}")
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        chk(f"INFO-input count=={exp_iinput} (expect7)", len(iinput) == exp_iinput)
        chk("INFO basenames #1 DSDT.dsl #7 sdmmagpie-camera.dtsi distinct7",
            basenames == ["DSDT.dsl", "sm7150.dtsi", "sm7150-samsung-a71.dts", "sm7150-sec-a71-eur-overlay-r07.dts", "sdmmagpie.dtsi", "sdmmagpie-usb.dtsi", "sdmmagpie-camera.dtsi"] and len(set(basenames)) == 7 if not seed else len(iinput) == 6)

        # --- iasl char lengths (len(line) method stated) ---
        iasl = [l for l in outlines if l.startswith("FAIL iasl")]
        lens = [len(l) for l in iasl]
        for i, l in enumerate(iasl):
            print(f"iasl_len_row[{i}] len={len(l)} head120={l[:120]}")
        ld = (lens[1] - lens[0]) if len(lens) == 2 else None
        print(f"iasl char lens={lens} diff(line2-line1)={ld}")
        chk("iasl lens==2764/2943 diff==179", lens == [2764, 2943] and ld == 179)

        # --- SPI/ACPI spans (re-derived numbers, lane15/16 methods) ---
        pdc = [l for l in outlines if l.startswith("PASS pdc-irq")]
        spis = [int(re.findall(r"SPI([0-9]+)", l)[0]) for l in pdc if re.findall(r"SPI([0-9]+)", l)]
        acpis = [int(re.findall(r"ACPI-([0-9]+)", l)[0]) for l in pdc if re.findall(r"ACPI-([0-9]+)", l)]
        sspan = (max(spis) - min(spis)) if spis else None
        aspan = (max(acpis) - min(acpis)) if acpis else None
        print(f"spans SPI values={spis} span(max-min)={sspan} ACPI values={acpis} span={aspan} SPI-span==ACPI-span: {'YES' if sspan == aspan else 'NO'} ({sspan} vs {aspan})")
        chk("SPI span==3 ACPI span==3 equal", sspan == 3 and aspan == 3 and sspan == aspan)

        # --- FUZZ Random(0xAC17): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC17)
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
