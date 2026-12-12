#!/usr/bin/env python3
"""FUZZFIX8 harness. Stdlib only, text tokens only.

default                 validate FUZZFIX8-AUDIT.md + logs, live spot-checks
                        (prodimg bad-arg rc1 no rc2 + --help rc0; fetcher
                        IPv6 clean rc1 no Traceback; prodimg iso-absent rc1;
                        fetcher non-allowlist + loopback refuse instant rc1),
                        scratch must be absent at end.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzzfix8/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup,
                        then remove tmp/phase-fuzzfix8/ and rerun default for PASS).
Exit 0=PASS 1=FAIL.
"""
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzzfix8"
NICE = shutil.which("nice") or "/usr/bin/nice"
PY = sys.executable
NEEDLES = [
    "prodimg_cases=152 fetch_cases=107 total_cases=259",
    "violations_prodimg_cases=0 violations_fetch_cases=0 violations_total_cases=0",
    "VERDICT NONE-FOUND",
    "rc_dist_prodimg={0: 28, 1: 124} rc_dist_fetch={0: 1, 1: 97, 2: 9}",
    "guard_hits=11 execute_rc0=0",
    "fuzz_rerun_wall_s=19.6",
    "seed 20261219",
    "35874ee45b97448002ce4149ad32626e56b38a0c2147216ac5b90bd23fdf1160",
    "30f3ef4aaf580828bb227b296e23d0fe7dfc4b0c0cf3d6cc8cc55c65d183da36",
    "560573a6c1a3d1563ef1a20b464afd08d51f5e8c57fc6c1183c8f7ffb85f0140",
    "edd8c0ea1639acb01c67588a120d763cbd40ff40b3e9194e9b9222bcdaf475c5",
    "244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd",
    "Every refusal is a clean FAIL rc 1, never a traceback.",
    "class _Parser(argparse.ArgumentParser):",
    "ValueError: Invalid IPv6 URL",
    "2d2d6f75741f746d702f70686173652d66757a7a382f6d696e2e696d671f2d2d73697a652d62797465731f616263",
    "2d2d75726c1f68747470733a2f2f5b3a3a312f782f43505f413731354658585342445842312e7a69701f2d2d6f75741f746d702f70686173652d66757a7a382f6d696e66657463682f6f75745f43505f413731354658585342445842312e7a69701f2d2d746f6b656e1f43505f413731354658585342445842311f2d2d6d656d6265722d72656765781f2e2a",
    "BASELINES",
    "1901068800",
    "838825984",
    "a-iso-absent-nonexistent-rc1",
    "c-execute-gpt-reparse-matches-plan",
    "stockdl1-loopback-refused-clean-rc1",
    "stockdl1-nonallowlist-instant-rc1",
    "RESULT PASS: 0 failure(s)",
]
LOG_NEEDLES = {
    "logs/phase-fuzzfix8-repro.log": [
        "35874ee45b97448002ce4149ad32626e56b38a0c2147216ac5b90bd23fdf1160",
        "error: the following arguments are required: --out",
        "rc=2",
        "ValueError: Invalid IPv6 URL",
    ],
    "logs/phase-fuzzfix8-verify.log": [
        "560573a6c1a3d1563ef1a20b464afd08d51f5e8c57fc6c1183c8f7ffb85f0140",
        "244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd",
        "FETCH-FAILED invalid URL",
        "DRY-RUN default: plan printed, NOTHING written",
    ],
    "logs/phase-fuzzfix8-rerun.log": [
        "prodimg_cases=152 fetch_cases=107 total_cases=259",
        "violations_prodimg_cases=0 violations_fetch_cases=0 violations_total_cases=0",
        "guard_hits=11 execute_rc0=0",
        "fuzz_rerun_wall_s=19.6",
        "VERDICT NONE-FOUND",
    ],
    "logs/phase-fuzzfix8-baselines.log": [
        "a-iso-absent-nonexistent-rc1",
        "c-execute-gpt-reparse-matches-plan",
        "stockdl1-loopback-refused-clean-rc1",
        "stockdl1-nonallowlist-instant-rc1",
        "minimum_total_bytes=1901068800",
        "RESULT PASS: 0 failure(s)",
    ],
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def run_spot(script, argv):
    env = dict(os.environ)
    env.pop("WIN11ARM_ISO", None)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    t0 = time.monotonic()
    r = subprocess.run([NICE, "-n", "10", PY, str(script)] + argv,
                       cwd=str(ROOT), env=env, capture_output=True, text=True, timeout=15)
    return r, time.monotonic() - t0


def spot_check(fails):
    """Live: prodimg bad-arg rc1 (no rc2) + --help rc0; fetcher IPv6 clean rc1;
    prodimg iso-absent rc1; fetcher non-allowlist + loopback refuse instant rc1."""
    spot = SCRATCH / "spotcheck"
    try:
        spot.mkdir(parents=True, exist_ok=True)
        prod = ROOT / "scripts/make-production-image.py"
        fetch = ROOT / "scripts/fetch-stock-cp-csc.py"
        tok = "CP_A715FXXSBDXB1"

        r, dur = run_spot(prod, [])
        out = r.stdout + r.stderr
        print(f"spot: prodimg bad-arg [] rc={r.returncode} dur={dur:.3f} out_head={out[:120]!r}")
        if r.returncode != 1 or "Traceback" in out or "usage:" not in out:
            print(f"FAIL spot: prodimg bad-arg not clean rc1 (rc={r.returncode})")
            fails.append("spot-prodimg-badarg")
        else:
            print("ok   spot: prodimg bad-arg rc1 no rc2 no Traceback")

        r, dur = run_spot(prod, ["--out", str(spot / "x.img"), "--size-bytes", "abc"])
        out = r.stdout + r.stderr
        print(f"spot: prodimg invalid-int rc={r.returncode} dur={dur:.3f} out_head={out[:120]!r}")
        if r.returncode != 1 or "Traceback" in out or "invalid int value" not in out:
            print(f"FAIL spot: prodimg invalid-int not clean rc1 (rc={r.returncode})")
            fails.append("spot-prodimg-int")
        else:
            print("ok   spot: prodimg invalid-int rc1 no rc2")

        r, dur = run_spot(prod, ["--help"])
        print(f"spot: prodimg --help rc={r.returncode} dur={dur:.3f}")
        if r.returncode != 0 or "Traceback" in (r.stdout + r.stderr):
            print(f"FAIL spot: prodimg --help not rc0 (rc={r.returncode})")
            fails.append("spot-prodimg-help")
        else:
            print("ok   spot: prodimg --help rc0")

        r, dur = run_spot(prod, ["--iso", str(spot / "missing.iso"), "--out", str(spot / "out.img")])
        out = r.stdout + r.stderr
        print(f"spot: prodimg iso-absent rc={r.returncode} dur={dur:.3f} out_head={out[:120]!r}")
        if r.returncode != 1 or "Traceback" in out or "FAIL" not in out:
            print(f"FAIL spot: prodimg iso-absent not clean rc1 (rc={r.returncode})")
            fails.append("spot-prodimg-isoabsent")
        else:
            print("ok   spot: prodimg iso-absent rc1 no Traceback")

        r, dur = run_spot(fetch, ["--url", f"https://[::1/x/{tok}.zip",
                                  "--out", str(spot / f"out_{tok}.zip"),
                                  "--token", tok, "--member-regex", ".*"])
        out = r.stdout + r.stderr
        print(f"spot: fetch IPv6 rc={r.returncode} dur={dur:.3f} out_head={out[:140]!r}")
        if r.returncode != 1 or "Traceback" in out or "FETCH-FAILED" not in out or "Invalid IPv6 URL" not in out:
            print(f"FAIL spot: fetcher IPv6 not clean rc1 (rc={r.returncode})")
            fails.append("spot-fetch-ipv6")
        else:
            print("ok   spot: fetcher IPv6 clean rc1 FETCH-FAILED no Traceback")

        for name, url in [("non-allowlist", f"https://evil.com/x/{tok}.zip"),
                          ("loopback", f"https://127.0.0.1:9/x/{tok}.zip")]:
            r, dur = run_spot(fetch, ["--url", url,
                                      "--out", str(spot / f"out_{tok}.zip"),
                                      "--token", tok, "--member-regex", ".*"])
            out = r.stdout + r.stderr
            print(f"spot: fetch {name} rc={r.returncode} dur={dur:.3f} out_head={out[:120]!r}")
            if r.returncode != 1 or "not in allowlist" not in out or "Traceback" in out or dur >= 2.0:
                print(f"FAIL spot: fetcher {name} did not refuse instant rc1")
                fails.append(f"spot-fetch-{name}")
            else:
                print(f"ok   spot: fetcher {name} refuse instant rc1")
    except Exception as e:
        print(f"FAIL spot-check error: {e}")
        fails.append("spot-error")
    finally:
        shutil.rmtree(spot, ignore_errors=True)
        try:
            SCRATCH.rmdir()  # only succeeds if empty (post-cleanup state)
        except OSError:
            pass


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZFIX8-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("violations_total_cases=0", "violations_total_cases=21")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped violations_total_cases=0->21 in {seed_path}: rejects={len(fails)}")
        for f in fails:
            print(f"  {f}")
        print("RESULT FAIL (seed, expected)" if fails else "RESULT FAIL (seed): flip NOT detected")
        return 1
    if arg:
        path = Path(arg)
        text = read_or_fail(path)
        if text is None:
            return 1
        fails = validate(text)
        for f in fails:
            print(f"FAIL {f}")
        print("PASS" if not fails else "FAIL")
        return 0 if not fails else 1

    fails = []
    text = read_or_fail(ROOT / "FUZZFIX8-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flipped = text.replace("prodimg_cases=152", "prodimg_cases=151")
    if validate(flipped):
        print("ok   seed(internal): flipped prodimg_cases=152->151 rejected")
    else:
        print("FAIL seed(internal): flipped case-count accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("violations_total_cases=0", "violations_total_cases=21")
    if validate(flipped2):
        print("ok   seed(internal): flipped violations_total_cases=0->21 rejected")
    else:
        print("FAIL seed(internal): flipped violations-total accepted")
        fails.append("seed-internal-violations")
    flipped3 = text.replace("VERDICT NONE-FOUND", "VERDICT VIOLATIONS-FOUND")
    if validate(flipped3):
        print("ok   seed(internal): flipped verdict NONE-FOUND->VIOLATIONS-FOUND rejected")
    else:
        print("FAIL seed(internal): flipped verdict accepted")
        fails.append("seed-internal-verdict")
    flipped4 = text.replace("244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd",
                            "0000000000000000000000000000000000000000000000000000000000000000")
    if validate(flipped4):
        print("ok   seed(internal): flipped fetcher sha rejected")
    else:
        print("FAIL seed(internal): flipped fetcher sha accepted")
        fails.append("seed-internal-sha")
    for rel, needles in LOG_NEEDLES.items():
        lt = read_or_fail(ROOT / rel)
        if lt is None:
            fails.append(f"log-missing:{rel}")
            continue
        for n in needles:
            if n not in lt:
                print(f"FAIL missing log token in {rel}: {n[:80]}")
                fails.append(f"log:{rel}:{n[:40]}")
    preexisting = SCRATCH.exists() and any(SCRATCH.iterdir())
    if preexisting:
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending; remove it, then rerun)")
        fails.append("scratch-present")
    else:
        spot_check(fails)
        if SCRATCH.exists():
            print(f"FAIL scratch still present after spot-check cleanup: {SCRATCH}")
            fails.append("scratch-present-after-spot")
        else:
            print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
