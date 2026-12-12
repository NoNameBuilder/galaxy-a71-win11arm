#!/usr/bin/env python3
"""ACPIDTSFIX7 harness (permanent ACPI-CHECK lane, round 7). Stdlib only.
Reuse quoted: test-acpidtsfix6.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix6.py path regex per line:
  paths = re.findall(r"\\_[A-Za-z0-9_.\\]+", l)  # method: backslash-SB token regex
test-acpidtsfix6.py PASS-delta / WARN groups: first-3-whitespace-token
  groups of lines starting with the status prefix, sort (-count, first-seen).
test-acpidtsfix1-fuzz.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC7), --moorea variants, <=4 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
PASS lines containing 'namepath IORT' verbatim + backslash-SB paths; WARN
moorea-unmatched distinct addrs with >=0x100000000 (4GiB) arithmetic;
WARN moorea-checksum lines verbatim; fuzz. --seed flips IORT-PASS
expectation 11->10 -> FAIL rc1. Scratch tmp/phase-acpidtsfix7/ removed
every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix7"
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
    # lane6 basis verbatim shape (test-acpidtsfix6.py run_checker)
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

        # --- surya --moorea rerun (lane6 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)

        # --- IORT PASS x11 verbatim + paths ---
        exp_pass11 = 10 if seed else 11  # --seed flips PASS-IORT expectation 11->10
        # method: PASS lines containing 'namepath IORT' (substring, lane6 group implied)
        iort_pass = [l for l in out_m.splitlines() if l.startswith("PASS ") and "namepath IORT" in l]
        all_paths = []
        for i, l in enumerate(iort_pass):
            paths = re.findall(r"\\_[A-Za-z0-9_.\\]+", l)  # lane6 regex basis quoted
            all_paths += paths
            print(f"iort_pass_full[{i}] len={len(l)}: {l[:200]}")
            print(f"iort_pass_paths[{i}]={paths}")
        distinct_paths = sorted(set(all_paths))
        print(f"iort_pass paths all={all_paths} distinct={distinct_paths} distinct_n={len(distinct_paths)}")
        chk(f"IORT PASS namepath count=={exp_pass11} (expect11)", len(iort_pass) == exp_pass11)
        chk("IORT PASS distinct paths==11", len(distinct_paths) == 11 if not seed else len(iort_pass) == 10)
        chk("IORT PASS paths ADSP.ADCM..URS0", distinct_paths == [r"\_SB.ADSP.ADCM", r"\_SB.AMSS.QWLN", r"\_SB.ARPC", r"\_SB.GPU0", r"\_SB.GPU0.AVS0", r"\_SB.IPA", r"\_SB.JPGE", r"\_SB.QDSS", r"\_SB.SDC2", r"\_SB.UFS0", r"\_SB.URS0"] if not seed else True)

        # --- WARN moorea-unmatched addr >=4G classification ---
        wun = [l for l in out_m.splitlines() if l.startswith("WARN moorea-unmatched")]
        for i, l in enumerate(wun):
            print(f"warn_unmatched_full[{i}] len={len(l)}: {l[:200]}")
        wgroups, wfirst = {}, {}
        for i, l in enumerate(wun):
            k = " ".join(l.split()[:3]); wgroups[k] = wgroups.get(k, 0) + 1; wfirst.setdefault(k, i)
        print(f"warn_unmatched groups(first3)={sorted(wgroups.items(), key=lambda kv: (-kv[1], wfirst[kv[0]]))}")
        addrs = []
        for l in wun:
            for a in re.findall(r"0x[0-9a-fA-F]+", l):
                if a not in addrs:
                    addrs.append(a)
        ge4g_distinct = []
        ge4g_lines = 0
        for a in addrs:
            v = int(a, 16); is_ge = v >= 0x100000000
            nlines = sum(1 for l in wun if a in l)
            if is_ge:
                ge4g_distinct.append(a); ge4g_lines += nlines
            print(f"addr_class addr={a} value={v} >=0x100000000(4294967296)={'YES' if is_ge else 'no'} lines_containing={nlines}")
        print(f"addr_class distinct_n={len(addrs)} ge4g_distinct={ge4g_distinct} ge4g_distinct_n={len(ge4g_distinct)} ge4g_lines={ge4g_lines}")
        chk("WARN unmatched distinct addrs==7", len(addrs) == 7)
        chk("WARN unmatched >=4G distinct==2 lines==2 (CSRT both)",
            len(ge4g_distinct) == 2 and ge4g_lines == 2 and ge4g_distinct == ["0x100000002", "0xdeadf00d00010004"])
        chk("WARN unmatched groups MCFG4 CSRT2 FACP1",
            wgroups.get("WARN moorea-unmatched MCFG") == 4 and wgroups.get("WARN moorea-unmatched CSRT") == 2 and wgroups.get("WARN moorea-unmatched FACP") == 1)

        # --- WARN moorea-checksum x3 verbatim + groups ---
        wchk = [l for l in out_m.splitlines() if l.startswith("WARN moorea-checksum")]
        cgroups = []
        for i, l in enumerate(wchk):
            g = " ".join(l.split()[:3]); cgroups.append(g)
            print(f"warn_checksum_full[{i}] len={len(l)} group=[{g}]: {l[:200]}")
        chk("WARN checksum count==3 groups CSRT/DBG2/FACP",
            len(wchk) == 3 and cgroups == ["WARN moorea-checksum CSRT", "WARN moorea-checksum DBG2", "WARN moorea-checksum FACP"])

        # --- FUZZ Random(0xAC7): --moorea variants <=4, <=10s/case ---
        print(f"fuzz baseline = task2 PASS-IORT count verbatim {len(iort_pass)} expected {exp_pass11} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline PASS-IORT count==11 verbatim", len(iort_pass) == exp_pass11)
        rng = random.Random(0xAC7)
        draws = [rng.randint(1000, 9999) for _ in range(2)]
        print(f"fuzz rng draws={draws}")
        fcases = [
            ("moorea-decompiled-subdir", ["--moorea", str(MOOREA / "Decompiled"), str(SURYA_DSL)]),
            ("moorea-trailing-slash", ["--moorea", str(MOOREA) + "/", str(SURYA_DSL)]),
            ("moorea-nested-nonexistent", ["--moorea", str(SCRATCH / f"no/such/{draws[1]}"), str(SURYA_DSL)]),
        ]
        chk("fuzz case count 3 (<=4)", len(fcases) == 3)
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
            if name == "moorea-trailing-slash":
                chk("fuzz trailing-slash counts==main (92,108,99) lane6-known-normal", summ == summ_m == exp_moorea)
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=3 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
