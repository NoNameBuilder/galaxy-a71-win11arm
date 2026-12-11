#!/usr/bin/env python3
"""PUSH16 harness (stdlib): verify whitelist commit pushed, exclusions held.

Checks push16 commit (45a6494) tree: all 10 whitelist paths present in
HEAD/commit tree, commit diff (parent 1941c10..commit) touches exactly
the 10 whitelist paths, scripts/check-acpi.py blob sha256 via git show ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py blob sha256 via git show ==
01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3,
HARD EXCLUDE paths absent from commit tree+diff (config/a71.env,
vendor/**, out/**, tmp/** tree; CHKSUM/ISOHUNT/WINPEDEPLOY/VALMEM/
TOUCHSTAGE/BISECTPROTO/VERIFYDRV lane tokens and sibling FD11BUILD/
PILPGMRECOVER/BISECT-PROTOCOL lane files; logs/** diff-only),
commit blobs <=1MiB, remote==HEAD via ls-remote.
--seed [path] (default config/a71.env; bare "config" also maps to
config/a71.env) injects the path into the checked tree so the
excluded-absent check must FAIL (exit 1). Exit 1 on any FAIL.

Whitelist note: entry "TASWIMINT-AUDIT.md" is present only as
"acpi/TASWIMINT-AUDIT.md" (its sole on-disk location); that exact
path is the 10th whitelist member checked here.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "45a6494c4cd4127778a66457d2e20907a77eb3b2"
PARENT = "1941c1000b3484224ec0360b9b9952b3e7e42d36"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "01e368c6a3d828f9f1d1786a7714f697eab9a90e32d7ef3d8f1fe438a2e1ece3"

WHITELIST = [
    "PUSH15-AUDIT.md", "scripts/test-push15.py",
    "acpi/TASWIMINT-AUDIT.md", "scripts/test-taswimint.py",
    "scripts/stage-drivers.py", "README.md",
    "README2-AUDIT.md", "scripts/test-readme2.py",
    "acpi/TOUCHHUNT-AUDIT.md", "scripts/test-touchhunt.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
    "BISECT-PROTOCOL.md", "scripts/test-bisectproto.py",
    "FD11BUILD-AUDIT.md", "scripts/test-fd11build.py",
    "ISOHUNT-AUDIT.md", "scripts/test-isohunt.py",
    "PILPGMRECOVER-AUDIT.md", "scripts/test-pilpgmrecover.py",
    "VERIFYDRV-AUDIT.md", "scripts/test-verifydrv.py",
    "scripts/test-valmem.py", "scripts/test-winpeploy.py",
}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_TREE_TOKENS = (
    "chksum", "isohunt", "winpedeploy", "valmem", "touchstage",
    "bisectproto", "bisect-protocol", "verifydrv",
    "fd11build", "pilpgmrecover",
)
EXCLUDED_DIFF_EXACT = set(EXCLUDED_TREE_EXACT)
EXCLUDED_DIFF_PREFIXES = ("vendor/", "tmp/", "logs/", "out/")
EXCLUDED_DIFF_TOKENS = EXCLUDED_TREE_TOKENS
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
        seed = None
        if a.startswith("--seed="):
            seed = a.split("=", 1)[1]
        elif a == "--seed":
            nxt = argv[i + 1] if i + 1 < len(argv) else ""
            seed = nxt if nxt and not nxt.startswith("--") else "config/a71.env"
        if seed is not None:
            if seed in ("", "config"):
                return "config/a71.env"
            return seed
    return None


def is_excluded_tree(p):
    low = p.lower()
    return (p in EXCLUDED_TREE_EXACT or p.startswith(EXCLUDED_TREE_PREFIXES)
            or any(t in low for t in EXCLUDED_TREE_TOKENS))


def is_excluded_diff(p):
    low = p.lower()
    return (p in EXCLUDED_DIFF_EXACT or p.startswith(EXCLUDED_DIFF_PREFIXES)
            or any(t in low for t in EXCLUDED_DIFF_TOKENS))


def blob_sha(rev_path):
    rc, blob, _ = git("show", rev_path, binary=True)
    return hashlib.sha256(blob).hexdigest() if rc == 0 else ""


def main():
    seed = seed_path_from(sys.argv[1:])
    rc, head, _ = git("rev-parse", "HEAD")
    head = head.strip()
    check("commit-exists", git("cat-file", "-e", COMMIT + "^{commit}")[0] == 0, COMMIT)
    parents = git("rev-parse", COMMIT + "^")[1].strip()
    check("commit-parent", parents == PARENT, parents[:12])
    check("commit-ancestor-of-HEAD",
          git("merge-base", "--is-ancestor", COMMIT, head)[0] == 0, head[:12])

    sha = blob_sha(f"{COMMIT}:scripts/check-acpi.py")
    check("check-acpi-sha-git-show", sha == CHECKACPI_SHA, sha)

    sha = blob_sha(f"{COMMIT}:scripts/stage-drivers.py")
    check("stage-drivers-sha-git-show", sha == STAGE_DRIVERS_SHA, sha)

    commit_tree = set(git("ls-tree", "-r", "--name-only", COMMIT)[1].splitlines())
    head_tree = set(git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines())
    missing = [p for p in WHITELIST if p not in commit_tree]
    check("whitelist-in-commit-tree", not missing,
          f"{len(WHITELIST) - len(missing)}/{len(WHITELIST)}" + (f" missing={missing}" if missing else ""))
    missing_h = [p for p in WHITELIST if p not in head_tree]
    check("whitelist-in-head-tree", not missing_h,
          f"{len(WHITELIST) - len(missing_h)}/{len(WHITELIST)}" + (f" missing={missing_h}" if missing_h else ""))

    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-expected10", diff == set(EXPECTED_DIFF),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(EXPECTED_DIFF))} missing={sorted(set(EXPECTED_DIFF) - diff)}"
                                    if diff != set(EXPECTED_DIFF) else ""))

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
