#!/usr/bin/env python3
"""ACPIDTSFIX12 harness (permanent ACPI-CHECK lane, round 12). Stdlib only.
Reuse quoted: test-acpidtsfix11.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix11.py census2 rule quoted: group = first 2 whitespace
tokens incl status prefix, sort (-count, first-seen), lines <2 tokens
grouped under whole stripped line. Remainder = groups NOT in topN of
that census, derived from the rerun itself (top names cross-checked).
test-acpidtsfix11.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC12), --moorea variants, <=3 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
PASS remainder (not first2-top5) lines verbatim; FAIL remainder (not
first2-top3) first line per group; INFO-prefix lines + RESULT line;
fuzz. --seed flips PASS-remainder expectation 8->7 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix12/ removed every run. Live/trees read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix12"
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
    # lane11 basis verbatim shape (test-acpidtsfix11.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def census2(lines, prefix):
    # lane11 rule quoted: first2 tokens, sort (-count, first-seen); <2tok whole line
    sel = [l for l in lines if l.startswith(prefix)]
    groups, first = {}, {}
    for i, l in enumerate(sel):
        k = " ".join(l.split()[:2]) if len(l.split()) >= 2 else l.strip()
        groups[k] = groups.get(k, 0) + 1; first.setdefault(k, i)
    order = sorted(groups, key=lambda k: (-groups[k], first[k]))
    return sel, groups, order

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

        # --- surya --moorea rerun (lane11 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # --- PASS remainder: first2 groups NOT in top5 ---
        psel, pgroups, porder = census2(outlines, "PASS ")
        ptop5 = porder[:5]
        prem_groups = [k for k in porder if k not in ptop5]
        prem = [l for l in psel if " ".join(l.split()[:2]) in prem_groups]
        print(f"pass census distinct={len(pgroups)} top5={ptop5} remainder_groups={[(k, pgroups[k]) for k in prem_groups]} remainder_lines={len(prem)}")
        for i, l in enumerate(prem):
            print(f"pass_remainder_full[{i}] len={len(l)} group=[{' '.join(l.split()[:2])}]: {l[:200]}")
        longest2 = sorted(prem, key=lambda x: -len(x))[:2]
        for i, l in enumerate(longest2):
            print(f"pass_remainder_longest[{i}] len={len(l)} trunc160={l[:160]}")
        exp_prem = 7 if seed else 8  # --seed flips PASS-remainder expectation 8->7
        chk(f"PASS remainder lines=={exp_prem} (expect8)", len(prem) == exp_prem)
        chk("PASS top5 names agree lane11 (addr-dts/irq-trigger/irq-complete/moorea-namepath/moorea-table)",
            ptop5 == ["PASS addr-dts", "PASS irq-trigger", "PASS irq-complete", "PASS moorea-namepath", "PASS moorea-table"])
        chk("PASS remainder groups==4 (reserved-ok3 pdc-irq3 duplicate1 psub1)",
            prem_groups == ["PASS reserved-ok", "PASS pdc-irq", "PASS duplicate", "PASS psub"] if not seed else len(prem) == 7)

        # --- FAIL remainder: first2 groups NOT in top3 ---
        fsel, fgroups, forder = census2(outlines, "FAIL ")
        ftop3 = forder[:3]
        frem_groups = [k for k in forder if k not in ftop3]
        frem_lines = [l for l in fsel if " ".join(l.split()[:2]) in frem_groups]
        print(f"fail census distinct={len(fgroups)} top3={ftop3} remainder_groups={[(k, fgroups[k]) for k in frem_groups]} remainder_lines={len(frem_lines)}")
        for k in frem_groups:
            ex = next(l for l in fsel if " ".join(l.split()[:2]) == k)
            print(f"fail_remainder_first group=[{k}] count={fgroups[k]} ex160 len={len(ex)}: {ex[:160]}")
        chk("FAIL top3 names agree lane11 (irq-trigger/overlap/irq-complete)",
            ftop3 == ["FAIL irq-trigger", "FAIL overlap", "FAIL irq-complete"])
        chk("FAIL remainder groups==4 lines==9 (moorea-namepath4 iasl2 overlap-reserved2 cls-format1)",
            frem_groups == ["FAIL moorea-namepath", "FAIL iasl", "FAIL overlap-reserved", "FAIL cls-format"] and len(frem_lines) == 9)

        # --- INFO / RESULT non-status lines ---
        # method: lines starting with 'INFO' (prefix); RESULT line separately
        info = [l for l in outlines if l.startswith("INFO")]
        result = [l for l in outlines if l.startswith("RESULT")]
        print(f"info_prefix count={len(info)} (expect13)")
        if info:
            print(f"info_first_full len={len(info[0])}: {info[0][:200]}")
        for i, l in enumerate(info):
            print(f"info_line[{i}] first80: {l[:80]}")
        print(f"result_lines count={len(result)}")
        for l in result:
            print(f"result_full len={len(l)}: {l[:200]}")
        chk("INFO prefix count==13", len(info) == 13)
        chk("RESULT single verbatim RESULT FAIL", result == ["RESULT FAIL"])

        # --- FUZZ Random(0xAC12): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = PASS-remainder count verbatim {len(prem)} (task2 number) expected {exp_prem} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline PASS-remainder verbatim", len(prem) == exp_prem)
        rng = random.Random(0xAC12)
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
