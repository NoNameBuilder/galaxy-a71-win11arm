#!/usr/bin/env python3
"""PUSH45 harness (stdlib): verify whitelist commit pushed, exclusions held.

Checks push45 commit tree: all 13 whitelist paths present in HEAD/commit
tree, commit diff (parent 6c8a13f5..commit) touches exactly the 13 whitelist
paths, scripts/check-acpi.py blob sha256 via git show ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py blob sha256 via git show HEAD/commit ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh blob sha256 via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
TEST-GUIDE.md in HEAD (and commit) contains R1 token
`do not reflash boot10/boot11 just to recreate Stage 0`,
HARD EXCLUDE paths absent from commit diff and tree
(SECLOGFD/PMICTIME/HOBLINE/SHAFIX6/MEMMAPFD/VERIFY4/HOSTGUIDE tokens;
config/a71.env, vendor/**, tmp/**+out/** tree, logs/** diff-only
because historical logs are in tree; modified sibling files diff-only
because they are in the historical tree; fd11build diff-only because
FD11BUILD2 files are in tree).
--seed [path] (default config/a71.env; bare "config" also maps to
config/a71.env) injects the path into the checked tree so the
excluded-absent check must FAIL (exit 1). Exit 1 on any FAIL.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "448868de351e6f73f51f9b0a01c710797218131f"
PARENT = "6c8a13f5a96360e8b126b7636bae3528581fa5fe"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD11_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
R1_TOKEN = "do not reflash boot10/boot11 just to recreate Stage 0"

WHITELIST = [
    "PUSH44-AUDIT.md", "scripts/test-push44.py",
    "PUSH43PREP-AUDIT.md", "scripts/test-push43prep.py",
    "acpi/HANGSYNTH3-AUDIT.md", "scripts/test-hangsynth3.py",
    "GUIDE8-AUDIT.md", "scripts/test-guide8.py",
    "TEST-GUIDE.md",
    "acpi/SECASSERT-AUDIT.md", "scripts/test-secassert.py",
    "acpi/HANDLEDB-AUDIT.md", "scripts/test-handledb.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
    "out/Mu-a71-boot-seclog.img", "out/Mu-a71-boot-memmaprev.img",
    "VERIFY4-AUDIT.md", "scripts/test-verify4.py",
    "SHAFIX6-AUDIT.md",
    "acpi/PMICTIME-AUDIT.md",
    "SHAFIX3-AUDIT.md", "SHAFIX5-AUDIT.md",
    "GUIDE7-AUDIT.md", "scripts/test-guide7.py",
    "FD11BUILD-AUDIT.md", "scripts/test-fd11build.py",
    "patches/fd11-defaults.patch",
    "PILPGMRECOVER-AUDIT.md",
    "PRODREHEARSE-AUDIT.md", "scripts/test-prodreh.py",
    "SCRIPTDIFF-AUDIT.md", "scripts/test-scriptdiff.py",
    "acpi/AUDSTACK-AUDIT.md", "scripts/test-audstack.py",
    "patches/stage-drivers-audstack.patch",
    "acpi/BDSWIN-AUDIT.md", "scripts/test-bdswin.py",
    "acpi/PAGETBL-AUDIT.md", "scripts/test-pagetbl.py",
}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_TREE_TOKENS = (
    "seclogfd", "pmictime", "hobline", "shafix6", "memmapfd",
    "verify4", "hostguide",
    "shafix3", "shafix5", "guide7", "scriptdiff", "audstack",
    "bdswin", "pagetbl", "prodrehearse", "prodreh",
)
EXCLUDED_DIFF_EXACT = set(EXCLUDED_TREE_EXACT) | {
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/fd-build-windows9.sh",
    "scripts/test-amssrecover.py",
    "scripts/test-push18.py", "scripts/test-push19.py",
    "scripts/test-push20.py", "scripts/test-push21.py",
    "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_PREFIXES = ("vendor/", "tmp/", "logs/", "out/")
EXCLUDED_DIFF_TOKENS = EXCLUDED_TREE_TOKENS + ("fd11build",)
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

def blob_text(rev_path):
    rc, blob, _ = git("show", rev_path, binary=True)
    return blob.decode("utf-8", "replace") if rc == 0 else ""

def main():
    seed = seed_path_from(sys.argv[1:])
    rc, head, _ = git("rev-parse", "HEAD")
    head = head.strip()
    check("commit-exists", git("cat-file", "-e", COMMIT + "^{commit}")[0] == 0, COMMIT)
    parents = git("rev-parse", COMMIT + "^")[1].strip()
    check("commit-parent", parents == PARENT, parents[:12])
    check("commit-ancestor-of-HEAD",
          git("merge-base", "--is-ancestor", COMMIT, head)[0] == 0, head[:12])

    sha = blob_sha("HEAD:scripts/check-acpi.py")
    check("checker-sha-git-show-HEAD", sha == CHECKACPI_SHA, sha)
    sha = blob_sha(f"{COMMIT}:scripts/check-acpi.py")
    check("checker-sha-git-show", sha == CHECKACPI_SHA, sha)

    sha = blob_sha("HEAD:scripts/stage-drivers.py")
    check("stage-drivers-sha-git-show-HEAD", sha == STAGE_DRIVERS_SHA, sha)
    sha = blob_sha(f"{COMMIT}:scripts/stage-drivers.py")
    check("stage-drivers-sha-git-show", sha == STAGE_DRIVERS_SHA, sha)

    sha = blob_sha("HEAD:scripts/fd-build-windows11.sh")
    check("fd-build-windows11-sha-git-show-HEAD", sha == FD11_SHA, sha)
    sha = blob_sha(f"{COMMIT}:scripts/fd-build-windows11.sh")
    check("fd-build-windows11-sha-git-show", sha == FD11_SHA, sha)

    check("test-guide-r1-token-HEAD", R1_TOKEN in blob_text("HEAD:TEST-GUIDE.md"), R1_TOKEN[:40])
    check("test-guide-r1-token-commit", R1_TOKEN in blob_text(f"{COMMIT}:TEST-GUIDE.md"), R1_TOKEN[:40])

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

    # Exclusions held at push time: check COMMIT tree (HEAD tree now
    # legitimately carries later-pushed lane files, SHAFIX5/6/7/8/9/10/11/11F/12/13/14/15/16/17).
    tree = commit_tree
    if seed:
        tree = tree | {seed}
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
