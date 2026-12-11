#!/usr/bin/env python3
"""VAL6035 harness (stdlib): iasl -vw 6035 patch, stacked on campfix.

Rebuilds patched checker copies in tmp/phase-val6035/harness from the
live scripts/check-acpi.py (read-only) + patches/check-acpi-campfix.patch
(if not already integrated) + patches/check-acpi-6035fix.patch, then runs
live vs patched on merged6/7/8 and a duplicate-SPK1 seed (iasl 6074 must
still FAIL). Scratch removed on exit. Exit 1 on any FAIL.
"""
import hashlib
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-val6035" / "harness"
LIVE = ROOT / "scripts" / "check-acpi.py"
CAMPFIX = ROOT / "patches" / "check-acpi-campfix.patch"
PATCH6035 = ROOT / "patches" / "check-acpi-6035fix.patch"
DSLS = {n: ROOT / f"acpi/{n}/a71-{n}.dsl" for n in ("merged6", "merged7", "merged8")}
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def run_checker(script, dsl):
    r = subprocess.run(["python3", str(script), str(dsl)], cwd=ROOT,
                       capture_output=True, text=True, timeout=900)
    return r.returncode, r.stdout + r.stderr


def apply_patch(workdir, patch):
    r = subprocess.run(["patch", "-p1", "--batch", "-i", str(patch)],
                       cwd=workdir, capture_output=True, text=True)
    return r.returncode


def build(variant, campfix):
    wd = SCRATCH / variant
    (wd / "scripts").mkdir(parents=True)
    shutil.copy2(LIVE, wd / "scripts" / "check-acpi.py")
    if campfix:
        # skip if campfix already integrated into the live tree
        if "primary_filter" not in LIVE.read_text(errors="ignore"):
            rc = apply_patch(wd, CAMPFIX)
            if rc != 0:
                return None, rc
    # ponytail: skip if 6035 already integrated into live tree; patch
    # would otherwise apply reversed (-R) and strip the -vw 6035 arg.
    if '"-vw", "6035"' in LIVE.read_text(errors="ignore"):
        rc = 0
    else:
        rc = apply_patch(wd, PATCH6035)
    return wd / "scripts" / "check-acpi.py", rc


def summary(out):
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
    return tuple(int(x) for x in m.groups()) if m else None


def fail_lines(out):
    return [l for l in out.splitlines() if l.startswith("FAIL ")]


def main():
    live_text = LIVE.read_text(errors="ignore")
    live_camp = "primary_filter" in live_text
    live_6035 = '"-vw", "6035"' in live_text
    for p in [LIVE, CAMPFIX, PATCH6035, *DSLS.values()]:
        check(f"exists {p.relative_to(ROOT)}", p.exists())
    if fails:
        print(f"SUMMARY fails={len(fails)} result=FAIL")
        return 1

    if SCRATCH.exists():
        shutil.rmtree(SCRATCH)
    SCRATCH.mkdir(parents=True)
    try:
        stacked, rc1 = build("stacked", campfix=True)
        live6035, rc2 = build("live6035", campfix=False)
        stacked2, rc3 = build("stacked2", campfix=True)
        check("apply campfix+6035 rc0", rc1 == 0 and rc3 == 0, f"rc={rc1}/{rc3}")
        check("apply 6035-alone-to-live rc0", rc2 == 0, f"rc={rc2}")
        if not (stacked and live6035 and stacked2):
            print(f"SUMMARY fails={len(fails)} result=FAIL")
            return 1
        stext = stacked.read_text(errors="ignore")
        check("stacked has exactly one -vw 6035", stext.count('"-vw", "6035"') == 1)
        check("stacked byte-rebuild identical",
              stacked.read_bytes() == stacked2.read_bytes(),
              hashlib.sha256(stacked.read_bytes()).hexdigest()[:12])
        check("decompile site untouched (-d, no -vw)",
              '[iasl, "-d", "-p"' in stext)

        # merged8: live (6035 FAIL) vs live+6035 (6035 gone) vs stacked (0 FAIL)
        rc, live8 = run_checker(LIVE, DSLS["merged8"])
        if not live_6035:
            fl = [l for l in fail_lines(live8) if " iasl " in l]
            check("live merged8 iasl FAIL has 6035",
                  any("'6035'" in l for l in fl), f"rc={rc} {summary(live8)}")
        rc, out8 = run_checker(live6035, DSLS["merged8"])
        fl8 = fail_lines(out8)
        camp_only = len(fl8) == 1 and "extra-_SB.CAMP" in fl8[0] and "491" in fl8[0]
        zero_fail = (summary(out8) == (74, 0, 45) and rc == 0)
        if live_camp:
            check("live6035 merged8 stacked-verdict 74/0/45", zero_fail,
                  f"rc={rc} {summary(out8)}")
        else:
            check("live6035 merged8 CAMP491 only 72/1/46",
                  camp_only and summary(out8) == (72, 1, 46) and rc == 1,
                  f"rc={rc} {summary(out8)} fails={fl8[:1]}")
        check("live6035 merged8 no iasl FAIL / has iasl PASS",
              not any(" iasl " in l for l in fl8)
              and any(l.startswith("PASS iasl") for l in out8.splitlines()))
        rc, out8s = run_checker(stacked, DSLS["merged8"])
        check("stacked merged8 0 FAIL 74/0/45 rc0",
              rc == 0 and summary(out8s) == (74, 0, 45), f"rc={rc} {summary(out8s)}")

        # merged7/6: 6035 patch alone changes nothing (byte-identical output
        # on the same base); stacked==campfix on merged7/6.
        # campfix-only copy (no 6035): live + campfix patch only
        wd = SCRATCH / "campfixonly"; (wd / "scripts").mkdir(parents=True)
        shutil.copy2(LIVE, wd / "scripts" / "check-acpi.py")
        rc4 = 0 if live_camp else apply_patch(wd, CAMPFIX)
        campfix_only = wd / "scripts" / "check-acpi.py"
        check("campfix-only rebuild rc0", rc4 == 0, f"rc={rc4}")
        for dsl_name in ("merged7", "merged6"):
            rc_a, out_a = run_checker(campfix_only, DSLS[dsl_name])
            rc_b, out_b = run_checker(stacked, DSLS[dsl_name])
            check(f"stacked==campfix {dsl_name} identical output",
                  out_a == out_b and summary(out_b) == (74, 0, 45) and rc_b == 0,
                  f"rc={rc_b} {summary(out_b)}")
        rc_a, out_a = run_checker(LIVE, DSLS["merged7"])
        rc_b, out_b = run_checker(live6035, DSLS["merged7"])
        check("live6035==live merged7 identical output",
              out_a == out_b and rc_a == rc_b, f"rc={rc_b} {summary(out_b)}")
        if not live_camp and not live_6035:
            check("live merged7 baseline 72/1/46 CAMP-only",
                  summary(out_b) == (72, 1, 46) and rc_b == 1
                  and len(fail_lines(out_b)) == 1 and "491" in fail_lines(out_b)[0])

        # negative control: duplicate SPK1 block -> iasl 6074 must still FAIL
        lines = DSLS["merged8"].read_text(errors="ignore").splitlines()
        start = next(i for i, l in enumerate(lines)
                     if re.search(r"\bDevice\s*\(\s*SPK1\s*\)", l))
        depth, end, started = 0, None, False
        for i in range(start, len(lines)):
            for ch in lines[i]:
                if ch == "{":
                    depth, started = depth + 1, True
                elif ch == "}":
                    depth -= 1
            if started and depth == 0:
                end = i
                break
        seed_lines = lines[:end + 1] + lines[start:end + 1] + lines[end + 1:]
        seed = SCRATCH / "seed-dup-spk1.dsl"
        seed.write_text("\n".join(seed_lines) + "\n")
        rc, out_seed = run_checker(stacked, seed)
        fl_seed = [l for l in fail_lines(out_seed) if " iasl " in l]
        check("seed stacked rc1", rc == 1, f"{summary(out_seed)}")
        check("seed iasl FAIL codes include 6074 (not suppressed)",
              any("'6074'" in l for l in fl_seed))
        check("seed iasl FAIL codes exclude 6035 (suppression narrow)",
              bool(fl_seed) and all("'6035'" not in l for l in fl_seed))
        check("seed duplicate _SB.SPK1 FAIL",
              any("duplicate _SB.SPK1 " in l or "duplicate _SB.SPK1 defined" in l
                  for l in fail_lines(out_seed)))
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        try:
            SCRATCH.parent.rmdir()  # only if empty (own scratch root)
        except OSError:
            pass
    cleaned = not SCRATCH.exists()
    check("scratch cleaned", cleaned)
    print(f"SUMMARY fails={len(fails)} result={'PASS' if not fails else 'FAIL'}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
