#!/usr/bin/env python3
"""ACPIDTSFIX13 harness (permanent ACPI-CHECK lane, round 13). Stdlib only.
Reuse quoted: test-acpidtsfix12.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix12.py census2 rule quoted: group = first 2 whitespace
tokens incl status prefix, sort (-count, first-seen). FAIL-remainder =
first2 groups not in top3, derived from rerun (top3 cross-checked).
test-acpidtsfix12.py fuzz basis: scratch, subprocess timeout 10s/case,
  rc in {0,1}, SUMMARY ints parseable-or-absent-stated, traceback=FINDING.
  Here Random(0xAC13), --moorea variants, <=3 cases.
Methods stated: INFO lines = startswith 'INFO '; second token =
whitespace-split token index1. iasl codes = quoted-string tokens inside
the bracketed (codes [...]) span via regex on that span. reserved-ok /
pdc-irq device = 3rd whitespace token (index2); line numbers via regex
line([0-9]+). Positions = 1-based index in stdout splitlines.
Sections: live/patched sha (patch fuzz0 scratch); surya --moorea rerun;
INFO all; FAIL iasl both; PASS reserved-ok/pdc-irq rows; RESULT/SUMMARY
positions; fuzz. --seed flips FAIL-remainder expectation 9->8 -> FAIL
rc1. Scratch tmp/phase-acpidtsfix13/ removed every run."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix13"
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
    # lane12 basis verbatim shape (test-acpidtsfix12.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def census2(lines, prefix):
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

        # --- surya --moorea rerun (lane12 argv) ---
        exp_moorea = (92, 108, 99)
        rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", str(MOOREA)))
        (cap / "surya-moorea.stdout.txt").write_text(out_m)
        print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} (expect {exp_moorea}) stderr1={err_m.splitlines()[:1]}")
        chk("moorea rerun rc1 (92,108,99) no-drift", rc_m == 1 and summ_m == exp_moorea)
        outlines = out_m.splitlines()

        # FAIL-remainder9 baseline (lane12 method, fuzz uses it at task6)
        fsel, fgroups, forder = census2(outlines, "FAIL ")
        frem = [l for l in fsel if " ".join(l.split()[:2]) not in forder[:3]]
        exp_frem = 8 if seed else 9  # --seed flips FAIL-remainder expectation 9->8
        print(f"fail-remainder (not top3 {forder[:3]}): lines={len(frem)} expected {exp_frem}")

        # --- INFO x13 all verbatim + second tokens ---
        # method: lines starting 'INFO '; token#2 = whitespace split index1
        info = [l for l in outlines if l.startswith("INFO ")]
        tok2 = []
        for i, l in enumerate(info, 1):
            t2 = l.split()[1] if len(l.split()) > 1 else None
            tok2.append(t2)
            print(f"info_full[{i}] len={len(l)} tok2={t2}: {l}")
        distinct_tok2 = sorted(set(t for t in tok2 if t is not None))
        print(f"info tok2 distinct={distinct_tok2} n_distinct={len(distinct_tok2)} counts_input={tok2.count('input')} dts={tok2.count('dts')} stock-dts={tok2.count('stock-dts')} dsl={tok2.count('dsl')}")
        chk("INFO prefix count==13", len(info) == 13)
        chk("INFO tok2 distinct==4 (dsl,dts,input,stock-dts)", distinct_tok2 == ["dsl", "dts", "input", "stock-dts"])
        if len(info) >= 3:
            print(f"info_line2_full: {info[1][:200]}")
            print(f"info_line3_full: {info[2][:200]}")

        # --- FAIL iasl x2 detail ---
        iasl = [l for l in outlines if l.startswith("FAIL iasl")]
        union_codes = []
        for i, l in enumerate(iasl):
            print(f"iasl_full[{i}] len={len(l)}: {l}")
            cm = re.search(r"FAIL iasl (\d+) compile (errors|warnings)", l)
            cnt = int(cm.group(1)) if cm else None
            bm = re.search(r"\(codes \[(.*)\]\)", l)
            codes = re.findall(r"'([^']+)'", bm.group(1)) if bm else []
            distinct = sorted(set(codes), key=lambda x: int(x) if x.isdigit() else 0)
            for c in distinct:
                if c not in union_codes:
                    union_codes.append(c)
            print(f"iasl_row[{i}] count_number={cnt} kind={cm.group(2) if cm else None} coded_tokens={len(codes)} distinct_n={len(distinct)} distinct={distinct}")
            if i == 0:
                chk("iasl line0 count==17 compile errors (lane12 candidate)", cnt == 17)
            if i == 1:
                chk("iasl line1 count==29 compile warnings (actual, differs from errors form)", cnt == 29)
        chk("iasl count==2 lines", len(iasl) == 2)
        print(f"iasl codes union distinct sorted={sorted(union_codes, key=lambda x: int(x))} n={len(set(union_codes))}")
        chk("iasl union distinct codes==17", len(set(union_codes)) == 17)

        # --- PASS reserved-ok x3 ---
        # method: device = 3rd whitespace token (index2); lineNN via line([0-9]+)
        res = [l for l in outlines if l.startswith("PASS reserved-ok")]
        res_devs, res_lines = [], []
        for i, l in enumerate(res):
            dev = l.split()[2] if len(l.split()) > 2 else None
            ln = re.findall(r"line([0-9]+)", l)
            res_devs.append(dev); res_lines += ln
            print(f"reserved_full[{i}] len={len(l)} dev3={dev} lineNN={ln}: {l[:200]}")
        print(f"reserved devices={res_devs} line_numbers={res_lines}")
        chk("reserved-ok count==3 devices QWLN/QSM/VFE0", res_devs == ["QWLN", "QSM", "VFE0"])
        chk("reserved lineNN==29434/29546/41920", res_lines == ["29434", "29546", "41920"])

        # --- PASS pdc-irq x3 + RESULT/SUMMARY positions ---
        pdc = [l for l in outlines if l.startswith("PASS pdc-irq")]
        pdc_devs = []
        for i, l in enumerate(pdc):
            dev = l.split()[2] if len(l.split()) > 2 else None
            pdc_devs.append(dev)
            print(f"pdc_full[{i}] len={len(l)} dev3={dev}: {l[:200]}")
        print(f"pdc devices(3rd token)={pdc_devs}")
        chk("pdc-irq count==3 devices USB0x3", len(pdc) == 3 and pdc_devs == ["USB0", "USB0", "USB0"])
        # positions method: 1-based index over stdout splitlines
        pos = {}
        for i, l in enumerate(outlines, 1):
            if l.startswith("SUMMARY "):
                pos["SUMMARY"] = i
            if l.startswith("RESULT "):
                pos["RESULT"] = i
        total = len(outlines)
        before = pos.get("RESULT", 0) + 1 == pos.get("SUMMARY", -1)
        after = pos.get("SUMMARY", 0) + 1 == pos.get("RESULT", -1)
        print(f"positions total_lines={total} SUMMARY_line={pos.get('SUMMARY')} RESULT_line={pos.get('RESULT')} RESULT_immediately_before_SUMMARY={'yes' if before else 'no'} RESULT_immediately_after_SUMMARY={'yes' if after else 'no'}")
        chk("positions SUMMARY313 RESULT314 total314 RESULT after SUMMARY", pos.get("SUMMARY") == 313 and pos.get("RESULT") == 314 and total == 314 and after and not before)

        # --- FUZZ Random(0xAC13): --moorea variants <=3, timeout10s/case (<=30s cap) ---
        print(f"fuzz baseline = FAIL-remainder count verbatim {len(frem)} (lane12; task6) expected {exp_frem} (moorea SUMMARY {summ_m})")
        chk("fuzz baseline FAIL-remainder9 verbatim", len(frem) == exp_frem)
        rng = random.Random(0xAC13)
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
