#!/usr/bin/env python3
"""Harness for FLASHREHEARSE1 (host-only, stdlib; stub heimdall only).

Default: runs scripts/rehearse-flash.py live on out/Mu-a71-boot15-fd15.img
(read-only input) in scratch tmp/phase-flashrehearse1/, asserts
REHEARSAL-PASS + stub flash total 0; workdir-outside-tmp refusal rc1;
missing-img rc1 clean (no Traceback). Scratch self-cleans every exit.

--seed: live run PASS, then flips BOOT token 16384->16385 in the scratch
stub copy (workdir/bin/heimdall; rehearsal reuses a pre-existing stub
verbatim instead of rebuilding it) and reruns rehearsal on the SAME
workdir: capture yields BOOT_bytes=67112960 != 67108864, so leg2 must
REHEARSAL-FAIL rc1. Production scripts/img untouched. Scratch cleaned.

Exit: 0 PASS, 1 FAIL (seed: 1 = seeded failure detected, expected),
2 BLOCKED (missing required input).
"""
import argparse
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-flashrehearse1"
IMG = ROOT / "out" / "Mu-a71-boot15-fd15.img"
REHEARSE = ROOT / "scripts" / "rehearse-flash.py"

FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def run_rehearse(img, workdir):
    cmd = ["nice", "-n", "10", "python3", str(REHEARSE),
           "--img", str(img), "--workdir", str(workdir)]
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, timeout=55)
    return p.returncode, p.stdout or ""


def stub_counts(workdir):
    log = workdir / "stub.log"
    c = {"print-pit": 0, "detect": 0, "flash": 0, "other": 0}
    if log.is_file():
        for line in log.read_text(errors="replace").splitlines():
            for k in c:
                if f"kind={k} " in line or line.rstrip().endswith(f"kind={k}"):
                    c[k] += 1
    return c


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")
    return not SCRATCH.exists()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip stub BOOT token 16384->16385; rehearsal rerun must FAIL rc1")
    args = ap.parse_args()
    if not IMG.is_file() or not REHEARSE.is_file():
        print(f"BLOCKED: img={IMG.is_file()} rehearse={REHEARSE.is_file()}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    img_before, rehearse_before = sha(IMG), sha(REHEARSE)
    try:
        if args.seed:
            return run_seed(img_before, rehearse_before)
        return run_default(img_before, rehearse_before)
    finally:
        ok = cleanup()
        if not ok:
            print("FAIL cleanup: scratch still exists")
            FAILS.append("cleanup")


def run_default(img_before, rehearse_before):
    workdir = SCRATCH / "work"
    rc, out = run_rehearse(IMG, workdir)
    print(out.rstrip())
    check("live rehearsal rc0", rc == 0, f"rc={rc}")
    check("live rehearsal REHEARSAL-PASS", "REHEARSAL-PASS" in out)
    check("live rehearsal no Traceback", "Traceback" not in out)
    check("live stub_flash=0 token", "stub_flash=0" in out)
    c = stub_counts(workdir)
    print(f"stub counts: {c}")
    check("stub.log flash total 0", c["flash"] == 0, str(c))
    check("stub.log print-pit total 1", c["print-pit"] == 1, str(c))
    check("stub.log detect total 1", c["detect"] == 1, str(c))

    outside = ROOT / "tmp-outside-probe"
    rc, out = run_rehearse(IMG, outside)
    print(out.rstrip())
    check("workdir outside tmp/ rc1", rc == 1, f"rc={rc}")
    check("outside refusal names tmp/", "under project tmp/" in out)
    check("outside workdir not created", not outside.exists())
    check("outside refusal no Traceback", "Traceback" not in out)

    rc, out = run_rehearse(ROOT / "out" / "no-such-boot.img", SCRATCH / "work-missing")
    print(out.rstrip())
    check("missing img rc1", rc == 1, f"rc={rc}")
    check("missing img clean refuse", "image not found" in out, out[:200])
    check("missing img no Traceback", "Traceback" not in out)

    check("img untouched", sha(IMG) == img_before)
    check("rehearse script untouched", sha(REHEARSE) == rehearse_before)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


def run_seed(img_before, rehearse_before):
    workdir = SCRATCH / "work"
    rc, out = run_rehearse(IMG, workdir)
    print(out.rstrip())
    check("seed prereq: live rehearsal PASS", rc == 0 and "REHEARSAL-PASS" in out, f"rc={rc}")
    stub = workdir / "bin" / "heimdall"
    check("seed: stub copy exists", stub.is_file())
    if not stub.is_file():
        print(f"RESULT FAIL (seed): {len(FAILS)} failure(s), {CHECKS} checks")
        return 1
    text = stub.read_text()
    flipped = text.replace("16384", "16385")
    check("seed: BOOT token flipped 16384->16385 in stub copy",
          flipped != text and flipped.count("16385") == 1 and "16384" not in flipped)
    stub.write_text(flipped)
    print(f"seed: flipped token in {stub}; rerunning rehearsal same workdir "
          f"(stub reused verbatim, not rebuilt)")
    rc, out = run_rehearse(IMG, workdir)
    print(out.rstrip())
    check("seed: rehearsal FAIL rc1", rc == 1, f"rc={rc}")
    check("seed: REHEARSAL-FAIL leg2", "REHEARSAL-FAIL leg2" in out)
    check("seed: BOOT_bytes=67112960 seen", "67112960" in out)
    check("seed: no Traceback", "Traceback" not in out)
    c = stub_counts(workdir)
    print(f"seed stub counts (cumulative): {c}")
    check("seed: stub flash total still 0", c["flash"] == 0, str(c))
    check("seed: rehearsal script untouched", sha(REHEARSE) == rehearse_before)
    check("seed: img untouched", sha(IMG) == img_before)
    detected = bool(FAILS == [] and rc == 1)
    print(f"RESULT {'FAIL' if detected else 'PASS'} (seed): "
          f"{len(FAILS)} harness failure(s), {CHECKS} checks"
          + (" - expected (seeded rehearsal failure detected)" if detected else " - UNEXPECTED"))
    return 1 if detected else 0


if __name__ == "__main__":
    sys.exit(main())
