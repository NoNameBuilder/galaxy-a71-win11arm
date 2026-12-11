#!/usr/bin/env python3
"""Verify FD10 docs push (stdlib + git).

Usage:
  python3 scripts/test-docpush.py          # PASS/FAIL, exit 0/1
  python3 scripts/test-docpush.py --seed   # assert config/a71.env in HEAD -> FAIL expected

Checks: HEAD commit (git show --name-only) contains the whitelist paths
present at snapshot and changed in that commit; HEAD tree (git ls-tree)
contains all present-at-snapshot whitelist paths and NOT config/a71.env;
remote main == local HEAD (live git ls-remote, else LSREMOTE_MAIN cached
in logs/phase-docpush-*.log recorded during the lane).

Snapshot exception: scripts/extract-stock-drivers.py was present on disk
but already tracked and clean at pre-push HEAD (git diff HEAD empty), so
it is in the HEAD tree but not in the commit diff. NEVER edit contents,
so it cannot (and need not) appear in git show --name-only.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

WHITELIST_PRESENT_AT_SNAPSHOT = [
    "README.md", "TEST-GUIDE.md", "FD10-REPORT.md", "BOOT10-AUDIT.md",
    "CLEANUP-AUDIT.md", "STOCKBOOT-AUDIT.md", "README-STATUS-AUDIT.md",
    "acpi/HANG-AUDIT.md", "scripts/test-boot10.py", "scripts/test-cleanup.py",
    "scripts/test-hang.py", "scripts/test-stockboot.py",
    "scripts/test-readme-status.py", "scripts/fd-build-windows10.sh",
    "scripts/extract-stock-drivers.py", "patches/memmap-heap-fix.patch",
]
PRETRACKED_CLEAN = ["scripts/extract-stock-drivers.py"]
EXPECTED_IN_COMMIT = [p for p in WHITELIST_PRESENT_AT_SNAPSHOT if p not in PRETRACKED_CLEAN]

fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def run(cmd):
    r = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True, timeout=60)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def ls_remote_main():
    try:
        rc, out, err = run(["git", "ls-remote", "origin", "refs/heads/main"])
    except Exception:
        rc, out = 1, ""
    if rc == 0 and out:
        for line in out.splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[-1] == "refs/heads/main":
                return parts[0], "live"
    # Offline fallback: cached proof recorded in lane log.
    logs = sorted((ROOT / "logs").glob("phase-docpush-*.log"),
                  key=lambda p: p.stat().st_mtime, reverse=True)
    for log in logs:
        text = log.read_text(errors="ignore")
        hits = re.findall(r"LSREMOTE_MAIN=([0-9a-f]{40})", text)
        if not hits:
            hits = re.findall(r"([0-9a-f]{40})\s+refs/heads/main", text)
        if hits:
            return hits[-1], f"cached:{log.name}"
    return "", "none"


def main():
    seed = "--seed" in sys.argv[1:]

    rc, head, err = run(["git", "rev-parse", "HEAD"])
    check("local HEAD exists", rc == 0 and len(head) == 40, head[:12] + err[:100])

    rc, show_out, err = run(["git", "show", "--name-only", "--pretty=format:", "HEAD"])
    commit_files = [ln.strip() for ln in show_out.splitlines() if ln.strip()]
    missing = [p for p in EXPECTED_IN_COMMIT if p not in commit_files]
    check("HEAD commit contains whitelist changed paths (git show --name-only)",
          rc == 0 and not missing, f"missing={missing} count={len(commit_files)}")
    stray = [p for p in commit_files if p not in WHITELIST_PRESENT_AT_SNAPSHOT]
    check("HEAD commit contains no non-whitelist paths", rc == 0 and not stray, f"stray={stray}")

    rc, tree_out, err = run(["git", "ls-tree", "-r", "--name-only", "HEAD"])
    tree = [ln.strip() for ln in tree_out.splitlines() if ln.strip()]
    missing_tree = [p for p in WHITELIST_PRESENT_AT_SNAPSHOT if p not in tree]
    check("HEAD tree contains all whitelist paths present at snapshot (git ls-tree)",
          rc == 0 and not missing_tree, f"missing={missing_tree}")
    check("scripts/extract-stock-drivers.py in HEAD tree (pre-tracked clean)",
          "scripts/extract-stock-drivers.py" in tree)

    if seed:
        print("SEED asserting deliberately absent config/a71.env in HEAD tree")
        check("SEED config/a71.env in HEAD tree", "config/a71.env" in tree,
              "expected present (seed, must FAIL)")
    else:
        # Exact path only: config/a71.env.example is tracked at HEAD (pre-existing).
        check("config/a71.env NOT in HEAD tree (git ls-tree)",
              "config/a71.env" not in tree)
    check("config/a71.env not in HEAD commit", "config/a71.env" not in commit_files)

    remote, source = ls_remote_main()
    check("remote main == local HEAD", len(remote) == 40 and remote == head,
          f"remote={remote[:12]} source={source} local={head[:12]}")

    print(f"RESULT {'FAIL' if fails else 'PASS'} seed={seed} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
