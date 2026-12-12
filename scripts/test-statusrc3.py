#!/usr/bin/env python3
"""STATUSRC3 harness: stdlib only. Tokens in STATUSRC3-AUDIT.md + live
RELEASE40-AUDIT.md PRESENT token at STATUS54-AUDIT.md:251. --seed flips
that token in tmp copy -> FAIL rc1."""
import os
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT = os.path.join(ROOT, "STATUSRC3-AUDIT.md")
STATUS54 = os.path.join(ROOT, "STATUS54-AUDIT.md")
SCRATCH = os.path.join(ROOT, "tmp", "phase-statusrc3")
TOKEN = "RELEASE40-AUDIT.md` PRESENT"

TOKENS = [
    TOKEN,
    "8544b4bd",
    "8544b4bd45734b124bad122a0ddce7279c72b3f9",
    "4b9aa4e6",
    "4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26",
    "a1ac6c99b64872cabd0f8de4dc9bfa31a1553161",
    "STATUS54-CURRENT",
    "CLAIMS: 13",
    "CHANGED: 2",
    "UNCHANGED: 11",
    "50870",
    "8533143552",
    "e10dde4b7c862524fcee0b91cde64d07b95a18c0d48055400bfdada9460271ca",
    "STATUS55-AUDIT.md",
    "tmp/phase-statusrc3",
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
        flipped = text.replace(TOKEN, "RELEASE40-AUDIT.md` ABSENT")
        assert flipped != text
        open(target, "w", encoding="utf-8").write(flipped)
        print(f"SEED flipped token {TOKEN!r}->ABSENT in {target}")
    fails = check(target)
    if not seed:
        try:
            lines = open(STATUS54, encoding="utf-8", errors="replace").read().splitlines()
        except OSError as e:
            fails.append(f"cannot read STATUS54-AUDIT.md: {e}")
        else:
            text54 = "\n".join(lines)
            if TOKEN not in text54:
                fails.append(f"missing STATUS54 token: {TOKEN!r}")
            line251 = lines[250] if len(lines) > 250 else ""
            if TOKEN not in line251:
                fails.append(f"STATUS54 token not at :251, got: {line251!r}")
            print(f"STATUS54 token_count={text54.count(TOKEN)} size={os.path.getsize(STATUS54)} line251={line251.strip()!r}")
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
