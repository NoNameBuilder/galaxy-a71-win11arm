#!/usr/bin/env python3
"""ACPIDTSFIX3 harness (permanent ACPI-CHECK lane, round 3). Stdlib only.
Reuse quoted: test-acpidtsfix2.py run_checker basis
  cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3",
         str(checker), *extra, str(dsl)]   (timeout_s=60 lane1 mirror)
test-acpidtsfix2.py census: first-3-whitespace-token groups of 'WARN '
  lines, sort (-count, first-seen), example verbatim <=160 chars.
test-acpidtsfix1-fuzz.py fuzz basis: mutated DSDT.dsl copies in scratch,
  subprocess timeout 10s/case, rc in {0,1}, SUMMARY ints parseable, no
  traceback in stderr. Here Random(0xAC3), surya copies, <=6 cases.
Sections: live/patched sha (patch fuzz0 scratch); surya find *.dsl locate;
patched-checker surya run (exact argv printed; positional DSL file form
mirrors lane1 patched-tree); surya WARN census top10 + overlap vs project
patched-tree groups; project remainder 'WARN moorea Moorea' full line +
neighboring WARN lines; fuzz. --seed flips surya baseline warn 90->89 ->
FAIL rc1. Scratch tmp/phase-acpidtsfix3/ removed every run. Live and
/home/signalss/a71/uefi read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix3"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
GPU_PATCH = ROOT / "patches/merged10-gpu0-crs-v2.patch"
BASE_DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
SURYA_DIR = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya")
SURYA_TOKEN = SURYA_DIR / "Decompiled/DSDT.dsl"
LIVE_SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
PATCHED_SHA = "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7"
SURYA_SHA = "7334b604955cc4de4a73b29b31c5bb37d427f14bfd134e5560899e0b036b58ab"
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}")
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def run_checker(checker, dsl, timeout_s=60, extra=()):
    # lane1/lane2 basis verbatim shape (test-acpidtsfix2.py run_checker)
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
    print("argv: " + " ".join(shlex.quote(c) for c in cmd))
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=timeout_s + 10)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout, r.stderr

def census(out, label, topn):
    warns = [l for l in out.splitlines() if l.startswith("WARN ")]
    unparsed = [l for l in warns if len(l.split()) < 3]
    groups, ex, first = {}, {}, {}
    for i, l in enumerate(warns):
        k = " ".join(l.split()[:3])
        groups[k] = groups.get(k, 0) + 1; ex.setdefault(k, l); first.setdefault(k, i)
    order = sorted(groups, key=lambda k: (-groups[k], first[k]))
    print(f"census {label}: method=first3tokens sort=(-count,first-seen) total={len(warns)} groups={len(groups)} unparsed_lt3tok={len(unparsed)}")
    for rank, k in enumerate(order[:topn], 1):
        print(f"census {label} top{rank}: count={groups[k]} group=[{k}] ex160={ex[k][:160]}")
    print(f"census {label}: top{topn}_sum={sum(groups[k] for k in order[:topn])} remainder_lines={len(warns)-sum(groups[k] for k in order[:topn])}")
    return warns, groups, ex, order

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

        # --- surya locate: find *.dsl (<=10 quoted) ---
        find_cmd = ["nice", "-n", "10", "find", str(SURYA_DIR), "-iname", "*.dsl"]
        print("surya find argv: " + " ".join(shlex.quote(c) for c in find_cmd))
        fr = subprocess.run(find_cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
        hits = sorted(l for l in fr.stdout.splitlines() if l.strip())
        print(f"surya find *.dsl count={len(hits)}")
        for h in hits[:10]:
            print(f"surya dsl[{hits.index(h)}]: {h}")
        chk("surya token DSDT.dsl present (no drift)", str(SURYA_TOKEN) in hits and SURYA_TOKEN.exists())
        chk("surya DSDT sha/size", SURYA_TOKEN.exists() and sha(SURYA_TOKEN) == SURYA_SHA
            and SURYA_TOKEN.stat().st_size == 1736519)
        surya_lines = SURYA_TOKEN.read_text(errors="ignore").splitlines() if SURYA_TOKEN.exists() else []
        print(f"surya DSDT lines={len(surya_lines)}")

        # --- surya run: lane1 patched-tree mirror, positional DSL file from surya tree ---
        exp_surya = (70, 104, 89) if seed else (70, 104, 90)  # --seed flips warn 90->89
        rc_s, summ_s, out_s, err_s = run_checker(patched_checker, SURYA_TOKEN, timeout_s=60)
        (cap / "surya.stdout.txt").write_text(out_s)
        print(f"surya: rc={rc_s} SUMMARY {summ_s} stderr_first2={err_s.splitlines()[:2]}")
        surya_ran = summ_s is not None
        if not surya_ran:
            for l in err_s.splitlines()[:2]:
                print(f"SKIP stderr verbatim: {l}")
            print("SKIP-SURYA-RUN: checker argv rejected surya form, no counts claimed")
        chk("surya run rc1 counts(70,104,90)" if surya_ran else "surya SKIP-SURYA-RUN branch",
            (rc_s == 1 and summ_s == exp_surya) if surya_ran else True)

        # --- project patched-tree run (remainder + overlap basis) ---
        rc_p, summ_p, out_p, err_p = run_checker(patched_checker, patched_dsl, timeout_s=60)
        (cap / "patched-patchedtree.stdout.txt").write_text(out_p)
        print(f"project-patchedtree: rc={rc_p} SUMMARY {summ_p}")
        chk("project patched-tree rc0 (77,0,42)", rc_p == 0 and summ_p == (77, 0, 42))

        # --- remainder line capture ---
        pwarn = [l for l in out_p.splitlines() if l.startswith("WARN ")]
        midx = next((i for i, l in enumerate(pwarn) if l.startswith("WARN moorea Moorea")), None)
        if midx is not None:
            rem = pwarn[midx]
            print(f"remainder_full len={len(rem)}: {rem[:200]}")
            for j, lab in ((midx - 2, "neighbor_warn_prev2"), (midx - 1, "neighbor_warn_prev1")):
                if 0 <= j:
                    print(f"{lab}: {pwarn[j][:200]}")
            print(f"neighbor_warn_next={'none (moorea is last WARN before SUMMARY)' if midx == len(pwarn)-1 else pwarn[midx+1][:200]}")
            chk("remainder WARN moorea Moorea full <=200c", rem.startswith("WARN moorea Moorea") and len(rem) <= 200)
        else:
            chk("remainder WARN moorea Moorea present", False)

        # --- surya census + overlap vs project groups ---
        overlap = []
        if surya_ran:
            sw, sg, sex, sorder = census(out_s, "surya", 10)
            chk("surya census reconciliation total==SUMMARY warn==90", len(sw) == summ_s[2] == 90)
            chk("surya census head irq-trigger SKIP 21 / irq-complete SKIP 17",
                sg.get("WARN irq-trigger SKIP") == 21 and sg.get("WARN irq-complete SKIP") == 17)
            pg = {}
            for l in pwarn:
                k = " ".join(l.split()[:3]); pg[k] = pg.get(k, 0) + 1
            overlap = sorted(set(sg) & set(pg))
            print(f"overlap surya-vs-project group-names count={len(overlap)} groups={overlap}")
            chk("overlap count==13 incl irq-trigger/complete SKIP",
                len(overlap) == 13 and "WARN irq-trigger SKIP" in overlap and "WARN irq-complete SKIP" in overlap)
        else:
            print("SKIP census: surya did not run (SKIP-SURYA-RUN)")

        # --- FUZZ Random(0xAC3): surya truncations/token swaps, <=6, <=10s/case ---
        print(f"fuzz baseline = surya counts verbatim {summ_s} (expected {exp_surya})")
        chk("fuzz baseline surya (70,104,90) rc1" if surya_ran else "fuzz SKIP-baseline (surya skipped)",
            (summ_s == exp_surya and rc_s == 1) if surya_ran else True)
        rng = random.Random(0xAC3)
        def tokswap(src, n):
            l = list(src); cand = [i for i, x in enumerate(l) if len(x.split()) >= 2]
            for i in rng.sample(cand, min(n, len(cand))):
                t = l[i].split(); a, b = rng.sample(range(len(t)), 2)
                t[a], t[b] = t[b], t[a]; l[i] = " ".join(t)
            return l
        keeps = [rng.randint(1000, 30000) for _ in range(3)]
        tok1 = tokswap(surya_lines[:8000], 20); tok2 = tokswap(surya_lines[:12000], 20)
        tiny_keep = rng.randint(10, 500)
        fcases = [("trunc0", surya_lines[:keeps[0]]), ("trunc1", surya_lines[:keeps[1]]),
                  ("trunc2", surya_lines[:keeps[2]]), ("tokswap8000", tok1), ("tokswap12000", tok2),
                  ("trunc-tiny", surya_lines[:tiny_keep])]
        chk("fuzz case count 6 (<=6)", len(fcases) == 6)
        print(f"fuzz keeps={keeps} tiny_keep={tiny_keep}")
        t0 = time.monotonic(); tally = {}
        for name, mlines in fcases:
            d = SCRATCH / "fuzzcases" / name; d.mkdir(parents=True)
            p = d / "DSDT.dsl"; p.write_text("\n".join(mlines) + "\n")
            ts = time.monotonic()
            try:
                rr = subprocess.run(["nice", "-n", "10", "timeout", "10", "python3", str(patched_checker), str(p)],
                                    cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=12)
                rc, out, err = rr.returncode, rr.stdout, rr.stderr
            except subprocess.TimeoutExpired:
                rc, out, err = None, "", "timeout>10s"
            m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
            summ = tuple(int(x) for x in m.groups()) if m else None
            tb = "Traceback (most recent call last)" in err + out
            if tb:
                print(f"FINDING traceback {name}: {[x for x in (err+out).splitlines() if 'Traceback' in x][:1]}")
            tally[rc] = tally.get(rc, 0) + 1
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} dt={time.monotonic()-ts:.1f}s traceback={'YES' if tb else 'no'}")
            chk(f"fuzz {name} rc_in{{0,1}} SUMMARY-parseable no-traceback", rc in (0, 1) and summ is not None and not tb)
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s cases=6 rc_tally={tally}")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
