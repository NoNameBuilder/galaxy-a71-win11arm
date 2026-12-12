#!/usr/bin/env python3
"""SECFIX1 harness (stdlib only): validate sec-heap-lookup-fix.patch on a fresh
scratch copy of the live Sec.c (CRLF preserved), no build/device/QEMU.

Default: fresh copy under tmp/phase-secfix1/work, apply patch via subprocess
`patch -p1`, assert D1 tokens present/absent + exact diff scope (1 hunk,
4 removed / 6 added lines), source sha256 before/after unchanged (pin).
Work scratch is removed by the harness itself in default mode.
--seed: writes a flipped patch copy (guard || -> &&) under
tmp/phase-secfix1/seed/ and checks THAT copy -> must FAIL rc1. Seed scratch
is left for the lane's external cleanup step.
"""
import hashlib
import pathlib
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
REL = "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
PIN = "9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754"
PATCH = ROOT / "patches/sec-heap-lookup-fix.patch"
AUDIT = ROOT / "SECFIX1-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-secfix1"

EXPECTED_HUNK = "@@ -55,19 +55,21 @@"
EXPECTED_REMOVED = [
    "-  EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;",
    '-  LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);',
    '-  LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);',
    "-  if (UefiMemoryBase == 0 && UefiMemorySize == 0) {",
]
EXPECTED_ADDED = [
    "+  EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion = {0};",
    '+  Status = LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);',
    "+  if (EFI_ERROR (Status)) {",
    '+    Status = LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);',
    "+  }",
    "+  if (EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0) {",
]
PRESENT = [
    "UefiMemoryRegion = {0};",
    'Status = LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);',
    "if (EFI_ERROR (Status)) {",
    'Status = LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);',
    "if (EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0) {",
]
ABSENT = [
    "UefiMemoryBase == 0 && UefiMemorySize == 0",
    "EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;\n",
    '\n  LocateMemoryRegionByName ("DXE Heap"',
    '\n  LocateMemoryRegionByName ("DXE_Heap"',
]
HEADER_TOKENS = ["SILICIUMBUG1 D1", "NOT-APPLIED", "89-descriptor",
                 'exact "DXE Heap" x1', "FD17 owns applying"]
AUDIT_TOKENS = ["SECFIX-VALIDATED", "SILICIUMBUG1 D1", "NOT-APPLIED", PIN,
                EXPECTED_HUNK, "UefiMemoryRegion = {0}",
                "EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0",
                "89-descriptor", 'exact "DXE Heap" x1', REL]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_patch(patch_path):
    fails = []
    if not patch_path.is_file():
        return [f"patch missing: {patch_path}"]
    text = patch_path.read_bytes().decode(errors="replace")
    for tok in HEADER_TOKENS:
        if tok not in text:
            fails.append(f"patch header token missing: {tok!r}")
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith("--- a/")), None)
    if start is None:
        return fails + ["patch has no --- a/ header"]
    if lines[start] != f"--- a/{REL}" or lines[start + 1] != f"+++ b/{REL}":
        fails.append(f"patch file headers wrong: {lines[start]!r} / {lines[start+1]!r}")
    hunks = [l for l in lines if l.startswith("@@")]
    if hunks != [EXPECTED_HUNK]:
        fails.append(f"diff scope: hunks {hunks} != {[EXPECTED_HUNK]}")
    removed = [l for l in lines[start:] if l.startswith("-") and not l.startswith("---")]
    added = [l for l in lines[start:] if l.startswith("+") and not l.startswith("+++")]
    if removed != EXPECTED_REMOVED:
        fails.append(f"diff scope: removed mismatch {removed}")
    if added != EXPECTED_ADDED:
        fails.append(f"diff scope: added mismatch {added}")
    return fails


def apply_and_check(patch_path, work_root):
    fails = []
    if not SOURCE.is_file():
        return [f"source missing: {SOURCE}"]
    before = sha(SOURCE)
    print(f"SOURCE-SHA-BEFORE {before}")
    if before != PIN:
        fails.append(f"source sha != pin: {before}")
    dest = work_root / REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    r = subprocess.run(["nice", "-n", "10", "patch", "-p1", "--batch",
                        "-i", str(patch_path)],
                       cwd=work_root, capture_output=True, text=True, timeout=20)
    for line in (r.stdout + r.stderr).splitlines():
        print(f"PATCH: {line}")
    if r.returncode != 0:
        fails.append(f"patch rc={r.returncode}")
    else:
        text = dest.read_text(errors="replace")
        for tok in PRESENT:
            if tok not in text:
                fails.append(f"patched token missing: {tok!r}")
        for tok in ABSENT:
            if tok in text:
                fails.append(f"patched token still present: {tok!r}")
        if text.count("{") != text.count("}") or text.count("{") != 15:
            fails.append(f"brace balance patched: open={text.count('{')} close={text.count('}')}")
        if len(text.splitlines()) != 186:
            fails.append(f"patched line count {len(text.splitlines())} != 186")
    after = sha(SOURCE)
    print(f"SOURCE-SHA-AFTER {after}")
    if after != before:
        fails.append("source sha changed by harness run")
    return fails


def check_audit(path):
    if not path.is_file():
        return [f"audit missing: {path}"]
    text = path.read_text(errors="replace")
    return [f"audit token missing: {t!r}" for t in AUDIT_TOKENS if t not in text]


def main(argv):
    seed = "--seed" in argv
    fails = check_audit(AUDIT)
    if seed:
        seed_dir = SCRATCH / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        flipped_path = seed_dir / "sec-heap-lookup-fix.seed.patch"
        raw = PATCH.read_bytes().replace(
            b"EFI_ERROR (Status) || UefiMemoryBase",
            b"EFI_ERROR (Status) && UefiMemoryBase")
        assert raw != PATCH.read_bytes(), "seed flip had no effect"
        flipped_path.write_bytes(raw)
        print(f"SEED mode: flipped patch copy at {flipped_path} (must FAIL rc1)")
        patch_to_check, work = flipped_path, SCRATCH / "seed-work"
    else:
        patch_to_check, work = PATCH, SCRATCH / "work"
    fails += check_patch(patch_to_check)
    try:
        fails += apply_and_check(patch_to_check, work)
    finally:
        shutil.rmtree(work, ignore_errors=True)
        if not seed:
            shutil.rmtree(SCRATCH, ignore_errors=True)
    for f in fails:
        print(f"FAIL: {f}")
    print(f"checks: pin+before/after sha, {len(PRESENT)} present, {len(ABSENT)} absent, "
          f"1 hunk scope, {len(HEADER_TOKENS)} header, {len(AUDIT_TOKENS)} audit tokens")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
