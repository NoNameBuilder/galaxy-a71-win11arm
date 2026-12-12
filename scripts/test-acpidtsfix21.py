#!/usr/bin/env python3
"""ACPIDTSFIX21 harness (permanent ACPI-CHECK lane, round 21). Stdlib only.
Reuse quoted: test-acpidtsfix20.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix20.py reserved parse quoted (lane14-19): first bracket
[0xBASE+0xSIZE) match, dec=int(token,16), hex token verbatim from match;
end = base_dec + size_dec; end_hex via '0x%x' % end_dec.
test-acpidtsfix20.py hex-case method quoted: lowercase-a-f token = any
char in abcdef among the 6 tokens (3 bases+3 sizes, row order).
test-acpidtsfix20.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC21), --moorea variants, <=3 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
VFE0 size-token + QSM base-token rechecks; lowercase identities x2;
end-dec reconciles vs lane17; int(end-hex,16) checks; fuzz. --seed flips
INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix21/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix21"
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
    # lane20 basis verbatim shape (test-acpidtsfix20.py run_checker)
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

        # --- surya --moorea rerun (lane20 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- reserved rows: tokens, end-dec, end-hex (quoted parse lane14-20) ---
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        lane17_ends = {"QWLN": 2540175360, "QSM": 2555379712, "VFE0": 2332033024}
        rows = {}  # dev -> dict
        toks = []  # (dev, field, token) x6 row order base,size
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            m = re.search(r"\[(0x[0-9a-fA-F]+)\+(0x[0-9a-fA-F]+)\)", l)
            if not m:
                print(f"reserved_row[{i}] dev={dev} UNPARSED: {l[:160]}"); continue
            btok, stok = m.group(1), m.group(2)
            bdec, sdec = int(btok, 16), int(stok, 16)
            end = bdec + sdec
            eh = "0x%x" % end
            rows[dev] = {"btok": btok, "stok": stok, "bdec": bdec, "sdec": sdec, "end": end, "eh": eh}
            toks += [(dev, "base", btok), (dev, "size", stok)]
            print(f"reserved_row[{i}] dev={dev} base_token={btok} size_token={stok} base_dec={bdec} size_dec={sdec} end_dec={end} end_hex={eh}: {l[:200]}")
        vfe = rows.get("VFE0"); qsm = rows.get("QSM")
        print(f"VFE0 size-token verbatim={vfe['stok'] if vfe else None} (candidate 0x500000 from size_dec 5242880: {'AGREE' if vfe and vfe['stok'] == '0x500000' and vfe['sdec'] == 5242880 else 'DIFFER'})")
        print(f"QSM base-token verbatim={qsm['btok'] if qsm else None} (candidate 0x97f00000 lane19: {'AGREE verbatim incl lowercase f' if qsm and qsm['btok'] == '0x97f00000' else 'DIFFER'} dec={qsm['bdec'] if qsm else None})")
        chk("VFE0 size-token verbatim 0x500000", vfe is not None and vfe["stok"] == "0x500000")
        chk("QSM base-token recheck 0x97f00000 lowercase-f dec2549088256", qsm is not None and qsm["btok"] == "0x97f00000" and qsm["bdec"] == 2549088256)

        # --- lowercase-a-f identities among 6 tokens (lane20 method quoted) ---
        lowers = [(d, f, t) for (d, f, t) in toks if any(c in "abcdef" for c in t)]
        print(f"lowercase_a-f_tokens={lowers} count={len(lowers)} of 6 tokens={[(d, f, t) for d, f, t in toks]}")
        chk("lowercase identities==2 QSM-base 0x97f00000 + VFE0-base 0x8ab00000",
            lowers == [("QSM", "base", "0x97f00000"), ("VFE0", "base", "0x8ab00000")])

        # --- end-dec reconciles vs lane17 + int(end-hex,16) checks ---
        mism = 0; hexmism = 0
        for dev in ["QWLN", "QSM", "VFE0"]:
            row = rows.get(dev)
            if not row:
                mism += 1; hexmism += 1; print(f"end_row dev={dev} MISSING"); continue
            d_end = row["end"] - lane17_ends[dev]
            ih = int(row["eh"], 16)
            eq = (ih == row["end"])
            if d_end != 0:
                mism += 1
            if not eq:
                hexmism += 1
            print(f"end_reconcile dev={dev} end_dec={row['end']} lane17={lane17_ends[dev]} diff={d_end} end_hex={row['eh']} int(end_hex,16)={ih} equals_end_dec={'YES' if eq else 'NO'}")
        print(f"end-dec mismatch-vs-lane17 count={mism} (expect0 candidate) int-hex mismatch count={hexmism}")
        chk("end-dec reconciles vs lane17 mismatch==0 (VFE0 2332033024 candidate agree)", mism == 0 and vfe is not None and vfe["end"] == 2332033024)
        chk("int(end-hex,16)==end-dec x3 hex mismatch==0 (VFE0 int==2332033024)", hexmism == 0 and vfe is not None and int(vfe["eh"], 16) == 2332033024 == vfe["end"])

        # --- FUZZ Random(0xAC21): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC21)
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
