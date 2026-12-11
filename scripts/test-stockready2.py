#!/usr/bin/env python3
"""STOCKREADY2 harness. Stdlib only, text tokens only (no zip reads).

default   validate STOCK-READY.md APVERIFY facts + <=44 lines.
<path>    validate that file instead (seed copy must FAIL rc1).
Exit 0=PASS 1=FAIL. Prefix tokens only; full AP sha stays audit-only.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEEDLES = [
    "boot.img.lz4",
    "17972985",
    "e965bdc6",
    "a6d6fa4a",
    "full sha in APVERIFY-AUDIT",
    "plain `boot.img` absent",
    "identical in both zips",
    "UNKNOWN — not claimed here",
    "_meta_OS13",
    "5853721210 bytes",
]
FORBIDDEN = [
    "sha256 pending agent check (APVERIFY), not computed here",
]


def validate(text):
    fails = []
    for n in NEEDLES:
        if n not in text:
            fails.append(f"missing token: {n[:80]}")
    for n in FORBIDDEN:
        if n in text:
            fails.append(f"stale/forbidden token present: {n[:80]}")
    if len(text.splitlines()) > 44:
        fails.append(f"too many lines: {len(text.splitlines())} > 44")
    return fails


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else None
    path = Path(arg) if arg else ROOT / "STOCK-READY.md"
    try:
        text = path.read_text(errors="replace")
    except Exception as e:
        print(f"FAIL cannot read {path}: {e}")
        return 1
    print(f"file {path} lines={len(text.splitlines())}")
    fails = validate(text)
    for n in NEEDLES:
        print(("ok  " if n in text else "FAIL") + f" token {n[:80]}")
    for n in FORBIDDEN:
        print(("ok  " if n not in text else "FAIL") + f" absent {n[:80]}")
    print(f"ok   lines <= 44 ({len(text.splitlines())})"
          if len(text.splitlines()) <= 44 else "FAIL lines > 44")
    flipped = text.replace("17972985", "17972986")
    if validate(flipped):
        print("ok   seed: flipped boot size 17972985->17972986 rejected")
    else:
        print("FAIL seed: flipped boot size accepted")
        fails.append("seed")
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
