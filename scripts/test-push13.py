#!/usr/bin/env python3
"""PUSH13 harness (stdlib): verify whitelist commit pushed, exclusions held.

Checks push13 commit (82dc0f7) tree: all 14 whitelist paths present in
HEAD/commit tree, commit diff (parent 2df6743..commit) touches exactly
the 13 changed whitelist paths (patches/moorea-pil-ext-subsys.patch is
whitelisted but pre-tracked unchanged since 483dc51, identical blob, so
it is in the tree but cannot appear in the diff), scripts/check-acpi.py
blob sha256 via git show ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/make-winpe-image.py blob sha256 via git show ==
594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49,
HARD EXCLUDE paths absent from commit tree+diff (config/a71.env,
vendor/**, out/**, tmp/** tree; WINPEBUILD/DXESEQ/BISECTREADY/HOBSRC/
TASWIMFIX/GUIDE2/VENDORPOP lane files; logs/** diff-only as historical
logs are tracked; TEST-GUIDE.md and pre-existing windows9 mods
scripts/fd-build-windows9.sh, scripts/test-winpe-image.py are
historical-tree paths, so diff-only), commit blobs <=1MiB,
remote==HEAD via ls-remote. --seed [path] (default config/a71.env;
bare "config" also maps to config/a71.env) injects the path into the
checked tree so the excluded-absent check must FAIL (exit 1).
Exit 1 on any FAIL.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "82dc0f79d73851c8d9f210b95627fc0be149d0ed"
PARENT = "2df6743ce87b7fa8ca8dc4e73f56168790d35d99"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
BUILDER_SHA = "594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49"
MOOREA_SHA = "6db013cdf3b07a8302692523c9b4abd8ca68954b91877ec97ec6867a65287422"

WHITELIST = [
    "PUSH12-AUDIT.md", "scripts/test-push12.py",
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "acpi/UKEREBASE-AUDIT.md", "patches/uke-gccbcr-fix2.patch",
    "scripts/test-ukerebase.py",
    "acpi/TASSTAGE-AUDIT.md", "scripts/test-tasstage.py",
    "WINDOWS-HOST-GUIDE.md", "scripts/test-winhostspec.py",
    "PILEXTRECOVER-AUDIT.md", "patches/moorea-pil-ext-subsys.patch",
    "scripts/test-pilextrecover.py",
]
# Pre-tracked unchanged at parent: in tree, never in diff.
EXPECTED_DIFF = [p for p in WHITELIST if p != "patches/moorea-pil-ext-subsys.patch"]
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
    "BISECTREADY-AUDIT.md", "scripts/test-bisectready.py",
    "scripts/test-hobsrc.py",
    "scripts/test-taswimfix.py", "patches/wim-stage-tasfix.patch",
    "scripts/test-winpebuild.py", "scripts/test-dxeseq.py",
    "scripts/test-guide2.py",
    "FD11BUILD-AUDIT.md", "scripts/test-fd11build.py",
    "FDMEMMAP-AUDIT.md", "scripts/test-fdmemmap.py",
    "PILPGMRECOVER-AUDIT.md", "scripts/test-pilpgmrecover.py",
}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_TREE_TOKENS = (
    "winpebuild", "dxeseq", "bisectready", "hobsrc", "taswimfix",
    "vendorpop", "guide2", "fd11build", "fdmemmap", "pilpgmrecover",
)
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "TEST-GUIDE.md",
    "scripts/fd-build-windows9.sh",
    "scripts/test-winpe-image.py",
}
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


def main():
    seed = seed_path_from(sys.argv[1:])
    rc, head, _ = git("rev-parse", "HEAD")
    head = head.strip()
    check("commit-exists", git("cat-file", "-e", COMMIT + "^{commit}")[0] == 0, COMMIT)
    parents = git("rev-parse", COMMIT + "^")[1].strip()
    check("commit-parent", parents == PARENT, parents[:12])
    check("commit-ancestor-of-HEAD",
          git("merge-base", "--is-ancestor", COMMIT, head)[0] == 0, head[:12])

    rc, blob, err = git("show", f"{COMMIT}:scripts/check-acpi.py", binary=True)
    sha = hashlib.sha256(blob).hexdigest() if rc == 0 else ""
    check("check-acpi-sha-git-show", sha == CHECKACPI_SHA, sha or err.strip()[:80])

    rc, blob, err = git("show", f"{COMMIT}:scripts/make-winpe-image.py", binary=True)
    sha = hashlib.sha256(blob).hexdigest() if rc == 0 else ""
    check("builder-sha-git-show", sha == BUILDER_SHA, sha or err.strip()[:80])

    rc, blob, err = git("show", f"{COMMIT}:patches/moorea-pil-ext-subsys.patch", binary=True)
    sha = hashlib.sha256(blob).hexdigest() if rc == 0 else ""
    check("moorea-patch-sha-git-show", sha == MOOREA_SHA, sha or err.strip()[:80])

    commit_tree = set(git("ls-tree", "-r", "--name-only", COMMIT)[1].splitlines())
    head_tree = set(git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines())
    missing = [p for p in WHITELIST if p not in commit_tree]
    check("whitelist-in-commit-tree", not missing,
          f"{len(WHITELIST) - len(missing)}/{len(WHITELIST)}" + (f" missing={missing}" if missing else ""))
    missing_h = [p for p in WHITELIST if p not in head_tree]
    check("whitelist-in-head-tree", not missing_h,
          f"{len(WHITELIST) - len(missing_h)}/{len(WHITELIST)}" + (f" missing={missing_h}" if missing_h else ""))

    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-expected13", diff == set(EXPECTED_DIFF),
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
