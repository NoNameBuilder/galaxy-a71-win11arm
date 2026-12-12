"""PUSH251 harness (stdlib): verify PUSH251 commit since PUSH250 (STEP0 actual).

Checks COMMIT 21bbaf8a2caf9f324c745787262741a194301691 (parent
9e44f179874847c369589714d11e4745a37d5726, STEP0 expected=actual): all 12
derived whitelist paths in HEAD/commit tree, `git show` and
parent..COMMIT diff touch exactly the 12 whitelist paths,
scripts/check-acpi.py blob sha256 ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and (tree-scoped lanes present
at STEP0 freeze) from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH251).
STEP0 actual: HEAD matched expected 9e44f179874847c369589714d11e4745a37d5726.
Derived whitelist (12, 202902 B committed blobs): candidates present on
disk AND absent-or-modified vs STEP0 HEAD (all 12 absent vs HEAD untracked
at freeze). Transient probe seen: formal polls poll0-poll4 (x12s, <=5
authorized, used 5) candidates identical all polls (202902 B); excluded
lanes grew poll0->poll4 (poll0: 12 files incl. HANGSYNTH144 pair,
TMPIMAGE204-AUDIT.md only, ASSERTSCAN x3, HEALTH178 pair,
ASSETS165 pair, TMPIMAGE153 pair; poll1 +RELEASE174-AUDIT.md,
ASSETS198-AUDIT.md, scripts/test-tmpimage204.py, PHOTOREC33 pair,
TMPIMAGE204-AUDIT.md 24262->24207 B (17 files); poll2 +STATUS158-AUDIT.md,
scripts/test-release174.py, scripts/test-assets198.py (20 files);
poll3 identical (20 files); poll4 scripts/test-release174.py
16662->16611 B (20 files)); freeze poll4 (last authorized) governs,
candidates unchanged in all polls; actual list governs.
Excluded lane files present on disk at STEP0 freeze poll4 (actual, not
staged): STATUS158-AUDIT.md, RELEASE174 pair, acpi/HANGSYNTH144-AUDIT.md
pair, ASSETS198 pair, TMPIMAGE204 pair, PHOTOREC33 pair, HEALTH178 pair,
ASSETS165 pair, TMPIMAGE153 pair (17 lane files, plus ASSERTSCAN x3
diff-scoped).
Present lane tokens tree-scoped: STATUS158, RELEASE174, HANGSYNTH144,
ASSETS198, TMPIMAGE204, PHOTOREC33, HEALTH178, ASSETS165, TMPIMAGE153.
ASSERTSCAN + HOLDs (scripts/fd-build-windows9.sh, scripts/test-winpe-image.py),
config/a71.env, vendor/**, out/**, tmp/**, logs/** (logs diff only) excluded.
ASSERTSCAN already in HEAD tree, so diff-scoped only.
Remote: ls-remote origin HEAD == HEAD.
--seed [path] (default config/a71.env; bare "config" also maps to it)
injects the path into the checked tree so excluded-absent must FAIL.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "21bbaf8a2caf9f324c745787262741a194301691"
PARENT = "9e44f179874847c369589714d11e4745a37d5726"
SUBJECT = "work: push250 record, status157, release151, health177, assets164, tmpimage152"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# STEP0 actual derived whitelist: candidates present on disk AND
# absent-or-modified vs HEAD 9e44f17 (12 files, 202902 B; all 12
# absent vs HEAD untracked at freeze poll4, candidates identical poll0-poll4).
WHITELIST = [
    "PUSH250-AUDIT.md", "scripts/test-push250.py",
    "STATUS157-AUDIT.md", "scripts/test-status157.py",
    "RELEASE151-AUDIT.md", "scripts/test-release151.py",
    "HEALTH177-AUDIT.md", "scripts/test-health177.py",
    "ASSETS164-AUDIT.md", "scripts/test-assets164.py",
    "TMPIMAGE152-AUDIT.md", "scripts/test-tmpimage152.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {"config/a71.env"}
# Tree-scoped: only excluded lanes present on disk at STEP0 freeze poll4.
EXCLUDED_TREE_TOKENS = ("STATUS158", "RELEASE174", "HANGSYNTH144", "ASSETS198", "TMPIMAGE204", "PHOTOREC33", "HEALTH178", "ASSETS165", "TMPIMAGE153")
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "ASSERTSCANFIX-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
}
# Diff-scoped: all hard-exclude lanes plus ASSERTSCAN.
EXCLUDED_DIFF_TOKENS = ("STATUS158", "RELEASE174", "HANGSYNTH144", "ASSETS198", "TMPIMAGE204", "PHOTOREC33", "HEALTH178", "ASSETS165", "TMPIMAGE153", "ASSERTSCAN")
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
    check("present-lanes-not-in-diff",
          not any(t in p.upper() for p in diff
                  for t in EXCLUDED_TREE_TOKENS), "")
    check("next-lanes-not-in-diff",
          not any(t in p.upper() for p in diff for t in EXCLUDED_LANES), "")
    for lane in EXCLUDED_LANES:
        check(f"{lane.lower()}-not-in-tree",
              not any(lane in p.upper() for p in commit_tree), "")
    for name, audit, script in (
        ("push250", "PUSH250-AUDIT.md", "scripts/test-push250.py"),
        ("status157", "STATUS157-AUDIT.md", "scripts/test-status157.py"),
        ("release151", "RELEASE151-AUDIT.md", "scripts/test-release151.py"),
        ("health177", "HEALTH177-AUDIT.md", "scripts/test-health177.py"),
        ("assets164", "ASSETS164-AUDIT.md", "scripts/test-assets164.py"),
        ("tmpimage152", "TMPIMAGE152-AUDIT.md", "scripts/test-tmpimage152.py"),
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
    check("commit-blobs-total-202902B", total == 202902, f"total={total}B")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
