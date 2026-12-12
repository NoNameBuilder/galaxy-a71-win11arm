#!/usr/bin/env python3
"""CNTFIX1 harness: patch applies clean to scratch copy, anchors present. Stdlib only."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
ORIG = Path("/home/signalss/a71/uefi/Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/"
            "AArch64/PlatformHelper.S")
REL = "Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/AArch64/PlatformHelper.S"
PATCH = PROJECT / "patches" / "el3-cnt-enable.patch"
TRACE = PROJECT / "patches" / "el3-cnt-trace.patch"
SCRATCH = PROJECT / "tmp" / "phase-cntfix1"
ANCHORS = ["cnthctl_el2", "cntfrq_el0", "CurrentEL", "BIT0 | BIT1"]


def setup_tree(tag: str) -> Path:
    root = SCRATCH / tag
    dest = root / REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ORIG, dest)
    return root


def apply_patch(patch_file: Path, root: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["patch", "-p1", "-i", str(patch_file)], cwd=root,
        capture_output=True, text=True, timeout=55)


def check_result(root: Path) -> list:
    fails = []
    patched = root / REL
    if not patched.is_file():
        return [f"patched file missing {patched}"]
    text = patched.read_text(errors="ignore")
    for a in ANCHORS:
        if a not in text:
            fails.append(f"anchor '{a}' missing in patched file")
    if text == ORIG.read_text(errors="ignore"):
        fails.append("patched file identical to original")
    s_files = [p for p in root.rglob("*.S")]
    if len(s_files) != 1:
        fails.append(f"expected exactly 1 .S file in scratch, found {len(s_files)}")
    rej = list(root.rglob("*.rej"))
    if rej:
        fails.append(f"reject files left: {rej}")
    return fails


def run(patch_file: Path, tag: str) -> int:
    if not PATCH.is_file():
        print(f"FAIL patch missing {PATCH}")
        return 1
    if TRACE.exists():
        print(f"FAIL both patches present; exactly one allowed ({TRACE})")
        return 1
    if not ORIG.is_file():
        print(f"FAIL original missing {ORIG}")
        return 1
    root = setup_tree(tag)
    try:
        r = apply_patch(patch_file, root)
        if r.returncode != 0:
            print(f"FAIL patch rc={r.returncode}: {r.stdout.strip()} {r.stderr.strip()}")
            return 1
        fails = check_result(root)
        if fails:
            for f in fails:
                print(f"FAIL {f}")
            return 1
        print(f"PASS patch applies clean ({tag}), anchors {ANCHORS}, 1 file changed")
        return 0
    finally:
        shutil.rmtree(root, ignore_errors=True)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="mangle context line in tmp patch copy; expected FAIL rc1")
    args = ap.parse_args()
    try:
        if args.seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            seeded = SCRATCH / "seed.patch"
            seeded.write_text(
                PATCH.read_text(errors="ignore").replace(
                    "cntfrq_el0", "cntfrq_el9"))
            rc = run(seeded, "seed")
            print(f"SEED flipped-patch check rc={rc} (expected 1)")
            return 1 if rc != 0 else 0
        return run(PATCH, "applytest")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
