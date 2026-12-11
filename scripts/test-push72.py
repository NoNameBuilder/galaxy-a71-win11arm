#!/usr/bin/env python3
"""PUSH72 harness (stdlib): verify PUSH72 commit since d2aefdd9.

Checks new COMMIT 6e7197f (parent d2aefdd9): all 20 whitelist paths
present in HEAD/commit tree, `git show` and parent..COMMIT diff touch
exactly the 18 actually-changed whitelist paths (TMPRM1-AUDIT.md and
scripts/test-tmprm1.py are whitelisted/present in tree but unchanged
vs parent, already committed by PUSH71 d2aefdd9, so absent from diff),
scripts/check-acpi.py blob sha256 ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and never-tracked/in-flight
exclusions absent from COMMIT tree (snapshot-scoped; HEAD-tree landed
later in descendants). PUSH70's 13 pre-existing modified
names are absent from this commit diff (TRIAGE1 in flight).
Excluded from diff (PUSH73/in-flight): BISECT-PROTOCOL.md, GUIDE27
pair, GUIDE30 files, SHAFIX30 pair, STATUS2 pair, RELEASE3 pair,
FEEDRESTORE4 files, TMPRM2/TMPIMAGE3/TRIAGE1 lane files,
config/a71.env, vendor/**, out/**, tmp/**, logs/**.
Remote: ls-remote origin HEAD == HEAD.
--seed [path] (default config/a71.env; bare "config" also maps to it)
injects the path into the checked tree so the excluded-absent check
must FAIL (exit 1).
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "6e7197fe97d22d2fd2017609345b3bae710f7e97"
PARENT = "d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f"
SUBJECT = ("work: guide26/28/29 doc gaps closed, health7, tmpimage cleanup "
           "records, feedrestore3, push71 record")
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# Whitelist present in HEAD tree (20 present at stage time, 132806 B).
WHITELIST = [
    "PUSH71-AUDIT.md", "scripts/test-push71.py",
    "HEALTH7-AUDIT.md", "scripts/test-health7.py",
    "GUIDE26-AUDIT.md", "scripts/test-guide26.py",
    "GUIDE28-AUDIT.md", "scripts/test-guide28.py",
    "PHONE-READY.md",
    "GUIDE29-AUDIT.md", "scripts/test-guide29.py",
    "TEST-GUIDE.md",
    "SHAFIX31-AUDIT.md", "scripts/test-tmpimage.py",
    "TMPRM1-AUDIT.md", "scripts/test-tmprm1.py",
    "TMPIMAGE2-AUDIT.md", "scripts/test-tmpimage2.py",
    "FEEDRESTORE3-AUDIT.md", "scripts/test-feedrestore3.py",
]
# Actual commit diff (18, 127034 B): TMPRM1 pair unchanged vs parent.
EXPECTED_DIFF = [p for p in WHITELIST
                 if p not in ("TMPRM1-AUDIT.md", "scripts/test-tmprm1.py")]
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
}
EXCLUDED_TREE_TOKENS = (
    "GUIDE27", "GUIDE30", "SHAFIX30", "STATUS2", "RELEASE3",
    "FEEDRESTORE4", "TMPRM2", "TMPIMAGE3", "TRIAGE1",
)
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
# PUSH70's 13 pre-existing modified tracked names (TRIAGE1 in flight).
PREEXISTING_DIFF_EXCLUDED = {
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/test-amssrecover.py",
    "scripts/test-push18.py", "scripts/test-push19.py",
    "scripts/test-push22.py", "scripts/test-push23.py",
    "scripts/test-push30.py", "scripts/test-push31.py",
    "scripts/test-push32.py", "scripts/test-push33.py",
    "scripts/test-push34.py", "scripts/test-push35.py",
    "scripts/test-winpeploy.py",
}
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | PREEXISTING_DIFF_EXCLUDED | {
    "BISECT-PROTOCOL.md",
    "GUIDE27-AUDIT.md", "scripts/test-guide27.py",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_PREFIXES = ("vendor/", "out/", "tmp/", "logs/")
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
            return "config/a71.env" if seed in ("", "config") else seed
    return None


def is_excluded_tree(p):
    return (p in EXCLUDED_TREE_EXACT
            or p.startswith(EXCLUDED_TREE_PREFIXES)
            or any(t in p.upper() for t in EXCLUDED_TREE_TOKENS))


def is_excluded_diff(p):
    return (p in EXCLUDED_DIFF_EXACT
            or p.startswith(EXCLUDED_DIFF_PREFIXES)
            or any(t in p.upper() for t in EXCLUDED_TREE_TOKENS))


def blob_sha(rev_path):
    rc, blob, _ = git("show", rev_path, binary=True)
    return hashlib.sha256(blob).hexdigest() if rc == 0 else ""


def main():
    seed = seed_path_from(sys.argv[1:])
    head = git("rev-parse", "HEAD")[1].strip()
    check("commit-exists", git("cat-file", "-e", COMMIT + "^{commit}")[0] == 0, COMMIT)
    parents = git("rev-parse", COMMIT + "^")[1].strip()
    check("commit-parent", parents == PARENT, parents[:12])
    subject = git("log", "-1", "--format=%s", COMMIT)[1].strip()
    check("commit-subject", subject == SUBJECT, subject)
    check("commit-ancestor-of-HEAD",
          git("merge-base", "--is-ancestor", COMMIT, head)[0] == 0, head[:12])

    for label, path, want in (
        ("checker", "scripts/check-acpi.py", CHECKACPI_SHA),
        ("stage-drivers-HEAD", "scripts/stage-drivers.py", STAGE_DRIVERS_SHA),
        ("fd-build-windows11", "scripts/fd-build-windows11.sh", FD_SHA),
    ):
        for rev in ("HEAD", COMMIT):
            sha = blob_sha(f"{rev}:{path}")
            check(f"{label}-sha-git-show-{rev}", sha == want, sha)
    check("stage-drivers-HEAD-pin",
          blob_sha("HEAD:scripts/stage-drivers.py") == STAGE_DRIVERS_SHA,
          STAGE_DRIVERS_SHA[:12])

    commit_tree = set(git("ls-tree", "-r", "--name-only", COMMIT)[1].splitlines())
    head_tree = set(git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines())
    for label, tree in (("commit-tree", commit_tree), ("head-tree", head_tree)):
        missing = [p for p in WHITELIST if p not in tree]
        check(f"whitelist-in-{label}", not missing,
              f"{len(WHITELIST) - len(missing)}/{len(WHITELIST)}"
              + (f" missing={missing}" if missing else ""))

    shown = set(git("show", "--name-only", "--format=", COMMIT)[1].splitlines())
    check("show-eq-whitelist18", shown == set(EXPECTED_DIFF),
          f"{len(shown)} files actual={sorted(shown)}"
          if shown != set(EXPECTED_DIFF) else "18 files, no mismatch vs expected 18")
    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-expected18", diff == set(EXPECTED_DIFF),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(EXPECTED_DIFF))}"
                                  f" missing={sorted(set(EXPECTED_DIFF) - diff)}"
                                  if diff != set(EXPECTED_DIFF) else ""))

    tree = commit_tree  # snapshot-scoped: absent at COMMIT (SHAFIX26 precedent)
    if seed:
        tree = tree | {seed}
        print(f"SEED {seed} injected into checked tree (assert-expected-absent)")
    bad_tree = sorted(p for p in tree if is_excluded_tree(p))
    check("excluded-absent-tree", not bad_tree,
          f"bad={bad_tree}" if bad_tree else "")
    bad_diff = sorted(p for p in diff if is_excluded_diff(p))
    check("excluded-absent-diff", not bad_diff,
          f"bad={bad_diff}" if bad_diff else "")

    oversize = []
    total = 0
    for p in sorted(diff):
        rc2, sz, _ = git("cat-file", "-s", f"{COMMIT}:{p}")
        size = int((sz or "0").strip() or 0) if rc2 == 0 else 0
        total += size
        if rc2 != 0 or size > 1024 * 1024:
            oversize.append(p)
    check("commit-blobs-le-1mib", not oversize,
          f"total={total}B oversize={oversize}" if oversize else f"total={total}B")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
