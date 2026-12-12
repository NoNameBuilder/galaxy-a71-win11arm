#!/usr/bin/env python3
"""test-r08delta.py — stdlib harness for OUTCOME-AUDIT.md r08rev delta.

Asserts: live out/Mu-a71-boot-r08rev.img sha256+size == R08FD2 record,
OUTCOME tokens (7518706f prefix, R22 flash-gated-on-B1-photo wording,
oversize-flag style, dated delta superseded note), stale ABSENT claims
absent. --seed flips sha prefix in a tmp audit copy (must FAIL rc1);
production audit untouched.
"""
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "OUTCOME-AUDIT.md"
IMG = ROOT / "out" / "Mu-a71-boot-r08rev.img"
TMP = ROOT / "tmp" / "phase-r08delta"

EXP_SHA = "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb"
EXP_SIZE = 1564672

TOKENS = [
    "7518706f",
    "flash-gated-on-B1-photo",
    "out/Mu-a71-boot-r08rev.img",
    "1564672",
    "1533952",
    "oversize-flag",
    "fit NOT claimed",
    "img size must be ≤ BOOT size else STOP",
    "2026-12-12",
    "superseded",
    "Delta 2026-12-12 (R08DELTA)",
]

STALE = [
    "r08rev.img` — **ABSENT",
    "ABSENT at snapshot, NO-FLASH until present",
    "NO-FLASH until present + live sha/size verified",
    "gate FAIL — NO-FLASH until img present",
    "| ABSENT | ABSENT",
    "R08FD2-AUDIT.md` (sibling) | **ABSENT**",
    "r08rev.img` ABSENT snapshot",
]


def check(text, label):
    fails = []

    def req(cond, msg):
        print(f"{'ok  ' if cond else 'FAIL'}  {msg}")
        if not cond:
            fails.append(msg)

    for tok in TOKENS:
        req(tok in text, f"{label}: token {tok!r} present")
    for tok in STALE:
        req(tok not in text, f"{label}: stale ABSENT claim {tok[:60]!r} absent")

    r22 = [ln for ln in text.splitlines() if ln.startswith("| R22 |")]
    req(len(r22) == 1, f"{label}: exactly one R22 row")
    if r22:
        req("flash-gated-on-B1-photo" in r22[0], f"{label}: R22 flash-gated wording")
        req("7518706f" in r22[0], f"{label}: R22 sha prefix")
        req("1564672 B (>1533952 B, fit NOT claimed)" in r22[0],
            f"{label}: R22 oversize-flag style")
        req("ABSENT" not in r22[0], f"{label}: R22 no ABSENT claim")
        req("NO-FLASH until" not in r22[0], f"{label}: R22 no NO-FLASH-until claim")
    return fails


def live_sha(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    text = AUDIT.read_text()
    if "--seed" in sys.argv:
        TMP.mkdir(parents=True, exist_ok=True)
        seed = TMP / "seed-OUTCOME-AUDIT.md"
        seed.write_text(text.replace("7518706f", "0518706f"))
        print(f"seed: flipped sha prefix in {seed}")
        fails = check(seed.read_text(), "seed")
        if fails:
            print(f"RESULT FAIL (seed expected): {len(fails)} checks failed")
            return 1
        print("RESULT PASS (seed UNEXPECTED)")
        return 0

    fails = check(text, "audit")
    sha = live_sha(IMG) if IMG.exists() else ""
    ok = sha == EXP_SHA
    print(f"{'ok  ' if ok else 'FAIL'}  live img sha256 == R08FD2 record ({sha[:12]}...)")
    if not ok:
        fails.append("live sha mismatch")
    size = IMG.stat().st_size if IMG.exists() else -1
    ok = size == EXP_SIZE
    print(f"{'ok  ' if ok else 'FAIL'}  live img size == {EXP_SIZE} (got {size})")
    if not ok:
        fails.append("live size mismatch")
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
