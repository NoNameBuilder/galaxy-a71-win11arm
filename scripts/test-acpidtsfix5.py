#!/usr/bin/env python3
"""ACPIDTSFIX5 harness (permanent ACPI-CHECK lane, round 5). Stdlib only.
Reuse quoted: test-acpidtsfix4.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix4.py grouping(out, prefix, label, topn): lines starting with
  prefix, group = first 3 whitespace tokens, sort (-count, first-seen),
  example verbatim <=160 chars, reconciliation vs SUMMARY status count.
test-acpidtsfix1-fuzz.py fuzz basis: scratch copies, subprocess timeout
  10s/case, rc in {0,1}, SUMMARY ints parseable, traceback = FINDING.
  Here Random(0xAC5), --moorea variants, <=4 cases.
Sections: live/patched sha (patch fuzz0 scratch); Moorea dir listing
counts (read-only); BOTH surya configs (no-moorea 70/104/90 +
--moorea <path> 92/108/99) FAIL grouping top8 each; group-name delta;
WARN moorea* full lines; fuzz. --seed flips moorea-run warn 99->98 ->
FAIL rc1. Scratch tmp/phase-acpidtsfix5/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix5"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
SURYA_DSL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
SURYA_DIR = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya")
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
    # lane4 basis verbatim shape (test-acpidtsfix4.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def grouping(out, prefix, label, topn):
    # lane4/lane2 method: first-3-token groups, sort (-count, first-seen)
    sel = [l for l in out.splitlines() if l.startswith(prefix)]
    unparsed = [l for l in sel if len(l.split()) < 3]
    groups, ex, first = {}, {}, {}
    for i, l in enumerate(sel):
        k = " ".join(l.split()[:3])
        groups[k] = groups.get(k, 0) + 1; ex.setdefault(k, l); first.setdefault(k, i)
    order = sorted(groups, key=lambda k: (-groups[k], first[k]))
    print(f"grouping {label}: prefix={prefix!r} total={len(sel)} groups={len(groups)} unparsed_lt3tok={len(unparsed)}")
    for rank, k in enumerate(order[:topn], 1):
        print(f"grouping {label} top{rank}: count={groups[k]} group=[{k}] ex160={ex[k][:160]}")
    print(f"grouping {label}: top{topn}_sum={sum(groups[k] for k in order[:topn])} remainder_lines={len(sel)-sum(groups[k] for k in order[:topn])}")
    return sel, groups, ex, order

def run(seed=False):
    global fails
    fails = []
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    work = SCRATCH / "work"; cap = SCRATCH / "capture"
    (work / "scripts").mkdir(parents=True); cap.mkdir(parents=True)
    try:
        b = LIVE.read_bytes()
        chk("live checker sha/size", sha(LIVE) == LIVE_SHA and len(b) == 63925)
        # Moorea read-only listing counts (top-level *.dsl/*.asl as stated)
        top_dsl = sorted(p.name for p in MOOREA.glob("*.dsl")) if MOOREA.is_dir() else []
        top_asl = sorted(p.name for p in MOOREA.glob("*.asl")) if MOOREA.is_dir() else []
        dec_dsl = sorted(p.name for p in (MOOREA / "Decompiled").glob("*.dsl")) if (MOOREA / "Decompiled").is_dir() else []
        top_aml = len(list(MOOREA.glob("*.aml"))) if MOOREA.is_dir() else 0
        print(f"moorea exists={MOOREA.is_dir()} top_dsl={len(top_dsl)}{top_dsl} top_asl={len(top_asl)}{top_asl} decompiled_dsl={len(dec_dsl)}{dec_dsl} top_aml={top_aml}")
        chk("moorea listing counts top_dsl0 top_asl1 dec_dsl9 aml10",
            MOOREA.is_dir() and len(top_dsl) == 0 and len(top_asl) == 1 and len(dec_dsl) == 9 and top_aml == 10)

        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        patched_checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        print(r.stdout.strip())
        chk("patch fuzz0 rc0 + patched sha vs token", r.returncode == 0 and sha(patched_checker) == PATCHED_SHA)

        # --- BOTH surya configs ---
        exp_moorea = (92, 108, 98) if seed else (92, 108, 99)  # --seed flips warn 99->98
        rc_b, summ_b, out_b, err_b = run_checker(patched_checker, SURYA_DSL, timeout_s=60)
        (cap / "surya-baseline.stdout.txt").write_text(out_b)
        print(f"surya-no-moorea: rc={rc_b} SUMMARY {summ_b} (expect (70, 104, 90))")
        chk("no-moorea rc1 (70,104,90) no-drift", rc_b == 1 and summ_b == (70, 104, 90))
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect (92, 108, 99))")
        chk("moorea rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)

        # --- FAIL grouping top8 both + reconciliation ---
        bsel, bgroups, bex, border = grouping(out_b, "FAIL ", "surya-baseline-FAIL", 8)
        chk("baseline FAIL reconciliation lines==SUMMARY fail==104", len(bsel) == summ_b[1] == 104)
        msel, mgroups, mex, morder = grouping(out_m, "FAIL ", "surya-moorea-FAIL", 8)
        chk("moorea FAIL reconciliation lines==SUMMARY fail==108", len(msel) == summ_m[1] == 108)

        # --- group-name delta (names quoted <=15 total: only-* full, both sample5) ---
        only_m = sorted(set(mgroups) - set(bgroups)); only_b = sorted(set(bgroups) - set(mgroups)); both = sorted(set(mgroups) & set(bgroups))
        print(f"group-delta: only_moorea={len(only_m)}{only_m} only_baseline={len(only_b)}{only_b} both={len(both)} both_sample5={both[:5]}")
        print(f"group-delta MMU0: baseline={bgroups.get('FAIL irq-trigger _SB.MMU0')} moorea={mgroups.get('FAIL irq-trigger _SB.MMU0')}")
        chk("delta only-moorea=[FAIL moorea-namepath IORT]x4 only-baseline=0 both=33",
            only_m == ["FAIL moorea-namepath IORT"] and mgroups.get("FAIL moorea-namepath IORT") == 4
            and only_b == [] and len(both) == 33)
        chk("MMU0 count 58 both runs", bgroups.get("FAIL irq-trigger _SB.MMU0") == 58 and mgroups.get("FAIL irq-trigger _SB.MMU0") == 58)
        for l in out_m.splitlines():
            if l.startswith("FAIL moorea-namepath IORT"):
                print(f"moorea-namepath FAIL full: {l[:160]}")

        # --- WARN moorea* full lines (<=10 verbatim) + their groups ---
        wm = [l for l in out_m.splitlines() if l.startswith("WARN moorea")]
        for i, l in enumerate(wm):
            print(f"warn_moorea_full[{i}] len={len(l)}: {l[:200]}")
        wgroups = {}
        for l in wm:
            k = " ".join(l.split()[:3]); wgroups[k] = wgroups.get(k, 0) + 1
        print(f"warn_moorea groups(first3)={sorted(wgroups.items(), key=lambda kv: (-kv[1], kv[0]))}")
        chk("WARN moorea* count==10", len(wm) == 10)

        # --- FUZZ Random(0xAC5): --moorea variants <=4, <=10s/case ---
        print(f"fuzz baseline = moorea-run counts verbatim {summ_m} expected {exp_moorea}")
        chk("fuzz baseline moorea-run (92,108,99) rc1", summ_m == exp_moorea and rc_m == 1)
        rng = random.Random(0xAC5)
        draws = [rng.randint(1000, 9999) for _ in range(3)]
        print(f"fuzz rng draws={draws}")
        emptydir = SCRATCH / f"empty-moorea-{draws[0]}"; emptydir.mkdir(parents=True)
        fcases = [
            ("moorea-empty-dir", ["--moorea", str(emptydir), str(SURYA_DSL)]),
            ("moorea-surya-dir-as-moorea", ["--moorea", str(SURYA_DIR), str(SURYA_DSL)]),
            ("moorea-nested-nonexistent", ["--moorea", str(SCRATCH / f"no/such/{draws[2]}"), str(SURYA_DSL)]),
            ("moorea-surya-decompiled-as-moorea", ["--moorea", str(SURYA_DIR / "Decompiled"), str(SURYA_DSL)]),
        ]
        chk("fuzz case count 4 (<=4)", len(fcases) == 4)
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
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} summary={'present' if summ else 'ABSENT'} dt={time.monotonic()-ts:.1f}s traceback={'YES' if tb else 'no'}")
            chk(f"fuzz {name} rc_in{{0,1}} no-traceback summary-parseable-or-absent-stated",
                rc in (0, 1) and not tb)
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=4 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
