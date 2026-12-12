#!/usr/bin/env python3
"""Harness for FUZZFIX38 (host-only, stdlib; flash-plan.py executes nothing).

Default: live spots (guide candidate rows subset of the live
flash-a71-boot.sh case table + planner entries token equal to the live
sh entry count; bisect plan rc0 with exact sha; boot16 rc0; scratch
malformed-copy table -> rc2 malformed-line token; sparse >8MiB scratch
img -> rc1 oversize before hashing; stub heimdall/adb zero calls).
Scratch only tmp/phase-fuzzfix38/, self-cleans every exit.

--seed: flips the bisect sha-prefix token (c4ff708b -> 04ff708b) in a
scratch table copy only; scratch planner on the production bisect img
must FAIL rc1 (expected; harness exits 1). Production files untouched.

Exit: 0 PASS, 1 FAIL (seed: 1 = seeded refusal detected, expected),
2 BLOCKED (missing required input).
"""
import argparse
import hashlib
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fuzzfix38"
BISECT = ROOT / "out" / "Mu-a71-boot-bisect.img"
BOOT16 = ROOT / "out" / "Mu-a71-boot16-fd16.img"
PLAN = ROOT / "scripts" / "flash-plan.py"
FLASH_SH = ROOT / "scripts" / "flash-a71-boot.sh"
GUIDE = ROOT / "TEST-GUIDE.md"
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
BOOT16_SHA = "daf48e92b02f971b05ef127f0d384d13c80e126b0bbb2a70f33b186bc7dc398a"
ENTRY_RE = re.compile(r'^\s*([A-Za-z0-9_.-]+\.img)\)\s*EXPECTED="([0-9a-f]{64})"\s*;;\s*$', re.M)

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


def live_entries():
    return dict(ENTRY_RE.findall(FLASH_SH.read_text()))


def guide_candidates():
    lines = GUIDE.read_text(errors="strict").splitlines()
    start = next(i for i, ln in enumerate(lines) if "CANDIDATE IMAGES" in ln)
    rows = []
    for ln in lines[start + 1:]:
        if ln.startswith("### "):
            break
        m = re.search(r'^\| `out/([^`]+)`.*`([0-9a-f]{64})`', ln)
        if m:
            rows.append(m.groups())
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip bisect sha-prefix token in scratch table copy; plan must FAIL rc1")
    args = ap.parse_args()
    required = (BISECT, BOOT16, PLAN, FLASH_SH, GUIDE)
    if not all(p.is_file() for p in required):
        print("BLOCKED: " + " ".join(f"{p.name}={p.is_file()}" for p in required), file=sys.stderr)
        return 2
    if ROOT.resolve() not in SCRATCH.resolve().parents:
        print(f"BLOCKED: scratch escapes project: {SCRATCH}", file=sys.stderr)
        return 2
    watched = {p: sha(p) for p in required}
    try:
        env = stub_env()
        rc = run_seed(watched, env) if args.seed else run_default(watched, env)
    finally:
        clean_ok = cleanup()
    if not clean_ok:
        print("FAIL cleanup: scratch still exists")
        return 1
    return rc


def run_default(watched, env):
    entries = live_entries()
    cand = guide_candidates()
    subset = bool(cand) and all(entries.get(n) == s for n, s in cand)
    print(f"GUIDE tokens: sh_entries={len(entries)} guide_candidate_rows={len(cand)} guide_subset_equal={1 if subset else 0}")
    check("guide candidate rows subset of live sh table", subset)
    check("live sh table non-empty", len(entries) > 0, f"entries={len(entries)}")

    rel_bisect = "out/Mu-a71-boot-bisect.img"
    rc, out = run_plan(rel_bisect, env=env)
    print(out.rstrip())
    check("bisect plan rc0", rc == 0, f"rc={rc}")
    check("bisect exact sha in plan", BISECT_SHA in out)
    check("bisect entries token equals live sh count",
          f"({len(entries)} entries parsed from scripts/flash-a71-boot.sh)" in out)
    check("bisect PITGO execute line", f"PITGO=1 scripts/flash-a71-boot.sh {rel_bisect} --execute" in out)
    check("bisect no Traceback", "Traceback" not in out)

    rc, out = run_plan("out/Mu-a71-boot16-fd16.img", env=env)
    print(out.rstrip())
    check("boot16 plan rc0", rc == 0, f"rc={rc}")
    check("boot16 exact sha in plan", BOOT16_SHA in out)
    check("boot16 no Traceback", "Traceback" not in out)

    # FUZZFIX38 spot: spacing-variant malformed row in scratch copy -> rc2 (no silent drop)
    space_plan = scratch_tree(
        "space-tree",
        lambda t: t.replace("Mu-a71-boot-bisect.img)    EXPECTED=", "Mu-a71-boot-bisect.img )    EXPECTED=", 1))
    rc, out = run_plan(BISECT, planner=space_plan, env=env)
    print(out.rstrip())
    print(f"MALFORMED-COPY token: rc={rc} malformed={'malformed known-sha table line' in out}")
    check("malformed-copy rc2", rc == 2, f"rc={rc}")
    check("malformed-copy malformed-line token", "malformed known-sha table line" in out)
    check("malformed-copy no Traceback", "Traceback" not in out)

    # FUZZFIX38 spot: sparse oversize refused before hashing (rc1, fast)
    SCRATCH.mkdir(parents=True, exist_ok=True)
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
