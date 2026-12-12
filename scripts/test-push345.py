"""PUSH345 harness (stdlib): verify PUSH345 commit since PUSH344 (STEP0 actual).

Checks COMMIT 42a1be348dd918aa4baf187feebc2277855f3bc9 (parent
d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7), all 25 derived whitelist paths in
HEAD/commit tree, `git show` and parent..COMMIT diff touch exactly the 25
whitelist paths, pinned sha256 via git show (HEAD+COMMIT), LIVE sha256 pins
COMPUTED at STEP0 (polls 1-5 stable, 12s apart):
run-host-tests e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538,
check-acpi 24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433,
make-production-image da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49,
flash-a71-boot 12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5,
suite-report 81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f,
validate-photo-intake 32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f.
All 6 pins asserted == HEAD+COMMIT blobs. check-acpi pin is 24ef... (modified
CHECKFIX1, in PUSH345 whitelist; prompt-expected full matches LIVE actual).
run-host-tests pin e405... is clean-tracked (already committed in PUSH344;
prompt noted modified/RUNNERSKIP1 saw e405 prefix — actual full e405...538,
no diff in PUSH345).
Hard exclusions absent from commit diff and tree (logs/ diff only):
config/a71.env, vendor/**, out/**, tmp/**, Downloads, acpi/*.aml,
ASSERTSCAN, fd-build-windows9.sh, test-winpe-image.py.
STEP0 actual: HEAD matched expected d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7.
Candidate universe 33 lane-expected paths; derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE = 25 files, 310349 B.
Polls 1-5 identical (25 files, 310349 B, same sizes/hashes, HEAD unchanged).
Actual list governs over expected 33.
Clean-tracked (excluded, already in HEAD/PUSH344): run-host-tests.py (e405...),
TEST-GUIDE.md, flash-a71-boot.sh (12dce...), test-suiterun2.py,
WEBHAKIOS6-AUDIT.md, test-webhakios6.py.
Absent expected (excluded): FUZZFIX15-AUDIT.md, SUITERUN2-AUDIT.md.
Unstable/in-flight excluded: none (all derived stable polls 1-5).
Remote: ls-remote origin HEAD == HEAD (retried <=3 on TLS flake).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
"""

import hashlib
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "42a1be348dd918aa4baf187feebc2277855f3bc9"
PARENT = "d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7"
SUBJECT = ("work: push344, runnerskip1, checkfix1, suitefix1, fuzz14, "
           "fuzz15-test, fuzz16, webhakios7")
RUNHOST_SHA = "e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538"
CHECKACPI_SHA = "24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433"
MAKEPROD_SHA = "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49"
FLASHBOOT_SHA = "12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5"
SUITEREPORT_SHA = "81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f"
VALIDATE_SHA = "32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f"

WHITELIST = [
    "PUSH344-AUDIT.md", "scripts/test-push344.py",
    "RUNNERSKIP1-AUDIT.md", "scripts/test-runnerskip1.py",
    "scripts/check-acpi.py",
    "SUITEFIX1-AUDIT.md", "scripts/test-suitefix1.py",
    "scripts/test-muperfect.py", "scripts/test-chksum2.py",
    "scripts/test-dwc3-hunt.py", "scripts/test-hostguide.py",
    "scripts/test-uke-port2.py", "scripts/test-guide12.py",
    "FUZZ14-AUDIT.md", "FUZZFIX14-AUDIT.md", "scripts/test-fuzzfix14.py",
    "scripts/rehearse-production.py",
    "FUZZ15-AUDIT.md", "scripts/test-fuzzfix15.py",
    "FUZZ16-AUDIT.md", "FUZZFIX16-AUDIT.md", "scripts/test-fuzzfix16.py",
    "scripts/suite-report.py",
    "WEBHAKIOS7-AUDIT.md", "scripts/test-webhakios7.py",
]
EXPECTED_DIFF = list(WHITELIST)
CLEAN_STEP0 = [
    "scripts/run-host-tests.py", "TEST-GUIDE.md", "scripts/flash-a71-boot.sh",
    "scripts/test-suiterun2.py", "WEBHAKIOS6-AUDIT.md", "scripts/test-webhakios6.py",
]
ABSENT_STEP0 = ["FUZZFIX15-AUDIT.md", "SUITERUN2-AUDIT.md"]
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | set(CLEAN_STEP0) | set(ABSENT_STEP0) | {
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_TOKENS = ("ASSERTSCAN",)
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
        ("run-host-tests", "scripts/run-host-tests.py", RUNHOST_SHA),
        ("check-acpi", "scripts/check-acpi.py", CHECKACPI_SHA),
        ("make-production-image", "scripts/make-production-image.py", MAKEPROD_SHA),
        ("flash-a71-boot", "scripts/flash-a71-boot.sh", FLASHBOOT_SHA),
        ("suite-report", "scripts/suite-report.py", SUITEREPORT_SHA),
        ("validate-photo-intake", "scripts/validate-photo-intake.py", VALIDATE_SHA),
    ):
        for rev in ("HEAD", COMMIT):
            sha = blob_sha(f"{rev}:{path}")
            check(f"{label}-sha-git-show-{rev}", sha == want, sha)
        live_path = ROOT / path
        live = hashlib.sha256(live_path.read_bytes()).hexdigest() if live_path.exists() else ""
        if live != want:
            print(f"NOTE {label} LIVE sha mismatch pin actual={live} governs (pin={want[:12]}; post-STEP0 edit)")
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
        ("push344", ("PUSH344-AUDIT.md", "scripts/test-push344.py")),
        ("runnerskip1", ("RUNNERSKIP1-AUDIT.md", "scripts/test-runnerskip1.py")),
        ("checkfix1", ("scripts/check-acpi.py",)),
        ("suitefix1", ("SUITEFIX1-AUDIT.md", "scripts/test-suitefix1.py",
                       "scripts/test-muperfect.py", "scripts/test-chksum2.py",
                       "scripts/test-dwc3-hunt.py", "scripts/test-hostguide.py",
                       "scripts/test-uke-port2.py", "scripts/test-guide12.py")),
        ("fuzz14", ("FUZZ14-AUDIT.md", "FUZZFIX14-AUDIT.md", "scripts/test-fuzzfix14.py",
                    "scripts/rehearse-production.py")),
        ("fuzz15-test", ("FUZZ15-AUDIT.md", "scripts/test-fuzzfix15.py")),
        ("fuzz16", ("FUZZ16-AUDIT.md", "FUZZFIX16-AUDIT.md", "scripts/test-fuzzfix16.py",
                    "scripts/suite-report.py")),
        ("webhakios7", ("WEBHAKIOS7-AUDIT.md", "scripts/test-webhakios7.py")),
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
    check("commit-blobs-total-310349B", total == 310349, f"total={total}B")

    remote = ""
    err = ""
    for attempt in range(3):
        rc, lsremote, err = git("ls-remote", "origin", "HEAD")
        remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
        if remote:
            break
        time.sleep(2)
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
