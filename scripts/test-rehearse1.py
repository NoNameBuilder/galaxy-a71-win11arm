#!/usr/bin/env python3
"""Live harness for scripts/rehearse-winpe-deploy.py (scratch only).

Default: run rehearsal in fresh run1 + run2 workdirs, assert REHEARSAL-PASS
and equal ENTRYTABLE-HASH/ENTRY lines (idempotence); rerun run1 -> clean
REHEARSAL-FAIL step2 rc1; workdir under out/ -> rc1, nothing created.
--seed: copy rehearsal script into scratch, flip 458786->458787, run it;
expect-success assert must FAIL -> harness rc1 (as designed).
Scratch tmp/phase-rehearse1/ removed at exit; absent-after-cleanup checked.
Missing-prereq (PATH) test SKIPPED: tools are found by ROOT/scripts path
with sys.executable, so PATH stripping cannot remove them without renaming
real scripts (artificial/destructive) — stated skip, not faked.
Stdlib only. Exit 0 PASS / 1 FAIL.
"""
import argparse, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = (ROOT / "tmp" / "phase-rehearse1").resolve()
FAILURES = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS; CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""), flush=True)
    if not ok: FAILURES.append(name)
    return ok


def run(args, **kw):
    exe = shutil.which("nice")
    cmd = ([exe, "-n", "10"] if exe else []) + [sys.executable] + [str(a) for a in args]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60, **kw)
    for ln in (r.stdout + r.stderr).splitlines(): print("  | " + ln, flush=True)
    return r


def cleanup():
    shutil.rmtree(SCRATCH, ignore_errors=True)
    check("cleanup scratch absent", not SCRATCH.exists(), str(SCRATCH))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); a = ap.parse_args()
    shutil.rmtree(SCRATCH, ignore_errors=True); SCRATCH.mkdir(parents=True)
    try:
        if a.seed:
            seeddir = SCRATCH / "seedcopy" / "scripts"; seeddir.mkdir(parents=True)
            src = ROOT / "scripts" / "rehearse-winpe-deploy.py"
            dst = seeddir / "rehearse-winpe-deploy.py"
            txt = src.read_text()
            check("seed token present in rehearsal script", "458786" in txt)
            dst.write_text(txt.replace("458786", "458787"))
            r = run([dst, "--workdir", SCRATCH / "seed-run"])
            # Expect-success assert: flipped expectation must make it fail.
            check("seed rehearsal REHEARSAL-PASS (expect FAIL by design)",
                  r.returncode == 0 and "REHEARSAL-PASS" in r.stdout, f"rc={r.returncode}")
            check("seed no traceback", "Traceback" not in (r.stdout + r.stderr))
        else:
            outs = []
            for run_name in ("run1", "run2"):
                wd = SCRATCH / run_name
                r = run([ROOT / "scripts" / "rehearse-winpe-deploy.py", "--workdir", wd])
                outs.append(r)
                check(f"{run_name} rc0", r.returncode == 0, f"rc={r.returncode}")
                check(f"{run_name} REHEARSAL-PASS", "REHEARSAL-PASS" in r.stdout)
                for n in range(1, 6):
                    check(f"{run_name} STEP{n}-PASS", f"STEP{n}-PASS" in r.stdout)
                check(f"{run_name} no traceback", "Traceback" not in (r.stdout + r.stderr))
                check(f"{run_name} backup+image exist",
                      (wd / "disk.img.bak-gpt").is_file() and (wd / "disk.img").is_file())
                check(f"{run_name} prod dry-run wrote nothing", not (wd / "prod.img").exists())
            def field(r, pat):
                m = re.search(pat, r.stdout); return m.group(1) if m else None
            h1, h2 = (field(r, r"ENTRYTABLE-HASH sha256=([0-9a-f]+)") for r in outs)
            check("idempotence entry-table hash equal", bool(h1) and h1 == h2, f"{h1} vs {h2}")
            e1 = [ln for ln in outs[0].stdout.splitlines() if ln.startswith("ENTRY ")]
            e2 = [ln for ln in outs[1].stdout.splitlines() if ln.startswith("ENTRY ")]
            check("idempotence ENTRY lines equal", e1 == e2 and len(e1) == 3, f"{e1} vs {e2}")
            for ln in e1: print("FINAL " + ln)
            print(f"ENTRYTABLE-HASH sha256={h1}")
            # Rerun same workdir: pe exists -> deploy step fails clean.
            r = run([ROOT / "scripts" / "rehearse-winpe-deploy.py", "--workdir", SCRATCH / "run1"])
            check("rerun rc1", r.returncode == 1, f"rc={r.returncode}")
            check("rerun REHEARSAL-FAIL step2", "REHEARSAL-FAIL step2" in r.stdout, r.stdout[-400:])
            check("rerun no REHEARSAL-PASS", "REHEARSAL-PASS" not in r.stdout)
            check("rerun no traceback", "Traceback" not in (r.stdout + r.stderr))
            # Workdir refusal under real out/.
            bad = ROOT / "out" / "phase-rehearse1-refuse-probe"
            pre = bad.exists()
            if not pre:
                r = run([ROOT / "scripts" / "rehearse-winpe-deploy.py", "--workdir", bad])
                check("out/ workdir rc1", r.returncode == 1, f"rc={r.returncode}")
                check("out/ workdir REHEARSAL-FAIL", "REHEARSAL-FAIL step0" in r.stdout)
                check("out/ workdir not created", not bad.exists())
            else:
                check("out/ workdir probe pre-absent", False, "probe path already exists, refusing to touch")
            print("SKIP missing-prereq PATH test: tools resolved by ROOT/scripts path, PATH strip artificial (see docstring)")
    finally:
        cleanup()
    print(f"CHECKS {CHECKS} FAILURES {len(FAILURES)} {FAILURES}")
    print("HARNESS-PASS" if not FAILURES else "HARNESS-FAIL")
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
