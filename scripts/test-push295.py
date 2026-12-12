"""PUSH295 harness (stdlib): verify PUSH295 commit since PUSH294 (STEP0 actual).

Checks COMMIT 1c025a60d27608f4427fccb4072dd4f9fe483401 (parent
83b26d76eb5294a1666d985582b7bcd3c1f9f8b2, STEP0 expected=actual): all 12
derived whitelist paths in HEAD/commit tree, `git show` and
parent..COMMIT diff touch exactly the 12 whitelist paths,
scripts/check-acpi.py blob sha256 ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and (tree-scoped lanes present
at STEP0 final) from COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH295).
STEP0 actual: HEAD matched expected 83b26d76eb5294a1666d985582b7bcd3c1f9f8b2.
Derived whitelist (12, 240108 B committed blobs): candidates present on
disk AND absent-or-modified vs STEP0 HEAD (12 absent vs HEAD untracked).
Transient probe seen: poll0 excluded-lane scripts absent
(scripts/test-status197.py, scripts/test-hangsynth182.py,
scripts/test-assets256.py) and STATUS197-AUDIT.md 60027 B;
poll1 those scripts appeared, STATUS197-AUDIT.md 60298 B;
poll2 acpi/HANGSYNTH182-AUDIT.md 51603->52106 B; polls2-5 stable;
all 12 candidates stable (size+sha) polls0-5+final; polled 5 polls 12s
apart (<=5x12s stability); re-derived final list governs (stagecheck
disk==staged==probe). Actual list governs.
Excluded lane files present on disk at STEP0 final (actual, not staged):
STATUS197-AUDIT.md, scripts/test-status197.py,
RELEASE230-AUDIT.md, scripts/test-release230.py,
acpi/HANGSYNTH182-AUDIT.md, scripts/test-hangsynth182.py,
ASSETS256-AUDIT.md, scripts/test-assets256.py,
TMPIMAGE268-AUDIT.md, scripts/test-tmpimage268.py,
PITGATE45-AUDIT.md, scripts/test-pitgate45.py
(12 lane files; 6 lanes present at STEP0 final).
Present lane tokens tree-scoped: STATUS197, RELEASE230, HANGSYNTH182,
ASSETS256, TMPIMAGE268, PITGATE45.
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
COMMIT = "1c025a60d27608f4427fccb4072dd4f9fe483401"
PARENT = "83b26d76eb5294a1666d985582b7bcd3c1f9f8b2"
SUBJECT = "work: push294 record, status196, release195, health221, assets208, tmpimage196"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# STEP0 actual derived whitelist: candidates present on disk AND
# absent-or-modified vs HEAD 83b26d7 (12 files, 240108 B; all 12 absent;
# re-derived after transient polls, stagecheck disk==staged==probe).
WHITELIST = [
    "PUSH294-AUDIT.md", "scripts/test-push294.py",
    "STATUS196-AUDIT.md", "scripts/test-status196.py",
    "RELEASE195-AUDIT.md", "scripts/test-release195.py",
    "HEALTH221-AUDIT.md", "scripts/test-health221.py",
    "ASSETS208-AUDIT.md", "scripts/test-assets208.py",
    "TMPIMAGE196-AUDIT.md", "scripts/test-tmpimage196.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_TOKENS = ("STATUS197", "RELEASE230", "HANGSYNTH182", "ASSETS256", "TMPIMAGE268", "PITGATE45")
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "ASSERTSCANFIX-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_TOKENS = ("STATUS197", "RELEASE230", "HANGSYNTH182", "ASSETS256", "TMPIMAGE268", "PITGATE45", "ASSERTSCAN")
EXCLUDED_DIFF_PREFIXES = ("vendor/", "out/", "tmp/", "logs/")
EXCLUDED_LANES = EXCLUDED_TREE_TOKENS
ALL_HARD_LANES = ("STATUS197", "RELEASE230", "HANGSYNTH182", "ASSETS256", "TMPIMAGE268", "PITGATE45")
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
          not any(t in p.upper() for p in diff for t in ALL_HARD_LANES), "")
    for lane in EXCLUDED_LANES:
        check(f"{lane.lower()}-not-in-tree",
              not any(lane in p.upper() for p in commit_tree), "")
    for name, audit, script in (
        ("push294", "PUSH294-AUDIT.md", "scripts/test-push294.py"),
        ("status196", "STATUS196-AUDIT.md", "scripts/test-status196.py"),
        ("release195", "RELEASE195-AUDIT.md", "scripts/test-release195.py"),
        ("health221", "HEALTH221-AUDIT.md", "scripts/test-health221.py"),
        ("assets208", "ASSETS208-AUDIT.md", "scripts/test-assets208.py"),
        ("tmpimage196", "TMPIMAGE196-AUDIT.md", "scripts/test-tmpimage196.py"),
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
    check("commit-blobs-total-240108B", total == 240108, f"total={total}B")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
