#!/usr/bin/env python3
"""PUSH4 harness (stdlib): verify whitelist commit pushed, exclusions held.

Checks push4 commit (13d6308) tree: all 8 whitelist paths present in
HEAD/commit tree, commit diff (parent 378512f..commit) touches exactly
the whitelist paths, scripts/check-acpi.py blob sha256 via git show ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
HARD EXCLUDE paths absent from commit tree+diff (config/a71.env,
vendor/**, GCD, TASADAPT, PRODIMG2, FD11BUILD, HOBZERO, UFSWIN,
out/ artifact; pre-existing winpe/fd9 mods absent from diff only),
commit blobs <=1MiB, remote==HEAD via ls-remote. --seed [path]
(default config/a71.env) injects the path into the checked tree so
the excluded-absent check must FAIL (exit 1). Exit 1 on any FAIL.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "13d6308f868feb3ae88da0e24007e58f0f1a9f10"
PARENT = "378512f556b8f6b06a2ff8211d30c51983422da8"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"

WHITELIST = [
    "patches/uke-gccbcr-fix.patch", "acpi/GCCBCR-AUDIT.md",
    "scripts/test-gccbcr.py", "acpi/MMUALLOC-AUDIT.md",
    "patches/mmualoc-note.patch", "scripts/test-mmualoc.py",
    "PUSH3-AUDIT.md", "scripts/test-push3.py",
]
# Absent from commit tree (exact; vendor/out by prefix, hobzero/ufswin by token).
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
    "acpi/TASADAPT-AUDIT.md", "patches/tas256x-adapt-draft.patch",
    "scripts/test-tasadapt.py",
    "acpi/GCD-AUDIT.md", "patches/memmap-heap2-fix.patch",
    "scripts/test-gcd.py",
    "PRODIMG2-AUDIT.md", "scripts/test-prodimg2.py",
    "FD11BUILD-AUDIT.md", "scripts/test-fd11build.py",
    "out/SILICIUM_UEFI-windows11.fd", "patches/ufs-inf-fix.patch",
}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/")
EXCLUDED_TOKENS = ("hobzero", "ufswin")
# Absent from commit diff (exact + prefixes + tokens); tree may
# pre-contain logs/** and the winpe/fd9 scripts via parent history.
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "scripts/fd-build-windows9.sh", "scripts/make-winpe-image.py",
    "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_PREFIXES = ("vendor/", "tmp/", "logs/", "out/")
EXCLUDED_DIFF_TOKENS = EXCLUDED_TOKENS + (
    "tasadapt", "tas256x", "prodimg2", "fd11build", "test-gcd",
    "gcd-audit", "memmap-heap2",
)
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


def seed_path_from(argv):
    for i, a in enumerate(argv):
        if a.startswith("--seed="):
            return a.split("=", 1)[1] or "config/a71.env"
        if a == "--seed":
            nxt = argv[i + 1] if i + 1 < len(argv) else ""
            return nxt if nxt and not nxt.startswith("--") else "config/a71.env"
    return None


def is_excluded_tree(p):
    low = p.lower()
    return (p in EXCLUDED_TREE_EXACT or p.startswith(EXCLUDED_TREE_PREFIXES)
            or any(t in low for t in EXCLUDED_TOKENS))


def is_excluded_diff(p):
    low = p.lower()
    return (p in EXCLUDED_DIFF_EXACT or p.startswith(EXCLUDED_DIFF_PREFIXES)
            or any(t in low for t in EXCLUDED_DIFF_TOKENS))


def main():
    seed = seed_path_from(sys.argv[1:])
    rc, head, _ = git("rev-parse", "HEAD")
    head = head.strip()
    check("commit-exists", git("cat-file", "-e", COMMIT + "^{commit}")[0] == 0, COMMIT)
    parents = git("rev-parse", COMMIT + "^")[1].strip()
    check("commit-parent", parents == PARENT, parents[:12])
    check("commit-ancestor-of-HEAD",
          git("merge-base", "--is-ancestor", COMMIT, head)[0] == 0, head[:12])
    check("head-is-commit", head == COMMIT, head[:12])

    rc, blob, err = git("show", f"{COMMIT}:scripts/check-acpi.py", binary=True)
    sha = hashlib.sha256(blob).hexdigest() if rc == 0 else ""
    check("check-acpi-sha-git-show", sha == CHECKACPI_SHA, sha or err.strip()[:80])

    commit_tree = set(git("ls-tree", "-r", "--name-only", COMMIT)[1].splitlines())
    missing = [p for p in WHITELIST if p not in commit_tree]
    check("whitelist-in-commit-tree", not missing,
          f"{len(WHITELIST) - len(missing)}/{len(WHITELIST)}" + (f" missing={missing}" if missing else ""))
    head_tree = set(git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines())
    missing_h = [p for p in WHITELIST if p not in head_tree]
    check("whitelist-in-head-tree", not missing_h,
          f"{len(WHITELIST) - len(missing_h)}/{len(WHITELIST)}" + (f" missing={missing_h}" if missing_h else ""))

    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-whitelist", diff == set(WHITELIST),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(WHITELIST))} missing={sorted(set(WHITELIST) - diff)}"
                                   if diff != set(WHITELIST) else ""))

    tree = commit_tree
    if seed:
        tree = tree | {seed}  # poison: assert presence => absent-check must FAIL
        print(f"SEED {seed} injected into checked tree (assert-expected-absent)")
    bad_tree = sorted(p for p in tree if is_excluded_tree(p))
    check("excluded-absent-tree", not bad_tree, f"bad={bad_tree}" if bad_tree else "")
    bad_diff = sorted(p for p in diff if is_excluded_diff(p))
    check("excluded-absent-diff", not bad_diff, f"bad={bad_diff}" if bad_diff else "")

    oversize = []
    for p in sorted(diff):
        rc2, sz, _ = git("cat-file", "-s", f"{COMMIT}:{p}")
        if rc2 != 0 or int((sz or "0").strip() or 0) > 1024 * 1024:
            oversize.append(p)
    check("commit-blobs-le-1mib", not oversize, f"oversize={oversize}" if oversize else "")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD", timeout=60)
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote==HEAD", remote == head, f"remote={remote[:12]} HEAD={head[:12]} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
