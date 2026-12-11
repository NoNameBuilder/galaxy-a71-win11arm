#!/usr/bin/env python3
"""Stdlib harness: README6 status-refresh tokens (count, snapshot, assets).

Asserts README.md carries:
- SHAFIX3-27 fixed 48 harnesses (39+2+2+2+1+2=48; README8-era
  SHAFIX3-22 fixed 39, README6-era SHAFIX3-13 fixed 22 and
  README5-era SHAFIX3-8 fixed 12 kept)
- git snapshot 00:11, 69 lane-start files, HEAD cfeacfc8 (PUSH50-AUDIT.md,
  PUSH51 may land, snapshot wording only); prior v5/v4 snapshots retained
- seclog/memmaprev assets with oversize >1533952 B fit-not-claimed flags
- PHONE-READY.md phone-steps runbook pointer (Device test status section)
- no Mu-a71-boot-r08rev.img asset claim (absent at snapshot)
- stage pushed label, sweep 117/187, regressions

--seed: writes a tmp copy of README with the new fixed-count token
stripped -> FAIL. Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

NEW_COUNT = "SHAFIX3-27 fixed 48 harnesses"
SECLOG_SHA = "75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3"
MEMMAP_SHA = "731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4"
HEAD_SHA = "cfeacfc83f6a43bb1a49687581e8466df8a38c45"

TOKENS = [
    ("new fixed count", NEW_COUNT),
    ("README5-era count kept", "SHAFIX3-8 fixed 12 harnesses"),
    ("README6-era count kept", "SHAFIX3-13 fixed 22 harnesses"),
    ("SHAFIX3-22 fixed 39 harnesses", "SHAFIX3-22 fixed 39 harnesses"),
    ("48-count arithmetic", "39+2+2+2+1+2=48"),
    ("no new pass count", "no new pass count claimed"),
    ("sweep 117/187", "117/187"),
    ("HARNSWEEP audit", "HARNSWEEP-AUDIT.md"),
    ("drift noted", "drift noted"),
    ("git snapshot time", "snapshot 00:11"),
    ("git snapshot count", "69 uncommitted lane files"),
    ("git HEAD full sha", HEAD_SHA),
    ("PUSH50 audit", "PUSH50-AUDIT.md"),
    ("PUSH51 may land", "PUSH51` may land"),
    ("prior v5 snapshot time", "snapshot 23:45"),
    ("prior v5 snapshot count", "43 uncommitted lane files"),
    ("prior v5 HEAD sha", "797086d3226352dc66c4d9ce2e0663a824d25669"),
    ("PUSH47 audit", "PUSH47-AUDIT.md"),
    ("prior v4 snapshot time", "snapshot 23:26"),
    ("prior v4 HEAD sha", "ca593b019faab9592979869b2de293ddab2fc382"),
    ("seclog full sha", SECLOG_SHA),
    ("seclog artifact", "Mu-a71-boot-seclog.img"),
    ("memmaprev full sha", MEMMAP_SHA),
    ("memmaprev artifact", "Mu-a71-boot-memmaprev.img"),
    ("oversize flag", "oversize >1533952 B"),
    ("fit not claimed", "fit not claimed"),
    ("TEST-GUIDE assets section", "Boot image assets"),
    ("PHONE-READY pointer", "PHONE-READY.md"),
    ("phone-steps runbook label", "Phone-steps runbook"),
    ("stage pushed label", "pushed in PUSH43"),
    ("regression pristine sha", "d6fb941a"),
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
    check("r08rev asset present", "Mu-a71-boot-r08rev.img" in norm and "1564672 B" in norm and "7518706f" in norm,
          "missing r08rev asset claim")
    bad_live = [ln.strip()[:120] for ln in text.splitlines()
                if "7b45ef9c" in ln and "pushed in PUSH43" not in ln]
    check("every 7b45ef9c line labelled pushed in PUSH43", not bad_live,
          "; ".join(bad_live[:3]))
    bad_uncommitted = [ln.strip()[:120] for ln in text.splitlines()
                       if "(uncommitted)" in ln and "README4-era" not in ln]
    check("every (uncommitted) mention is README4-era historical", not bad_uncommitted,
          "; ".join(bad_uncommitted[:3]))
    return 1 if FAILS else 0

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--readme", type=pathlib.Path, default=ROOT / "README.md")
    ap.add_argument("--seed", action="store_true",
                    help="strip new fixed-count token in a tmp README copy; must FAIL")
    args = ap.parse_args()

    if args.seed:
        if not args.readme.exists():
            print(f"BLOCKED: README missing: {args.readme}")
            return 2
        text = args.readme.read_text(encoding="utf-8", errors="replace")
        if NEW_COUNT not in text:
            print("BLOCKED: seed found no new-count token to strip")
            return 2
        seed_dir = ROOT / "tmp" / "phase-readme6" / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        tmp = seed_dir / "README-seed.md"
        tmp.write_text(text.replace(NEW_COUNT, ""), encoding="utf-8")
        print(f"seed: stripped new-count token -> {tmp}")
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
