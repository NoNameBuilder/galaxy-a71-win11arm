#!/usr/bin/env python3
"""ACPIDTSFIX26 harness (permanent ACPI-CHECK lane, round 26). Stdlib only.
Reuse quoted: test-acpidtsfix25.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix25.py stdout method quoted (lane23-25): captured
splitlines, 1-based indices; substring counts via str.count;
devices_top count = quoted names '...' inside devices_top=[...] span.
test-acpidtsfix25.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC26), --moorea variants, <=3 cases.
Methods stated: mem32=/irqs= values via regex mem32=([0-9]+) /
irqs=([0-9]+) on line17; range-token = first bracket [0x...+0x...) match.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
line23 FULL + QWLN count/range; line35 FULL + VFE0/pil_ counts; line298
FULL + ABSENT/_SB.NPU0; line17 recount mem32/irqs/names; fuzz. --seed
flips INFO-input expectation 7->6 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix26/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix26"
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
    # lane25 basis verbatim shape (test-acpidtsfix25.py run_checker)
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

        # --- surya --moorea rerun (lane25 argv); stdout splitlines 1-based ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()
        print(f"stdout total lines={len(outlines)} (1-based indexing lane23-25 quoted)")

        # --- line23 FULL + QWLN count + range-token ---
        l23 = outlines[22] if len(outlines) >= 23 else ""
        rm = re.search(r"\[(0x[0-9a-fA-F]+\+0x[0-9a-fA-F]+)\)", l23)
        rng = ("[" + rm.group(0)[1:]) if rm else None  # full bracket incl '['
        rng = rm.group(0) if rm else None
        print(f"line23_full len={len(l23)} QWLN_count={l23.count('QWLN')} range_token={rng}: {l23}")
        chk("line23 QWLN==1 range [0x97500000+0x180000)", l23.count("QWLN") == 1 and rng == "[0x97500000+0x180000)")

        # --- line35 FULL + VFE0/pil_ counts ---
        l35 = outlines[34] if len(outlines) >= 35 else ""
        print(f"line35_full len={len(l35)} VFE0_count={l35.count('VFE0')} pil_count={l35.count('pil_')}: {l35}")
        chk("line35 VFE0==1 pil_==0", l35.count("VFE0") == 1 and l35.count("pil_") == 0)

        # --- line298 FULL + ABSENT/_SB.NPU0 ---
        l298 = outlines[297] if len(outlines) >= 298 else ""
        has = "\\_SB.NPU0" in l298
        print(f"line298_full len={len(l298)} ABSENT_count={l298.count('ABSENT')} has_backslash_SB_NPU0={has}: {l298}")
        chk("line298 ABSENT==1 \\_SB.NPU0 present", l298.count("ABSENT") == 1 and has)

        # --- line17 recount: mem32 / irqs / devices_top names ---
        l17 = outlines[16] if len(outlines) >= 17 else ""
        mm = re.search(r"mem32=([0-9]+)", l17); im = re.search(r"irqs=([0-9]+)", l17)
        m = re.search(r"devices_top=\[(.*)\] mem32=", l17)
        names = re.findall(r"'([^']+)'", m.group(1)) if m else []
        print(f"line17_recount mem32={mm.group(1) if mm else None} irqs={im.group(1) if im else None} devices_top_quoted_names={len(names)} (candidate 93 lane25) full_len={len(l17)}")
        chk("line17 mem32==70 irqs==160 names==93", mm and im and (mm.group(1), im.group(1), len(names)) == ("70", "160", 93))

        # --- FUZZ Random(0xAC26): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        iinput = [l for l in outlines if l.startswith("INFO input ")]
        exp_iinput = 6 if seed else 7  # --seed flips INFO-input expectation 7->6
        print(f"fuzz baseline = INFO-input count verbatim {len(iinput)} expected {exp_iinput} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline INFO-input7 verbatim", len(iinput) == exp_iinput)
        rngr = random.Random(0xAC26)
        draws = [rngr.randint(1000, 9999) for _ in range(2)]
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
