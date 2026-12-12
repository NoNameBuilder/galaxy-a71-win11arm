#!/usr/bin/env python3
"""FUZZ2 harness. Stdlib only, text tokens only.

default                 validate FUZZ2-AUDIT.md + logs; scratch must be absent.
<path>                  validate that audit file instead (flipped tmp copy FAILs rc1).
--seed                  write flipped-token tmp copy under tmp/phase-fuzz2/,
                        validate it must FAIL; exits 1 by design (run pre-cleanup).
Exit 0=PASS 1=FAIL.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fuzz2"
NEEDLES = [
    "pack_cases=110 gpt_cases=110 total_cases=220",
    "violations_pack=22 violations_gpt=16 violations_total=38",
    "VERDICT VIOLATIONS-FOUND",
    "distinct_signatures=14 distinct_root_causes=9",
    "case pack#006 kind=length_lie/type_lie rc=1 why=traceback",
    "case pack#064 kind=truncate rc=1 why=traceback",
    "case pack#069 kind=bad_cli rc=1 why=traceback",
    "case gpt#014 kind=cli_value rc=1 why=traceback",
    "case gpt#007 kind=bad_cli/out_path rc=1 why=traceback",
    "scripts/pack-bootimg.py:105",
    "scripts/pack-bootimg.py:161",
    "scripts/make-gpt.py:18",
    "ValueError: Unknown format code 'x' for object of type 'str'",
    "a buffer of at least 24 bytes for unpacking 16 bytes at offset 8",
    "pack_cap_bytes=4194304 gpt_cap_bytes=67108864",
    "total_wall_s=33.3",
    "MINIMIZED_HEX pack#064 81",
    "MINIMIZED_HEX pack#012 230a23204465766963",
    "MINIMIZED_HEX gpt#014 746d702f70686173652d66757a7a322f6770742f6d2e696d6720",
]
LOG_NEEDLES = {
    "logs/phase-fuzz2-run.log": ["pack_cases=110 gpt_cases=110 total_cases=220",
                                 "violations_pack=22 violations_gpt=16 violations_total=38",
                                 "VERDICT VIOLATIONS-FOUND",
                                 "fuzz_wall_s=30.1"],
    "logs/phase-fuzz2-minimize.log": ["MINIMIZED_HEX pack#006 ",
                                      "MINIMIZED pack#018 group=pack-toml-parse",
                                      "total_wall_s=33.3"],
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
        text = read_or_fail(ROOT / "FUZZ2-AUDIT.md")
        if text is None:
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        flipped = text.replace("pack_cases=110", "pack_cases=109")
        seed_path.write_text(flipped)
        fails = validate(seed_path.read_text(errors="replace"))
        print(f"seed: flipped pack_cases=110->109 in {seed_path}: rejects={len(fails)}")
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
    text = read_or_fail(ROOT / "FUZZ2-AUDIT.md")
    if text is None:
        return 1
    fails += validate(text)
    flipped = text.replace("pack_cases=110", "pack_cases=109")
    if validate(flipped):
        print("ok   seed(internal): flipped pack_cases=110->109 rejected")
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
