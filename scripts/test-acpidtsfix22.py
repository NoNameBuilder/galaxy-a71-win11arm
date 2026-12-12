#!/usr/bin/env python3
"""ACPIDTSFIX22 harness (permanent ACPI-CHECK lane, round 22). Stdlib only.
Reuse quoted: test-acpidtsfix21.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix21.py reserved parse quoted (lane14-20): first bracket
[0xBASE+0xSIZE) match, dec=int(token,16), hex token verbatim from match.
test-acpidtsfix21.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC22), --moorea variants, <=3 cases.
Methods stated: int checks compare int(token,16) vs lane15-20 dec values
per device; digits-only token = no [a-fA-F] letter after '0x' among the
6 tokens (3 bases+3 sizes, row order); INFO kinds = lines among
INFO-input x7 containing literal substrings dsl= / dts= / stock-dts=
(lane17 method quoted; 'dts=' also matches inside 'stock-dts=' lines,
overlap; plain-kind split by 'INFO input <kind>=' prefix also stated).
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
base-token int checks x3; size-token int checks x3; digits-only
identities x4; INFO kinds recount; fuzz. --seed flips INFO-input
expectation 7->6 -> FAIL rc1. Scratch tmp/phase-acpidtsfix22/ removed."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix22"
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
    # lane21 basis verbatim shape (test-acpidtsfix21.py run_checker)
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

        # --- surya --moorea rerun (lane21 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- reserved rows: base/size token int checks (quoted parse) ---
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        exp_bases = {"QWLN": 2538602496, "QSM": 2549088256, "VFE0": 2326790144}
        exp_sizes = {"QWLN": 1572864, "QSM": 6291456, "VFE0": 5242880}
        rows = {}
        toks = []
        bmism = smism = 0
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            m = re.search(r"\[(0x[0-9a-fA-F]+)\+(0x[0-9a-fA-F]+)\)", l)
            if not m:
                bmism += 1; smism += 1; print(f"reserved_row[{i}] dev={dev} UNPARSED: {l[:160]}"); continue
            btok, stok = m.group(1), m.group(2)
            bint, sint = int(btok, 16), int(stok, 16)
            bok = (bint == exp_bases.get(dev)); sok = (sint == exp_sizes.get(dev))
            if not bok:
                bmism += 1
            if not sok:
                smism += 1
            rows[dev] = (btok, bint, stok, sint)
            toks += [(dev, "base", btok), (dev, "size", stok)]
            print(f"intcheck_row[{i}] dev={dev} base_token={btok} int(base,16)={bint} exp_base_dec={exp_bases.get(dev)} base_match={'OK' if bok else 'MISMATCH'} size_token={stok} int(size,16)={sint} exp_size_dec={exp_sizes.get(dev)} size_match={'OK' if sok else 'MISMATCH'}: {l[:160]}")
        print(f"base-int mismatch count={bmism} (expect0 candidate) size-int mismatch count={smism} (expect0 candidate)")
        print(f"QWLN base-int={rows.get('QWLN', (None, None))[1]} (candidate 2538602496) QSM size-int={rows.get('QSM', (None, None, None, None))[3]} (candidate 6291456 from 0x600000)")
        chk("base-token int checks x3 mismatch==0 QWLN2538602496", bmism == 0 and rows.get("QWLN", (None, None))[1] == 2538602496)
        chk("size-token int checks x3 mismatch==0 QSM6291456", smism == 0 and rows.get("QSM", (None, None, None, None))[3] == 6291456)

        # --- digits-only identities (no [a-fA-F] after 0x, method stated) ---
        digs = [(d, f, t) for (d, f, t) in toks if not re.search(r"[a-fA-F]", t[2:])]
        print(f"digits_only_tokens={digs} count={len(digs)} of 6={toks}")
        first = digs[0] if digs else None
        print(f"digits-only first identity={first} (device+field+token)")
        chk("digits-only identities==4 first QWLN-base-0x97500000",
            digs == [("QWLN", "base", "0x97500000"), ("QWLN", "size", "0x180000"), ("QSM", "size", "0x600000"), ("VFE0", "size", "0x500000")])

        # --- INFO kinds recount (lane17 substring method quoted) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        kc = {s: sum(1 for l in iinput if s in l) for s in ["dsl=", "dts=", "stock-dts="]}
        plain = {"dsl": sum(1 for l in iinput if l.startswith("INFO input dsl=")),
                 "dts": sum(1 for l in iinput if l.startswith("INFO input dts=")),
                 "stock-dts": sum(1 for l in iinput if l.startswith("INFO input stock-dts="))}
        print(f"INFO kinds substring lines-containing={kc} (candidates 1/6/3-overlap lane17: {'AGREE' if kc == {'dsl=': 1, 'dts=': 6, 'stock-dts=': 3} else 'DIFFER'}) plain-kind split={plain} total={len(iinput)}")
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        chk(f"INFO-input count=={exp_iinput} (expect7)", len(iinput) == exp_iinput)
        chk("INFO kinds substring 1/6/3 agree lane17 stock-dts==3", kc == {"dsl=": 1, "dts=": 6, "stock-dts=": 3} and plain == {"dsl": 1, "dts": 3, "stock-dts": 3})

        # --- FUZZ Random(0xAC22): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC22)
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
