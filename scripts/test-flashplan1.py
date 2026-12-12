#!/usr/bin/env python3
"""Harness for FLASHPLAN1 (host-only, stdlib; flash-plan.py executes nothing).

Default: live runs of scripts/flash-plan.py —
 bisect img rc0 (exact sha + PITGO execute line + photograph step in plan),
 boot16 img rc0, scratch flipped-copy img rc1 unknown-sha,
 --json parses (json.loads) with table_match true, nonexistent img rc1
 clean (no Traceback). Scratch only tmp/phase-flashplan1/, self-cleans.

--seed: copies flash-plan.py + flash-a71-boot.sh into scratch tree
(tmp/phase-flashplan1/seedtree/scripts/), flips the bisect sha-prefix
token (c4ff708b -> 0cff708b) in the SCRATCH table copy only, then runs
the scratch planner on the production bisect img: table sha no longer
matches live sha -> must PLAN-REFUSE rc1 (seed detected, exits 1).
Production files untouched.

Exit: 0 PASS, 1 FAIL (seed: 1 = seeded failure detected, expected),
2 BLOCKED (missing required input).
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-flashplan1"
BISECT = ROOT / "out" / "Mu-a71-boot-bisect.img"
BOOT16 = ROOT / "out" / "Mu-a71-boot16-fd16.img"
PLAN = ROOT / "scripts" / "flash-plan.py"
FLASH_SH = ROOT / "scripts" / "flash-a71-boot.sh"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
BOOT16_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"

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
    if not p.is_file():
        return None
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_plan(img, extra=(), planner=None):
    cmd = ["nice", "-n", "10", "python3", str(planner or PLAN), str(img), *extra]
    p = subprocess.run(cmd, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, timeout=55)
    return p.returncode, p.stdout or ""


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")
    return not SCRATCH.exists()


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip bisect sha-prefix token in scratch table copy; plan must FAIL rc1")
    args = ap.parse_args()
    if not (BISECT.is_file() and BOOT16.is_file() and PLAN.is_file() and FLASH_SH.is_file()):
        print(f"BLOCKED: bisect={BISECT.is_file()} boot16={BOOT16.is_file()} "
              f"plan={PLAN.is_file()} flash_sh={FLASH_SH.is_file()}", file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    watched = {BISECT: sha(BISECT), BOOT16: sha(BOOT16), PLAN: sha(PLAN), FLASH_SH: sha(FLASH_SH)}
    try:
        rc = run_seed(watched) if args.seed else run_default(watched)
    finally:
        if not cleanup():
            print("FAIL cleanup: scratch still exists")
            FAILS.append("cleanup")
    return rc


def untouched(watched):
    return all(sha(p) == before for p, before in watched.items())


def run_default(watched):
    rel_bisect = "out/Mu-a71-boot-bisect.img"
    rc, out = run_plan(rel_bisect)
    print(out.rstrip())
    check("bisect plan rc0", rc == 0, f"rc={rc}")
    check("bisect exact sha in plan", BISECT_SHA in out)
    check("bisect PITGO execute line", f"PITGO=1 scripts/flash-a71-boot.sh {rel_bisect} --execute" in out)
    check("bisect photograph step", "photograph" in out and "PHOTO-INTAKE.md" in out)
    check("bisect capture-pit step", "scripts/capture-pit.sh" in out and "PIT-GO" in out)
    check("bisect detect step", "heimdall detect" in out)
    check("bisect size unknown-until-capture", "unknown-until-capture" in out)
    check("bisect WEB-EVIDENCE-NOT-DUMP hint", "WEB-EVIDENCE-NOT-DUMP" in out and "67108864" in out)
    check("bisect no Traceback", "Traceback" not in out)

    rc, out = run_plan("out/Mu-a71-boot16-fd16.img")
    print(out.rstrip())
    check("boot16 plan rc0", rc == 0, f"rc={rc}")
    check("boot16 exact sha in plan", BOOT16_SHA in out)
    check("boot16 no Traceback", "Traceback" not in out)

    # flipped copy in scratch: byte0 XOR 0xFF, renamed basename not in table
    SCRATCH.mkdir(parents=True, exist_ok=True)
    flipped = SCRATCH / "Mu-a71-boot-bisect-flipped.img"
    data = bytearray(BISECT.read_bytes())
    data[0] ^= 0xFF
    flipped.write_bytes(bytes(data))
    rc, out = run_plan(flipped)
    print(out.rstrip())
    check("flipped-copy rc1", rc == 1, f"rc={rc}")
    check("flipped-copy unknown-sha", "unknown-sha" in out)
    check("flipped-copy PLAN-REFUSE", "PLAN-REFUSE" in out)
    check("flipped-copy no Traceback", "Traceback" not in out)

    rc, out = run_plan(rel_bisect, extra=("--json",))
    print(out.rstrip())
    ok = False
    try:
        doc = json.loads(out)
        ok = (doc.get("table_match") is True and doc.get("sha256") == BISECT_SHA
              and doc.get("size") == BISECT.stat().st_size
              and isinstance(doc.get("steps"), list) and len(doc["steps"]) >= 8
              and any("photograph" in s for s in doc["steps"])
              and any("PITGO=1" in s for s in doc["steps"]))
    except Exception as e:
        print(f"json parse error: {e}")
    check("json rc0 + parses table_match=true sha/size/steps", rc == 0 and ok, f"rc={rc}")

    rc, out = run_plan("out/no-such-boot.img")
    print(out.rstrip())
    check("nonexistent img rc1", rc == 1, f"rc={rc}")
    check("nonexistent no Traceback", "Traceback" not in out)

    check("production files untouched", untouched(watched))
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


def run_seed(watched):
    tree = SCRATCH / "seedtree" / "scripts"
    tree.mkdir(parents=True, exist_ok=True)
    scratch_plan = tree / "flash-plan.py"
    scratch_flash = tree / "flash-a71-boot.sh"
    shutil.copyfile(PLAN, scratch_plan)
    text = FLASH_SH.read_text()
    flipped_tok = "0" + BISECT_SHA[1:8]  # c4ff708b -> 04ff708b (sha-prefix token flip)
    check("seed: bisect sha-prefix token present once-ish in table",
          text.count(BISECT_SHA) == 1 and text.count("c4ff708b") == 1)
    scratch_flash.write_text(text.replace(BISECT_SHA, flipped_tok + BISECT_SHA[8:]))
    print(f"seed: flipped sha-prefix c4ff708b->{flipped_tok} in scratch copy {scratch_flash}")
    rc, out = run_plan(BISECT, planner=scratch_plan)
    print(out.rstrip())
    check("seed: plan FAIL rc1 (sha mismatch vs flipped table)", rc == 1, f"rc={rc}")
    check("seed: PLAN-REFUSE unknown-sha", "PLAN-REFUSE" in out and "unknown-sha" in out)
    check("seed: no Traceback", "Traceback" not in out)
    check("seed: production files untouched", untouched(watched))
    detected = (FAILS == [] and rc == 1)
    print(f"RESULT {'FAIL' if detected else 'PASS'} (seed): {len(FAILS)} harness failure(s), "
          f"{CHECKS} checks" + (" - expected (seeded refusal detected)" if detected else " - UNEXPECTED"))
    return 1 if detected else 0


if __name__ == "__main__":
    sys.exit(main())
