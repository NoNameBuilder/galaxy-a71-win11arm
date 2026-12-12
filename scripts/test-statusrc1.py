#!/usr/bin/env python3
"""STATUSRC1 harness: stdlib only. Tokens in STATUSRC1-AUDIT.md + live
7091 token in STATUS41-AUDIT.md. --seed flips 7091 token in tmp copy -> FAIL rc1."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUSRC1-AUDIT.md")
STATUS41 = os.path.join(ROOT, "STATUS41-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-statusrc1")
TOKEN = "7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23"

TOKENS = [
    TOKEN,
    "7e0be3d9",
    "7e0be3d9ba2eb95cd1dd5998d82441c3dded0982",
    "3e1bd6fa",
    "3e1bd6fa3311565dfdea996cb86f5771c17e11ce",
    "STATUS41-CURRENT",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "52561",
    "9059377152",
    "STATUS42-AUDIT.md",
    "tmp/phase-statusrc1",
    "RESULT PASS",
]


def check(path):
    try:
        text = open(path, encoding="utf-8", errors="replace").read()
    except OSError as e:
        return [f"cannot read {path}: {e}"]
    return [f"missing audit token: {t!r}" for t in TOKENS if t not in text]


def main():
    seed = "--seed" in sys.argv
    target = AUDIT
    if seed:
        os.makedirs(SCRATCH, exist_ok=True)
        target = os.path.join(SCRATCH, "seed-audit.md")
        text = open(AUDIT, encoding="utf-8").read()
        flipped = text.replace(TOKEN, "0" * 64)
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token {TOKEN}->000...0 in {target}")
    fails = check(target)
    if not seed:
        try:
            s41 = open(STATUS41, encoding="utf-8", errors="replace").read()
        except OSError as e:
            fails.append(f"cannot read STATUS41-AUDIT.md: {e}")
        else:
            if TOKEN not in s41:
                fails.append(f"missing STATUS41 token: {TOKEN!r}")
            print(f"STATUS41 7091_count={s41.count(TOKEN)} size={os.path.getsize(STATUS41)}")
    for f in fails:
        print(f"FAIL {f}")
    if seed:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        print(f"SEED_SCRATCH_CLEANED exists={os.path.exists(SCRATCH)}")
    if fails:
        print(f"RESULT FAIL ({len(fails)} fails)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
