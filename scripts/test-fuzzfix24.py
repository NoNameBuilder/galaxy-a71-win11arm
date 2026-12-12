#!/usr/bin/env python3
"""FUZZFIX24 harness. Stdlib only.

default                 validate FUZZFIX24-AUDIT.md tokens + live stage sha,
                        rebuild minimized live cases in tmp/phase-fuzzfix24/
                        (merged9 stage 13 + verify PASS, dup-key tamper
                        verify rc1, sentinel untouched), clean scratch,
                        assert absent. Exit 0=PASS 1=FAIL.
<path>                  validate that audit file instead (flipped copy FAILs rc1).
--seed                  flip a token in a tmp copy, validate must FAIL;
                        exits 1 by design; scratch cleaned afterwards.
"""
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix24"
STAGE = ROOT / "scripts/stage-drivers.py"
AUDIT = ROOT / "FUZZFIX24-AUDIT.md"
M9 = ROOT / "acpi/merged9/a71-merged9.dsl"
NEEDLES = [
    "55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd",
    "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5",
    "total_cases=156",
    "stage_cases=64 verify_cases=98 control_cases=6",
    "violations_total=0",
    "VERDICT NONE-FOUND",
    "fuzz_cases_wall_s=39.7",
    "seed 20261236",
    "FUZZFIX3-final stage rc0 13 patched + verify PASS 13: True",
    "STAGE9 merged9 differential 13==13",
    "TSC1_hid=STFT556A UFS0_hid=QCOM24A5 QCOM24A5_verdict=NO-INF-INBOX-STORAGE",
    "BASELINE PASS",
    "logs/phase-fuzzfix24-fuzz.log",
    "logs/phase-fuzzfix24-baseline.log",
    "logs/phase-fuzzfix24-repro-prefix.log",
    "logs/phase-fuzzfix24-repro-postfix.log",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix24-fuzz.log": ["total_cases=156", "violations_total=0",
                                     "VERDICT NONE-FOUND", "fuzz_cases_wall_s=39.7"],
    "logs/phase-fuzzfix24-baseline.log": ["BASELINE PASS", "TSC1_hid=STFT556A"],
    "logs/phase-fuzzfix24-repro-prefix.log": ["repro hrv-hex-huge rc=1 traceback=True",
                                             "repro patch-traversal-binary rc=1 traceback=False sentinel_changed=True"],
    "logs/phase-fuzzfix24-repro-postfix.log": ["repro hrv-hex-huge rc=0 traceback=False",
                                              "repro patch-traversal-binary rc=1 traceback=False sentinel_changed=False"],
    "FUZZ24-AUDIT.md": ["total_cases=156", "VERDICT NONE-FOUND", "fuzz_cases_wall_s=39.7"],
}


def cleanup():
    if SCRATCH.exists():
        for p in sorted(SCRATCH.rglob("*"), reverse=True):
            try:
                os.chmod(p, 0o755)
            except OSError:
                pass
        shutil.rmtree(SCRATCH, ignore_errors=True)


def validate(text):
    fails = [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]
    try:
        digest = hashlib.sha256(STAGE.read_bytes()).hexdigest()
    except Exception as e:
        return fails + [f"sha256 unreadable stage-drivers.py: {e}"]
    if digest not in text:
        fails.append(f"missing live sha256 token for stage-drivers.py: {digest[:16]}...")
    return fails


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def run(args):
    try:
        p = subprocess.run(["nice", "-n", "10", "python3"] + [str(a) for a in args],
                           capture_output=True, text=True, timeout=60)
        return p.returncode, p.stdout, p.stderr
    except subprocess.TimeoutExpired:
        return -1, "", "TIMEOUT"


def live_cases(fails):
    spec = importlib.util.spec_from_file_location("t9", ROOT / "scripts/test-stage9.py")
    t9 = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t9)
    work = SCRATCH / "live"
    work.mkdir(parents=True, exist_ok=True)
    targets = t9.build_stage_seed(work / "src")
    sentinel = work / "sentinel.txt"
    sentinel.write_text("SENTINEL\n")
    sent_hash = hashlib.sha256(sentinel.read_bytes()).hexdigest()

    def check(tag, args, want_rc, want_sub=None):
        rc, out, err = run(args)
        ok = rc == want_rc and "Traceback" not in err and (want_sub is None or want_sub in out + err)
        print(f"{'ok  ' if ok else 'FAIL'} live {tag}: rc={rc} traceback={'Traceback' in err}")
        if not ok:
            fails.append(f"live:{tag}:rc={rc}:err={(err.strip().splitlines() or [''])[0][:100]}")

    stage_args = [STAGE, "--src", work / "src", "--out", work / "out",
                  "--manifest", work / "m.json", "--dsdt", M9]
    check("merged9-stage-13", stage_args, 0, "staged 13 INFs (13 patched)")
    check("merged9-verify-13", [STAGE, "--verify", "--out", work / "out",
                                "--manifest", work / "m.json"], 0, "VERIFY PASS: 13 INFs")
    # duplicate-key tampered manifest must VERIFY FAIL rc1, never PASS
    man = json.loads((work / "m.json").read_text())
    good = man["infs"][0]["sha256_after"]
    txt = (work / "m.json").read_text().replace(
        f'"sha256_after": "{good}"', f'"sha256_after": "{"0" * 64}, "sha256_after": "{good}"', 1)
    (work / "dup.json").write_text(txt)
    check("verify-dupkey-tamper", [STAGE, "--verify", "--out", work / "out",
                                   "--manifest", work / "dup.json"], 1, "VERIFY FAIL")
    # manifest symlink must refuse clean rc1 and leave sentinel untouched
    link = work / "mlink.json"
    link.symlink_to(sentinel)
    check("manifest-symlink-refused", [STAGE, "--src", work / "src", "--out", work / "out2",
                                       "--manifest", link, "--dsdt", M9], 1, "manifest path is a symlink")
    # out==src must refuse clean rc1 before touching src
    check("out-eq-src-refused", [STAGE, "--src", work / "src", "--out", work / "src",
                                   "--manifest", work / "m2.json", "--dsdt", M9], 1, "overlaps src")
    if hashlib.sha256(sentinel.read_bytes()).hexdigest() != sent_hash:
        print("FAIL sentinel changed during live cases")
        fails.append("live:sentinel-changed")
    else:
        print("ok   sentinel untouched during live cases")
    if len(targets) != 13:
        fails.append(f"live:seed-targets={len(targets)}")


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(AUDIT)
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(text.replace("violations_total=0", "violations_total=9"))
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped violations_total=0->9 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        cleanup()
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        text = read_or_fail(Path(arg))
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    cleanup()  # fresh scratch (also clears any prior fuzz scratch)
    fails = []
    text = read_or_fail(AUDIT)
    if text is None:
        print("FAIL")
        return 1
    fails += validate(text)
    if validate(text.replace("violations_total=0", "violations_total=9")):
        print("ok   seed(internal): flipped violations_total=0->9 rejected")
    else:
        print("FAIL seed(internal): flipped violations_total accepted")
        fails.append("seed-internal")
    if validate(text.replace("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND")):
        print("ok   seed(internal): flipped verdict NONE-FOUND->VIOLATIONS-FOUND rejected")
    else:
        print("FAIL seed(internal): flipped verdict accepted")
        fails.append("seed-internal-verdict")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    live_cases(fails)
    cleanup()
    if SCRATCH.exists():
        print(f"FAIL scratch still present after cleanup: {SCRATCH}")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
