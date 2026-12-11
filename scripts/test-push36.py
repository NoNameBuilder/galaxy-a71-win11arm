#!/usr/bin/env python3
"""PUSH36 harness (stdlib): verify whitelist commit pushed, exclusions held.

Checks push36 commit tree: all 19 whitelist paths present in HEAD/commit
tree, commit diff (parent 41e8b03..commit) touches exactly the 19 whitelist
paths, scripts/check-acpi.py blob sha256 via git show ==
1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48,
scripts/stage-drivers.py blob sha256 via git show HEAD ==
7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39
(live HEAD, DSDTFIX merged8; commit blob retained below ==
db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831),
scripts/fd-build-windows11.sh blob sha256 via git show ==
f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e,
scripts/test-bisectproto.py in HEAD PASSes (HEAD blob == worktree file,
then subprocess run rc0 asserted), HARD EXCLUDE paths absent from commit
diff and never-tracked/sibling paths absent from tree (config/a71.env,
vendor/**, out/**, tmp/** tree; ASSERTSCANFIX/PRODREHEARSE/PAGETBL/
CAP128/PEPWIN/GUIDE3FIX/GCD2357 lane tokens; FD11BUILD/PILPGMRECOVER/
SCRIPTDIFF/AUDSTACK/BDSWIN sibling files exact, ASSERTSCAN/GUIDE3
historical sibling files diff-only because historical paths are in tree;
logs/** diff-only because historical logs are in tree; FD11BUILD token
avoided in tree check because historical FD11BUILD2 paths are in tree).
--seed [path] (default config/a71.env; bare "config" also maps to
config/a71.env) injects the path into the checked tree so the
excluded-absent check must FAIL (exit 1). Exit 1 on any FAIL.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "fed09660dfe9b5f85774159726cc45b1d83f6bab"
PARENT = "41e8b03975cb2a014e23e867b11011eb55a001a4"
CHECKACPI_SHA = "1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48"
# Live HEAD blob (DSDTFIX merged8, SHAFIX3/5/6/7/8/9/10/11/11F); COMMIT blob below is historical.
STAGE_DRIVERS_HEAD_SHA = "7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39"
STAGE_DRIVERS_SHA = "db6c118eeafac471b33b5e38310cf9ee702f046b34bb7d2f0d7b08a826645831"
FD11_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

WHITELIST = [
    "PUSH35-AUDIT.md", "scripts/test-push35.py",
    "BISECTFIX-AUDIT.md", "scripts/test-bisectproto.py",
    "acpi/DEVSWEEP-AUDIT.md", "scripts/test-devsweep.py",
    "acpi/INBOX12-AUDIT.md", "scripts/test-inbox12.py",
    "acpi/FALSEASSERT-AUDIT.md", "scripts/test-falseassert.py",
    "acpi/HOBPOOL-AUDIT.md", "scripts/test-hobpool.py",
    "acpi/CNTVCT-AUDIT.md", "scripts/test-cntvct.py",
    "acpi/WLANWIN-AUDIT.md", "scripts/test-wlanwin.py",
    "ISOSPEC-AUDIT.md", "scripts/test-isospec.py",
    "TEST-GUIDE.md",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {
    "config/a71.env",
    "ASSERTSCANFIX-AUDIT.md", "acpi/ASSERTSCANFIX-AUDIT.md",
    "scripts/test-assertscanfix.py",
    "GUIDE3FIX-AUDIT.md", "acpi/GUIDE3FIX-AUDIT.md",
    "scripts/test-guide3fix.py",
    "acpi/CAP128-AUDIT.md", "scripts/test-cap128.py",
    "FD11BUILD-AUDIT.md", "scripts/test-fd11build.py",
    "patches/fd11-defaults.patch",
    "PILPGMRECOVER-AUDIT.md", "scripts/test-pilpgmrecover.py",
    "SCRIPTDIFF-AUDIT.md", "scripts/test-scriptdiff.py",
    "acpi/AUDSTACK-AUDIT.md", "scripts/test-audstack.py",
    "patches/stage-drivers-audstack.patch",
    "acpi/BDSWIN-AUDIT.md", "scripts/test-bdswin.py",
    "out/Mu-a71-boot12.img", "out/SILICIUM_UEFI-windows11.fd",
    "out/driver-manifest.json",
}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_TREE_TOKENS = (
    "assertscanfix", "prodrehearse", "pagetbl", "cap128", "pepwin",
    "guide3fix", "gcd2357", "pilpgmrecover", "scriptdiff", "audstack",
    "bdswin",
)
EXCLUDED_DIFF_EXACT = set(EXCLUDED_TREE_EXACT) | {
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
    "scripts/test-guide3.py",
}
EXCLUDED_DIFF_PREFIXES = ("vendor/", "tmp/", "logs/", "out/")
EXCLUDED_DIFF_TOKENS = EXCLUDED_TREE_TOKENS + (
    "fd11build", "assertscan", "pilpgmrecover",
)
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
            if seed in ("", "config"):
                return "config/a71.env"
            return seed
    return None

def is_excluded_tree(p):
    low = p.lower()
    return (p in EXCLUDED_TREE_EXACT or p.startswith(EXCLUDED_TREE_PREFIXES)
            or any(t in low for t in EXCLUDED_TREE_TOKENS))

def is_excluded_diff(p):
    low = p.lower()
    return (p in EXCLUDED_DIFF_EXACT or p.startswith(EXCLUDED_DIFF_PREFIXES)
            or any(t in low for t in EXCLUDED_DIFF_TOKENS))

def blob_sha(rev_path):
    rc, blob, _ = git("show", rev_path, binary=True)
    return hashlib.sha256(blob).hexdigest() if rc == 0 else ""

def main():
    seed = seed_path_from(sys.argv[1:])
    rc, head, _ = git("rev-parse", "HEAD")
    head = head.strip()
    check("commit-exists", git("cat-file", "-e", COMMIT + "^{commit}")[0] == 0, COMMIT)
    parents = git("rev-parse", COMMIT + "^")[1].strip()
    check("commit-parent", parents == PARENT, parents[:12])
    check("commit-ancestor-of-HEAD",
          git("merge-base", "--is-ancestor", COMMIT, head)[0] == 0, head[:12])

    sha = blob_sha("HEAD:scripts/check-acpi.py")
    check("checker-sha-git-show-HEAD", sha == CHECKACPI_SHA, sha)
    sha = blob_sha(f"{COMMIT}:scripts/check-acpi.py")
    check("checker-sha-git-show", sha == CHECKACPI_SHA, sha)

    sha = blob_sha("HEAD:scripts/stage-drivers.py")
    check("stage-drivers-sha-git-show-HEAD", sha == STAGE_DRIVERS_HEAD_SHA, sha)
    sha = blob_sha(f"{COMMIT}:scripts/stage-drivers.py")
    check("stage-drivers-sha-git-show", sha == STAGE_DRIVERS_SHA, sha)

    sha = blob_sha("HEAD:scripts/fd-build-windows11.sh")
    check("fd-build-windows11-sha-git-show-HEAD", sha == FD11_SHA, sha)
    sha = blob_sha(f"{COMMIT}:scripts/fd-build-windows11.sh")
    check("fd-build-windows11-sha-git-show", sha == FD11_SHA, sha)

    commit_tree = set(git("ls-tree", "-r", "--name-only", COMMIT)[1].splitlines())
    head_tree = set(git("ls-tree", "-r", "--name-only", "HEAD")[1].splitlines())
    missing = [p for p in WHITELIST if p not in commit_tree]
    check("whitelist-in-commit-tree", not missing,
          f"{len(WHITELIST) - len(missing)}/{len(WHITELIST)}" + (f" missing={missing}" if missing else ""))
    missing_h = [p for p in WHITELIST if p not in head_tree]
    check("whitelist-in-head-tree", not missing_h,
          f"{len(WHITELIST) - len(missing_h)}/{len(WHITELIST)}" + (f" missing={missing_h}" if missing_h else ""))

    diff = set(git("diff", "--name-only", PARENT, COMMIT)[1].splitlines())
    check("diff-eq-expected19", diff == set(EXPECTED_DIFF),
          f"{len(diff)} files" + (f" extra={sorted(diff - set(EXPECTED_DIFF))} missing={sorted(set(EXPECTED_DIFF) - diff)}"
                                    if diff != set(EXPECTED_DIFF) else ""))

    # test-bisectproto.py in HEAD PASSes: HEAD blob == worktree file, run rc0
    rc_b, blob_bisect, _ = git("show", "HEAD:scripts/test-bisectproto.py", binary=True)
    wt = ROOT / "scripts/test-bisectproto.py"
    wt_bytes = wt.read_bytes() if wt.is_file() else b""
    check("bisectproto-head-eq-worktree",
          rc_b == 0 and hashlib.sha256(blob_bisect).hexdigest() == hashlib.sha256(wt_bytes).hexdigest(),
          hashlib.sha256(blob_bisect).hexdigest()[:12] if rc_b == 0 else "git-show-failed")
    try:
        rb = subprocess.run([sys.executable, str(wt)], cwd=str(ROOT),
                            capture_output=True, text=True, timeout=120)
        tail = (rb.stdout.strip().splitlines() or [""])[-1]
        check("bisectproto-head-passes", rb.returncode == 0,
              f"rc={rb.returncode} {tail} {rb.stderr.strip()[:120]}".strip())
    except Exception as e:
        check("bisectproto-head-passes", False, repr(e))

    # Exclusions held at push time: check COMMIT tree (HEAD tree now
    # legitimately carries later-pushed lane files, SHAFIX5/6/7/8/9/10/11/11F).
    tree = commit_tree
    if seed:
        tree = tree | {seed}
        print(f"SEED {seed} injected into checked tree (assert-expected-absent)")
    bad_tree = sorted(p for p in tree if is_excluded_tree(p))
    check("excluded-absent-tree", not bad_tree, f"bad={bad_tree}" if bad_tree else "")
    bad_diff = sorted(p for p in diff if is_excluded_diff(p))
    check("excluded-absent-diff", not bad_diff, f"bad={bad_diff}" if bad_diff else "")

    oversize = []
    for p in sorted(diff):
        rc2, sz, _ = git("cat-file", "-s", f"{COMMIT}:{p}")
        if rc2 != 0 or int((sz or "0").strip() or 0) > 1024 * 1024:
            oversize.append(p)
    check("commit-blobs-le-1mib", not oversize, f"oversize={oversize}" if oversize else "")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD", timeout=60)
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote==HEAD", remote == head, f"remote={remote[:12]} HEAD={head[:12]} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
