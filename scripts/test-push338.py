"""PUSH338 harness (stdlib): verify PUSH338 commit since PUSH336 (STEP0 actual).

Checks COMMIT 557b60032b5744a6ae76e494475619ac3242c8b1 (parent
a6111b0fb07f061d2d81dec4e81dd174581eebd3), all 26 derived whitelist paths in
HEAD/commit tree, `git show` and parent..COMMIT diff touch exactly the 26
whitelist paths, pinned sha256 via git show (HEAD+COMMIT):
checker 6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057,
pack-bootimg d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a,
make-gpt 703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0,
stage-drivers 9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5,
extract-stock-drivers c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916,
winpe-image 61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65,
rehearsal f6546bf0a91e1023bf7c9b82b9030190f845bf6260971ff0405631caae735045,
fd-build-windows11 f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e.
LIVE disk sha256 at STEP0 matched all pins; any later LIVE mismatch vs pin is
NOTE only (actual sha governs), FAIL only if LIVE != HEAD blob (uncommitted).
Hard exclusions absent from commit diff and tree (logs/ diff only):
config/a71.env, vendor/**, out/**, tmp/**, ASSERTSCAN, fd-build-windows9.sh,
test-winpe-image.py, PUSH337 pair (absent at STEP0), merged9 .aml (gitignored
*.aml, present-on-disk but neither untracked nor modified, not force-added),
in-flight modified/deleted out-of-scope files. STEP0 actual: HEAD matched
expected a6111b0fb07f061d2d81dec4e81dd174581eebd3. Derived whitelist (26,
335228 B): PUSH336-AUDIT.md, scripts/test-push336.py, FLASHKIT1 pair +
flash-a71-boot.sh, PITCAPTURE1 pair + capture-pit.sh, TRACEPATCH1 pair +
sec-dxe-trace.patch, CNTFIX1 pair + el3-cnt-enable.patch, ACCFIX1 pair +
merged8-fixes.patch, MERGED9 pair + acpi/merged9/a71-merged9.dsl,
FUZZFIX4 pair, modified make-winpe-image.py + make-image-rehearsal.py,
DEVSESS-LIVE pair (24 absent vs HEAD untracked, 2 modified at STEP0).
Candidates checked: 37 expected paths; 26 included stable, PUSH337 pair
absent, FUZZ4 pair + DRIVGAP1 pair + RTCWIN1 pair + MODELJOINT1 pair clean
already in HEAD at STEP0, merged9 .aml ignored at STEP0 (all stable across
5x12s poll). Actual list governs. Remote: ls-remote origin HEAD == HEAD.
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
"""

import hashlib
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMIT = "557b60032b5744a6ae76e494475619ac3242c8b1"
PARENT = "a6111b0fb07f061d2d81dec4e81dd174581eebd3"
SUBJECT = ("work: push336 record, flashkit1, pitcapture1, tracepatch1, "
           "cntfix1, accfix1, merged9, fuzzfix4, devsess-live")
CHECKACPI_SHA = "6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057"
PACK_BOOTIMG_SHA = "d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a"
MAKE_GPT_SHA = "703006c05d3e121f4018a57ce48a404b1461d92832957f4a302c352a08bad6e0"
STAGE_DRIVERS_SHA = "9d873d38645b322852cace8ef5da89005771c56230ccffe4cb45bbe6493e7bc5"
EXTRACT_SHA = "c437d61a6c55d35d981f9087e33945dfe11641cb1eae6659f4673e691dc50916"
WINPE_SHA = "61d55170d74d03366d2fcc08368f1952949447a3196344a72c30e14660ae5b65"
REHEARSAL_SHA = "f6546bf0a91e1023bf7c9b82b9030190f845bf6260971ff0405631caae735045"
FD_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"

WHITELIST = [
    "PUSH336-AUDIT.md", "scripts/test-push336.py",
    "FLASHKIT1-AUDIT.md", "scripts/test-flashkit1.py", "scripts/flash-a71-boot.sh",
    "PITCAPTURE1-AUDIT.md", "scripts/test-pitcapture1.py", "scripts/capture-pit.sh",
    "TRACEPATCH1-AUDIT.md", "scripts/test-tracepatch1.py", "patches/sec-dxe-trace.patch",
    "CNTFIX1-AUDIT.md", "scripts/test-cntfix1.py", "patches/el3-cnt-enable.patch",
    "ACCFIX1-AUDIT.md", "scripts/test-accfix1.py", "patches/merged8-fixes.patch",
    "MERGED9-AUDIT.md", "scripts/test-merged9.py", "acpi/merged9/a71-merged9.dsl",
    "FUZZFIX4-AUDIT.md", "scripts/test-fuzzfix4.py",
    "scripts/make-winpe-image.py", "scripts/make-image-rehearsal.py",
    "DEVSESS-LIVE-AUDIT.md", "scripts/test-devsesslive.py",
]
EXPECTED_DIFF = list(WHITELIST)
EXCLUDED_TREE_EXACT = {"config/a71.env", "PUSH337-AUDIT.md", "scripts/test-push337.py",
                      "acpi/merged9/a71-merged9.aml"}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | {
    "acpi/ASSERTSCAN-AUDIT.md", "scripts/test-assertscan.py",
    "ASSERTSCANFIX-AUDIT.md",
    "scripts/fd-build-windows9.sh", "scripts/test-winpe-image.py",
    "HEALTH87-AUDIT.md", "scripts/test-health87.py",
    "STATUS190-AUDIT.md", "scripts/test-status190.py",
    "STATUSRC1-AUDIT.md", "scripts/test-statusrc1.py",
    "STOCKREADY3-AUDIT.md", "scripts/test-stockready3.py",
    "STOCKREADY4-AUDIT.md", "scripts/test-stockready4.py",
    "EL3CNT1-AUDIT.md", "scripts/test-el3cnt1.py",
}
EXCLUDED_DIFF_TOKENS = ("ASSERTSCAN", "PUSH337")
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
        ("winpe-image", "scripts/make-winpe-image.py", WINPE_SHA),
        ("rehearsal", "scripts/make-image-rehearsal.py", REHEARSAL_SHA),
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
        check(f"{label}-live-eq-head", live == head_sha, live[:12])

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
    check("merged9-aml-not-in-diff",
          "acpi/merged9/a71-merged9.aml" not in diff
          and "acpi/merged9/a71-merged9.dsl" in diff, "")
    check("push337-absent-not-in-diff",
          "PUSH337-AUDIT.md" not in diff and "scripts/test-push337.py" not in diff, "")
    for lane, paths in (
        ("push336", ("PUSH336-AUDIT.md", "scripts/test-push336.py")),
        ("flashkit1", ("FLASHKIT1-AUDIT.md", "scripts/test-flashkit1.py", "scripts/flash-a71-boot.sh")),
        ("pitcapture1", ("PITCAPTURE1-AUDIT.md", "scripts/test-pitcapture1.py", "scripts/capture-pit.sh")),
        ("tracepatch1", ("TRACEPATCH1-AUDIT.md", "scripts/test-tracepatch1.py", "patches/sec-dxe-trace.patch")),
        ("cntfix1", ("CNTFIX1-AUDIT.md", "scripts/test-cntfix1.py", "patches/el3-cnt-enable.patch")),
        ("accfix1", ("ACCFIX1-AUDIT.md", "scripts/test-accfix1.py", "patches/merged8-fixes.patch")),
        ("merged9", ("MERGED9-AUDIT.md", "scripts/test-merged9.py", "acpi/merged9/a71-merged9.dsl")),
        ("fuzzfix4", ("FUZZFIX4-AUDIT.md", "scripts/test-fuzzfix4.py",
                      "scripts/make-winpe-image.py", "scripts/make-image-rehearsal.py")),
        ("devsesslive", ("DEVSESS-LIVE-AUDIT.md", "scripts/test-devsesslive.py")),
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
    check("commit-blobs-total-335228B", total == 335228, f"total={total}B")

    rc, lsremote, err = git("ls-remote", "origin", "HEAD")
    remote = lsremote.split()[0] if rc == 0 and lsremote.split() else ""
    check("remote-eq-HEAD", remote == head,
          f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())

    print("OVERALL", "FAIL" if fails else "PASS", f"({len(fails)} fail)")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
