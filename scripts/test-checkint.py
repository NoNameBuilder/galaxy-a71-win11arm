#!/usr/bin/env python3
"""CHECKINT harness (stdlib): live checker integrates campfix + 6035fix.

Runs live scripts/check-acpi.py on acpi/merged6|7|8 DSLs (tracked,
read-only), asserts rc0 + SUMMARY 74/0/45 + CAMP PASS line, then a
CAMP IRQ 491->492 seed (tmp DSL copy under tmp/phase-checkint/) must
FAIL rc1. If a tracked DSL is absent (sparse-pruned checkout), falls
back to `git show HEAD:<path>` into the same scratch dir; no git op
runs when the files are present. Scratch removed on exit.
Exit 1 on any FAIL.
"""
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-checkint"
LIVE = ROOT / "scripts" / "check-acpi.py"
NAMES = ("merged6", "merged7", "merged8")
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def run_checker(dsl):
    r = subprocess.run(["python3", str(LIVE), str(dsl)], cwd=ROOT,
                       capture_output=True, text=True, timeout=900)
    return r.returncode, r.stdout + r.stderr


def summary(out):
    m = re.search(r"SUMMARY pass=(\d+) fail=(\d+) warn=(\d+)", out)
    return tuple(int(x) for x in m.groups()) if m else None


def main():
    check("exists scripts/check-acpi.py", LIVE.exists())
    if not LIVE.exists():
        print(f"SUMMARY fails={len(fails)} result=FAIL")
        return 1
    text = LIVE.read_text(errors="ignore")
    try:
        compile(text, str(LIVE), "exec")
        ok = True
    except SyntaxError as e:
        ok, text_err = False, e
    check("live checker compiles", ok, "" if ok else str(text_err))
    check("campfix integrated (primary_filter)", "primary_filter" in text)
    check("6035fix integrated (exactly one -vw 6035 iasl compile)",
          text.count('"-vw", "6035"') == 1)
    print(f"INFO live sha256={hashlib.sha256(LIVE.read_bytes()).hexdigest()}")

    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = None
    try:
        with tempfile.TemporaryDirectory(dir=SCRATCH) as td:
            td = Path(td)
            dsl_paths = {}
            for n in NAMES:
                rel = f"acpi/{n}/a71-{n}.dsl"
                p = ROOT / rel
                if p.exists():
                    dsl_paths[n] = p
                else:
                    # sparse-pruned fallback: materialise from HEAD
                    r = subprocess.run(["git", "show", f"HEAD:{rel}"],
                                       cwd=ROOT, capture_output=True, text=True)
                    check(f"{rel} present or git-show fallback", r.returncode == 0,
                          f"git rc={r.returncode}")
                    p = td / f"a71-{n}.dsl"
                    p.write_text(r.stdout)
                    dsl_paths[n] = p
            base8 = None
            for n in NAMES:
                rc, out = run_checker(dsl_paths[n])
                check(f"{n} rc0 74/0/45", rc == 0 and summary(out) == (74, 0, 45),
                      f"rc={rc} {summary(out)}")
                check(f"{n} CAMP PASS exact gic-n=3",
                      any(l.startswith("PASS irq-complete _SB.CAMP exact gic-n=3")
                          for l in out.splitlines()))
                check(f"{n} RESULT PASS", "RESULT PASS" in out)
                if n == "merged8":
                    base8 = dsl_paths[n].read_text(errors="ignore").splitlines()

            # negative control: CAMP IRQ 491 -> 492 must FAIL rc1
            start = next(i for i, l in enumerate(base8)
                         if re.search(r"\bDevice\s*\(\s*CAMP\s*\)", l))
            idx = next(i for i in range(start, min(start + 200, len(base8)))
                       if "0x000001EB" in base8[i])
            seed = list(base8)
            seed[idx] = seed[idx].replace("0x000001EB", "0x000001EC")
            seed_path = td / "seed-camp492.dsl"
            seed_path.write_text("\n".join(seed) + "\n")
            rc, out = run_checker(seed_path)
            check("seed CAMP 491->492 rc1", rc == 1, f"{summary(out)}")
            check("seed CAMP FAIL missing ACPI 491",
                  any(l.startswith("FAIL irq-complete missing-_SB.CAMP ACPI=[491]")
                      for l in out.splitlines()))
    finally:
        try:
            SCRATCH.rmdir()  # only if empty (own scratch root)
        except OSError:
            pass
    check("harness scratch cleaned (seed copy removed)",
          seed_path is None or not seed_path.exists())
    print(f"SUMMARY fails={len(fails)} result={'PASS' if not fails else 'FAIL'}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
