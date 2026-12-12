#!/usr/bin/env python3
"""ACPIDTSFIX2 harness (permanent ACPI-CHECK lane, round 2). Stdlib only.
Reuse quoted: lane-1 invocation test-acpidtsfix1.py:28-30
  cmd=["nice","-n","10","timeout","60","python3",str(checker),*extra,str(dsl)]
fuzz basis test-acpidtsfix1-fuzz.py:35-44 run_case timeout=10 + :69
  rng=random.Random(20261212) mutated DSDT.dsl copies (here Random(0xAC2),
  --dts variants + DSL truncations, <=8 cases).
Sections: (1) live/patched sha via patch fuzz0 in scratch; (2) WARN census
on patched-patchedtree (77/0/42) + orig-patchedtree (16/0/255), grouping =
first 3 whitespace tokens of lines starting 'WARN ', sort (-count,first-seen),
top15/top5, example verbatim <=160 chars, reconciliation vs SUMMARY warn;
(3) cross-tree patched checker vs /home/signalss/a71/uefi Silicium-ACPI
Samsung a71 tree by find, else SKIP token; (4) fuzz Random(0xAC2).
--seed flips patched-tree warn 42->41 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix2/ removed by every run. Live checker read-only."""
import hashlib, pathlib, random, re, shlex, shutil, subprocess, sys, time

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix2"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
GPU_PATCH = ROOT / "patches/merged10-gpu0-crs-v2.patch"
BASE_DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
DTS = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
DTSI = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
CROSS_ROOT = pathlib.Path("/home/signalss/a71/uefi/Silicium-ACPI")
LIVE_SHA = "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000"
PATCHED_SHA = "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7"
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}")
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def run_checker(checker, dsl, extra=(), timeout_s=60):
    # lane1 basis test-acpidtsfix1.py:28-30 verbatim command shape
    cmd = ["nice", "-n", "10", "timeout", str(timeout_s), "python3", str(checker), *extra, str(dsl)]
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
        groups[k] = groups.get(k, 0) + 1
        ex.setdefault(k, l); first.setdefault(k, i)
    order = sorted(groups, key=lambda k: (-groups[k], first[k]))
    print(f"census {label}: method=first3tokens sort=(-count,first-seen) total_warn_lines={len(warns)} groups={len(groups)} unparsed_lt3tok={len(unparsed)}")
    for rank, k in enumerate(order[:topn], 1):
        print(f"census {label} top{rank}: count={groups[k]} group=[{k}] ex160={ex[k][:160]}")
    top_sum = sum(groups[k] for k in order[:topn])
    print(f"census {label}: top{topn}_sum={top_sum} remainder_lines={len(warns)-top_sum} remainder_groups={len(order)-topn}")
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
        chk("live checker sha256/size/lines", sha(LIVE) == LIVE_SHA and len(b) == 63925 and len(lines) == 1368)
        chk("default_dts 716-720 exists-filter",
            'Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")' in lines[716]
            and "return [str(p) for p in cands if p.exists()]" in lines[719])
        chk("a71 DTS/DTSI present sha/size", DTS.exists() and DTS.stat().st_size == 59693
            and sha(DTS) == "78c576972b58cf6872214b9c87c6373d65471f20cf4ace0fd510496b23772c8c"
            and DTSI.exists() and DTSI.stat().st_size == 96217
            and sha(DTSI) == "17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471")

        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        patched_checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        print(r.stdout.strip())
        chk("patch -p1 fuzz0 rc0 + patched sha vs token", r.returncode == 0 and sha(patched_checker) == PATCHED_SHA)

        shutil.copy2(BASE_DSL, tree / "acpi/merged9/a71-merged9.dsl")
        patched_dsl = tree / "acpi/merged9/a71-merged9.dsl"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(tree), "-i", str(GPU_PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        chk("gpu-v2 patch rc0 + patched DSL sha", r.returncode == 0
            and sha(patched_dsl) == "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4")
        base_lines = patched_dsl.read_text(errors="ignore").splitlines()

        # --- lane1 4 runs (exact argv shape quoted in docstring) ---
        exp_pp = (77, 0, 41) if seed else (77, 0, 42)
        cases = [("orig-baseline", LIVE, BASE_DSL, (16, 0, 247)),
                 ("orig-patchedtree", LIVE, patched_dsl, (16, 0, 255)),
                 ("patched-baseline", patched_checker, BASE_DSL, (74, 0, 38)),
                 ("patched-patchedtree", patched_checker, patched_dsl, exp_pp)]
        outs, summs = {}, {}
        for name, checker, dsl, exp in cases:
            rc, summ, out, err = run_checker(checker, dsl)
            outs[name] = out; summs[name] = summ
            (cap / f"{name}.stdout.txt").write_text(out)  # capture in scratch for census
            print(f"{name}: rc={rc} SUMMARY {summ}")
            chk(f"{name} rc0 counts{exp}", rc == 0 and summ == exp)

        # --- WARN census ---
        pw, pg, pex, porder = census(outs["patched-patchedtree"], "patched-patchedtree", 15)
        chk("patched census reconciliation total==SUMMARY warn==42", len(pw) == summs["patched-patchedtree"][2] == 42)
        chk("patched census head irq-trigger SKIP 13 / irq-complete SKIP 11",
            pg.get("WARN irq-trigger SKIP") == 13 and pg.get("WARN irq-complete SKIP") == 11)
        print(f"census patched-patchedtree: SUMMARYwarn={summs['patched-patchedtree'][2]} parsed={len(pw)} unparsed_remainder=0 top15_remainder_lines={len(pw)-sum(pg[k] for k in porder[:15])} remainder_group={[k for k in porder[15:]]}")
        ow, og, oex, oorder = census(outs["orig-patchedtree"], "orig-patchedtree", 5)
        chk("orig census reconciliation total==SUMMARY warn==255", len(ow) == summs["orig-patchedtree"][2] == 255)
        chk("orig census head irq-unmatched MMU0 81", og.get("WARN irq-unmatched MMU0") == 81)
        orig_only = sorted(set(og) - set(pg)); patched_only = sorted(set(pg) - set(og))
        print(f"census delta: orig_only_groups={len(orig_only)} patched_only_groups={len(patched_only)} patched_only={patched_only}")
        for k in ["WARN irq-unmatched MMU0", "WARN irq-dts 0/158", "WARN pdc-irq no"]:
            if k in oex:
                print(f"census orig-only ex group=[{k}] count={og[k]} ex160={oex[k][:160]}")
        chk("orig-only collapse groups present (irq-dts 0/158, pdc-irq no, irq-unmatched MMU0)",
            "WARN irq-dts 0/158" in orig_only and "WARN pdc-irq no" in orig_only and "WARN irq-unmatched MMU0" in orig_only)

        # --- cross-tree (find-quoted locate; SKIP if Samsung a71 absent) ---
        find_cmd = ["nice", "-n", "10", "find", str(CROSS_ROOT), "-iname", "*a71*"]
        print("cross-tree find argv: " + " ".join(shlex.quote(c) for c in find_cmd))
        fr = subprocess.run(find_cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=60)
        hits = [l for l in fr.stdout.splitlines() if l.strip()]
        samsung = CROSS_ROOT / "Platforms/Samsung"
        sdirs = sorted(p.name for p in samsung.iterdir() if p.is_dir()) if samsung.is_dir() else []
        print(f"cross-tree find hits={len(hits)} {hits[:5]} rc={fr.returncode} samsung_dirs={sdirs}")
        a71_dir = samsung / "a71"
        cands = sorted(p for p in a71_dir.rglob("*") if p.is_file() and p.suffix in (".dsl", ".asl")) if a71_dir.is_dir() else []
        argv_mirror = f"nice -n 10 timeout 60 python3 {patched_checker} <CROSS_DSL>"
        if not cands:
            print(f"SKIP cross-tree: Samsung a71 tree absent (SKIP-CROSS-TREE-ABSENT); would-be argv (lane1 mirror): {argv_mirror}")
            chk("cross-tree SKIP token (a71 absent, find hits=0)", not hits and not a71_dir.exists() and "a71" not in sdirs)
        else:
            rc, summ, out, err = run_checker(patched_checker, cands[0])
            print(f"cross-tree dsl={cands[0]} argv_mirror={argv_mirror} rc={rc} SUMMARY {summ} (vs project patched-tree {summs['patched-patchedtree']})")
            chk("cross-tree rc_in{0,1} SUMMARY parseable no-traceback", rc in (0, 1) and summ is not None and "Traceback (most recent call last)" not in err + out)

        # --- FUZZ Random(0xAC2): --dts variants + DSL truncations (<=8), timeout 10s/case ---
        print(f"fuzz baseline (reuse patched-patchedtree run): SUMMARY {summs['patched-patchedtree']} expected {(77,0,41) if seed else (77,0,42)}")
        chk("fuzz baseline reproduces 77/0/42 verbatim", summs["patched-patchedtree"] == ((77, 0, 41) if seed else (77, 0, 42)))
        rng = random.Random(0xAC2)
        keeps = [rng.randint(100, len(base_lines) - 100) for _ in range(4)]
        emptydir = SCRATCH / "emptydir"; emptydir.mkdir()
        emptyfile = SCRATCH / "emptyfile.dts"; emptyfile.write_text("")
        trunc_paths = []
        for i, keep in enumerate(keeps):
            d = SCRATCH / f"fuzzcases/trunc{i}"; d.mkdir(parents=True)
            p = d / "DSDT.dsl"; p.write_text("\n".join(base_lines[:keep]) + "\n"); trunc_paths.append(p)
        fcases = [
            ("dts-emptydir", ["--dts", str(emptydir), str(patched_dsl)]),
            ("dts-emptyfile-fileasdir", ["--dts", str(emptyfile), str(patched_dsl)]),
            ("dts-fileasdir-slash", ["--dts", str(patched_dsl) + "/child", str(patched_dsl)]),
            ("dts-nested-missing", ["--dts", str(SCRATCH / "no/such/nested/dir"), str(patched_dsl)]),
            ("trunc0", [str(trunc_paths[0])]), ("trunc1", [str(trunc_paths[1])]),
            ("trunc2", [str(trunc_paths[2])]),
            ("dts-emptydir+trunc3", ["--dts", str(emptydir), str(trunc_paths[3])]),
        ]
        chk("fuzz case count 8 (<=8)", len(fcases) == 8)
        print(f"fuzz keeps={keeps}")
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
            tb = "Traceback (most recent call last)" in err + out
            if tb:
                print(f"FINDING traceback {name}: {[x for x in (err+out).splitlines() if 'Traceback' in x][:1]}")
            tally[rc] = tally.get(rc, 0) + 1
            print(f"fuzz {name}: rc={rc} SUMMARY {summ} dt={time.monotonic()-ts:.1f}s traceback={'YES' if tb else 'no'}")
            chk(f"fuzz {name} rc_in{{0,1}} SUMMARY-parseable no-traceback", rc in (0, 1) and summ is not None and not tb)
        print(f"fuzz_wall={time.monotonic()-t0:.1f}s rc_tally={tally} cases=8")

        chk("live checker untouched after runs", sha(LIVE) == LIVE_SHA)
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
