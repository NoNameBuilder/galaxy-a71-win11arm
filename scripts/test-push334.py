"""PUSH334 harness (stdlib): verify PUSH334 commit since PUSH333 (STEP0 actual).

Checks COMMIT 388d1dd8b4407f13e76aae492765a3e042a04d4f (parent
45f930a234a6776dfc14f185b738e604ccb5483a, STEP0 expected=actual): all 18
derived whitelist paths in HEAD/commit tree, `git show` and
parent..COMMIT diff touch exactly the 18 whitelist paths,
scripts/check-acpi.py blob sha256 ==
6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057,
scripts/pack-bootimg.py blob sha256 ==
d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a (STEP0 LIVE, unchanged),
scripts/make-gpt.py blob sha256 ==
703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0 (STEP0 LIVE, unchanged),
scripts/stage-drivers.py via git show HEAD ==
9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5 (FUZZFIX3 NEW;
old pin 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39 superseded),
scripts/extract-stock-drivers.py via git show HEAD ==
c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916 (FUZZFIX3, STEP0 LIVE),
scripts/fd-build-windows11.sh via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
hard exclusions absent from commit diff and (present-at-final-STEP0 lanes) from
COMMIT tree (snapshot-scoped; HEAD==COMMIT at PUSH334).
STEP0 actual: HEAD matched expected 45f930a234a6776dfc14f185b738e604ccb5483a.
Derived whitelist (18, 455481 B committed blobs): 18 candidates present on
disk AND absent-or-modified vs HEAD (16 absent, 2 modified: stage-drivers,
extract-stock-drivers). scripts/pack-bootimg.py and scripts/make-gpt.py
present but == HEAD at STEP0 (live sha == pin, unmodified), so not in
whitelist/diff. Transient: scripts/test-status233.py absent at first
STEP0 derivation, appeared (17307 B) during poll 1, grew to 17441 B;
STATUS233-AUDIT.md grew 53018 -> 53160 B during poll 2. Polled 5x12s
repeatedly (logs/phase-push334-step0-poll.log); final poll P3 all 5
snapshots identical (all 18 candidates, sizes/hashes unchanged) before
staging; staged blobs == disk at commit. Re-derived list above governs.
Actual list governs.
Excluded lane files present on disk at final STEP0 (actual, not staged):
STATUS234-AUDIT.md, RELEASE295-AUDIT.md, scripts/test-release295.py,
HEALTH299-AUDIT.md, ASSETS317-AUDIT.md, scripts/test-assets317.py,
TMPIMAGE338-AUDIT.md, scripts/test-tmpimage338.py,
TMPIMAGE339-AUDIT.md, scripts/test-tmpimage339.py,
acpi/HANGSYNTH221-AUDIT.md, scripts/test-hangsynth221.py
(scripts/test-status234.py and scripts/test-health299.py absent at final
STEP0; 7 successor lanes present).
Present lane tokens tree-scoped: STATUS234, RELEASE295, HEALTH299,
ASSETS317, TMPIMAGE338, TMPIMAGE339, HANGSYNTH221.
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
COMMIT = "388d1dd8b4407f13e76aae492765a3e042a04d4f"
PARENT = "45f930a234a6776dfc14f185b738e604ccb5483a"
SUBJECT = "work: push333 record, fuzzfix3 stage/extract guards, status233, release294, health298, assets316, tmpimage337, hangsynth220"
CHECKACPI_SHA = "6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057"
PACK_BOOTIMG_SHA = "d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a"
MAKE_GPT_SHA = "703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0"
STAGE_DRIVERS_SHA = "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5"
EXTRACT_SHA = "c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

# STEP0 actual derived whitelist: candidates present on disk AND
# absent-or-modified vs HEAD 45f930a (18 files, 455481 B; 16 absent, 2 modified).
WHITELIST = [
    "PUSH333-AUDIT.md", "scripts/test-push333.py",
    "FUZZFIX3-AUDIT.md", "scripts/test-fuzzfix3.py",
    "scripts/stage-drivers.py", "scripts/extract-stock-drivers.py",
    "STATUS233-AUDIT.md", "scripts/test-status233.py",
    "RELEASE294-AUDIT.md", "scripts/test-release294.py",
    "HEALTH298-AUDIT.md", "scripts/test-health298.py",
    "ASSETS316-AUDIT.md", "scripts/test-assets316.py",
    "TMPIMAGE337-AUDIT.md", "scripts/test-tmpimage337.py",
    "acpi/HANGSYNTH220-AUDIT.md", "scripts/test-hangsynth220.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_TOKENS = ("STATUS234", "RELEASE295", "HEALTH299", "ASSETS317", "TMPIMAGE338", "TMPIMAGE339", "HANGSYNTH221")
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "ASSERTSCANFIX-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_TOKENS = ("STATUS234", "RELEASE295", "HEALTH299", "ASSETS317", "TMPIMAGE338", "TMPIMAGE339", "HANGSYNTH221", "ASSERTSCAN")
EXCLUDED_DIFF_PREFIXES = ("vendor/", "out/", "tmp/", "logs/")
EXCLUDED_LANES = EXCLUDED_TREE_TOKENS
ALL_HARD_LANES = ("STATUS234", "RELEASE295", "HEALTH299", "ASSETS317", "TMPIMAGE338", "TMPIMAGE339", "HANGSYNTH221")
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
        ("pack-bootimg", "scripts/pack-bootimg.py", PACK_BOOTIMG_SHA),
        ("make-gpt", "scripts/make-gpt.py", MAKE_GPT_SHA),
        ("stage-drivers-HEAD", "scripts/stage-drivers.py", STAGE_DRIVERS_SHA),
        ("extract-stock-drivers-HEAD", "scripts/extract-stock-drivers.py", EXTRACT_SHA),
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
        ("push333", "PUSH333-AUDIT.md", "scripts/test-push333.py"),
        ("fuzzfix3", "FUZZFIX3-AUDIT.md", "scripts/test-fuzzfix3.py"),
        ("status233", "STATUS233-AUDIT.md", "scripts/test-status233.py"),
        ("release294", "RELEASE294-AUDIT.md", "scripts/test-release294.py"),
        ("health298", "HEALTH298-AUDIT.md", "scripts/test-health298.py"),
        ("assets316", "ASSETS316-AUDIT.md", "scripts/test-assets316.py"),
        ("tmpimage337", "TMPIMAGE337-AUDIT.md", "scripts/test-tmpimage337.py"),
        ("hangsynth220", "acpi/HANGSYNTH220-AUDIT.md", "scripts/test-hangsynth220.py"),
    ):
        check(f"{name}-in-diff", audit in diff and script in diff, "")
    check("stage-extract-in-diff",
          "scripts/stage-drivers.py" in diff and "scripts/extract-stock-drivers.py" in diff, "")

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
    check("commit-blobs-total-455481B", total == 455481, f"total={total}B")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
