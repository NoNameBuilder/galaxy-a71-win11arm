#!/usr/bin/env python3
"""flash-plan.py IMG [--json] — print ordered device-session flash plan.

Printer only: executes NOTHING (no heimdall/adb/subprocess at all; reads
files, streams sha256 internally). Reads live state only: the known-sha
table is parsed from scripts/flash-a71-boot.sh text at run time.

Exit: 0 plan printed (table match); 1 PLAN-REFUSE (missing img, oversize,
or unknown-sha / sha mismatch); 2 usage/parse error. No Traceback ever.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TABLE_FILE = ROOT / "scripts" / "flash-a71-boot.sh"
# ponytail: regex parse scoped to the case "$BASE" block; upgrade to sourcing only if table format changes.
TABLE_RE = re.compile(r'^\s*([A-Za-z0-9_.-]+\.img)\)\s*EXPECTED="([0-9a-f]{64})"\s*;;\s*$')
TABLE_CASE_RE = re.compile(r'^\s*case\s+"\$BASE"\s+in\b')
TABLE_ESAC_RE = re.compile(r'^\s*esac\b')
TABLE_CAND_RE = re.compile(r'(?i)\.img|expected')  # any .img/EXPECTED mention, any spacing/case: entry attempt
MAX_IMG_BYTES = 8 * 1024 * 1024  # known imgs <=1564672B; >5x headroom — refuse huge/sparse before hashing
WEB_HINT_BOOT_BYTES = 67108864  # 16384*4096, labelled WEB-EVIDENCE-NOT-DUMP everywhere used


def parse_table():
    """Return {basename: sha}. Raises ValueError/OSError on parse problems.

    Reads only the case "$BASE" in ... esac block. Non-comment lines in the
    block that name a .img) EXPECTED= entry but fail the strict anchored
    form (bad sha length/case, missing quotes/;;, trailing junk, or any
    spacing/case variant of the .img/EXPECTED tokens) raise ValueError
    (fail closed rc2) instead of being silently dropped.
    """
    lines = TABLE_FILE.read_text(errors="strict").splitlines()
    start = next((i for i, ln in enumerate(lines) if TABLE_CASE_RE.match(ln)), None)
    end = next((i for i, ln in enumerate(lines)
                if start is not None and i > start and TABLE_ESAC_RE.match(ln)), None)
    if start is None or end is None:
        raise ValueError(f"known-sha case block not found in {TABLE_FILE}")
    table = {}
    for ln in lines[start + 1:end]:
        stripped = ln.strip()
        if not stripped or stripped.startswith("#"):
            continue
        m = TABLE_RE.match(ln)
        if m is None:
            if TABLE_CAND_RE.search(ln):
                raise ValueError(f"malformed known-sha table line: {stripped!r}")
            continue
        base, sha = m.groups()
        if base in table and table[base] != sha:
            raise ValueError(f"conflicting table entries for {base}")
        table[base] = sha
    if not table:
        raise ValueError(f"no known-sha entries parsed from {TABLE_FILE}")
    return table


def sha256_streamed(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def build_steps(img_arg, sha, size, n_entries):
    return [
        f"user: power phone off, then phone->Download mode (hold VolDn+Power from off "
        f"until blue SM-A715F Download screen); if screen still shows old assert/frozen "
        f"text, photograph FIRST (whole screen) before pressing any button",
        f"heimdall detect (expect rc0 / device detected; STOP if rc!=0, do not proceed)",
        f"scripts/capture-pit.sh --img {img_arg} (expect PIT-GO BOOT_bytes=<parsed_int*4096> "
        f"from same-session dump; STOP on PIT-STOP/PIT-STOP-TOO-SMALL/PIT-STOP-HEIMDALL)",
        f"scripts/flash-a71-boot.sh {img_arg} (dry-run default, executes NOTHING; "
        f"REVIEW output gate lines: pit_file/parsed_int/BOOT_bytes, "
        f"size_gate=PASS ({size} <= BOOT_bytes), sha_gate=KNOWN MATCH expected={sha}, "
        f"heimdall flash --BOOT {img_arg}, dry-run: nothing executed)",
        f"user review gate STOP: review dry-run gate lines (PIT/sha/size) above; "
        f"do not proceed without explicit go-ahead",
        f"PITGO=1 scripts/flash-a71-boot.sh {img_arg} --execute "
        f"(only after step 5 gate; exact --execute flag spelling per flash-a71-boot.sh CLI; "
        f"require rc0 / BOOT upload successful)",
        f"boot phone, photograph ALL screen text whole-screen top-to-bottom as soon as it "
        f"freezes; transcribe every visible line (hex verbatim, last line first) into "
        f"PHOTO-INTAKE.md fields",
        f"recovery if hang: hold VolDn+Power ~10s to power off; then stop and report "
        f"(photo + transcription + exact host outputs); do not reflash blindly",
    ]


def size_note(size):
    return (f"img_size={size} vs BOOT_bytes=unknown-until-capture (same-session PIT "
            f"dump governs; dump rule: capture-pit PIT-GO BOOT_bytes must be >= img size "
            f"else STOP) WEB-EVIDENCE-NOT-DUMP web hint BOOT_bytes={WEB_HINT_BOOT_BYTES}B "
            f"(16384*4096 web value, NOT a dump, do not flash on the hint)")


def refuse_json(img_arg, sha, size, as_json, msg):
    if as_json:
        print(json.dumps({"img": img_arg, "sha256": sha, "size": size,
                          "table_match": False, "steps": [], "error": msg}, indent=2))
    else:
        print(f"PLAN-REFUSE {msg}")
    return 1


def main(argv=None):
    ap = argparse.ArgumentParser(description="print ordered BOOT flash plan; executes NOTHING")
    ap.add_argument("img", help="boot image path (regular file)")
    ap.add_argument("--json", action="store_true", help="emit machine-readable JSON plan")
    try:
        args = ap.parse_args(argv)
    except SystemExit as e:  # argparse: 0=help, 2=parse error; keep clean, no Traceback
        return int(e.code or 0)
    img_arg = args.img
    img = Path(img_arg)
    try:
        table = parse_table()
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print(f"PLAN-ERROR rc2: cannot parse known-sha table ({e})", file=sys.stderr)
        return 2
    if not img.is_file():
        return refuse_json(img_arg, None, None, args.json,
                           f"rc1: image not found / not a regular file: {img_arg}")
    try:
        size = img.stat().st_size
    except OSError as e:
        return refuse_json(img_arg, None, None, args.json, f"rc1: cannot read image: {e}")
    if size > MAX_IMG_BYTES:
        return refuse_json(img_arg, None, size, args.json,
                           f"rc1: oversize image size={size} > {MAX_IMG_BYTES} "
                           f"(refused before hashing; known-sha imgs <=1564672B)")
    try:
        sha = sha256_streamed(img)
    except OSError as e:
        return refuse_json(img_arg, None, None, args.json, f"rc1: cannot read image: {e}")
    base = img.name
    expected = table.get(base)
    if expected is None:
        return refuse_json(img_arg, sha, size, args.json,
                           f"unknown-sha rc1: basename {base} not in known-sha table "
                           f"({len(table)} entries parsed from scripts/flash-a71-boot.sh) sha256={sha}")
    if sha != expected:
        return refuse_json(img_arg, sha, size, args.json,
                           f"unknown-sha rc1: sha mismatch basename={base} live={sha} expected={expected}")
    steps = build_steps(img_arg, sha, size, len(table))
    if args.json:
        print(json.dumps({"img": img_arg, "sha256": sha, "size": size,
                          "table_match": True, "steps": steps}, indent=2))
        return 0
    print("FLASH-PLAN printer-only: executes NOTHING (no heimdall/adb run by this script)")
    print(f"img={img_arg}")
    print(f"img_size={size}")
    print(f"sha256={sha}")
    print(f"table_match=true basename={base} expected={expected} "
          f"({len(table)} entries parsed from scripts/flash-a71-boot.sh)")
    print(f"size_note: {size_note(size)}")
    print("steps:")
    for i, s in enumerate(steps, 1):
        print(f"{i}. {s}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(2)
    except Exception as e:  # parse/unexpected errors: rc2 clean, no Traceback
        print(f"PLAN-ERROR rc2: {e}", file=sys.stderr)
        sys.exit(2)
