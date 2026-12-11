#!/usr/bin/env python3
"""Stdlib harness: README4 status-refresh tokens (pristine, sweep, git).

Asserts README.md carries:
- pristine control `Mu-a71-boot-pristine.img` 1488896 B sha `d6fb941a...`,
  control only / not a fix, flash gated on FD2 outcome-A (Stage 1.5 A1/A2)
- harness sweep snapshot 117/187 (`HARNSWEEP-AUDIT.md`, drift noted)
- live stage-drivers sha `7b45ef9c...` always labelled `(uncommitted)`;
  committed HEAD blob `db6c118e...` only as committed HEAD blob
- git snapshot 23:26, 34 uncommitted lane files, HEAD ca593b0... =
  last known pushed per PUSH41-AUDIT.md
- regressions: boot11 sha prefix, DXE Heap, Hang cause unknown

--seed: writes a tmp copy of README with pristine sha stripped -> FAIL.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

PRISTINE_SHA = "d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7"
LIVE_STAGE_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
HEAD_SHA = "ca593b019faab9592979869b2de293ddab2fc382"
HEAD_BLOB_SHA = "db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831"

TOKENS = [
    ("pristine sha prefix", "d6fb941a"),
    ("pristine full sha", PRISTINE_SHA),
    ("pristine artifact", "Mu-a71-boot-pristine.img"),
    ("pristine size", "1488896 B"),
    ("PRISTINEBUILD audit", "PRISTINEBUILD-AUDIT.md"),
    ("pristine control only", "control only"),
    ("pristine not a fix", "not a fix"),
    ("outcome-A gate", "outcome-A"),
    ("Stage 1.5 gate", "Stage 1.5"),
    ("A1/A2 outcomes", "A1/A2"),
    ("sweep 117/187", "117/187"),
    ("HARNSWEEP audit", "HARNSWEEP-AUDIT.md"),
    ("drift noted", "drift noted"),
    ("live stage sha prefix", "7b45ef9c"),
    ("live stage full sha", LIVE_STAGE_SHA),
    ("uncommitted label", "(uncommitted)"),
    ("committed HEAD blob label", "committed HEAD blob"),
    ("HEAD blob full sha", HEAD_BLOB_SHA),
    ("git snapshot time", "snapshot 23:26"),
    ("git snapshot count", "34 uncommitted lane files"),
    ("git HEAD full sha", HEAD_SHA),
    ("last known pushed", "last known pushed"),
    ("PUSH41 audit", "PUSH41-AUDIT.md"),
    ("13 patched", "13 patched"),
    ("110 on disk", "110 on disk"),
    ("regression boot11 sha", "592331d9"),
    ("regression DXE Heap", "DXE Heap"),
    ("regression hang cause unknown", "Hang cause unknown"),
]

FAILS = []


def check(label, ok, detail=""):
    status = "PASS" if ok else "FAIL"
    print(f"[{status}] {label}" + (f" -- {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(label)


def run_checks(readme_path):
    global FAILS
    FAILS = []
    if not readme_path.exists():
        print(f"BLOCKED: README missing: {readme_path}")
        return 2
    text = readme_path.read_text(encoding="utf-8", errors="replace")
    norm = re.sub(r"\s+", " ", text)
    low = norm.lower()
    for label, token in TOKENS:
        check(f"README contains {label} {token!r}", token in norm or token.lower() in low,
              f"missing {token!r}")
    bad_live = [ln.strip()[:120] for ln in text.splitlines()
                if "7b45ef9c" in ln and "(uncommitted)" not in ln]
    check("every 7b45ef9c line labelled (uncommitted)", not bad_live,
          "; ".join(bad_live[:3]))
    bad_blob = [ln.strip()[:120] for ln in text.splitlines()
                if "db6c118e" in ln and "committed HEAD blob" not in ln]
    check("every db6c118e line labelled committed HEAD blob", not bad_blob,
          "; ".join(bad_blob[:3]))
    return 1 if FAILS else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--readme", type=pathlib.Path, default=ROOT / "README.md")
    ap.add_argument("--seed", action="store_true",
                    help="strip pristine sha in a tmp README copy; must FAIL")
    args = ap.parse_args()

    if args.seed:
        if not args.readme.exists():
            print(f"BLOCKED: README missing: {args.readme}")
            return 2
        text = args.readme.read_text(encoding="utf-8", errors="replace")
        if PRISTINE_SHA not in text:
            print("BLOCKED: seed found no pristine sha to strip")
            return 2
        seed_dir = ROOT / "tmp" / "phase-readme4" / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        tmp = seed_dir / "README-seed.md"
        tmp.write_text(text.replace(PRISTINE_SHA, ""), encoding="utf-8")
        print(f"seed: stripped pristine sha -> {tmp}")
        try:
            rc = run_checks(tmp)
        finally:
            shutil.rmtree(seed_dir, ignore_errors=True)
            print(f"seed: cleaned {seed_dir} (in tmp scratch)")
        if rc == 0:
            print("RESULT FAIL (seed unexpectedly passed)")
            return 1
        print("RESULT FAIL (seed, expected)")
        return 1

    rc = run_checks(args.readme)
    print("RESULT PASS" if rc == 0 else "RESULT FAIL")
    return rc


if __name__ == "__main__":
    sys.exit(main())
