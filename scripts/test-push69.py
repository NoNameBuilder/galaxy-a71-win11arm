#!/usr/bin/env python3
"""PUSH69 harness (stdlib): verify PUSH69 commit since 00db2947.

Checks new COMMIT d857df48 (parent 00db2947): all 15 whitelist paths
present in HEAD/commit tree, `git show` and parent..COMMIT diff touch
exactly the 15 whitelist paths, scripts/check-acpi.py blob sha256 ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and never-tracked exclusions
absent from HEAD tree (historical tree entries such as TEST-GUIDE.md,
BISECT-PROTOCOL.md and logs/** are diff-only).
Remote: ls-remote origin HEAD == HEAD (or COMMIT/descendant recorded).
--seed [path] (default config/a71.env; bare "config" also maps to it)
injects the path into the checked tree so the excluded-absent check
must FAIL (exit 1).
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "d857df486d82f6c7fa3ccec4c6ffbb844a864b5d"
PARENT = "00db29474a8c2257831dd97934a9c2c3b7bdbad0"
SUBJECT = ("work: hakios union closure, qaz web records, SHAFIX28, "
           "outcome3fix, push68 record")
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# Actual staged list at commit time (15): brief 13 + OUTCOME3FIX pair
# (both present on disk -> recount 13+2=15).
WHITELIST = [
    "PUSH68-AUDIT.md", "scripts/test-push68.py",
    "WEBHAKIOS4-AUDIT.md", "scripts/test-webhakios4.py",
    "WEBHAKIOS5-AUDIT.md", "scripts/test-webhakios5.py",
    "WEBQAZ-AUDIT.md", "scripts/test-webqaz.py",
    "WEBQAZ2-AUDIT.md", "scripts/test-webqaz2.py",
    "SHAFIX28-AUDIT.md", "scripts/test-verify2.py", "scripts/test-winpechk.py",
    "OUTCOME3FIX-AUDIT.md", "scripts/test-outcome3.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
}
EXCLUDED_TREE_TOKENS = (
    "GUIDE22", "GUIDE25", "HEALTH4", "HEALTH5", "SPECX2", "RUNBOOK5",
    "FEEDRESTORE", "FEEDWEB2", "FEEDTOML", "FEEDWEB3",
    "FD12SPEC3", "HANGSYNTH7", "RELEASE2", "SAFETY1",
    "PITPARSE4", "DISKGUARD", "SHAFIX29",
)
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "TEST-GUIDE.md", "BISECT-PROTOCOL.md",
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


def remote_ok(remote, head):
    if not remote:
        return False, "none"
    if remote == head:
        return True, "eq-HEAD"
    if remote == COMMIT:
        return True, "eq-COMMIT"
    if git("cat-file", "-e", remote + "^{commit}")[0] == 0 and \
            git("merge-base", "--is-ancestor", COMMIT, remote)[0] == 0:
        return True, "descendant-of-COMMIT"
    return False, "not-HEAD-or-descendant"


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
    check("show-eq-whitelist15", shown == set(WHITELIST),
          f"{len(shown)} files actual={sorted(shown)}"
          if shown != set(WHITELIST) else "15 files, no mismatch vs expected 15")
    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-expected15", diff == set(EXPECTED_DIFF),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(EXPECTED_DIFF))}"
                                  f" missing={sorted(set(EXPECTED_DIFF) - diff)}"
                                  if diff != set(EXPECTED_DIFF) else ""))

    tree = head_tree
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
    ok, mode = remote_ok(remote, head)
    check("remote-eq-HEAD-or-descendant", ok,
          f"remote={remote} HEAD={head} remote==HEAD:{remote == head} mode={mode} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
