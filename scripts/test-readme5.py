#!/usr/bin/env python3
"""Stdlib harness: README5 status-refresh tokens (assets, pushed sha, snapshot).

Asserts README.md carries:
- seclog asset `Mu-a71-boot-seclog.img` 1542144 B sha `75bfa64c...`, FD
  `79db0073...`, inner glyph 0 vs canonical 43, A1-branch gated asset
- memmaprev asset `Mu-a71-boot-memmaprev.img` 1564672 B sha `731d8033...`,
  FD `266fd748...`, 82 descriptors, B-branch / outcome-B gated asset
- stage-drivers sha `7b45ef9c...` labelled pushed in PUSH43 (HEAD blob);
  `(uncommitted)` only as README4-era historical mention; historical
  former committed HEAD blob `db6c118e...`
- git snapshot 23:45, 43 lane-start files, HEAD `797086d3...` (snapshot
  only, PUSH47-AUDIT.md)
- harness sweep 117/187 + SHAFIX3-8 fixed 12 harnesses, no new count
- regressions: pristine `d6fb941a...`, DXE Heap, Hang cause unknown

--seed: writes a tmp copy of README with the seclog sha stripped -> FAIL.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

SECLOG_SHA = "75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3"
SECLOG_FD_SHA = "79db00735d6b34d4ea35e752cf710f84db3410450dafec3e0a48c00d495818ed"
MEMMAP_SHA = "731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4"
MEMMAP_FD_SHA = "266fd7480b6fa9230ed2dc47a2c5edb9e2ca768d11c7acf3cb6e5d32af9f3702"
LIVE_STAGE_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
HEAD_SHA = "797086d3226352dc66c4d9ce2e0663a824d25669"
HEAD_BLOB_SHA = "db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831"

TOKENS = [
    ("seclog sha prefix", "75bfa64c"),
    ("seclog full sha", SECLOG_SHA),
    ("seclog artifact", "Mu-a71-boot-seclog.img"),
    ("seclog size", "1542144 B"),
    ("seclog FD prefix", "79db0073"),
    ("seclog FD full sha", SECLOG_FD_SHA),
    ("seclog glyph 0 vs 43", "glyph 0 vs canonical 43"),
    ("SECLOGFD audit", "SECLOGFD-AUDIT.md"),
    ("seclog A1-branch label", "A1-branch"),
    ("memmaprev sha prefix", "731d8033"),
    ("memmaprev full sha", MEMMAP_SHA),
    ("memmaprev artifact", "Mu-a71-boot-memmaprev.img"),
    ("memmaprev size", "1564672 B"),
    ("memmaprev FD prefix", "266fd748"),
    ("memmaprev FD full sha", MEMMAP_FD_SHA),
    ("memmaprev 82 descriptors", "82 descriptors"),
    ("MEMMAPFD audit", "MEMMAPFD-AUDIT.md"),
    ("memmaprev B-branch label", "B-branch"),
    ("memmaprev outcome-B label", "outcome-B"),
    ("branch not a fix", "not a fix"),
    ("stage sha prefix", "7b45ef9c"),
    ("stage full sha", LIVE_STAGE_SHA),
    ("stage pushed label", "pushed in PUSH43"),
    ("stage HEAD blob label", "HEAD blob"),
    ("historical HEAD blob label", "historical former committed HEAD blob"),
    ("historical HEAD blob full sha", HEAD_BLOB_SHA),
    ("git snapshot time", "snapshot 23:45"),
    ("git snapshot count", "43 uncommitted lane files"),
    ("git HEAD full sha", HEAD_SHA),
    ("PUSH47 audit", "PUSH47-AUDIT.md"),
    ("sweep 117/187", "117/187"),
    ("HARNSWEEP audit", "HARNSWEEP-AUDIT.md"),
    ("drift noted", "drift noted"),
    ("SHAFIX3-8 fixed count", "SHAFIX3-8 fixed 12 harnesses"),
    ("no new pass count", "no new pass count claimed"),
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
    bad_blob = [ln.strip()[:140] for ln in text.splitlines()
                if "db6c118e" in ln and "historical former committed HEAD blob" not in ln]
    check("every db6c118e line labelled historical former committed HEAD blob",
          not bad_blob, "; ".join(bad_blob[:3]))
    return 1 if FAILS else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--readme", type=pathlib.Path, default=ROOT / "README.md")
    ap.add_argument("--seed", action="store_true",
                    help="strip seclog sha in a tmp README copy; must FAIL")
    args = ap.parse_args()

    if args.seed:
        if not args.readme.exists():
            print(f"BLOCKED: README missing: {args.readme}")
            return 2
        text = args.readme.read_text(encoding="utf-8", errors="replace")
        if SECLOG_SHA not in text:
            print("BLOCKED: seed found no seclog sha to strip")
            return 2
        seed_dir = ROOT / "tmp" / "phase-readme5" / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        tmp = seed_dir / "README-seed.md"
        tmp.write_text(text.replace(SECLOG_SHA, ""), encoding="utf-8")
        print(f"seed: stripped seclog sha token -> {tmp}")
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
