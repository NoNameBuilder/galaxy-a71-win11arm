#!/usr/bin/env python3
"""ACPIDTSFIX20 harness (permanent ACPI-CHECK lane, round 20). Stdlib only.
Reuse quoted: test-acpidtsfix19.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix19.py reserved parse quoted (lane14-18): first bracket
[0xBASE+0xSIZE) match, dec=int(token,16), hex token verbatim from match.
Basename method quoted (lane17-19): substring after last '/'.
test-acpidtsfix19.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC20), --moorea variants, <=3 cases.
Methods stated: computed end-hex via format '0x%x' % end_dec; hex-case
census per token (6 tokens = 3 bases+3 sizes): lowercase-a-f token =
any char in abcdef, uppercase-A-F token = any char in ABCDEF,
digits-only token = all chars after '0x' in 0-9.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
reserved hex tokens verbatim; computed end-hexes; INFO#1/#7 rechecks;
hex-case census; fuzz. --seed flips INFO-input expectation 7->6 -> FAIL
rc1. Scratch tmp/phase-acpidtsfix20/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix20"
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
    # lane19 basis verbatim shape (test-acpidtsfix19.py run_checker)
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

        # --- surya --moorea rerun (lane19 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- reserved hex tokens verbatim + computed end-hexes (quoted parse) ---
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        toks = []  # 6 tokens in row order base,size per device
        endhex = {}
        rows = {}
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            m = re.search(r"\[(0x[0-9a-fA-F]+)\+(0x[0-9a-fA-F]+)\)", l)
            if not m:
                print(f"reserved_row[{i}] dev={dev} UNPARSED: {l[:160]}"); continue
            btok, stok = m.group(1), m.group(2)
            bdec, sdec = int(btok, 16), int(stok, 16)
            end = bdec + sdec
            eh = "0x%x" % end  # format stated: 0x%x
            toks += [btok, stok]; endhex[dev] = eh; rows[dev] = (btok, stok, bdec, sdec, end, eh)
            print(f"reserved_hex_row[{i}] dev={dev} base_token={btok} size_token={stok} base_dec={bdec} size_dec={sdec} end_dec={end} end_hex(0x%x)={eh}: {l[:200]}")
        print(f"hex tokens6={toks}")
        print(f"computed end-hexes={endhex} (QWLN candidate 0x97680000 from 2540175360)")
        chk("QWLN base token verbatim 0x97500000 size 0x180000", rows.get("QWLN", (None, None))[:2] == ("0x97500000", "0x180000"))
        chk("QSM size token verbatim 0x600000, VFE0 size 0x500000", rows.get("QSM", (None, None))[1] == "0x600000" and rows.get("VFE0", (None, None))[1] == "0x500000")
        chk("end-hexes QWLN0x97680000 QSM0x98500000 VFE00x8b000000", endhex == {"QWLN": "0x97680000", "QSM": "0x98500000", "VFE0": "0x8b000000"})

        # --- hex-case census (per-token char scan method stated) ---
        n_lower = sum(1 for t in toks if any(c in "abcdef" for c in t))
        n_upper = sum(1 for t in toks if any(c in "ABCDEF" for c in t))
        n_digits = sum(1 for t in toks if all(c in "0123456789" for c in t[2:]))
        print(f"hex_case_census tokens6={toks} lowercase_a-f_tokens={n_lower} uppercase_A-F_tokens={n_upper} digits_only_tokens={n_digits} sum={n_lower + n_upper + n_digits}")
        chk("hex-case counts lower2 upper0 digits4 sum6", (n_lower, n_upper, n_digits) == (2, 0, 4) and n_lower + n_upper + n_digits == 6)

        # --- INFO #1/#7 rechecks (lane17 tokens, re-derived) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        b1 = iinput[0].rsplit("/", 1)[-1] if iinput else None
        b7 = iinput[6].rsplit("/", 1)[-1] if len(iinput) >= 7 else None
        if iinput:
            print(f"info1_full len={len(iinput[0])}: {iinput[0][:200]}")
            print(f"info1_head80={iinput[0][:80]}")
        print(f"INFO recheck #1 basename={b1} vs lane17 DSDT.dsl: {'AGREE' if b1 == 'DSDT.dsl' else 'DIFFER'}; #7 basename={b7} vs lane17 sdmmagpie-camera.dtsi: {'AGREE' if b7 == 'sdmmagpie-camera.dtsi' else 'DIFFER'}")
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        chk(f"INFO-input count=={exp_iinput} (expect7)", len(iinput) == exp_iinput)
        chk("INFO #1 DSDT.dsl #7 sdmmagpie-camera.dtsi agree lane17 (no drift)", b1 == "DSDT.dsl" and b7 == "sdmmagpie-camera.dtsi")

        # --- FUZZ Random(0xAC20): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC20)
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
