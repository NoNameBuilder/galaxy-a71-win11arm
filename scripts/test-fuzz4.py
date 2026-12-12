#!/usr/bin/env python3
"""FUZZ4 harness. Stdlib only, text tokens only.

default                 validate FUZZ4-AUDIT.md + logs; scratch must be absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzz4/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz4"
NEEDLES = [
    "winpe_cases=100 reh_cases=100 total_cases=200",
    "violations_winpe=30 violations_reh=32 violations_total=62",
    "VERDICT VIOLATIONS-FOUND",
    "distinct_signatures=11 distinct_root_causes=11",
    "case winpe#001 kind=work_inside_pe rc=1 why=traceback",
    "case winpe#003 kind=broken_symlink rc=1 why=traceback",
    "case reh#003 kind=readme_dir rc=1 why=traceback",
    "case reh#035 kind=out_parent_file rc=1 why=traceback",
    "scripts/make-winpe-image.py:199",
    "scripts/make-winpe-image.py:193",
    "scripts/make-winpe-image.py:198",
    "scripts/make-image-rehearsal.py:198",
    "scripts/make-image-rehearsal.py:185",
    "scripts/make-image-rehearsal.py:179",
    "scripts/make-image-rehearsal.py:67",
    "scripts/make-image-rehearsal.py:174",
    "winpe_cap_bytes=67108864 reh_cap_bytes=67108864 stdout_cap_bytes=1000000",
    "total_wall_s=36.2",
    "fuzz_cases_wall_s=34.1",
    "MINIMIZED_HEX winpe#001 2d2d70652d64697220",
    "MINIMIZED_HEX reh#035 2d2d6f7574202f686f6d65",
]
LOG_NEEDLES = {
    "logs/phase-fuzz4-run.log": ["winpe_cases=100 reh_cases=100 total_cases=200",
                                 "violations_winpe=30 violations_reh=32 violations_total=62",
                                 "VERDICT VIOLATIONS-FOUND",
                                 "fuzz_cases_wall_s=34.1"],
    "logs/phase-fuzz4-minimize.log": ["MINIMIZED winpe#001 group=('winpe', 'make-winpe-image.py:199', 'RecursionError')",
                                      "MINIMIZED_HEX reh#035 ",
                                      "total_wall_s=36.2"],
}


def validate(text):
    return [f"missing token: {n[:80]}" for n in NEEDLES if n not in text]


def read_or_fail(path):
    try:
        return path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return None


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    if arg == "--seed":
        text = read_or_fail(ROOT / "FUZZ4-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("winpe_cases=100", "winpe_cases=99")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped winpe_cases=100->99 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZ4-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flipped = text.replace("winpe_cases=100", "winpe_cases=99")
    if validate(flipped):
        print("ok   seed(internal): flipped winpe_cases=100->99 rejected")
    else:
        print("FAIL seed(internal): flipped case-count accepted")
        fails.append("seed-internal")
    flipped2 = text.replace("VERDICT VIOLATIONS-FOUND", "VERDICT NONE-FOUND")
    if validate(flipped2):
        print("ok   seed(internal): flipped verdict VIOLATIONS-FOUND->NONE-FOUND rejected")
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
    if SCRATCH.exists():
        print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")
        fails.append("scratch-present")
    else:
        print(f"ok   scratch absent: {SCRATCH}")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
