#!/usr/bin/env python3
"""PUSH125 harness (stdlib): verify PUSH125 commit since PUSH124 (STEP0 actual).

Checks new COMMIT 99f10af58291a209d548079b0be723a8c8e86e9a (parent
3e1bd6fa3311565dfdea996cb86f5771c17e11ce, STEP0 actual): all 12 derived
whitelist paths present in HEAD/commit tree, `git show` and
parent..COMMIT diff touch exactly the 12 whitelist paths,
scripts/check-acpi.py blob sha256 ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and in-flight exclusions
absent from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH125).
STEP0 actual: HEAD matched expected 3e1bd6fa3311565dfdea996cb86f5771c17e11ce.
Derived whitelist (12, 304362 B): candidates present on disk AND
absent-or-modified vs STEP0 HEAD (11 absent vs HEAD + 
scripts/test-bisectproto.py modified). scripts/test-status41.py included:
SHAFIX53-AUDIT.md present at STEP0 (SHAFIX53-AUDIT.md itself not a
candidate, not in whitelist/diff).
Excluded (diff): SHAFIX53-AUDIT.md, acpi/ASSERTSCAN-AUDIT.md +
scripts/test-assertscan.py and HOLDs (scripts/fd-build-windows9.sh,
scripts/test-winpe-image.py), config/a71.env, vendor/**, out/**, tmp/**,
logs/** (logs diff only).
Excluded tree tokens (present at STEP0 actual, untracked lanes):
STATUS42, RELEASE32, RELEASE33, HANGSYNTH37, ASSETS38, ASSETS39,
HEALTH60, TMPIMAGE28, TMPIMAGE29 (audit+script pairs on disk).
ASSETS40, BISECT3: no audit/script lane files at STEP0 (logs only,
plus tmp/phase-assets40/snapshot.py for ASSETS40); also tree-checked.
Remote: ls-remote origin HEAD == HEAD.
--seed [path] (default config/a71.env; bare "config" also maps to it)
injects the path into the checked tree so excluded-absent must FAIL.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "99f10af58291a209d548079b0be723a8c8e86e9a"
PARENT = "3e1bd6fa3311565dfdea996cb86f5771c17e11ce"
SUBJECT = "work: push124 record, shafix52 bisectproto guard, status41, hangsynth35/36, release31"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# STEP0 actual derived whitelist: candidates present on disk AND
# absent-or-modified vs HEAD 3e1bd6f (12 files, 304362 B: 11 absent vs
# HEAD + scripts/test-bisectproto.py modified). test-status41.py
# derived AND SHAFIX53-AUDIT.md present at STEP0 -> included.
WHITELIST = [
    "PUSH124-AUDIT.md", "scripts/test-push124.py",
    "SHAFIX52-AUDIT.md", "scripts/test-bisectproto.py",
    "STATUS41-AUDIT.md", "scripts/test-status41.py",
    "acpi/HANGSYNTH35-AUDIT.md", "scripts/test-hangsynth35.py",
    "acpi/HANGSYNTH36-AUDIT.md", "scripts/test-hangsynth36.py",
    "RELEASE31-AUDIT.md", "scripts/test-release31.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_TOKENS = ("STATUS42", "RELEASE32", "RELEASE33",
                        "HANGSYNTH37", "ASSETS38", "ASSETS39", "ASSETS40",
                        "HEALTH60", "BISECT3", "TMPIMAGE28", "TMPIMAGE29")
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
    "SHAFIX53-AUDIT.md",
}
EXCLUDED_DIFF_TOKENS = EXCLUDED_TREE_TOKENS + ("ASSERTSCAN", "SHAFIX53")
EXCLUDED_DIFF_PREFIXES = ("vendor/", "out/", "tmp/", "logs/")
EXCLUDED_LANES = EXCLUDED_TREE_TOKENS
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
    check(f"show-eq-whitelist{len(WHITELIST)}", shown == set(EXPECTED_DIFF),
          f"{len(shown)} files actual={sorted(shown)}"
          if shown != set(EXPECTED_DIFF) else f"{len(WHITELIST)} files, no mismatch vs expected {len(WHITELIST)}")
    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check(f"diff-eq-expected{len(WHITELIST)}", diff == set(EXPECTED_DIFF),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(EXPECTED_DIFF))}"
                                   f" missing={sorted(set(EXPECTED_DIFF) - diff)}"
                                   if diff != set(EXPECTED_DIFF) else ""))
    check("assertscan-not-in-diff",
          "acpi/ASSERTSCAN-AUDIT.md" not in diff
          and "scripts/test-assertscan.py" not in diff
          and not any("ASSERTSCAN" in p.upper() for p in diff), "")
    check("holds-not-in-diff",
          "scripts/fd-build-windows9.sh" not in diff
          and "scripts/test-winpe-image.py" not in diff, "")
    check("shafix53-not-in-diff",
          "SHAFIX53-AUDIT.md" not in diff
          and not any("SHAFIX53" in p.upper() for p in diff), "")
    check("absent-lanes-not-in-diff",
          not any(t in p.upper() for p in diff
                  for t in ("STATUS42", "RELEASE32", "RELEASE33",
                            "HANGSYNTH37", "ASSETS38", "ASSETS39", "ASSETS40",
                            "HEALTH60", "BISECT3", "TMPIMAGE28", "TMPIMAGE29")), "")
    check("next-lanes-not-in-diff",
          not any(t in p.upper() for p in diff for t in EXCLUDED_LANES), "")
    for lane in EXCLUDED_LANES:
        check(f"{lane.lower()}-not-in-tree",
              not any(lane in p.upper() for p in commit_tree), "")
    for name, audit, script in (
        ("push124", "PUSH124-AUDIT.md", "scripts/test-push124.py"),
        ("shafix52", "SHAFIX52-AUDIT.md", "scripts/test-bisectproto.py"),
        ("status41", "STATUS41-AUDIT.md", "scripts/test-status41.py"),
        ("hangsynth35", "acpi/HANGSYNTH35-AUDIT.md", "scripts/test-hangsynth35.py"),
        ("hangsynth36", "acpi/HANGSYNTH36-AUDIT.md", "scripts/test-hangsynth36.py"),
        ("release31", "RELEASE31-AUDIT.md", "scripts/test-release31.py"),
    ):
        check(f"{name}-in-diff", audit in diff and script in diff, "")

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
