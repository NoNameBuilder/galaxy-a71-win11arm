#!/usr/bin/env python3
"""PUSH2 harness (stdlib): verify whitelist commit pushed, exclusions held.

Checks HEAD tree contains all snapshot-present whitelist paths, HEAD
commit (via git show --name-only) touches only whitelist paths and no
HARD EXCLUDE path, config/a71.env + vendor/** absent from HEAD additions
and tree, recorded sha is HEAD/ancestor, and remote==HEAD when network
allows. --seed injects config/a71.env into checked additions so the
config check must FAIL (exit 1). Exit 1 on any FAIL.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RECORDED_SHA = "56f569ac82fd0d8ceb82e65d9f2e50adb3e66dec"
BASE_SHA = "13e26136e1cf474722315f8cef2aa04e0e786dfd"

WHITELIST = [
    "acpi/SECPHIT-AUDIT.md", "acpi/CAMP-AUDIT.md", "acpi/FD10FV-AUDIT.md",
    "acpi/MUPERFECT2-AUDIT.md", "acpi/UKEBUILD-AUDIT.md", "acpi/UKEFIX-AUDIT.md",
    "acpi/DEBUGCAP-AUDIT.md", "acpi/DWC3VENDOR-AUDIT.md", "acpi/CHECKFIX-AUDIT.md",
    "acpi/VAL6035-AUDIT.md", "acpi/merged8/a71-merged8.dsl", "MERGE8-REPORT.md",
    "FD11PREP-AUDIT.md", "WINIMG-AUDIT.md", "PIT-AUDIT.md", "RECOVERYALT-AUDIT.md",
    "STOCKHUNT-AUDIT.md", "patches/secphit-note.patch", "patches/fd10fv-note.patch",
    "patches/a71pkg-mu-perfect2.patch", "patches/uke-buildfix.patch",
    "patches/uke-wiring-fix.patch", "patches/debugcap-note.patch",
    "patches/check-acpi-campfix.patch", "patches/check-acpi-6035fix.patch",
    "scripts/test-secphit.py", "scripts/test-fd10fv.py", "scripts/test-muperfect2.py",
    "scripts/test-ukebuild.py", "scripts/test-ukefix.py", "scripts/test-debugcap.py",
    "scripts/test-dwc3vendor.py", "scripts/test-checkfix.py", "scripts/test-val6035.py",
    "scripts/test-merge8.py", "scripts/test-fd11prep.py", "scripts/test-winimg.py",
    "scripts/test-pit.py", "scripts/test-recoveryalt.py", "scripts/test-stockhunt.py",
    "acpi/extra-campfix.dsl",
]
HARD_EXACT = {
    "scripts/fd-build-windows11.sh", "scripts/fd-build-windows10.sh",
    "scripts/fd-build-windows9.sh", "scripts/check-acpi.py", "acpi/GCD-AUDIT.md",
    "patches/memmap-heap2-fix.patch", "scripts/test-gcd.py", "acpi/GCCBCR-AUDIT.md",
    "patches/uke-gccbcr-fix.patch", "scripts/test-gccbcr.py", "scripts/test-mmualoc.py",
    "acpi/MMUALLOC-AUDIT.md", "patches/mmualoc-note.patch", "acpi/TASADAPT-AUDIT.md",
    "patches/tas256x-adapt-draft.patch", "scripts/test-tasadapt.py",
    "scripts/test-checkint.py", "acpi/CHECKINT-AUDIT.md", "scripts/wim-stage.py",
    "scripts/stage-drivers.py", "scripts/make-gpt.py", "scripts/test-prodimg.py",
    "PRODIMG-AUDIT.md", "acpi/FD11VENDOR-AUDIT.md", "scripts/test-fd11vendor.py",
    "config/a71.env", "scripts/make-winpe-image.py", "scripts/test-winpe-image.py",
}
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def git(*args, timeout=30):
    r = subprocess.run(["git", "-C", str(ROOT), *args],
                       capture_output=True, text=True, timeout=timeout)
    return r.returncode, r.stdout, r.stderr


def is_hard(p):
    return p in HARD_EXACT or p.startswith(("vendor/", "tmp/", "out/", "logs/"))


def main():
    seed = "--seed" in sys.argv[1:]
    rc, head, _ = git("rev-parse", "HEAD")
    head = head.strip()
    check("head-readable", rc == 0 and len(head) == 40, head)
    check("recorded-sha-is-head", head == RECORDED_SHA, head)

    rc, tree_out, _ = git("ls-tree", "-r", "--name-only", "HEAD")
    tree = set(tree_out.splitlines())
    check("head-tree-readable", rc == 0, str(len(tree)))

    missing = [p for p in WHITELIST if p not in tree]
    check("whitelist-present-in-head-tree", not missing,
          f"missing={missing}" if missing else f"{len(WHITELIST)} paths")

    rc, show_out, _ = git("show", "--name-only", "--pretty=format:", "HEAD")
    commit_files = [l for l in show_out.splitlines() if l.strip()]
    check("commit-files-readable", rc == 0 and bool(commit_files), str(len(commit_files)))
    check("commit-files-subset-whitelist",
          all(p in WHITELIST for p in commit_files),
          f"non-whitelist={[p for p in commit_files if p not in WHITELIST]}")
    bad_hard = [p for p in commit_files if is_hard(p)]
    check("no-hard-exclude-in-commit", not bad_hard, f"bad={bad_hard}")

    # Additions relative to pre-push base; seed injects forbidden config path.
    rc, diff_out, _ = git("diff", "--name-only", f"{BASE_SHA}..{RECORDED_SHA}")
    additions = diff_out.splitlines() if rc == 0 else commit_files
    if seed:
        additions = additions + ["config/a71.env"]
    check("config-env-absent-additions", "config/a71.env" not in additions,
          "seed-injected" if seed else "")
    check("vendor-absent-additions", not any(p.startswith("vendor/") for p in additions))
    check("config-env-absent-tree", "config/a71.env" not in tree)
    check("vendor-absent-tree", not any(p.startswith("vendor/") for p in tree))

    # Blob sizes in HEAD commit must be <= 1 MiB.
    rc, blobs, _ = git("show", "--pretty=format:", "--name-only", RECORDED_SHA)
    oversize = []
    for p in [l for l in blobs.splitlines() if l.strip()]:
        rc2, sz, _ = git("cat-file", "-s", f"{RECORDED_SHA}:{p}")
        if rc2 == 0 and int(sz.strip() or 0) > 1024 * 1024:
            oversize.append(p)
    check("commit-blobs-le-1mib", not oversize, f"oversize={oversize}")

    # Remote: recompute if network OK, else fall back to recorded sha.
    try:
        rc, remote_out, _ = git("ls-remote", "origin", "refs/heads/main", timeout=20)
        remote_sha = remote_out.split()[0] if rc == 0 and remote_out.split() else ""
    except Exception as e:  # network unavailable / timeout
        remote_sha, rc = "", -1
        print(f"WARN ls-remote unavailable: {e}")
    if remote_sha:
        check("remote-eq-head", remote_sha == head, remote_sha)
    else:
        rc2, _, _ = git("merge-base", "--is-ancestor", RECORDED_SHA, "HEAD")
        check("recorded-sha-ancestor-offline-fallback", rc2 == 0, RECORDED_SHA)

    print(f"SUMMARY {'PASS' if not fails else 'FAIL'} fails={fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
