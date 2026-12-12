#!/usr/bin/env python3
"""Live harness for scripts/rehearse-production.py (scratch only, stdlib).

SEAMFIX1: verdict must now be full PASS (rc0 REHEARSAL-PASS steps=6,
STEP4-PASS deploy creates pe; no INTEGRATION-SEAM) -- both fresh runs
must agree; STEP1-6 must pass, ENTRY lines + entry-table hash identical.
Rerun run1 -> clean REHEARSAL-FAIL step2 rc1 (prodimg out exists, no --force).
Workdir outside allowed scratch -> rc1 step0, nothing created.
--seed: copy rehearsal script into scratch, flip userdata_first token
1058850 -> 1058851; expect-success assert must FAIL -> harness rc1.
Scratch removed at exit; absent-after-cleanup checked. Exit 0 PASS / 1 FAIL.
"""
import argparse, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = (ROOT / "tmp" / "phase-prod-rehearse2").resolve()
SCRIPTS = ROOT / "scripts"
FAILURES = []
CHECKS = 0
EXPECTED_ENTRY = [
    "ENTRY idx=0 name=ESP first=34 last=1048609 sectors=1048576",
    "ENTRY idx=1 name=Windows first=1048610 last=1058849 sectors=10240",
    "ENTRY idx=2 name=userdata first=1058850 last=1060897 sectors=2048",
    "ENTRY idx=3 name=pe first=1060898 last=2699229 sectors=1638332",
]


def check(name, ok, detail=""):
    global CHECKS; CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""), flush=True)
    if not ok: FAILURES.append(name)
    return ok


def run(args):
    exe = shutil.which("nice")
    cmd = ([exe, "-n", "10"] if exe else []) + [sys.executable] + [str(a) for a in args]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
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
            src = SCRIPTS / "rehearse-production.py"
            dst = seeddir / "rehearse-production.py"
            txt = src.read_text()
            check("seed token present in rehearsal script", "1058850" in txt)
            dst.write_text(txt.replace("1058850", "1058851"))
            r = run([dst, "--workdir", SCRATCH / "seed-run"])
            check("seed rehearsal REHEARSAL-PASS (expect FAIL by design)",
                  r.returncode == 0 and "REHEARSAL-PASS" in r.stdout, f"rc={r.returncode}")
            check("seed clean REHEARSAL-FAIL rc1", r.returncode == 1 and "REHEARSAL-FAIL step3" in r.stdout,
                  r.stdout[-300:])
            check("seed no traceback", "Traceback" not in (r.stdout + r.stderr))
        else:
            outs, modes = [], []
            for run_name in ("run1", "run2"):
                wd = SCRATCH / run_name
                r = run([SCRIPTS / "rehearse-production.py", "--workdir", wd])
                outs.append(r)
                clean = (r.returncode == 0 and "REHEARSAL-PASS steps=6" in r.stdout
                         and "STEP4-PASS" in r.stdout)
                modes.append("PASS" if clean else "OTHER")
                check(f"{run_name} verdict PASS (seam closed)", clean,
                      f"rc={r.returncode} tail={r.stdout[-300:]}")
                check(f"{run_name} no INTEGRATION-SEAM", "INTEGRATION-SEAM" not in r.stdout)
                check(f"{run_name} STEP4 deploy rc0 pe created", "STEP4-PASS" in r.stdout
                      and "pe created by deploy" in r.stdout)
                for n in (1, 2, 3, 5, 6):
                    check(f"{run_name} STEP{n}-PASS", f"STEP{n}-PASS" in r.stdout)
                check(f"{run_name} STEP3 window rule quoted", "STEP3-SHA" in r.stdout
                      and "window=min(ISO size,Windows capacity)" in r.stdout)
                m = re.search(r"STEP3-SHA windows_slice_sha256=([0-9a-f]+) iso_sha256=([0-9a-f]+)", r.stdout)
                check(f"{run_name} windows slice sha == ISO sha", bool(m) and m.group(1) == m.group(2),
                      r.stdout[-300:])
                m5 = re.search(r"STEP5-SHA pe_slice_sha256=([0-9a-f]+) pe_image_sha256=([0-9a-f]+)", r.stdout)
                check(f"{run_name} pe slice sha == pe-image sha", bool(m5) and m5.group(1) == m5.group(2))
                check(f"{run_name} no traceback", "Traceback" not in (r.stdout + r.stderr))
                check(f"{run_name} img exists size 1382023168",
                      (wd / "prod.img").is_file() and (wd / "prod.img").stat().st_size == 1382023168)
                e = [ln for ln in r.stdout.splitlines() if ln.startswith("ENTRY ")]
                check(f"{run_name} ENTRY lines match plan", e == EXPECTED_ENTRY, str(e))
            check("run1/run2 verdicts agree", modes[0] == modes[1] == modes[0] and modes[0] != "OTHER",
                  str(modes))
            print(f"VERDICT mode={modes[0]}")
            def field(r, pat):
                m = re.search(pat, r.stdout); return m.group(1) if m else None
            h1, h2 = (field(r, r"ENTRYTABLE-HASH sha256=([0-9a-f]+)") for r in outs)
            check("idempotence entry-table hash equal", bool(h1) and h1 == h2, f"{h1} vs {h2}")
            # Rerun same workdir: prodimg out exists (no --force) -> step2 clean FAIL.
            r = run([SCRIPTS / "rehearse-production.py", "--workdir", SCRATCH / "run1"])
            check("rerun rc1", r.returncode == 1, f"rc={r.returncode}")
            check("rerun REHEARSAL-FAIL step2", "REHEARSAL-FAIL step2" in r.stdout, r.stdout[-400:])
            check("rerun no REHEARSAL-PASS", "REHEARSAL-PASS" not in r.stdout)
            check("rerun no traceback", "Traceback" not in (r.stdout + r.stderr))
            # Workdir outside scratch tmp.
            bad = ROOT / "out" / "phase-prod-rehearse2-refuse-probe"
            if not bad.exists():
                r = run([SCRIPTS / "rehearse-production.py", "--workdir", bad])
                check("outside-tmp workdir rc1", r.returncode == 1, f"rc={r.returncode}")
                check("outside-tmp REHEARSAL-FAIL step0", "REHEARSAL-FAIL step0" in r.stdout)
                check("outside-tmp not created", not bad.exists())
            else:
                check("outside-tmp probe pre-absent", False, "probe path already exists, refusing to touch")
    finally:
        cleanup()
    print(f"CHECKS {CHECKS} FAILURES {len(FAILURES)} {FAILURES}")
    print("HARNESS-PASS" if not FAILURES else "HARNESS-FAIL")
    return 0 if not FAILURES else 1


if __name__ == "__main__":
    sys.exit(main())
