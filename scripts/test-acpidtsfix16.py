#!/usr/bin/env python3
"""ACPIDTSFIX16 harness (permanent ACPI-CHECK lane, round 16). Stdlib only.
Reuse quoted: test-acpidtsfix15.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix15.py reserved method quoted (lane14): first bracket
[0xBASE+0xSIZE) match, dec = int(token,16); end = base_dec + size_dec.
test-acpidtsfix15.py iasl parse quoted (lane13/14): quoted-string tokens
inside bracketed (codes [...]) span; whitespace-token count = len(split()).
test-acpidtsfix15.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC16), --moorea variants, <=3 cases.
Methods stated: INFO-input = startswith 'INFO input ', file-order
positions among those lines; kind counts = lines containing literal
substring dsl= / dts= / stock-dts=. pdc device = token index2; SPI via
SPI([0-9]+), ACPI via ACPI-([0-9]+); diffs = consecutive subtraction.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
INFO-input #6/#7 + kind recount; pdc diffs; reserved ends; iasl ws-diff;
fuzz. --seed flips INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix16/ removed every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix16"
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
    # lane15 basis verbatim shape (test-acpidtsfix15.py run_checker)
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

        # --- surya --moorea rerun (lane15 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- INFO-input #6/#7 full + kind recount ---
        # method lane14/15 quoted: startswith 'INFO input ', file-order among those
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        for i, l in enumerate(iinput, 1):
            print(f"info_input_full[{i}] len={len(l)}: {l}")
        kc = {s: sum(1 for l in iinput if s in l) for s in ["dsl=", "dts=", "stock-dts="]}
        print(f"info_input kind recount lines-containing={kc} vs lane15 statement 1/6/3: {'AGREE' if kc == {'dsl=': 1, 'dts=': 6, 'stock-dts=': 3} else 'DIFFER'} (stock-dts= token here; lane15 substring was 'stock-dts' without =, same 3 lines)")
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        chk(f"INFO-input count=={exp_iinput} (expect7)", len(iinput) == exp_iinput)
        chk("INFO-input #6/#7 are sdmmagpie-usb / sdmmagpie-camera stock-dts lines",
            len(iinput) >= 7 and iinput[5].endswith("sdmmagpie-usb.dtsi") and iinput[6].endswith("sdmmagpie-camera.dtsi"))
        chk("kind recount agrees lane15 1/6/3", kc == {"dsl=": 1, "dts=": 6, "stock-dts=": 3})

        # --- pdc-irq all3 verbatim + diffs ---
        pdc = [l for l in outlines if l.startswith("PASS pdc-irq")]
        pdevs, pspis, pacpis = [], [], []
        for i, l in enumerate(pdc):
            dev = l.split()[2] if len(l.split()) > 2 else None
            spi = re.findall(r"SPI([0-9]+)", l); acpi = re.findall(r"ACPI-([0-9]+)", l)
            pdevs.append(dev); pspis.append(int(spi[0]) if spi else None); pacpis.append(int(acpi[0]) if acpi else None)
            print(f"pdc_full[{i}] len={len(l)} dev3={dev} SPI={spi} ACPI={acpi}: {l[:200]}")
        spid = [pspis[i + 1] - pspis[i] for i in range(len(pspis) - 1)] if len(pspis) == 3 else []
        acid = [pacpis[i + 1] - pacpis[i] for i in range(len(pacpis) - 1)] if len(pacpis) == 3 else []
        print(f"pdc devices={pdevs} SPI={pspis} SPI_diffs={spid} ACPI={pacpis} ACPI_diffs={acid} row3_recheck=({pdevs[2] if len(pdevs) > 2 else None},{pspis[2] if len(pspis) > 2 else None})")
        chk("pdc row3 recheck USB0/SPI489 (lane15 agree)", len(pdc) == 3 and pdevs[2] == "USB0" and pspis[2] == 489)
        chk("SPI diffs==[2,1] ACPI diffs==[2,1]", spid == [2, 1] and acid == [2, 1])

        # --- reserved ends (lane14/15 bracket parse quoted) ---
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        devs, ends = [], []
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            m = re.search(r"\[(0x[0-9a-fA-F]+)\+(0x[0-9a-fA-F]+)\)", l)
            bdec = int(m.group(1), 16) if m else None; sdec = int(m.group(2), 16) if m else None
            end = (bdec + sdec) if (bdec is not None and sdec is not None) else None
            devs.append(dev); ends.append(end)
            print(f"reserved_end_row[{i}] dev={dev} base_dec={bdec} size_dec={sdec} end_dec={end}: {l[:200]}")
        largest = None
        if devs and ends and None not in ends:
            j = ends.index(max(ends)); largest = (devs[j], ends[j])
        print(f"reserved ends device-labelled={list(zip(devs, ends))} largest_end={largest}")
        chk("reserved ends==2540175360/2555379712/2332033024 largest QSM2555379712",
            ends == [2540175360, 2555379712, 2332033024] and largest == ("QSM", 2555379712))

        # --- iasl ws-diff + code-token recheck (lane15 parse quoted) ---
        # quoted definition (lane13/15): code tokens = quoted-string tokens inside bracketed (codes [...]) span
        iasl = [l for l in outlines if l.startswith("FAIL iasl")]
        ws, ct = [], []
        for i, l in enumerate(iasl):
            bm = re.search(r"\(codes \[(.*)\]\)", l)
            codes = re.findall(r"'([^']+)'", bm.group(1)) if bm else []
            ws.append(len(l.split())); ct.append(len(codes))
            print(f"iasl_row[{i}] whitespace_tokens={len(l.split())} code_tokens={len(codes)} len={len(l)}")
        wsdiff = (ws[1] - ws[0]) if len(ws) == 2 else None
        print(f"iasl ws={ws} ws_diff(line2-line1)={wsdiff} code_tokens={ct} (candidates lane15 ws347/365 diff18 code341ea)")
        chk("iasl ws recheck 347/365 diff18 code341ea agree lane15", ws == [347, 365] and wsdiff == 18 and ct == [341, 341])

        # --- FUZZ Random(0xAC16): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC16)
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
