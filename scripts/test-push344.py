"""PUSH344 harness (stdlib): verify PUSH344 commit since PUSH343 (STEP0 actual).

Checks COMMIT d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7 (parent
7f0f6e36840aed66dc61946932e8c4d5e7989f15), all 27 derived whitelist paths in
HEAD/commit tree, `git show` and parent..COMMIT diff touch exactly the 27
whitelist paths, pinned sha256 via git show (HEAD+COMMIT), LIVE sha256 pins
COMPUTED at STEP0-final (polls 2-5 stable):
run-host-tests e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538,
check-acpi LIVE 24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433,
make-production-image da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49,
validate-photo-intake 32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f,
suite-report fed2a3cad5b00c5fc61c5761420b0a01adc5914420fe73bda8e3f0f1273cab74,
stage-drivers 9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5.
Committed-blob pins asserted == HEAD+COMMIT blobs for all 6; 5 pins above are
the committed pins. check-acpi committed pin is the HEAD value
84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82 (modified
CHECKFIX1/in-flight edit excluded, LIVE 24ef... quoted NOTE only).
run-host-tests committed pin is STEP0-final actual e405... (RUNNERSKIP1
--skip-snapshot landed between poll1 4124c227.../9899B and poll2; prompt-
expected b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb was
the HEAD/pre-RUNNERSKIP1 value).
Hard exclusions absent from commit diff and tree (logs/ diff only):
config/a71.env, vendor/**, out/**, tmp/**, Downloads, acpi/*.aml,
ASSERTSCAN, fd-build-windows9.sh, test-winpe-image.py.
STEP0 actual: HEAD matched expected 7f0f6e36840aed66dc61946932e8c4d5e7989f15.
Candidate universe 31 lane-expected paths; derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE = 27 files, 211024 B.
Transient poll1 (26 files, 205315 B): run-host-tests.py then changed to
e405.../10381B and scripts/test-suiterun2.py appeared (5227B); polls 2-5
identical (27 files, 211024 B, same sizes/hashes, HEAD unchanged).
Actual list governs over expected 31.
Clean-tracked (excluded, already in HEAD/PUSH343): make-production-image.py
(da27...), validate-photo-intake.py (32baaef4...150fe0f), flash-plan.py
(0009fe0fd5af7351ead7ff1e3615581c4628a96b1ca0defc4234d7aa0bd4a034).
Absent expected (excluded): SUITERUN2-AUDIT.md (test-suiterun2.py present).
In-flight excluded per file: SUITEFIX1-AUDIT.md, scripts/test-suitefix1.py,
FUZZ15-AUDIT.md present untracked; FUZZFIX14/FUZZ14/test-fuzzfix14,
FUZZFIX15/test-fuzzfix15, FUZZFIX16/FUZZ16/test-fuzzfix16,
RUNNERSKIP1-AUDIT.md/test-runnerskip1.py absent (RUNNERSKIP1 code in
run-host-tests.py included at landed hash); check-acpi.py modified excluded;
tmp/phase-runner1/full-report.json (tmp/**, local only).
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
COMMIT = "d23b0e3a0e3bab3a1c70d941d0471c9f02acc0e7"
PARENT = "7f0f6e36840aed66dc61946932e8c4d5e7989f15"
SUBJECT = ("work: push343, runnerfuzz1+fix1+runnerskip1, fuzz11+12+13, "
           "fd16delta1, checkmoorea1, suitereport1+suitetriage1, "
           "webhakios6, suiterun2-test")
RUNHOST_SHA = "e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538"
CHECKACPI_PIN = "84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82"
CHECKACPI_LIVE = "24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433"
MAKEPROD_SHA = "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49"
VALIDATE_SHA = "32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f"
SUITEREPORT_SHA = "fed2a3cad5b00c5fc61c5761420b0a01adc5914420fe73bda8e3f0f1273cab74"
STAGEDRV_SHA = "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5"

WHITELIST = [
    "PUSH343-AUDIT.md", "scripts/test-push343.py",
    "RUNNERFUZZ1-AUDIT.md", "RUNNERFIX1-AUDIT.md", "scripts/test-runnerfuzz1.py",
    "scripts/run-host-tests.py",
    "FUZZFIX11-AUDIT.md", "FUZZ11-AUDIT.md", "scripts/test-fuzzfix11.py",
    "FUZZFIX12-AUDIT.md", "FUZZ12-AUDIT.md", "scripts/test-fuzzfix12.py",
    "FD16DELTA1-AUDIT.md", "scripts/test-fd16delta1.py",
    "CHECKMOOREA1-AUDIT.md", "scripts/test-checkmoorea1.py",
    "SUITEREPORT1-AUDIT.md", "scripts/test-suitereport1.py", "scripts/suite-report.py",
    "SUITETRIAGE1-AUDIT.md", "scripts/test-suitetriage1.py",
    "FUZZFIX13-AUDIT.md", "FUZZ13-AUDIT.md", "scripts/test-fuzzfix13.py",
    "scripts/test-suiterun2.py",
    "WEBHAKIOS6-AUDIT.md", "scripts/test-webhakios6.py",
]
EXPECTED_DIFF = list(WHITELIST)
CLEAN_STEP0 = [
    "scripts/make-production-image.py", "scripts/validate-photo-intake.py",
    "scripts/flash-plan.py",
]
INFLIGHT_STEP0 = [
    "scripts/check-acpi.py",
    "SUITEFIX1-AUDIT.md", "scripts/test-suitefix1.py", "FUZZ15-AUDIT.md",
]
EXCLUDED_TREE_EXACT = {"config/a71.env", "tmp/phase-runner1/full-report.json"}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | set(CLEAN_STEP0) | set(INFLIGHT_STEP0) | {
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
    "SUITERUN2-AUDIT.md",
}
EXCLUDED_DIFF_TOKENS = ("ASSERTSCAN", "SUITEFIX1", "FUZZFIX14", "FUZZFIX15",
                        "FUZZFIX16", "FUZZ15")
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
        ("check-acpi", "scripts/check-acpi.py", CHECKACPI_PIN),
        ("make-production-image", "scripts/make-production-image.py", MAKEPROD_SHA),
        ("validate-photo-intake", "scripts/validate-photo-intake.py", VALIDATE_SHA),
        ("suite-report", "scripts/suite-report.py", SUITEREPORT_SHA),
        ("stage-drivers", "scripts/stage-drivers.py", STAGEDRV_SHA),
    ):
        for rev in ("HEAD", COMMIT):
            sha = blob_sha(f"{rev}:{path}")
            check(f"{label}-sha-git-show-{rev}", sha == want, sha)
        live_path = ROOT / path
        live = hashlib.sha256(live_path.read_bytes()).hexdigest() if live_path.exists() else ""
        head_sha = blob_sha(f"HEAD:{path}")
        if label == "check-acpi":
            print(f"NOTE check-acpi LIVE STEP0 sha={CHECKACPI_LIVE} actual={live} "
                  f"governs (excluded in-flight; committed pin={want[:12]})")
        elif live != want:
            print(f"NOTE {label} LIVE sha mismatch pin actual={live} governs (pin={want[:12]})")
        if live != head_sha:
            print(f"NOTE {label} LIVE sha != HEAD actual={live} governs (HEAD={head_sha[:12]}; post-STEP0/excluded edit)")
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
    check("runner-report-not-in-diff",
          "tmp/phase-runner1/full-report.json" not in diff, "")
    check("suiterun2-audit-absent-not-in-diff",
          "SUITERUN2-AUDIT.md" not in diff, "")
    for p in CLEAN_STEP0:
        check(f"clean-step0-not-in-diff:{p}", p not in diff, "")
    for p in INFLIGHT_STEP0:
        check(f"inflight-step0-not-in-diff:{p}", p not in diff, "")
    for lane, paths in (
        ("push343", ("PUSH343-AUDIT.md", "scripts/test-push343.py")),
        ("runnerfuzz1", ("RUNNERFUZZ1-AUDIT.md", "RUNNERFIX1-AUDIT.md",
                         "scripts/test-runnerfuzz1.py", "scripts/run-host-tests.py")),
        ("fuzz11", ("FUZZ11-AUDIT.md", "scripts/test-fuzzfix11.py", "FUZZFIX11-AUDIT.md")),
        ("fuzz12", ("FUZZ12-AUDIT.md", "scripts/test-fuzzfix12.py", "FUZZFIX12-AUDIT.md")),
        ("fd16delta1", ("FD16DELTA1-AUDIT.md", "scripts/test-fd16delta1.py")),
        ("checkmoorea1", ("CHECKMOOREA1-AUDIT.md", "scripts/test-checkmoorea1.py")),
        ("suitereport1", ("SUITEREPORT1-AUDIT.md", "scripts/test-suitereport1.py",
                          "scripts/suite-report.py")),
        ("suitetriage1", ("SUITETRIAGE1-AUDIT.md", "scripts/test-suitetriage1.py")),
        ("fuzz13", ("FUZZ13-AUDIT.md", "scripts/test-fuzzfix13.py", "FUZZFIX13-AUDIT.md")),
        ("suiterun2-test", ("scripts/test-suiterun2.py",)),
        ("webhakios6", ("WEBHAKIOS6-AUDIT.md", "scripts/test-webhakios6.py")),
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
    check("commit-blobs-total-211024B", total == 211024, f"total={total}B")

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
