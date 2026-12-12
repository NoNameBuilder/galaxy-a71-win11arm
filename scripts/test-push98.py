#!/usr/bin/env python3
"""PUSH98 harness (stdlib): verify PUSH98 commit since 166e9b16 (STEP0 actual).

Checks new COMMIT 6c2731a4 (parent 166e9b16, STEP0 actual): all 16
whitelist paths present in HEAD/commit tree, `git show` and
parent..COMMIT diff touch exactly the 16 whitelist paths,
scripts/check-acpi.py blob sha256 ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and in-flight exclusions
absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH98).
Excluded: GUIDE39 pair + TEST-GUIDE.md (TEST-GUIDE.md tracked in
tree, diff only), STATUS21/RELEASE17/HANGSYNTH19/HEALTH31/ASSETS11
lane files present at STEP0 (actual list in PUSH98-AUDIT.md),
acpi/ASSERTSCAN-AUDIT.md + HOLDs (scripts/fd-build-windows9.sh,
scripts/test-winpe-image.py; diff only), config/a71.env, vendor/**,
out/**, tmp/**, logs/** (logs diff only; legacy logs and
ASSERTSCAN/HOLDs/TEST-GUIDE.md tracked in tree, diff only).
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
COMMIT = "6c2731a4b0c413f01c3b792b55fae87614217a1f"
PARENT = "166e9b1681b4465e3e829619feb18c0c58c8a820"
SUBJECT = ("work: release16 webpit1, status20, health29/30 clean, "
           "tmpreclaim1 HOLD, webpit2 factor-conflict, tmpimage8")
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

WHITELIST = [
    "PUSH97-AUDIT.md", "scripts/test-push97.py",
    "RELEASE16-AUDIT.md", "scripts/test-release16.py",
    "STATUS20-AUDIT.md", "scripts/test-status20.py",
    "HEALTH29-AUDIT.md", "scripts/test-health29.py",
    "HEALTH30-AUDIT.md", "scripts/test-health30.py",
    "TMPRECLAIM1-AUDIT.md", "scripts/test-tmpreclaim1.py",
    "WEBPIT2-AUDIT.md", "scripts/test-webpit2.py",
    "TMPIMAGE8-AUDIT.md", "scripts/test-tmpimage8.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_TOKENS = ("GUIDE39", "STATUS21", "RELEASE17",
                        "HANGSYNTH19", "HEALTH31", "ASSETS11")
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "TEST-GUIDE.md",
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_TOKENS = EXCLUDED_TREE_TOKENS + ("ASSERTSCAN",)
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
            or any(t in p.upper() for t in EXCLUDED_DIFF_TOKENS))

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
    head_tree = set(git("ls-tree", "-r", "--name-only", head)[1].splitlines())
    for label, tree in (("commit-tree", commit_tree), ("head-tree", head_tree)):
        missing = [p for p in WHITELIST if p not in tree]
        check(f"whitelist-in-{label}", not missing,
              f"{len(WHITELIST) - len(missing)}/{len(WHITELIST)}"
              + (f" missing={missing}" if missing else ""))

    shown = set(git("show", "--name-only", "--format=", COMMIT)[1].splitlines())
    check("show-eq-whitelist16", shown == set(EXPECTED_DIFF),
          f"{len(shown)} files actual={sorted(shown)}"
          if shown != set(EXPECTED_DIFF) else "16 files, no mismatch vs expected 16")
    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-expected16", diff == set(EXPECTED_DIFF),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(EXPECTED_DIFF))}"
                                   f" missing={sorted(set(EXPECTED_DIFF) - diff)}"
                                   if diff != set(EXPECTED_DIFF) else ""))
    check("assertscan-not-in-diff",
          "acpi/ASSERTSCAN-AUDIT.md" not in diff, "")
    check("holds-not-in-diff",
          "scripts/fd-build-windows9.sh" not in diff
          and "scripts/test-winpe-image.py" not in diff, "")
    check("guide39-not-in-diff",
          "TEST-GUIDE.md" not in diff
          and not any("GUIDE39" in p.upper() for p in diff), "")
    check("guide39-not-in-tree",
          not any("GUIDE39" in p.upper() for p in commit_tree), "")
    for name, audit, script in (
        ("push97", "PUSH97-AUDIT.md", "scripts/test-push97.py"),
        ("release16", "RELEASE16-AUDIT.md", "scripts/test-release16.py"),
        ("status20", "STATUS20-AUDIT.md", "scripts/test-status20.py"),
        ("health29", "HEALTH29-AUDIT.md", "scripts/test-health29.py"),
        ("health30", "HEALTH30-AUDIT.md", "scripts/test-health30.py"),
        ("tmpreclaim1", "TMPRECLAIM1-AUDIT.md", "scripts/test-tmpreclaim1.py"),
        ("webpit2", "WEBPIT2-AUDIT.md", "scripts/test-webpit2.py"),
        ("tmpimage8", "TMPIMAGE8-AUDIT.md", "scripts/test-tmpimage8.py"),
    ):
        check(f"{name}-in-diff", audit in diff and script in diff, "")

    tree = commit_tree  # snapshot-scoped: absent at COMMIT (HEAD==COMMIT at PUSH98)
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
