#!/usr/bin/env python3
"""STATUSRC2 harness: stdlib only. Tokens in STATUSRC2-AUDIT.md + live
STATUS43-AUDIT.md PRESENT token at STATUS45-AUDIT.md:295. --seed flips
that token in tmp copy -> FAIL rc1."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUSRC2-AUDIT.md")
STATUS45 = os.path.join(ROOT, "STATUS45-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-statusrc2")
TOKEN = "STATUS43-AUDIT.md` PRESENT"

TOKENS = [
    TOKEN,
    "db1a2cbd",
    "db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe",
    "67ce7cf",
    "67ce7cfc66987afd50232f12793205ddcb69a432",
    "STATUS45-CURRENT",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "39727",
    "9012002816",
    "40355",
    "08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c",
    "STATUS46-AUDIT.md",
    "tmp/phase-statusrc2",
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
        flipped = text.replace(TOKEN, "STATUS43-AUDIT.md` ABSENT")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token {TOKEN!r}->ABSENT in {target}")
    fails = check(target)
    if not seed:
        try:
            lines = open(STATUS45, encoding="utf-8", errors="replace").read().splitlines()
        except OSError as e:
            fails.append(f"cannot read STATUS45-AUDIT.md: {e}")
        else:
            text45 = "\n".join(lines)
            if TOKEN not in text45:
                fails.append(f"missing STATUS45 token: {TOKEN!r}")
            line295 = lines[294] if len(lines) > 294 else ""
            if TOKEN not in line295:
                fails.append(f"STATUS45 token not at :295, got: {line295!r}")
            print(f"STATUS45 token_count={text45.count(TOKEN)} size={os.path.getsize(STATUS45)} line295={line295.strip()!r}")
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
