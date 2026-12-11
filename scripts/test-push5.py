#!/usr/bin/env python3
"""PUSH5 harness (stdlib): verify whitelist commit pushed, exclusions held.

Checks push5 commit (5ef94e6) tree: all 7 whitelist paths and the 5
PRODIMG2-restored paths present in HEAD/commit tree, commit diff
(parent 13d6308..commit) touches exactly the 7 whitelist paths
(restored five already in parent, byte-identical, no diff),
scripts/check-acpi.py blob sha256 via git show ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
restored-five blob sha256 match PRODIMG2-AUDIT.md, HARD EXCLUDE paths
absent from commit tree+diff (config/a71.env, vendor/**, GCD,
FD11BUILD/FD11IASL, HOBZERO, UFSWIN, Q6AFE, VENDRV, out/ artifact;
pre-existing winpe/fd9/fd11 mods absent from diff only), commit blobs
<=1MiB, remote==HEAD via ls-remote. --seed [path] (default
config/a71.env) injects the path into the checked tree so the
excluded-absent check must FAIL (exit 1). Exit 1 on any FAIL.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "5ef94e691d5da3c33abbd263ec216f6fdca22868"
PARENT = "13d6308f868feb3ae88da0e24007e58f0f1a9f10"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"

WHITELIST = [
    "patches/tas256x-adapt-draft.patch", "acpi/TASADAPT-AUDIT.md",
    "scripts/test-tasadapt.py", "PRODIMG2-AUDIT.md",
    "scripts/test-prodimg2.py", "PUSH4-AUDIT.md", "scripts/test-push4.py",
]
RESTORED5 = {
    "scripts/test-production-e2e.py": "83eb8a8eeb602b85e55a66f8b2e36f99534103f6aa11ff2776ac2f445a3b929c",
    "scripts/test-preinjected-wim.py": "998dc226e56d7404e3309f12d06295427d88d0507b03fd4a531ef252853d1745",
    "scripts/make-image-rehearsal.py": "0b2eb6d8cca0544f022a83973a912f1c5f48aa51836544df4f9208e5805a6d25",
    "scripts/test-image-rehearsal.py": "1d1a0190651ecb810fdf55cdfb9ba9d29bf4563d80fef2b9b3e41d4455ee476a",
    "scripts/validate.py": "34bc06957806650fa2349156227eb70e60164f104dd71533087932315c74862d",
}
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
    "acpi/GCD-AUDIT.md", "patches/memmap-heap2-fix.patch",
    "scripts/test-gcd.py",
    "FD11BUILD-AUDIT.md", "scripts/test-fd11build.py",
    "patches/hobzero-note.patch", "scripts/test-hobzero.py",
    "acpi/UFSWIN-AUDIT.md", "patches/ufs-inf-fix.patch",
    "scripts/test-ufswin.py",
    "out/SILICIUM_UEFI-windows11.fd",
}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/")
EXCLUDED_TOKENS = ("hobzero", "ufswin", "q6afe", "vendrv")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "scripts/fd-build-windows11.sh", "scripts/fd-build-windows9.sh",
    "scripts/make-winpe-image.py", "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_PREFIXES = ("vendor/", "tmp/", "logs/", "out/")
EXCLUDED_DIFF_TOKENS = EXCLUDED_TOKENS + (
    "fd11build", "fd11iasl", "test-gcd", "gcd-audit", "memmap-heap2",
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
    head_tree = set(git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines())
    want_tree = WHITELIST + list(RESTORED5)
    missing = [p for p in want_tree if p not in commit_tree]
    check("whitelist+restored5-in-commit-tree", not missing,
          f"{len(want_tree) - len(missing)}/{len(want_tree)}" + (f" missing={missing}" if missing else ""))
    missing_h = [p for p in want_tree if p not in head_tree]
    check("whitelist+restored5-in-head-tree", not missing_h,
          f"{len(want_tree) - len(missing_h)}/{len(want_tree)}" + (f" missing={missing_h}" if missing_h else ""))

    bad_sha = []
    for p, want in RESTORED5.items():
        r2, b2, _ = git("show", f"{COMMIT}:{p}", binary=True)
        if r2 != 0 or hashlib.sha256(b2).hexdigest() != want:
            bad_sha.append(p)
    check("restored5-blob-sha", not bad_sha, f"bad={bad_sha}" if bad_sha else "")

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
