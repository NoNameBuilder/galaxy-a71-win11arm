#!/usr/bin/env python3
"""Harness for FUZZFIX13 (host-only, stdlib; flash-plan.py executes nothing).

Default: FLASHPLAN1 baselines verbatim (bisect rc0 + plan tokens, boot16 rc0,
scratch flipped-copy rc1 unknown-sha, --json parses table_match=true,
nonexistent rc1 clean) PLUS fuzz-fix spots: uppercase-sha scratch table ->
rc2 malformed-line (fail closed, no Traceback), sparse oversize img -> rc1
refused before hashing, PATH-stub heimdall/adb zero calls. Scratch only
tmp/phase-fuzzfix13/, self-cleans every exit.

--seed: copies flash-plan.py + flash-a71-boot.sh into scratch tree, flips
the bisect sha-prefix token (c4ff708b -> 04ff708b) in the SCRATCH table
copy only; scratch planner on production bisect img must FAIL rc1
(expected; harness exits 1). Production files untouched.

Exit: 0 PASS, 1 FAIL (seed: 1 = seeded refusal detected, expected),
2 BLOCKED (missing required input).
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fuzzfix13"
BISECT = ROOT / "out" / "Mu-a71-boot-bisect.img"
BOOT16 = ROOT / "out" / "Mu-a71-boot16-fd16.img"
PLAN = ROOT / "scripts" / "flash-plan.py"
FLASH_SH = ROOT / "scripts" / "flash-a71-boot.sh"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
BOOT16_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"

FAILS = []
CHECKS = 0
STUBLOG = SCRATCH / "stub.log"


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


def stub_env():
    bin_dir = SCRATCH / "bin"
    bin_dir.mkdir(parents=True, exist_ok=True)
    for name in ("heimdall", "adb"):
        stub = bin_dir / name
        stub.write_text(f"#!/bin/sh\nprintf 'STUBCALL {name} %s\\n' \"$*\" >> '{STUBLOG}'\nexit 99\n")
        stub.chmod(0o755)
    env = dict(os.environ)
    env["PATH"] = str(bin_dir) + os.pathsep + env.get("PATH", "")
    return env


def stub_calls():
    return len(STUBLOG.read_text().splitlines()) if STUBLOG.exists() else 0


def run_plan(img, extra=(), planner=None, env=None):
    cmd = ["nice", "-n", "10", "python3", str(planner or PLAN), str(img), *extra]
    p = subprocess.run(cmd, cwd=ROOT, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                       text=True, timeout=10)
    return p.returncode, p.stdout or ""


def cleanup():
    if SCRATCH.is_dir():
        shutil.rmtree(SCRATCH, ignore_errors=True)
    print(f"cleaned {SCRATCH} exists={SCRATCH.exists()}")
    return not SCRATCH.exists()


def untouched(watched):
    return all(sha(p) == before for p, before in watched.items())


def scratch_tree(name, transform):
    tree = SCRATCH / name / "scripts"
    tree.mkdir(parents=True, exist_ok=True)
    scratch_plan = tree / "flash-plan.py"
    scratch_flash = tree / "flash-a71-boot.sh"
    shutil.copyfile(PLAN, scratch_plan)
    scratch_flash.write_text(transform(FLASH_SH.read_text()))
    return scratch_plan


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
        env = stub_env()
        rc = run_seed(watched, env) if args.seed else run_default(watched, env)
    finally:
        if not cleanup():
            print("FAIL cleanup: scratch still exists")
            FAILS.append("cleanup")
    return rc


def run_default(watched, env):
    rel_bisect = "out/Mu-a71-boot-bisect.img"
    rc, out = run_plan(rel_bisect, env=env)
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

    rc, out = run_plan("out/Mu-a71-boot16-fd16.img", env=env)
    print(out.rstrip())
    check("boot16 plan rc0", rc == 0, f"rc={rc}")
    check("boot16 exact sha in plan", BOOT16_SHA in out)
    check("boot16 no Traceback", "Traceback" not in out)

    SCRATCH.mkdir(parents=True, exist_ok=True)
    flipped = SCRATCH / "Mu-a71-boot-bisect-flipped.img"
    data = bytearray(BISECT.read_bytes())
    data[0] ^= 0xFF
    flipped.write_bytes(bytes(data))
    rc, out = run_plan(flipped, env=env)
    print(out.rstrip())
    check("flipped-copy rc1", rc == 1, f"rc={rc}")
    check("flipped-copy unknown-sha", "unknown-sha" in out)
    check("flipped-copy PLAN-REFUSE", "PLAN-REFUSE" in out)
    check("flipped-copy no Traceback", "Traceback" not in out)

    rc, out = run_plan(rel_bisect, extra=("--json",), env=env)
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

    rc, out = run_plan("out/no-such-boot.img", env=env)
    print(out.rstrip())
    check("nonexistent img rc1", rc == 1, f"rc={rc}")
    check("nonexistent no Traceback", "Traceback" not in out)

    # FUZZFIX13 spot: uppercase sha in scratch table -> fail-closed rc2
    upper_plan = scratch_tree("upper-tree", lambda t: t.replace(BISECT_SHA, BISECT_SHA.upper()))
    rc, out = run_plan(BISECT, planner=upper_plan, env=env)
    print(out.rstrip())
    print(f"UPPERCASE-TABLE token: rc={rc} malformed={'malformed known-sha table line' in out}")
    check("uppercase-table rc2", rc == 2, f"rc={rc}")
    check("uppercase-table malformed-line token", "malformed known-sha table line" in out)
    check("uppercase-table no Traceback", "Traceback" not in out)

    # FUZZFIX13 spot: sparse oversize refused before hashing (rc1, fast)
    sparse = SCRATCH / "Mu-a71-boot-bisect.img"
    with open(sparse, "wb") as f:
        f.truncate(16 * 1024 * 1024)
    rc, out = run_plan(sparse, env=env)
    print(out.rstrip())
    check("oversize-sparse rc1", rc == 1, f"rc={rc}")
    check("oversize-sparse token", "oversize image" in out)
    check("oversize-sparse no Traceback", "Traceback" not in out)

    check("stub heimdall/adb zero calls", stub_calls() == 0, f"calls={stub_calls()}")
    check("production files untouched", untouched(watched))
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


def run_seed(watched, env):
    flipped_tok = "0" + BISECT_SHA[1:8]  # c4ff708b -> 04ff708b (sha-prefix token flip)
    check("seed: bisect sha-prefix token present once-ish in table",
          FLASH_SH.read_text().count(BISECT_SHA) == 1 and FLASH_SH.read_text().count("c4ff708b") == 1)
    scratch_plan = scratch_tree("seedtree", lambda t: t.replace(BISECT_SHA, flipped_tok + BISECT_SHA[8:]))
    print(f"seed: flipped sha-prefix c4ff708b->{flipped_tok} in scratch copy")
    rc, out = run_plan(BISECT, planner=scratch_plan, env=env)
    print(out.rstrip())
    check("seed: plan FAIL rc1 (sha mismatch vs flipped table)", rc == 1, f"rc={rc}")
    check("seed: PLAN-REFUSE unknown-sha", "PLAN-REFUSE" in out and "unknown-sha" in out)
    check("seed: no Traceback", "Traceback" not in out)
    check("seed: stub heimdall/adb zero calls", stub_calls() == 0, f"calls={stub_calls()}")
    check("seed: production files untouched", untouched(watched))
    detected = (FAILS == [] and rc == 1)
    print(f"RESULT {'FAIL' if detected else 'PASS'} (seed): {len(FAILS)} harness failure(s), "
          f"{CHECKS} checks" + (" - expected (seeded refusal detected)" if detected else " - UNEXPECTED"))
    return 1 if detected else 0


if __name__ == "__main__":
    sys.exit(main())
