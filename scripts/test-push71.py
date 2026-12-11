#!/usr/bin/env python3
"""PUSH71 harness (stdlib): verify PUSH71 commit since 3d7d7c90.

Checks new COMMIT d2aefdd9 (parent 3d7d7c90): all 28 whitelist paths
present in HEAD/commit tree, `git show` and parent..COMMIT diff touch
exactly the 28 whitelist paths, scripts/check-acpi.py blob sha256 ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and never-tracked/in-flight
exclusions absent from HEAD tree. The 13 pre-existing modified names
from PUSH70-AUDIT are absent from this commit diff, except
scripts/test-winpeploy.py which is whitelisted here as the SHAFIX29
pair (the other 12 are in EXCLUDED_DIFF_EXACT below).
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
COMMIT = "d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f"
PARENT = "3d7d7c902f9992bbad4cda6745ff3f12d6797857"
SUBJECT = ("work: pitparse5, feedweb3/4, safety1, flashdry, "
           "status/release2, diskguard/tmpimage, feedtoml2, push70 record")
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# Actual staged list at commit time (28 present, 273666 B total).
WHITELIST = [
    "PUSH70-AUDIT.md", "scripts/test-push70.py",
    "SHAFIX29-AUDIT.md", "scripts/test-winpeploy.py",
    "PITPARSE5-AUDIT.md", "scripts/test-pitparse5.py",
    "FEEDWEB3-AUDIT.md", "scripts/test-feedweb3.py",
    "FEEDWEB4-AUDIT.md", "scripts/test-feedweb4.py",
    "TMPRM1-AUDIT.md", "scripts/test-tmprm1.py",
    "FLASHDRY-AUDIT.md", "scripts/test-flashdry.py",
    "SAFETY1-AUDIT.md", "scripts/test-safety1.py",
    "STATUS1-AUDIT.md", "scripts/test-status1.py",
    "RELEASE2-AUDIT.md", "scripts/test-release2.py",
    "DISKGUARD-AUDIT.md", "scripts/test-diskguard.py",
    "TMPIMAGE-AUDIT.md", "scripts/test-tmpimage.py",
    "FEEDTOML-AUDIT.md", "scripts/test-feedtoml.py",
    "FEEDTOML2-AUDIT.md", "scripts/test-feedtoml2.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
}
EXCLUDED_TREE_TOKENS = (
    "GUIDE26", "GUIDE27", "GUIDE28", "FEEDRESTORE3",
    "RELEASE3", "HEALTH7", "TMPIMAGE2",
)
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
# Pre-existing modified tracked names from PUSH70-AUDIT (13 total);
# scripts/test-winpeploy.py is whitelisted above, so the remaining 12
# must stay out of this commit diff (PUSH72 triage).
PREEXISTING_DIFF_EXCLUDED = {
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/test-amssrecover.py",
    "scripts/test-push18.py", "scripts/test-push19.py",
    "scripts/test-push22.py", "scripts/test-push23.py",
    "scripts/test-push30.py", "scripts/test-push31.py",
    "scripts/test-push32.py", "scripts/test-push33.py",
    "scripts/test-push34.py", "scripts/test-push35.py",
}
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | PREEXISTING_DIFF_EXCLUDED | {
    "PHONE-READY.md", "BISECT-PROTOCOL.md", "TEST-GUIDE.md",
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
    check("show-eq-whitelist28", shown == set(WHITELIST),
          f"{len(shown)} files actual={sorted(shown)}"
          if shown != set(WHITELIST) else "28 files, no mismatch vs expected 28")
    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-expected28", diff == set(EXPECTED_DIFF),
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
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
