"""PUSH330 harness (stdlib): verify PUSH330 commit since PUSH329 (STEP0 actual).

Checks COMMIT 44ab9709d1d72e7c549d85a1fddbdb107a457a10 (parent
b66290756450194eda76a20b304e438bd7e4caad, STEP0 expected=actual): all 14
derived whitelist paths in HEAD/commit tree, `git show` and
parent..COMMIT diff touch exactly the 14 whitelist paths,
scripts/check-acpi.py blob sha256 ==
6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057,
scripts/stage-drivers.py via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39,
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and (present-at-final-STEP0 lanes) from
COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH330).
STEP0 actual: HEAD matched expected b66290756450194eda76a20b304e438bd7e4caad.
Derived whitelist (14, 273406 B committed blobs): 12 candidates present on
disk AND absent vs HEAD (untracked), plus FUZZFIX2 code files
scripts/pack-bootimg.py and scripts/make-gpt.py present and modified vs
HEAD (includable per STEP0 actual list). Transient probe seen (excluded
lane RELEASE288-AUDIT.md materialising pre-poll, scripts/test-release288.py
by poll0; STATUS229-AUDIT.md appeared poll0->poll1, scripts/test-status229.py
by poll3), so poll <=5x12s was run (poll0-poll5): candidates settled by
poll3 and stable through poll5; excluded lanes present and stable from
poll0; pack-bootimg/make-gpt modified-stable on every poll. Re-derived
list above governs. Actual list governs.
STATUS229 is a whitelist lane in this push (candidate + commit subject),
so its token is diff-included by design and exempt from exclusion tokens;
FUZZFIX2 pack-bootimg/make-gpt code files are whitelist by STEP0 actual,
while FUZZFIX2 lane token remains diff-excluded (no FUZZFIX2-named path in
diff); all other hard lanes remain excluded.
Excluded lane files present on disk at final STEP0 (actual, not staged):
RELEASE288-AUDIT.md, scripts/test-release288.py,
ASSETS308-AUDIT.md, scripts/test-assets308.py,
TMPIMAGE327-AUDIT.md, scripts/test-tmpimage327.py,
acpi/HANGSYNTH216-AUDIT.md, scripts/test-hangsynth216.py
(FUZZFIX2-AUDIT.md and scripts/test-fuzzfix2.py absent at final STEP0)
(8 lane files; 4 lanes present at final STEP0: RELEASE288, ASSETS308,
TMPIMAGE327, HANGSYNTH216).
Present lane tokens tree-scoped: RELEASE288, ASSETS308, TMPIMAGE327,
HANGSYNTH216. All hard lanes diff-scoped except whitelist STATUS229
(i.e. RELEASE288, HANGSYNTH216, ASSETS308, TMPIMAGE327, FUZZFIX2).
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
COMMIT = "44ab9709d1d72e7c549d85a1fddbdb107a457a10"
PARENT = "b66290756450194eda76a20b304e438bd7e4caad"
SUBJECT = "work: push329 record, status229, release230, health256, assets243, tmpimage231"
CHECKACPI_SHA = "6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057"
STAGE_DRIVERS_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# STEP0 actual derived whitelist: candidates present on disk AND
# absent-or-modified vs HEAD b662907 (14 files, 273406 B; 12 absent,
# 2 modified FUZZFIX2 code files).
WHITELIST = [
    "PUSH329-AUDIT.md", "scripts/test-push329.py",
    "STATUS229-AUDIT.md", "scripts/test-status229.py",
    "RELEASE230-AUDIT.md", "scripts/test-release230.py",
    "HEALTH256-AUDIT.md", "scripts/test-health256.py",
    "ASSETS243-AUDIT.md", "scripts/test-assets243.py",
    "TMPIMAGE231-AUDIT.md", "scripts/test-tmpimage231.py",
    "scripts/pack-bootimg.py", "scripts/make-gpt.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_TOKENS = ("RELEASE288", "ASSETS308", "TMPIMAGE327", "HANGSYNTH216")
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "ASSERTSCANFIX-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_TOKENS = ("RELEASE288", "HANGSYNTH216", "ASSETS308", "TMPIMAGE327", "FUZZFIX2", "ASSERTSCAN")
EXCLUDED_DIFF_PREFIXES = ("vendor/", "out/", "tmp/", "logs/")
EXCLUDED_LANES = EXCLUDED_TREE_TOKENS
ALL_HARD_LANES = ("RELEASE288", "HANGSYNTH216", "ASSETS308", "TMPIMAGE327", "FUZZFIX2")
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
    check("hard-lanes-not-in-diff",
          not any(t in p.upper() for p in diff for t in ALL_HARD_LANES), "")
    for lane in EXCLUDED_LANES:
        check(f"{lane.lower()}-not-in-tree",
              not any(lane in p.upper() for p in commit_tree), "")
    for name, audit, script in (
        ("push329", "PUSH329-AUDIT.md", "scripts/test-push329.py"),
        ("status229", "STATUS229-AUDIT.md", "scripts/test-status229.py"),
        ("release230", "RELEASE230-AUDIT.md", "scripts/test-release230.py"),
        ("health256", "HEALTH256-AUDIT.md", "scripts/test-health256.py"),
        ("assets243", "ASSETS243-AUDIT.md", "scripts/test-assets243.py"),
        ("tmpimage231", "TMPIMAGE231-AUDIT.md", "scripts/test-tmpimage231.py"),
    ):
        check(f"{name}-in-diff", audit in diff and script in diff, "")
    check("fuzzfix2-code-in-diff",
          "scripts/pack-bootimg.py" in diff and "scripts/make-gpt.py" in diff, "")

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
    check("commit-blobs-total-273406B", total == 273406, f"total={total}B")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
