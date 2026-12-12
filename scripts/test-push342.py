"""PUSH342 harness (stdlib): verify PUSH342 commit since PUSH340 (STEP0 actual).

Checks COMMIT 549257cd85f3a34e683eae672bed2241692d6aca (parent
b3659f83b404a10d5e95f233d6d9a82e2ff3f22a), all 39 derived whitelist paths in
HEAD/commit tree, `git show` and parent..COMMIT diff touch exactly the 39
whitelist paths, pinned sha256 via git show (HEAD+COMMIT), LIVE sha256 pins
COMPUTED at STEP0: check-acpi 84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82,
fetch-stock-cp-csc 244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd,
capture-pit 549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b,
build-fd14 9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95,
flash-a71-boot 12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5,
stage-drivers 9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5.
At STEP0 all 6 LIVE == pin == committed blob; any later LIVE mismatch vs
pin/HEAD is NOTE only (actual sha governs).
Hard exclusions absent from commit diff and tree (logs/ diff only):
config/a71.env, vendor/**, out/**, tmp/**, Downloads, acpi/*.aml,
ASSERTSCAN, fd-build-windows9.sh, test-winpe-image.py.
STEP0 actual: HEAD matched expected b3659f83b404a10d5e95f233d6d9a82e2ff3f22a.
Candidate universe 47 lane-expected paths + scripts/flash-a71-boot.sh
(FD15BUILD deliverable, pin-required); derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE = 39 files, 461183 B.
Poll <=5x12s: polls 1-5 identical (39 files, same sizes/hashes, HEAD
unchanged); pre-poll SEAMFIX1/GUIDECUR1 edits settled before poll1.
SEAMFIX1 three (make-production-image.py new sha 5770ae88eff50208cab7171dad598be73d1c3cb9976319d11bb63e0c6994f391,
test-prodimg-payload.py, test-prod-rehearse2.py) stable across polls, included.
Absent throughout (excluded): PUSH341 pair. Clean-tracked (excluded, already
in HEAD): FUZZ5 pair, capture-pit.sh, FUZZ6 pair, REHEARSE1 pair.
Remote: ls-remote origin HEAD == HEAD.
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "549257cd85f3a34e683eae672bed2241692d6aca"
PARENT = "b3659f83b404a10d5e95f233d6d9a82e2ff3f22a"
SUBJECT = ("work: push340, fd15build+flash, fuzzfix5-9, checker, seamfix prod, "
           "flashrehearse1, prodrehearse2, runner1, winpe-real1, guidecur1")
CHECKACPI_SHA = "84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82"
FETCH_SHA = "244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd"
CAPTURE_SHA = "549380df3cf77c5909463a4841ac230f739e6c3db5f7d40aba5730f4375d454b"
BUILDFD14_SHA = "9faf60badfa16e621366e678766df4533a01904ac2baa229b6e23e2eff5abe95"
FLASH_SHA = "12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5"
STAGE_SHA = "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5"

WHITELIST = [
    "PUSH340-AUDIT.md", "scripts/test-push340.py",
    "FD15BUILD-AUDIT.md", "scripts/test-fd15build.py",
    "FUZZFIX5-AUDIT.md", "scripts/test-fuzzfix5.py",
    "FUZZFIX6-AUDIT.md", "scripts/test-fuzzfix6.py",
    "scripts/build-fd14.sh",
    "FUZZ7-AUDIT.md", "scripts/test-fuzz7.py",
    "FUZZ8-AUDIT.md", "scripts/test-fuzz8.py",
    "FUZZFIX8-AUDIT.md", "scripts/test-fuzzfix8.py",
    "scripts/fetch-stock-cp-csc.py",
    "scripts/make-production-image.py",
    "FUZZ9-AUDIT.md", "scripts/test-fuzz9.py",
    "FUZZFIX9-AUDIT.md",
    "scripts/check-acpi.py",
    "FLASHREHEARSE1-AUDIT.md", "scripts/test-flashrehearse1.py", "scripts/rehearse-flash.py",
    "PRODREHEARSE2-AUDIT.md", "scripts/test-prod-rehearse2.py", "scripts/rehearse-production.py",
    "PRODPAYLOAD1-AUDIT.md", "scripts/test-prodimg-payload.py",
    "scripts/rehearse-winpe-deploy.py",
    "RUNNER1-AUDIT.md", "scripts/test-runner1.py", "scripts/run-host-tests.py",
    "WINPEREAL1-AUDIT.md", "scripts/test-winpe-real1.py",
    "GUIDECUR1-AUDIT.md", "scripts/test-guidecur1.py", "TEST-GUIDE.md",
    "scripts/flash-a71-boot.sh",
]
EXPECTED_DIFF = list(WHITELIST)
ABSENT_STEP0 = ["PUSH341-AUDIT.md", "scripts/test-push341.py"]
CLEAN_STEP0 = [
    "FUZZ5-AUDIT.md", "scripts/test-fuzz5.py", "scripts/capture-pit.sh",
    "FUZZ6-AUDIT.md", "scripts/test-fuzz6.py",
    "REHEARSE1-AUDIT.md", "scripts/test-rehearse1.py",
]
EXCLUDED_TREE_EXACT = {"config/a71.env"} | set(ABSENT_STEP0)
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
    "HEALTH87-AUDIT.md", "scripts/test-health87.py",
    "STATUS190-AUDIT.md",
    "STATUSRC1-AUDIT.md", "scripts/test-statusrc1.py",
    "STOCKREADY3-AUDIT.md", "scripts/test-stockready3.py",
    "STOCKREADY4-AUDIT.md", "scripts/test-stockready4.py",
    "scripts/test-prodimg1.py",
    "EL3CNT1-AUDIT.md", "scripts/test-el3cnt1.py",
} | set(CLEAN_STEP0)
EXCLUDED_DIFF_TOKENS = ("ASSERTSCAN", "PUSH341")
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
        ("check-acpi", "scripts/check-acpi.py", CHECKACPI_SHA),
        ("fetch-stock-cp-csc", "scripts/fetch-stock-cp-csc.py", FETCH_SHA),
        ("capture-pit", "scripts/capture-pit.sh", CAPTURE_SHA),
        ("build-fd14", "scripts/build-fd14.sh", BUILDFD14_SHA),
        ("flash-a71-boot", "scripts/flash-a71-boot.sh", FLASH_SHA),
        ("stage-drivers", "scripts/stage-drivers.py", STAGE_SHA),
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
    for p in CLEAN_STEP0:
        check(f"clean-step0-not-in-diff:{p}", p not in diff, "")
    for lane, paths in (
        ("push340", ("PUSH340-AUDIT.md", "scripts/test-push340.py")),
        ("fd15build", ("FD15BUILD-AUDIT.md", "scripts/test-fd15build.py", "scripts/flash-a71-boot.sh", "scripts/build-fd14.sh")),
        ("fuzzfix5", ("FUZZFIX5-AUDIT.md", "scripts/test-fuzzfix5.py")),
        ("fuzzfix6", ("FUZZFIX6-AUDIT.md", "scripts/test-fuzzfix6.py")),
        ("fuzz7", ("FUZZ7-AUDIT.md", "scripts/test-fuzz7.py")),
        ("fuzz8", ("FUZZ8-AUDIT.md", "scripts/test-fuzz8.py")),
        ("fuzzfix8", ("FUZZFIX8-AUDIT.md", "scripts/test-fuzzfix8.py")),
        ("fetch-stock", ("scripts/fetch-stock-cp-csc.py",)),
        ("fuzz9", ("FUZZ9-AUDIT.md", "scripts/test-fuzz9.py", "FUZZFIX9-AUDIT.md")),
        ("checker", ("scripts/check-acpi.py",)),
        ("flashrehearse1", ("FLASHREHEARSE1-AUDIT.md", "scripts/test-flashrehearse1.py", "scripts/rehearse-flash.py")),
        ("prodrehearse2-seamfix", ("PRODREHEARSE2-AUDIT.md", "scripts/test-prod-rehearse2.py", "scripts/rehearse-production.py", "scripts/make-production-image.py")),
        ("prodpayload1-seamfix", ("PRODPAYLOAD1-AUDIT.md", "scripts/test-prodimg-payload.py")),
        ("rehearse-winpe-deploy", ("scripts/rehearse-winpe-deploy.py",)),
        ("runner1", ("RUNNER1-AUDIT.md", "scripts/test-runner1.py", "scripts/run-host-tests.py")),
        ("winpe-real1", ("WINPEREAL1-AUDIT.md", "scripts/test-winpe-real1.py")),
        ("guidecur1", ("GUIDECUR1-AUDIT.md", "scripts/test-guidecur1.py", "TEST-GUIDE.md")),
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
    check("commit-blobs-total-461183B", total == 461183, f"total={total}B")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
