#!/usr/bin/env python3
"""ACPIDTSFIX8 harness (permanent ACPI-CHECK lane, round 8). Stdlib only.
Reuse quoted: test-acpidtsfix7.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix7.py path regex per line (lane6 basis quoted there):
  paths = re.findall(r"\\_[A-Za-z0-9_.\\]+", l)
test-acpidtsfix7.py addr class method quoted: value = int(addr, 16);
  is_ge = value >= 0x100000000 (4GiB = 4294967296).
test-acpidtsfix1-fuzz.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC8), --moorea variants, <=3 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
WARN lines containing 'unmatched MCFG' verbatim + addr tokens + >=4G per
line; ALL lines containing 'namepath IORT' cross-tab (PASS11+FAIL4=15,
paths per line, PASS/FAIL per path rows); remaining unmatched CSRT/FACP
verbatim + >=4G reconcile vs lane7 total2; fuzz. --seed flips MCFG4
expectation 4->3 -> FAIL rc1. Scratch tmp/phase-acpidtsfix8/ removed
every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix8"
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
    # lane7 basis verbatim shape (test-acpidtsfix7.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def ge4g(addr):
    # lane7 threshold method quoted: int value >= 0x100000000 (4GiB)
    return int(addr, 16) >= 0x100000000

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

        # --- surya --moorea rerun (lane7 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- MCFG x4 verbatim (substring method) + addr tokens + >=4G per line ---
        exp_mcfg4 = 3 if seed else 4  # --seed flips MCFG4 expectation 4->3
        # method: WARN lines containing substring 'unmatched MCFG'
        mcfg = [l for l in outlines if l.startswith("WARN ") and "unmatched MCFG" in l]
        mcfg_addrs = []
        for i, l in enumerate(mcfg):
            addrs = sorted(set(re.findall(r"0x[0-9a-fA-F]+", l)))  # distinct per line list
            mcfg_addrs += addrs
            flags = {a: ("YES" if ge4g(a) else "no") for a in addrs}
            print(f"mcfg_full[{i}] len={len(l)} addrs={addrs} ge4g={flags}: {l[:200]}")
        print(f"mcfg addrs all={mcfg_addrs}")
        chk(f"MCFG unmatched count=={exp_mcfg4} (expect4)", len(mcfg) == exp_mcfg4)
        chk("MCFG addrs 40000000/60000000/68000000/70000000 all <4G",
            mcfg_addrs == ["0x40000000", "0x60000000", "0x68000000", "0x70000000"] and not any(ge4g(a) for a in mcfg_addrs) if not seed else len(mcfg) == 3)

        # --- namepath IORT cross-tab: PASS11 + FAIL4 = 15 ---
        # method: ALL lines containing substring 'namepath IORT'
        xt = [l for l in outlines if "namepath IORT" in l]
        xt_pass = [l for l in xt if l.startswith("PASS ")]
        xt_fail = [l for l in xt if l.startswith("FAIL ")]
        rows = []  # (path, status) per line
        for i, l in enumerate(xt):
            paths = re.findall(r"\\_[A-Za-z0-9_.\\]+", l)  # lane7 regex basis quoted
            status = l.split()[0]
            for pth in paths:
                rows.append((pth, status))
            print(f"crosstab_line[{i}] status={status} paths={paths}: {l[:200]}")
        union_paths = sorted(set(p for p, s in rows))
        pass_paths = sorted(set(p for p, s in rows if s == "PASS"))
        fail_paths = sorted(set(p for p, s in rows if s == "FAIL"))
        print(f"crosstab total={len(xt)} pass={len(xt_pass)} fail={len(xt_fail)} union_distinct={len(union_paths)} pass_distinct={len(pass_paths)} fail_distinct={len(fail_paths)} overlap={sorted(set(pass_paths) & set(fail_paths))}")
        print(f"crosstab union_paths_sorted={union_paths}")
        for pth, status in sorted(rows):
            print(f"crosstab_row path={pth} status={status}")
        chk("cross-tab total==15 (PASS11+FAIL4)", len(xt) == 15 and len(xt_pass) == 11 and len(xt_fail) == 4)
        chk("cross-tab union distinct==15 disjoint PASS/FAIL", len(union_paths) == 15 and not (set(pass_paths) & set(fail_paths)))

        # --- remaining unmatched CSRT x2 + FACP x1 verbatim + >=4G flags ---
        rem = [l for l in outlines if l.startswith("WARN ") and ("unmatched CSRT" in l or "unmatched FACP" in l)]
        ge4g_carriers = []
        for i, l in enumerate(rem):
            addrs = sorted(set(re.findall(r"0x[0-9a-fA-F]+", l)))
            flags = {a: ("YES" if ge4g(a) else "no") for a in addrs}
            if any(ge4g(a) for a in addrs):
                ge4g_carriers.append(l)
            print(f"remaining_unmatched_full[{i}] len={len(l)} addrs={addrs} ge4g={flags}: {l[:200]}")
        wun = [l for l in outlines if l.startswith("WARN moorea-unmatched")]
        ge4g_all = [l for l in wun if any(ge4g(a) for a in re.findall(r"0x[0-9a-fA-F]+", l))]
        print(f"remaining count={len(rem)} ge4g_lines_among_remaining={len(ge4g_carriers)} ge4g_lines_all_unmatched={len(ge4g_all)} carriers={[l[:80] for l in ge4g_carriers]}")
        chk("remaining unmatched count==3 (CSRT2+FACP1)", len(rem) == 3)
        chk(">=4G reconcile total2 lines, both CSRT carriers, MCFG none",
            len(ge4g_all) == 2 and len(ge4g_carriers) == 2 and all("unmatched CSRT" in l for l in ge4g_carriers))

        # --- FUZZ Random(0xAC8): --moorea variants <=3, <=10s/case ---
        print(f"fuzz baseline = task2 MCFG4 count verbatim {len(mcfg)} expected {exp_mcfg4} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline MCFG4 count verbatim", len(mcfg) == exp_mcfg4)
        rng = random.Random(0xAC8)
        draws = [rng.randint(1000, 9999) for _ in range(2)]
        print(f"fuzz rng draws={draws}")
        emptydir = SCRATCH / f"empty-moorea-{draws[0]}"; emptydir.mkdir(parents=True)
        fcases = [
            ("moorea-decompiled-as-moorea", ["--moorea", str(MOOREA / "Decompiled"), str(SURYA_DSL)]),
            ("moorea-empty-scratch-dir", ["--moorea", str(emptydir), str(SURYA_DSL)]),
        ]
        chk("fuzz case count 2 (<=3)", len(fcases) == 2)
        t0 = time.monotonic(); tally = {}
        for name, args in fcases:
            ts = time.monotonic()
            try:
                rr = subprocess.run(["nice", "-n", "10", "timeout", "10", "python3", str(patched_checker), *args],
                                    cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=12)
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
            if name == "moorea-decompiled-as-moorea":
                chk("fuzz decompiled-as-moorea == lane7 known (70,105,98)", summ == (70, 105, 98))
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=2 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
