#!/usr/bin/env python3
"""PUSH3 harness (stdlib): verify whitelist commit pushed, exclusions held.

Checks push3 commit (378512f) tree: check-acpi.py sha256 ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48, all 18
whitelist paths present in tree, commit diff (parent..commit) touches only
whitelist paths, HARD EXCLUDE paths absent from tree+diff (config/a71.env,
vendor/**, PRODIMG2, GCD, MMUALLOC, GCCBCR, TASADAPT, FD11BUILD, out/*.fd;
restored test-production-* / winpe files: absent from diff only, since
test-production-e2e.py pre-exists in parent tree), remote==HEAD via
ls-remote. --seed injects config/a71.env into checked tree so the
excluded-absent check must FAIL (exit 1). Exit 1 on any FAIL.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "378512f556b8f6b06a2ff8211d30c51983422da8"
PARENT = "56f569ac82fd0d8ceb82e65d9f2e50adb3e66dec"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"

WHITELIST = [
    "scripts/check-acpi.py", "acpi/CHECKINT-AUDIT.md", "scripts/test-checkint.py",
    "acpi/FD11VENDOR-AUDIT.md", "scripts/test-fd11vendor.py",
    "scripts/fd-build-windows11.sh", "scripts/wim-stage.py",
    "scripts/stage-drivers.py", "scripts/make-gpt.py", "scripts/test-wim-stage.py",
    "scripts/test-production-image.py", "PRODIMG-AUDIT.md",
    "scripts/test-prodimg.py", "acpi/AUDIOSTK-AUDIT.md", "acpi/extra-spkdep.dsl",
    "scripts/test-audiostk.py", "PUSH2-AUDIT.md", "scripts/test-push2.py",
]
# Absent from commit tree (exact paths; vendor/out checked by prefix below).
EXCLUDED_TREE_EXACT = {
    "config/a71.env", "PRODIMG2-AUDIT.md", "scripts/test-prodimg2.py",
    "acpi/GCD-AUDIT.md", "patches/memmap-heap2-fix.patch", "scripts/test-gcd.py",
    "acpi/MMUALLOC-AUDIT.md", "scripts/test-mmualoc.py", "patches/mmualoc-note.patch",
    "acpi/GCCBCR-AUDIT.md", "scripts/test-gccbcr.py", "patches/uke-gccbcr-fix.patch",
    "acpi/TASADAPT-AUDIT.md", "scripts/test-tasadapt.py",
    "patches/tas256x-adapt-draft.patch", "scripts/test-fd11build.py",
    "acpi/FD11BUILD-AUDIT.md", "out/SILICIUM_UEFI-windows11.fd",
}
EXCLUDED_PREFIXES = ("vendor/",)
# Absent from commit diff (exact + prefixes); tree may pre-contain some
# (test-production-e2e.py, winpe files) via parent history.
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "scripts/test-production-e2e.py", "scripts/test-production-preinjected.py",
    "scripts/test-production-rehearsal.py", "scripts/test-production-validate.py",
    "scripts/fd-build-windows9.sh", "scripts/make-winpe-image.py",
    "scripts/test-winpe-image.py",
}
fails = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok:
        fails.append(name)


def git(*args, timeout=60, binary=False):
    r = subprocess.run(["git", "-C", str(ROOT), *args],
                       capture_output=True, timeout=timeout)
    out = r.stdout if binary else r.stdout.decode("utf-8", "replace")
    return r.returncode, out, r.stderr.decode("utf-8", "replace")


def main():
    seed = "--seed" in sys.argv
    rc, head, _ = git("rev-parse", "HEAD")
    head = head.strip()
    check("commit-exists", git("cat-file", "-e", COMMIT + "^{commit}")[0] == 0, COMMIT)
    parents = git("rev-parse", COMMIT + "^")[1].strip()
    check("commit-parent", parents == PARENT, parents[:12])
    check("commit-ancestor-of-HEAD",
          git("merge-base", "--is-ancestor", COMMIT, head)[0] == 0, head[:12])

    rc, blob, _ = git("show", f"{COMMIT}:scripts/check-acpi.py", binary=True)
    sha = hashlib.sha256(blob).hexdigest() if rc == 0 else ""
    check("check-acpi-sha", sha == CHECKACPI_SHA, sha)

    tree = set(git("ls-tree", "-r", "--name-only", COMMIT)[1].splitlines())
    missing = [p for p in WHITELIST if p not in tree]
    check("whitelist-in-tree", not missing,
          f"{len(WHITELIST) - len(missing)}/{len(WHITELIST)}" + (f" missing={missing}" if missing else ""))

    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-subset-whitelist", diff <= set(WHITELIST),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(WHITELIST))}" if diff - set(WHITELIST) else ""))
    check("diff-includes-check-acpi", "scripts/check-acpi.py" in diff)

    if seed:
        tree = tree | {"config/a71.env"}  # poison: assert presence => absent-check must FAIL
        print("SEED config/a71.env injected into checked tree (assert-expected-present)")
    bad_tree = sorted(p for p in tree
                      if p in EXCLUDED_TREE_EXACT or p.startswith(EXCLUDED_PREFIXES))
    check("excluded-absent-tree", not bad_tree, f"bad={bad_tree}" if bad_tree else "")
    bad_diff = sorted(p for p in diff
                      if p in EXCLUDED_DIFF_EXACT or p.startswith(EXCLUDED_PREFIXES))
    check("excluded-absent-diff", not bad_diff, f"bad={bad_diff}" if bad_diff else "")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD", timeout=60)
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote==HEAD", remote == head, f"remote={remote[:12]} HEAD={head[:12]} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
