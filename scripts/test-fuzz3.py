#!/usr/bin/env python3
"""FUZZ3 harness. Stdlib only, text tokens only.

default                 validate FUZZ3-AUDIT.md + logs; scratch must be absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzz3/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz3"
NEEDLES = [
    "stage_cases=100 extract_cases=100 total_cases=200",
    "violations_stage=43 violations_extract=12 violations_total=55",
    "VERDICT VIOLATIONS-FOUND",
    "distinct_signatures=17 distinct_root_causes=11",
    "case stage#004 kind=insert rc=1 why=traceback",
    "case stage#035 kind=dsdt_hrv_huge rc=1 why=traceback",
    "case stage#053 kind=cli6 rc=1 why=traceback",
    "case extract#096 kind=byteflip rc=1 why=traceback",
    "case extract#025 kind=badpath1 rc=1 why=traceback",
    "scripts/stage-drivers.py:614",
    "scripts/stage-drivers.py:119",
    "scripts/stage-drivers.py:275",
    "scripts/extract-stock-drivers.py:119",
    "scripts/extract-stock-drivers.py:162",
    "stage_cap_bytes=4194304 ext_cap_bytes=1048576 stdout_cap_bytes=1000000",
    "total_wall_s=38.3",
    "fuzz_cases_wall_s=32.6",
    "MINIMIZED_HEX stage#004 ff",
    "MINIMIZED_HEX stage#013 5b5d",
    "MINIMIZED_HEX stage#018 fffe3b",
    "MINIMIZED_HEX extract#096 1f8b08000000000002038b770bf30000ea02db5204000000",
]
LOG_NEEDLES = {
    "logs/phase-fuzz3-run.log": ["stage_cases=100 extract_cases=100 total_cases=200",
                                 "violations_stage=43 violations_extract=12 violations_total=55",
                                 "VERDICT VIOLATIONS-FOUND",
                                 "fuzz_cases_wall_s=32.6"],
    "logs/phase-fuzz3-minimize.log": ["MINIMIZED stage#035 root=stage-dsdt-hrv-int",
                                      "MINIMIZED_HEX stage#004 ff",
                                      "total_wall_s=38.3"],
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
        text = read_or_fail(ROOT / "FUZZ3-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("stage_cases=100", "stage_cases=99")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped stage_cases=100->99 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZ3-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flipped = text.replace("stage_cases=100", "stage_cases=99")
    if validate(flipped):
        print("ok   seed(internal): flipped stage_cases=100->99 rejected")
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
