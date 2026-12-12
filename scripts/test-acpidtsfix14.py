#!/usr/bin/env python3
"""ACPIDTSFIX14 harness (permanent ACPI-CHECK lane, round 14). Stdlib only.
Reuse quoted: test-acpidtsfix13.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix13.py iasl codes method quoted: quoted-string tokens
inside the bracketed (codes [...]) span via regex on that span.
test-acpidtsfix13.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC14), --moorea variants, <=3 cases.
Methods stated: INFO-input = lines startswith 'INFO input '; reserved
size = first bracket [0xBASE+0xSIZE) match, size-dec = int(SIZE,16);
pdc device = 3rd whitespace token, SPI numbers via SPI([0-9]+).
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
INFO-input census; iasl distinct split/intersection/union; reserved-ok
sizes; pdc-irq rows; fuzz. --seed flips INFO-count expectation 13->12
-> FAIL rc1. Scratch tmp/phase-acpidtsfix14/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix14"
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
    # lane13 basis verbatim shape (test-acpidtsfix13.py run_checker)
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

        # --- surya --moorea rerun (lane13 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        info_all = [l for l in outlines if l.startswith("INFO ")]
        exp_info = 12 if seed else 13  # --seed flips INFO-count expectation 13->12

        # --- INFO-input census (prefix method stated) ---
        # method: lines starting 'INFO input '
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        for i, l in enumerate(iinput, 1):
            print(f"info_input_full[{i}] len={len(l)}: {l}")
        lane12_first = "INFO input dsl=/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl"
        recheck = bool(iinput) and iinput[0] == lane12_first
        print(f"info_input count={len(iinput)} (expect>=3 candidate; actual plainly) #1 recheck vs lane12 surya-dsl text: {'YES agree verbatim' if recheck else 'NO differ'}")
        chk("INFO-input count==7", len(iinput) == 7)
        chk("INFO-input #1 recheck lane12 surya-dsl verbatim", recheck)

        # --- iasl distinct split / intersection / union (lane13 parse quoted) ---
        iasl = [l for l in outlines if l.startswith("FAIL iasl")]
        sets = []
        for i, l in enumerate(iasl):
            bm = re.search(r"\(codes \[(.*)\]\)", l)  # lane13 bracketed span method
            codes = re.findall(r"'([^']+)'", bm.group(1)) if bm else []
            distinct = sorted(set(codes), key=lambda x: int(x) if x.isdigit() else 0)
            sets.append(set(distinct))
            print(f"iasl_distinct[{i}] tokens={len(codes)} distinct_n={len(distinct)} distinct={distinct}")
        inter = sorted(sets[0] & sets[1], key=int) if len(sets) == 2 else []
        union = sorted(set().union(*sets), key=int) if sets else []
        lane13_union = ["2011", "2089", "2095", "2120", "2146", "2173", "2184", "3079", "3101", "3107", "3115", "3134", "3141", "6033", "6084", "6088", "6105"]
        print(f"iasl intersection n={len(inter)} codes={inter}")
        print(f"iasl union n={len(union)} codes={union} vs lane13 list: {'AGREE identical' if union == lane13_union else 'DIFFER'}")
        chk("iasl lines==2 distinct each==17", len(iasl) == 2 and len(sets) == 2 and all(len(s) == 17 for s in sets))
        chk("iasl intersection==17 identical sets, union17 agrees lane13", inter == lane13_union and union == lane13_union)

        # --- reserved-ok sizes (first bracket method stated) ---
        # method: first [0xBASE+0xSIZE) bracket; size-dec = int(SIZE,16)
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        res_devs, res_sizes = [], []
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            m = re.search(r"\[(0x[0-9a-fA-F]+)\+(0x[0-9a-fA-F]+)\)", l)
            sizedec = int(m.group(2), 16) if m else None
            res_devs.append(dev); res_sizes.append(sizedec)
            print(f"reserved_row[{i}] dev={dev} base={m.group(1) if m else None} sizehex={m.group(2) if m else None} sizedec={sizedec}: {l[:200]}")
        largest = None
        if res_devs and res_sizes and None not in res_sizes:
            j = res_sizes.index(max(res_sizes)); largest = (res_devs[j], res_sizes[j])
        print(f"reserved devices={res_devs} sizes_dec={res_sizes} largest={largest}")
        chk("reserved devices recheck QWLN/QSM/VFE0", res_devs == ["QWLN", "QSM", "VFE0"])
        chk("reserved sizes_dec==1572864/6291456/5242880 largest QSM6291456", res_sizes == [1572864, 6291456, 5242880] and largest == ("QSM", 6291456))

        # --- pdc-irq x3 (3rd token + SPI regex methods stated) ---
        pdc = [l for l in outlines if l.startswith("PASS pdc-irq")]
        pdc_devs, pdc_spis = [], []
        for i, l in enumerate(pdc):
            dev = l.split()[2] if len(l.split()) > 2 else None
            spis = re.findall(r"SPI([0-9]+)", l)
            pdc_devs.append(dev); pdc_spis.append(spis[0] if spis else None)
            print(f"pdc_row[{i}] dev3={dev} SPI={spis}: {l[:200]}")
        print(f"pdc devices={pdc_devs} SPI_numbers={pdc_spis}")
        chk("pdc count==3 devices USB0x3 SPI 486/488/489", len(pdc) == 3 and pdc_devs == ["USB0"] * 3 and pdc_spis == ["486", "488", "489"])
        if len(pdc) >= 2:
            print(f"pdc_row2 brief: dev={pdc_devs[1]} SPI={pdc_spis[1]}")

        # --- FUZZ Random(0xAC14): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = INFO-count verbatim {len(info_all)} (lane13) expected {exp_info} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-count13 verbatim", len(info_all) == exp_info)
        rng = random.Random(0xAC14)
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
