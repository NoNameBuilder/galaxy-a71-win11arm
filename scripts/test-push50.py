#!/usr/bin/env python3
"""PUSH50 harness (stdlib, retroactive): verify cfeacfc8 whitelist pushed.

Created by PUSH51PREP2 lane — PUSH50 audit/harness were skipped at
landing (user stop); see PUSH50-AUDIT.md. Checks commit cfeacfc8 tree:
all 10 whitelist paths (actual `git show` file list, == expected 10)
present in HEAD/commit tree, commit diff (parent 2cc24e62..commit) and
`git show --name-only` touch exactly the 10 whitelist paths,
scripts/check-acpi.py blob sha256 via git show ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py HEAD blob sha256 via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
(commit blob is the same pin here), scripts/fd-build-windows11.sh
blob sha256 via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard-excluded paths absent from commit tree+diff (config/a71.env
exact; vendor/+out/+tmp/ tree+diff prefixes; logs/ diff-only because
historical logs/*.txt are in tree; pending lane files exact).
Remote check: ls-remote origin HEAD == HEAD, or COMMIT, or a
descendant of COMMIT when the object is locally present; the remote
value is always recorded. --seed [path] (default config/a71.env;
bare "config" also maps to config/a71.env) injects the path into the
checked tree so the excluded-absent check must FAIL (exit 1).
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "cfeacfc83f6a43bb1a49687581e8466df8a38c45"
PARENT = "2cc24e623188840e43e95844c2b0ea555608b04c"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD11_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# Actual `git show --name-only cfeacfc8` list (10 files; == expected 10).
WHITELIST = [
    "PREFLIGHT-AUDIT.md", "PUSH49-AUDIT.md", "README.md",
    "README5-AUDIT.md", "SHAFIX10-AUDIT.md",
    "scripts/test-preflight.py", "scripts/test-push28.py",
    "scripts/test-push29.py", "scripts/test-push49.py",
    "scripts/test-readme5.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
    "out/Mu-a71-boot-seclog.img",
    "out/Mu-a71-boot-memmaprev.img",
    # Pending lane files that stayed unpushed after PUSH50.
    "SHAFIX11-AUDIT.md", "SHAFIX11FINISH-AUDIT.md",
    "GUIDE11-AUDIT.md", "GUIDE10-AUDIT.md",
    "acpi/BOOTMGR-AUDIT.md", "scripts/test-bootmgr.py",
    "acpi/EXC2-AUDIT.md", "SPLITSPEC-AUDIT.md", "ASSETS-AUDIT.md",
    "PHONE-READY.md", "RUNBOOK-AUDIT.md",
    "R08FD-AUDIT.md", "R09FD-AUDIT.md", "R11FD-AUDIT.md",
}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = set(EXCLUDED_TREE_EXACT)
EXCLUDED_DIFF_PREFIXES = ("vendor/", "tmp/", "logs/", "out/")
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
    return p in EXCLUDED_TREE_EXACT or p.startswith(EXCLUDED_TREE_PREFIXES)


def is_excluded_diff(p):
    return p in EXCLUDED_DIFF_EXACT or p.startswith(EXCLUDED_DIFF_PREFIXES)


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
    check("commit-ancestor-of-HEAD",
          git("merge-base", "--is-ancestor", COMMIT, head)[0] == 0, head[:12])

    for label, path, want in (
        ("checker", "scripts/check-acpi.py", CHECKACPI_SHA),
        ("stage-drivers-HEAD", "scripts/stage-drivers.py", STAGE_DRIVERS_SHA),
        ("fd-build-windows11", "scripts/fd-build-windows11.sh", FD11_SHA),
    ):
        for rev in ("HEAD", COMMIT):
            sha = blob_sha(f"{rev}:{path}")
            check(f"{label}-sha-git-show-{rev}", sha == want, sha)
    # HEAD stage-drivers pin is the load-bearing one (task pin 7b45ef9c).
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
    check("show-eq-whitelist10", shown == set(WHITELIST),
          f"{len(shown)} files actual={sorted(shown)}"
          if shown != set(WHITELIST) else "10 files, no mismatch vs expected 10")
    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-expected10", diff == set(EXPECTED_DIFF),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(EXPECTED_DIFF))}"
                                  f" missing={sorted(set(EXPECTED_DIFF) - diff)}"
                                  if diff != set(EXPECTED_DIFF) else ""))

    tree = commit_tree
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
    for p in sorted(diff):
        rc2, sz, _ = git("cat-file", "-s", f"{COMMIT}:{p}")
        if rc2 != 0 or int((sz or "0").strip() or 0) > 1024 * 1024:
            oversize.append(p)
    check("commit-blobs-le-1mib", not oversize,
          f"oversize={oversize}" if oversize else "")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    ok, mode = remote_ok(remote, head)
    check("remote-HEAD-or-descendant", ok,
          f"remote={remote} HEAD={head} mode={mode} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
