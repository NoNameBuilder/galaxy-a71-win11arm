"""PUSH340 harness (stdlib): verify PUSH340 commit since PUSH339 (STEP0 actual).

Checks COMMIT b3659f83b404a10d5e95f233d6d9a82e2ff3f22a (parent
d0d66e86cd9374293bf3539889df59f609e15b5b), all 11 derived whitelist paths in
HEAD/commit tree, `git show` and parent..COMMIT diff touch exactly the 11
whitelist paths, pinned sha256 via git show (HEAD+COMMIT), LIVE sha256 pins
COMPUTED at STEP0: check-acpi b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f,
pack-bootimg d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a,
make-gpt 703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0,
stage-drivers 9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5,
extract-stock-drivers c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916,
fd-build-windows11 f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e.
At STEP0 all 6 LIVE == pin == committed blob; any later LIVE mismatch vs
pin/HEAD is NOTE only (actual sha governs).
Hard exclusions absent from commit diff and tree (logs/ diff only):
config/a71.env, vendor/**, out/**, tmp/**, ASSERTSCAN, fd-build-windows9.sh,
test-winpe-image.py, absent-at-STEP0 pairs FUZZFIX5/FUZZ7/FUZZ8/FD15BUILD,
in-flight modified out-of-scope files at STEP0.
STEP0 actual: HEAD matched expected d0d66e86cd9374293bf3539889df59f609e15b5b.
Candidate universe 19 lane-expected paths; derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE = 11 files, 153637 B.
Poll <=5x12s: poll1 +scripts/test-checkaml1.py, poll2 +CHECKAML1-AUDIT.md,
poll3 stable, poll4 test-checkaml1.py edited, poll5 stable identical.
Absent throughout (stable, excluded): FUZZFIX5 pair, FUZZ7 pair, FUZZ8 pair,
FD15BUILD pair. scripts/check-acpi.py modified vs HEAD (CHECKAML1 mid-flight
fix), stable, included; new sha above 61216 B.
Remote: ls-remote origin HEAD == HEAD.
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "b3659f83b404a10d5e95f233d6d9a82e2ff3f22a"
PARENT = "d0d66e86cd9374293bf3539889df59f609e15b5b"
SUBJECT = ("work: push339 record, checkaml1, checker-fix, capture-pit guard, "
           "fuzz6, rehearse1")
CHECKACPI_SHA = "b66dba1d50bfdf9751d57c2bb1ba4b5c1b570757e61108947c1a28589796744f"
PACK_BOOTIMG_SHA = "d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a"
MAKE_GPT_SHA = "703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0"
STAGE_DRIVERS_SHA = "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5"
EXTRACT_SHA = "c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

WHITELIST = [
    "PUSH339-AUDIT.md", "scripts/test-push339.py",
    "CHECKAML1-AUDIT.md", "scripts/test-checkaml1.py", "scripts/check-acpi.py",
    "scripts/capture-pit.sh",
    "FUZZ6-AUDIT.md", "scripts/test-fuzz6.py",
    "REHEARSE1-AUDIT.md", "scripts/test-rehearse1.py", "scripts/rehearse-winpe-deploy.py",
]
EXPECTED_DIFF = list(WHITELIST)
ABSENT_STEP0 = [
    "FUZZFIX5-AUDIT.md", "scripts/test-fuzzfix5.py",
    "FUZZ7-AUDIT.md", "scripts/test-fuzz7.py",
    "FUZZ8-AUDIT.md", "scripts/test-fuzz8.py",
    "FD15BUILD-AUDIT.md", "scripts/test-fd15build.py",
]
EXCLUDED_TREE_EXACT = {"config/a71.env"} | set(ABSENT_STEP0)
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "ASSERTSCANFIX-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
    "EL3CNT1-AUDIT.md", "scripts/test-el3cnt1.py",
    "HEALTH87-AUDIT.md", "scripts/test-health87.py",
    "STATUS190-AUDIT.md", "scripts/test-status190.py",
    "STATUSRC1-AUDIT.md", "scripts/test-statusrc1.py",
    "STOCKREADY3-AUDIT.md", "scripts/test-stockready3.py",
    "STOCKREADY4-AUDIT.md", "scripts/test-stockready4.py",
}
EXCLUDED_DIFF_TOKENS = ("ASSERTSCAN", "FUZZFIX5", "FUZZ7", "FUZZ8", "FD15BUILD")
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
    return p in EXCLUDED_TREE_EXACT or p.startswith(EXCLUDED_TREE_PREFIXES)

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
        ("stage-drivers", "scripts/stage-drivers.py", STAGE_DRIVERS_SHA),
        ("extract-stock-drivers", "scripts/extract-stock-drivers.py", EXTRACT_SHA),
        ("fd-build-windows11", "scripts/fd-build-windows11.sh", FD_SHA),
    ):
        for rev in ("HEAD", COMMIT):
            sha = blob_sha(f"{rev}:{path}")
            check(f"{label}-sha-git-show-{rev}", sha == want, sha)
        live_path = ROOT / path
        live = hashlib.sha256(live_path.read_bytes()).hexdigest() if live_path.exists() else ""
        head_sha = blob_sha(f"HEAD:{path}")
        if live != want:
            print(f"NOTE {label} LIVE sha mismatch pin actual={live} governs (pin={want[:12]})")
        if live != head_sha:
            print(f"NOTE {label} LIVE sha != HEAD actual={live} governs (HEAD={head_sha[:12]}; post-STEP0 edit)")
        check(f"{label}-live-note", True, live[:12])

    commit_tree = set(git("ls-tree", "-r", "--name-only", COMMIT)[1].splitlines())
    head_tree = set(git("ls-tree", "-r", "--name-only", head)[1].splitlines())
    for label, tree in (("commit-tree", commit_tree), ("head-tree", head_tree)):
        missing = [p for p in WHITELIST if p not in tree]
        check(f"whitelist-in-{label}", not missing,
              f"{len(WHITELIST) - len(missing)}/{len(WHITELIST)}"
              + (f" missing={missing}" if missing else ""))

    shown = set(git("show", "--name-only", "--format=", COMMIT)[1].splitlines())
    check(f"show-eq-whitelist{len(WHITELIST)}", shown == set(EXPECTED_DIFF),
          f"{len(shown)} files" if shown != set(EXPECTED_DIFF) else f"{len(WHITELIST)} files")
    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check(f"diff-eq-expected{len(WHITELIST)}", diff == set(EXPECTED_DIFF),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(EXPECTED_DIFF))}"
                                   f" missing={sorted(set(EXPECTED_DIFF) - diff)}"
                                   if diff != set(EXPECTED_DIFF) else ""))
    check("assertscan-not-in-diff",
          "acpi/ASSERTSCAN-AUDIT.md" not in diff
          and not any("ASSERTSCAN" in p.upper() for p in diff), "")
    check("holds-not-in-diff",
          "scripts/fd-build-windows9.sh" not in diff
          and "scripts/test-winpe-image.py" not in diff, "")
    for p in ABSENT_STEP0:
        check(f"absent-step0-not-in-diff:{p}", p not in diff, "")
    for lane, paths in (
        ("push339", ("PUSH339-AUDIT.md", "scripts/test-push339.py")),
        ("checkaml1", ("CHECKAML1-AUDIT.md", "scripts/test-checkaml1.py", "scripts/check-acpi.py")),
        ("capture-pit", ("scripts/capture-pit.sh",)),
        ("fuzz6", ("FUZZ6-AUDIT.md", "scripts/test-fuzz6.py")),
        ("rehearse1", ("REHEARSE1-AUDIT.md", "scripts/test-rehearse1.py",
                       "scripts/rehearse-winpe-deploy.py")),
    ):
        check(f"{lane}-in-diff", all(p in diff for p in paths), "")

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
    check("commit-blobs-total-153637B", total == 153637, f"total={total}B")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
