#!/usr/bin/env python3
"""ACPIDTSFIX25 harness (permanent ACPI-CHECK lane, round 25). Stdlib only.
Reuse quoted: test-acpidtsfix24.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix24.py stdout method quoted (lane23/24): captured
splitlines, 1-based indices; IORT FAIL hits = 'FAIL'+device CS same line.
test-acpidtsfix24.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC25), --moorea variants, <=3 cases.
Methods stated: device label = 3rd whitespace token; substring counts
via str.count; first-token = split()[0]; devices_top list-length =
count of quoted names '...' inside devices_top=[...] span (regex).
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
reserved-ok lines23/25/35 FULL; line22 range+overlaps count; IORT FAIL
heads 298/300/304/305; line17 tail + devices_top count; fuzz. --seed
flips INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix25/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix25"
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
    # lane24 basis verbatim shape (test-acpidtsfix24.py run_checker)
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

        # --- surya --moorea rerun (lane24 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (1-based indexing lane23/24 quoted)")

        # --- reserved-ok lines 23/25/35 FULL verbatim ---
        exp_res = {23: "QWLN", 25: "QSM", 35: "VFE0"}
        for n in [23, 25, 35]:
            l = outlines[n - 1] if len(outlines) >= n else ""
            dev = l.split()[2] if len(l.split()) > 2 else "?"
            print(f"reserved_ok_line#{n} dev={dev} len={len(l)} FULL: {l}")
        res_all = [l for l in outlines if "PASS reserved-ok" in l]
        print(f"reserved-ok count={len(res_all)} (candidates 23QWLN/25QSM/35VFE0 lane24) devices={[l.split()[2] for l in res_all if len(l.split()) > 2]}")
        chk("reserved-ok lines23/25/35 devices QWLN/QSM/VFE0 count3",
            len(res_all) == 3 and all(outlines[n - 1].split()[2] == exp_res[n] for n in exp_res))

        # --- line22 FULL + range-token + overlaps count ---
        l22 = outlines[21] if len(outlines) >= 22 else ""
        print(f"line22_full len={len(l22)} overlaps_count={l22.count('overlaps')}: {l22}")
        has_range = "[0x18800000+0x800000)" in l22
        print(f"line22 range-token [0x18800000+0x800000) present={has_range}")
        chk("line22 range-token present overlaps==1", has_range and l22.count("overlaps") == 1)

        # --- IORT FAIL heads lines 298/300/304/305 (lane23/24 quoted numbers re-derived) ---
        for n, dev_exp in [(298, "NPU0"), (300, "QUP"), (304, "USB0"), (305, "USBA")]:
            l = outlines[n - 1] if len(outlines) >= n else ""
            ft = l.split()[0] if l.split() else None
            print(f"iort_head line#{n} expected_dev={dev_exp} first_token={ft} head80={l[:80]}")
        l298 = outlines[297] if len(outlines) >= 298 else ""
        print(f"line298 first-token={l298.split()[0] if l298.split() else None} (candidate FAIL)")
        chk("IORT heads first-token==FAIL all4 line298 NPU0",
            all(outlines[n - 1].split()[0] == "FAIL" for n in [298, 300, 304, 305]) and "\\_SB.NPU0" in l298)

        # --- line17 FULL + tail + devices_top quoted-names count ---
        l17 = outlines[16] if len(outlines) >= 17 else ""
        print(f"line17_full len={len(l17)} first_token={l17.split()[0] if l17.split() else None}: {l17}")
        m = re.search(r"devices_top=\[(.*)\] mem32=", l17)
        names = re.findall(r"'([^']+)'", m.group(1)) if m else []
        print(f"line17 tail_last40={l17[-40:]} devices_top_quoted_names={len(names)} first_token_INFO_candidate={'AGREE INFO' if l17.split()[:1] == ['INFO'] else 'DIFFER'}")
        chk("line17 first-token INFO devices_top quoted-names==93", l17.split()[:1] == ["INFO"] and len(names) == 93)

        # --- FUZZ Random(0xAC25): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rng = random.Random(0xAC25)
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
