#!/usr/bin/env python3
"""Stdlib harness: README7 status-refresh tokens (count, snapshot, stock, r08rev).

Asserts README.md carries:
- SHAFIX3-27 fixed 48 harnesses (39+2+2+2+1+2=48; README8-era
  SHAFIX3-22 fixed 39, README7-era SHAFIX3-20 fixed 36, README6-era
  SHAFIX3-13 fixed 22 and README5-era SHAFIX3-8 fixed 12 kept as
  prior-era history)
- git snapshot 00:21, 90 lane-start files, HEAD 99327f32 (PUSH53-AUDIT.md,
  PUSH54 may land, snapshot wording only); prior v6/v5/v4 snapshots retained
- STOCK-READY.md stock pointer: AP+BL on disk in ~/Downloads/, AP sha256
  pending APVERIFY, no sha claimed
- seclog/memmaprev/r08rev/r11rev assets with oversize >1533952 B
  fit-not-claimed flags; r08rev/r11rev present host-side, B1-split,
  NOT a fix, GUIDE13 row landed pushed in PUSH57
- PHONE-READY.md phone-steps runbook pointer + PHOTO-INTAKE pointer
  landed per RUNBOOK4-AUDIT.md, stage pushed label, regressions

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
R08REV_SHA = "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb"
HEAD_SHA = "99327f32d3b22ee8fb933e1d7406d0814140bbd0"

TOKENS = [
    ("new fixed count", NEW_COUNT),
    ("README8-era count kept", "SHAFIX3-22 fixed 39 harnesses"),
    ("README7-era count kept", "SHAFIX3-20 fixed 36 harnesses"),
    ("README6-era count kept", "SHAFIX3-13 fixed 22 harnesses"),
    ("README5-era count kept", "SHAFIX3-8 fixed 12 harnesses"),
    ("count arithmetic 48", "39+2+2+2+1+2=48"),
    ("no new pass count", "no new pass count claimed"),
    ("sweep 117/187", "117/187"),
    ("HARNSWEEP audit", "HARNSWEEP-AUDIT.md"),
    ("drift noted", "drift noted"),
    ("git snapshot time", "snapshot 00:21"),
    ("git snapshot count", "90 uncommitted lane files"),
    ("git HEAD full sha", HEAD_SHA),
    ("PUSH53 audit", "PUSH53-AUDIT.md"),
    ("PUSH54 may land", "PUSH54` may land"),
    ("prior v6 snapshot time", "snapshot 00:11"),
    ("prior v6 snapshot count", "69 uncommitted lane files"),
    ("prior v6 HEAD sha", "cfeacfc83f6a43bb1a49687581e8466df8a38c45"),
    ("PUSH50 audit", "PUSH50-AUDIT.md"),
    ("prior v5 snapshot time", "snapshot 23:45"),
    ("prior v5 HEAD sha", "797086d3226352dc66c4d9ce2e0663a824d25669"),
    ("prior v4 HEAD sha", "ca593b019faab9592979869b2de293ddab2fc382"),
    ("STOCK-READY pointer", "STOCK-READY.md"),
    ("stock AP+BL on disk", "AP+BL files now on disk"),
    ("Downloads stock path", "~/Downloads/"),
    ("APVERIFY pending", "AP sha256 pending APVERIFY"),
    ("no AP sha claimed", "no sha claimed"),
    ("seclog full sha", SECLOG_SHA),
    ("seclog artifact", "Mu-a71-boot-seclog.img"),
    ("memmaprev full sha", MEMMAP_SHA),
    ("memmaprev artifact", "Mu-a71-boot-memmaprev.img"),
    ("r08rev full sha", R08REV_SHA),
    ("r08rev artifact", "Mu-a71-boot-r08rev.img"),
    ("r08rev embedded FD sha", "676167cc503ae2de423cfbf50302fa9979af5c93dbee4821c0c2d0b3e680a1a3"),
    ("r08rev B1-split label", "B1-split R08-only asset"),
    ("r08rev present host-side", "present host-side"),
    ("r08rev audit", "R08FD2-AUDIT.md"),
    ("r11rev full sha", "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b"),
    ("r11rev artifact", "Mu-a71-boot-r11rev.img"),
    ("guide13 row landed pushed PUSH57", "GUIDE13-AUDIT.md` (pushed in PUSH57"),
    ("oversize flag", "oversize >1533952 B"),
    ("fit not claimed", "fit not claimed"),
    ("TEST-GUIDE assets section", "Boot image assets"),
    ("PHONE-READY pointer", "PHONE-READY.md"),
    ("PHONE-READY PHOTO-INTAKE pointer landed", "PHOTO-INTAKE pointer landed per `RUNBOOK4-AUDIT.md`"),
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
        seed_dir = ROOT / "tmp" / "phase-readme7" / "seed"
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
