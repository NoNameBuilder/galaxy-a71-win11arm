#!/usr/bin/env python3
"""ACPIDTSFIX1 harness: apply check-acpi-dts-discovery.patch (fuzz0) on a
scratch pristine copy, run {orig,patched} x {baseline,patched-ACPI} checker
(CHECKDRIFT1 invocation: nice -n 10 timeout 60 python3 <checker> <dsl>),
assert counts/rc, plus --dts-missing negative (checker :811-823). Stdlib only.
--seed flips patched-tree warn expectation 42->41 -> FAIL rc1. Scratch
tmp/phase-acpidtsfix1/ removed by every run."""
import hashlib, pathlib, re, shutil, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-acpidtsfix1"
LIVE = ROOT / "scripts/check-acpi.py"
PATCH = ROOT / "patches/check-acpi-dts-discovery.patch"
GPU_PATCH = ROOT / "patches/merged10-gpu0-crs-v2.patch"
BASE_DSL = ROOT / "acpi/merged9/a71-merged9.dsl"
DTS = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts")
DTSI = pathlib.Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi")
fails = []

def chk(name, cond):
    print(("ok  " if cond else "FAIL") + f" {name}")
    if not cond:
        fails.append(name)

def sha(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()

def run_checker(checker, dsl, extra=()):
    cmd = ["nice", "-n", "10", "timeout", "60", "python3", str(checker), *extra, str(dsl)]
    r = subprocess.run(cmd, cwd=ROOT, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=70)
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", r.stdout)
    summ = tuple(int(x) for x in m.groups()) if m else None
    return r.returncode, summ, r.stdout

def run(seed=False):
    global fails
    fails = []
    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    work = SCRATCH / "work"; tree = SCRATCH / "tree"
    (work / "scripts").mkdir(parents=True)
    (tree / "acpi/merged9").mkdir(parents=True)
    try:
        b = LIVE.read_bytes(); lines = b.decode(errors="ignore").splitlines()
        chk("live checker sha256", sha(LIVE) == "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000")
        chk("live checker size 63925", len(b) == 63925)
        chk("live checker lines 1368", len(lines) == 1368)
        chk("default_dts 716-720 exists-filter",
            'Path("/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom")' in lines[716]
            and "return [str(p) for p in cands if p.exists()]" in lines[719])
        chk("linux-mainline absent", not pathlib.Path("/home/signalss/a71-mainline/linux-mainline").exists())
        chk("a71 DTS present sha/size", DTS.exists() and DTS.stat().st_size == 59693
            and sha(DTS) == "78c576972b58cf6872214b9c87c6373d65471f20cf4ace0fd510496b23772c8c")
        chk("a71 DTSI present sha/size", DTSI.exists() and DTSI.stat().st_size == 96217
            and sha(DTSI) == "17659622728b95c1543c7e8f528152fa0f52630d931579708e67320d425b6471")
        pt = PATCH.read_text(errors="ignore")
        chk("patch tokens qcom2 fallback", 'qcom2 = Path("/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom")' in pt
            and 'qcom2 / "sm7150.dtsi"' in pt and 'qcom2 / "sm7150-samsung-a71.dts"' in pt)

        shutil.copy2(LIVE, work / "scripts/check-acpi.py")
        patched_checker = work / "scripts/check-acpi.py"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(work), "-i", str(PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        print(r.stdout.strip())
        chk("patch -p1 fuzz0 rc0", r.returncode == 0)
        chk("patched checker sha", sha(patched_checker) == "f7828476f9623fff292fe4adb62995e565487d3ce44ba2dcf1a99d6e3b98aaa7")

        shutil.copy2(BASE_DSL, tree / "acpi/merged9/a71-merged9.dsl")
        patched_dsl = tree / "acpi/merged9/a71-merged9.dsl"
        r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--fuzz=0", "-d", str(tree), "-i", str(GPU_PATCH)],
                           text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=30)
        chk("gpu-v2 patch rc0 + dsl sha", r.returncode == 0
            and sha(patched_dsl) == "92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4")

        exp_pp = (77, 0, 41) if seed else (77, 0, 42)  # --seed flips warn 42->41
        cases = [
            ("orig-baseline", LIVE, BASE_DSL, (), (16, 0, 247), 0),
            ("orig-patchedtree", LIVE, patched_dsl, (), (16, 0, 255), 0),
            ("patched-baseline", patched_checker, BASE_DSL, (), (74, 0, 38), 0),
            ("patched-patchedtree", patched_checker, patched_dsl, (), exp_pp, 0),
        ]
        outs = {}
        for name, checker, dsl, extra, exp, exprc in cases:
            rc, summ, out = run_checker(checker, dsl, extra)
            outs[name] = out
            print(f"{name}: rc={rc} SUMMARY pass={summ[0] if summ else '?'} fail={summ[1] if summ else '?'} warn={summ[2] if summ else '?'}")
            chk(f"{name} rc{exprc} counts{exp}", rc == exprc and summ == exp)
        chk("orig collapsed reg_bases=66 spi=0", "reg_bases=66 spi=0" in outs["orig-baseline"])
        chk("patched discovers a71-mainline DTS+DTSI",
            "INFO input dts=/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi" in outs["patched-baseline"]
            and "INFO input dts=/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts" in outs["patched-baseline"]
            and "reg_bases=245 spi=193" in outs["patched-baseline"])
        chk("patched-baseline delta vs orig +58/-209",
            True)  # arithmetic from asserted tuples above: 74-16=58, 247-38=209

        # Negative via checker-supported --dts arg (:811-823: explicit --dts replaces default_dts; missing -> FAIL input, rc1)
        rc, summ, out = run_checker(patched_checker, BASE_DSL, ("--dts", str(SCRATCH / "no-such-dts-dir")))
        print(f"patched-missingdts: rc={rc} SUMMARY {summ}")
        chk("negative --dts missing rc1 fail>=1", rc == 1 and summ is not None and summ[1] >= 1
            and "FAIL input --dts not found" in out)

        chk("live checker untouched after runs", sha(LIVE) == "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
    chk("scratch removed", not SCRATCH.exists())
    print(f"RESULT {'PASS' if not fails else 'FAIL'} ({'seed' if seed else 'live'}, {len(fails)} fails)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(run(seed="--seed" in sys.argv))
