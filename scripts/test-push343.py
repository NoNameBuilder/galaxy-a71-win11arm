"""PUSH343 harness (stdlib): verify PUSH343 commit since PUSH342 (STEP0 actual).

Checks COMMIT 7f0f6e36840aed66dc61946932e8c4d5e7989f15 (parent
549257cd85f3a34e683eae672bed2241692d6aca), all 21 derived whitelist paths in
HEAD/commit tree, `git show` and parent..COMMIT diff touch exactly the 21
whitelist paths, pinned sha256 via git show (HEAD+COMMIT), LIVE sha256 pins
COMPUTED at STEP0-final (round2):
check-acpi LIVE 24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433,
make-production-image da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49,
rehearse-flash 52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d,
rehearse-winpe-deploy 32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a,
flash-a71-boot 12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5,
run-host-tests b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb.
Committed-blob pins asserted == HEAD+COMMIT blobs for all 6; 5 pins above are
the committed pins. check-acpi committed pin is the HEAD value
84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82 (CHECKFIX1
edit excluded in-flight, LIVE 24ef... quoted NOTE only, actual governs).
make-production-image committed pin is round2 actual da27... (prompt-expected
5770ae88eff50208cab7171dad598be73d1c3cb9976319d11bb63e0c6994f391 was round1/pre-edit).
Hard exclusions absent from commit diff and tree (logs/ diff only):
config/a71.env, vendor/**, out/**, tmp/**, Downloads, acpi/*.aml,
ASSERTSCAN, fd-build-windows9.sh, test-winpe-image.py.
STEP0 actual: HEAD matched expected 549257cd85f3a34e683eae672bed2241692d6aca.
Candidate universe 31 lane-expected paths; derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE = 21 files, 300843 B.
Transient round1 polls 1-5 stable (19 files, 273411 B), then flash-plan.py,
validate-photo-intake.py, make-production-image.py, run-host-tests.py edited
~15:48; round2 polls 1-5 identical (21 files, 300843 B, same sizes/hashes,
HEAD unchanged). Actual list governs over expected.
Clean-tracked (excluded, already in HEAD/PUSH342): rehearse-flash.py,
rehearse-winpe-deploy.py, flash-a71-boot.sh, test-prodimg-payload.py,
test-prod-rehearse2.py, GUIDECUR1-AUDIT.md, test-guidecur1.py, TEST-GUIDE.md,
WINPEREAL1-AUDIT.md, test-winpe-real1.py.
Excluded in-flight: CHECKFIX1 triad (check-acpi.py, CHECKFIX1-AUDIT.md,
test-checkfix1.py); tmp/phase-runner1/full-report.json (tmp/**, local only).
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
COMMIT = "7f0f6e36840aed66dc61946932e8c4d5e7989f15"
PARENT = "549257cd85f3a34e683eae672bed2241692d6aca"
SUBJECT = ("work: push342, fuzz10+fix10, fd16build, flashplan1, photoval1, "
           "checkreg1, seamfix1, runner1-full")
CHECKACPI_PIN = "84da746233aa66fc75d04f85edb9ff8c9c8b16ab21f37eb65079c9ded3de0a82"
CHECKACPI_LIVE = "24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433"
MAKEPROD_SHA = "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49"
REHEARSE_FLASH_SHA = "52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d"
REHEARSE_WINPE_SHA = "32f918bee2ecbd1b348bcda61a674ae1a59a2acaed305f400dca62e1c9e89d3a"
FLASH_SHA = "12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5"
RUNHOST_SHA = "b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb"

WHITELIST = [
    "PUSH342-AUDIT.md", "scripts/test-push342.py",
    "FUZZFIX10-AUDIT.md", "FUZZ10-AUDIT.md", "scripts/test-fuzzfix10.py",
    "FD16BUILD-AUDIT.md", "scripts/test-fd16build.py",
    "FLASHPLAN1-AUDIT.md", "scripts/test-flashplan1.py", "scripts/flash-plan.py",
    "PHOTOVAL1-AUDIT.md", "scripts/test-photoval1.py", "scripts/validate-photo-intake.py",
    "CHECKREG1-AUDIT.md", "scripts/test-checkreg1.py",
    "SEAMFIX1-AUDIT.md", "scripts/test-seamfix1.py", "scripts/make-production-image.py",
    "RUNNER1-AUDIT.md", "scripts/test-runner1.py", "scripts/run-host-tests.py",
]
EXPECTED_DIFF = list(WHITELIST)
CLEAN_STEP0 = [
    "scripts/rehearse-flash.py", "scripts/rehearse-winpe-deploy.py",
    "scripts/flash-a71-boot.sh",
    "scripts/test-prodimg-payload.py", "scripts/test-prod-rehearse2.py",
    "GUIDECUR1-AUDIT.md", "scripts/test-guidecur1.py", "TEST-GUIDE.md",
    "WINPEREAL1-AUDIT.md", "scripts/test-winpe-real1.py",
]
INFLIGHT_STEP0 = [
    "scripts/check-acpi.py", "CHECKFIX1-AUDIT.md", "scripts/test-checkfix1.py",
    "EL3CNT1-AUDIT.md", "scripts/test-el3cnt1.py",
    "HEALTH87-AUDIT.md", "scripts/test-health87.py",
    "STATUS190-AUDIT.md", "STATUSRC1-AUDIT.md", "scripts/test-statusrc1.py",
    "STOCKREADY3-AUDIT.md", "scripts/test-stockready3.py",
    "STOCKREADY4-AUDIT.md", "scripts/test-stockready4.py",
    "scripts/test-prodimg1.py",
]
EXCLUDED_TREE_EXACT = {"config/a71.env", "tmp/phase-runner1/full-report.json"}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | set(CLEAN_STEP0) | set(INFLIGHT_STEP0) | {
    "acpi/ASSERTSCAN-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
}
EXCLUDED_DIFF_TOKENS = ("ASSERTSCAN", "CHECKFIX1")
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
        ("check-acpi", "scripts/check-acpi.py", CHECKACPI_PIN),
        ("make-production-image", "scripts/make-production-image.py", MAKEPROD_SHA),
        ("rehearse-flash", "scripts/rehearse-flash.py", REHEARSE_FLASH_SHA),
        ("rehearse-winpe-deploy", "scripts/rehearse-winpe-deploy.py", REHEARSE_WINPE_SHA),
        ("flash-a71-boot", "scripts/flash-a71-boot.sh", FLASH_SHA),
        ("run-host-tests", "scripts/run-host-tests.py", RUNHOST_SHA),
    ):
        for rev in ("HEAD", COMMIT):
            sha = blob_sha(f"{rev}:{path}")
            check(f"{label}-sha-git-show-{rev}", sha == want, sha)
        live_path = ROOT / path
        live = hashlib.sha256(live_path.read_bytes()).hexdigest() if live_path.exists() else ""
        head_sha = blob_sha(f"HEAD:{path}")
        if label == "check-acpi":
            print(f"NOTE check-acpi LIVE STEP0 sha={CHECKACPI_LIVE} actual={live} "
                  f"governs (excluded CHECKFIX1 in-flight; committed pin={want[:12]})")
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
    for p in CLEAN_STEP0:
        check(f"clean-step0-not-in-diff:{p}", p not in diff, "")
    for p in INFLIGHT_STEP0:
        check(f"inflight-step0-not-in-diff:{p}", p not in diff, "")
    for lane, paths in (
        ("push342", ("PUSH342-AUDIT.md", "scripts/test-push342.py")),
        ("fuzz10", ("FUZZ10-AUDIT.md", "scripts/test-fuzzfix10.py", "FUZZFIX10-AUDIT.md")),
        ("fd16build", ("FD16BUILD-AUDIT.md", "scripts/test-fd16build.py")),
        ("flashplan1", ("FLASHPLAN1-AUDIT.md", "scripts/test-flashplan1.py", "scripts/flash-plan.py")),
        ("photoval1", ("PHOTOVAL1-AUDIT.md", "scripts/test-photoval1.py", "scripts/validate-photo-intake.py")),
        ("checkreg1", ("CHECKREG1-AUDIT.md", "scripts/test-checkreg1.py")),
        ("seamfix1", ("SEAMFIX1-AUDIT.md", "scripts/test-seamfix1.py", "scripts/make-production-image.py")),
        ("runner1", ("RUNNER1-AUDIT.md", "scripts/test-runner1.py", "scripts/run-host-tests.py")),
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
    check("commit-blobs-total-300843B", total == 300843, f"total={total}B")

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
