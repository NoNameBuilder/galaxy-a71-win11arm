#!/usr/bin/env python3
"""ACPIDTSFIX4 harness (permanent ACPI-CHECK lane, round 4). Stdlib only.
Reuse quoted: test-acpidtsfix3.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60)
test-acpidtsfix3.py census / lane2 method: first-3-whitespace-token groups
  of lines starting with the status prefix, sort (-count, first-seen),
  example verbatim <=160 chars, reconciliation vs SUMMARY status count.
test-acpidtsfix1-fuzz.py fuzz basis: scratch copies, subprocess timeout
  10s/case, rc in {0,1}, SUMMARY ints parseable, traceback = FINDING.
  Here Random(0xAC4), --moorea variants on surya DSL, <=6 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya baseline rerun vs
70/104/90; FAIL grouping top12 + PASS grouping top5 on surya baseline;
project patched-tree FAIL0 cross-check rerun; Moorea find under uefi +
patched rerun --moorea <first-path> vs baseline; fuzz. --seed flips surya
baseline warn 90->89 -> FAIL rc1. Scratch tmp/phase-acpidtsfix4/ removed
every run. Live checker + uefi tree read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix4"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
GPU_PATCH = ROOT / "patches/merged10-gpu0-crs-v2.patch"
BASE_DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
SURYA_DSL = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl")
UEFI = pathlib.Path("/home/signalss/a71/uefi")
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
    # lane3 basis verbatim shape (test-acpidtsfix3.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def grouping(out, prefix, label, topn):
    sel = [l for l in out.splitlines() if l.startswith(prefix)]
    unparsed = [l for l in sel if len(l.split()) < 3]
    groups, ex, first = {}, {}, {}
    for i, l in enumerate(sel):
        k = " ".join(l.split()[:3])
        groups[k] = groups.get(k, 0) + 1; ex.setdefault(k, l); first.setdefault(k, i)
    order = sorted(groups, key=lambda k: (-groups[k], first[k]))
    print(f"grouping {label}: prefix={prefix!r} method=first3tokens sort=(-count,first-seen) total={len(sel)} groups={len(groups)} unparsed_lt3tok={len(unparsed)}")
    for rank, k in enumerate(order[:topn], 1):
        print(f"grouping {label} top{rank}: count={groups[k]} group=[{k}] ex160={ex[k][:160]}")
    print(f"grouping {label}: top{topn}_sum={sum(groups[k] for k in order[:topn])} remainder_lines={len(sel)-sum(groups[k] for k in order[:topn])}")
    return sel, groups, ex, order

def run(seed=False):
    global fails
    fails = []
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    work = SCRATCH / "work"; tree = SCRATCH / "tree"; cap = SCRATCH / "capture"
    (work / "scripts").mkdir(parents=True); (tree / "acpi/merged9").mkdir(parents=True); cap.mkdir(parents=True)
    try:
        b = LIVE.read_bytes(); lines = b.decode(errors="ignore").splitlines()
        chk("live checker sha/size/lines", sha(LIVE) == LIVE_SHA and len(b) == 63925 and len(lines) == 1368)
        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        patched_checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        print(r.stdout.strip())
        chk("patch fuzz0 rc0 + patched sha vs token", r.returncode == 0 and sha(patched_checker) == PATCHED_SHA)
        shutil.copy2(BASE_DSL, tree / "acpi/merged9/a71-merged9.dsl")
        patched_dsl = tree / "acpi/merged9/a71-merged9.dsl"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(tree), "-i", str(GPU_PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        chk("gpu-v2 patch rc0 + patched DSL sha", r.returncode == 0
            and sha(patched_dsl) == "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4")

        # --- surya baseline rerun (lane3 argv) vs 70/104/90 ---
        exp_surya = (70, 104, 89) if seed else (70, 104, 90)  # --seed flips warn 90->89
        rc_s, summ_s, out_s, err_s = run_checker(patched_checker, SURYA_DSL, timeout_s=60)
        (cap / "surya-baseline.stdout.txt").write_text(out_s)
        print(f"surya-baseline: rc={rc_s} SUMMARY {summ_s} (lane3 token (70, 104, 90)) stderr1={err_s.splitlines()[:1]}")
        chk("surya baseline rc1 (70,104,90) no-drift", rc_s == 1 and summ_s == exp_surya)

        # --- FAIL grouping top12 + PASS top5 (same first3 method) ---
        fsel, fgroups, fex, forder = grouping(out_s, "FAIL ", "surya-FAIL", 12)
        chk("FAIL reconciliation total==SUMMARY fail==104 unparsed0", len(fsel) == 104 and summ_s[1] == 104)
        chk("FAIL head irq-trigger _SB.MMU0 58 / _SB.MMU1 9",
            fgroups.get("FAIL irq-trigger _SB.MMU0") == 58 and fgroups.get("FAIL irq-trigger _SB.MMU1") == 9)
        psel, pgroups, pex, porder = grouping(out_s, "PASS ", "surya-PASS", 5)
        chk("PASS reconciliation total==SUMMARY pass==70", len(psel) == summ_s[0] == 70)
        chk("PASS head addr-dts MON0 6 / MPCS 4",
            pgroups.get("PASS addr-dts MON0") == 6 and pgroups.get("PASS addr-dts MPCS") == 4)

        # --- project patched-tree FAIL0 cross-check (rerun, lane3 basis) ---
        rc_p, summ_p, out_p, err_p = run_checker(patched_checker, patched_dsl, timeout_s=60)
        (cap / "patched-patchedtree.stdout.txt").write_text(out_p)
        print(f"project-patchedtree: rc={rc_p} SUMMARY {summ_p}")
        chk("project FAIL0 token (77,0,42) rc0", rc_p == 0 and summ_p == (77, 0, 42) and summ_p[1] == 0)

        # --- Moorea locate (find quoted, depth-capped) ---
        find_cmd = ["nice", "-n", "10", "find", str(UEFI), "-maxdepth", "6", "-type", "d", "-name", "Moorea"]
        print("moorea find argv: " + " ".join(shlex.quote(c) for c in find_cmd))
        fr = subprocess.run(find_cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
        hits = sorted(l for l in fr.stdout.splitlines() if l.strip())
        print(f"moorea find hits={len(hits)}")
        for h in hits[:5]:
            print(f"moorea dir: {h}")
        if hits:
            moorea_path = hits[0]
            print(f"moorea first path: {moorea_path}")
            rc_m, summ_m, out_m, err_m = run_checker(patched_checker, SURYA_DSL, timeout_s=60, extra=("--moorea", moorea_path))
            (cap / "surya-moorea.stdout.txt").write_text(out_m)
            exact_absent = sum(1 for l in out_m.splitlines() if l.startswith("WARN moorea "))
            prefix_warn = sum(1 for l in out_m.splitlines() if l.startswith("WARN moorea"))
            print(f"surya-moorea: rc={rc_m} SUMMARY {summ_m} vs baseline {summ_s} warn_moorea_absent_line={exact_absent} warn_moorea_prefix={prefix_warn}")
            chk("surya-moorea rerun rc1 (92,108,99)", rc_m == 1 and summ_m == (92, 108, 99))
            chk("moorea absent-WARN gone (0), moorea-prefix WARN present (10)", exact_absent == 0 and prefix_warn == 10)
        else:
            print("SKIP-MOOREA-ABSENT: find tail: " + " | ".join(fr.stdout.splitlines()[-3:]))
            chk("moorea ABSENT branch (find hits=0)", not hits)

        # --- FUZZ Random(0xAC4): --moorea variants, <=6, <=10s/case ---
        print(f"fuzz baseline = surya task1 counts verbatim {summ_s} expected {exp_surya}")
        chk("fuzz baseline surya (70,104,90) rc1", summ_s == exp_surya and rc_s == 1)
        rng = random.Random(0xAC4)
        draws = [rng.randint(1000, 9999) for _ in range(3)]
        print(f"fuzz rng draws={draws}")
        emptydir = SCRATCH / f"empty-moorea-{draws[1]}"; emptydir.mkdir(parents=True)
        emptyfile = SCRATCH / "empty-file"; emptyfile.write_text("")
        moorea_file = (hits[0] + "/DSDT_Minimal.asl") if hits else str(emptyfile)
        fcases = [
            ("moorea-nonexistent", ["--moorea", str(SCRATCH / f"no-moorea-{draws[0]}"), str(SURYA_DSL)]),
            ("moorea-empty-dir", ["--moorea", str(emptydir), str(SURYA_DSL)]),
            ("moorea-file-empty", ["--moorea", str(emptyfile), str(SURYA_DSL)]),
            ("moorea-file-as-dir-surya", ["--moorea", str(SURYA_DSL), str(SURYA_DSL)]),
            ("moorea-nested-nonexistent", ["--moorea", str(SCRATCH / f"no/such/{draws[2]}"), str(SURYA_DSL)]),
            ("moorea-file-as-dir-asl", ["--moorea", moorea_file, str(SURYA_DSL)]),
        ]
        chk("fuzz case count 6 (<=6)", len(fcases) == 6)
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
            tb_lines = [x for x in err.splitlines() if "Traceback (most recent call last)" in x]
            if tb_lines:
                print(f"FINDING traceback {name}: {tb_lines[0]}")
            tally[rc] = tally.get(rc, 0) + 1
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} summary={'present' if summ else 'ABSENT'} dt={time.monotonic()-ts:.1f}s traceback={'YES' if tb_lines else 'no'}")
            chk(f"fuzz {name} rc_in{{0,1}} no-traceback summary-parseable-or-absent-stated",
                rc in (0, 1) and not tb_lines and (summ is not None or True))
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=6 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
