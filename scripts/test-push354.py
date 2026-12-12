"""PUSH354 harness (stdlib): verify PUSH354 commit since PUSH353 (STEP0 actual).

COMMIT 700baa6722586e3374a7fa8e36e44802c37a5183 parent
b1e9d955ff2956c4f9467a63e151beedf2a2a577 subject "work: push353, fuzz27, fuzz28, fuzz29, fuzz30, suitefix2-audit".
STEP0: HEAD matched expected b1e9d955ff2956c4f9467a63e151beedf2a2a577.
Candidate universe 29 lane-expected paths (PUSH353 pair; FUZZ27 trio +
check-acpi; FUZZ28 trio + make-production-image; FUZZ29 trio; FUZZ30 trio;
FUZZ31 trio; FUZZ32 trio; FUZZ33 trio; SUITEFIX2 pair; HAKIOSORIG1 pair).
Derived = present-on-disk AND untracked-or-modified vs HEAD minus HARD
EXCLUDE, polls 0-4 (12s): every poll identical 15 files, 120023 B, HEAD
unchanged; no unstable/inflight file in universe. FUZZ28 trio now stable
(was unstable poll4 PUSH353, excluded then; FUZZ28-AUDIT.md final sha
e818ceedb312343a32f542d58e569f0e4cd219c30add1ddc2aaff7138eb8f412 unchanged
since that poll4). Final whitelist = 15 files, 120023 B (<1 MiB), all
untracked at STEP0: PUSH353-AUDIT.md, scripts/test-push353.py, FUZZ27 trio,
FUZZ28 trio, FUZZ29 trio, FUZZ30 trio, SUITEFIX2-AUDIT.md.
Clean-tracked vs HEAD at STEP0 (already committed in PUSH353, not in diff,
3): scripts/check-acpi.py, scripts/make-production-image.py,
scripts/test-suitefix2.py. (Prompt expected check-acpi/make-production-image
"modified" with pins 0212bd01.../24ad2d43...; actual: clean, LIVE==HEAD==pin.)
Absent at STEP0-final (11): FUZZ31 trio, FUZZ32 trio, FUZZ33 trio,
HAKIOSORIG1 pair (HAKIOSORIG1 build lane still running; its clone scratch
tmp/phase-hakiosorig1/ excluded, no git ops on it).
Hard exclusions present but not staged: config/a71.env (present, not
tracked), acpi/ASSERTSCAN-AUDIT.md (modified), scripts/test-winpe-image.py
(modified), scripts/fd-build-windows9.sh (clean at STEP0, actual);
always excluded out/**, tmp/** (incl runner reports + hakios clone
scratch), logs/**, vendor/**, Downloads, gitignored acpi/*.aml.
Modified-not-staged outside universe (not in diff, NOTE): scripts/suite-report.py,
scripts/run-host-tests.py (SUITEFIX2 pattern-fix edits pending their own push).
LIVE sha256 pins COMPUTED at STEP0 (quoted actuals), committed pins asserted
== HEAD+COMMIT blobs:
 scripts/check-acpi.py LIVE=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000 PIN=same
 scripts/make-production-image.py LIVE=24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7 PIN=same
 scripts/suite-report.py LIVE=aef92f901e38aa5fbe0eae3055f82b88ce87921de2a1ea42e7446b6a346a70c9 PIN=81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f (pre-existing modified, excluded)
 scripts/run-host-tests.py LIVE=728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e PIN=e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538 (pre-existing modified, excluded)
 scripts/stage-drivers.py LIVE=55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd PIN=same
 scripts/pack-bootimg.py LIVE=a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91 PIN=same
LIVE mismatch for suite-report/run-host-tests is pre-existing at STEP0 (not a
post-STEP0 edit): NOTE only, per PUSH353 rule. LIVE poll0==poll4 for all 6.
Remote ls-remote==HEAD (retried <=3).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
ZERO-candidate STOP-NO-WORK case does not apply (actual=15); HEAD token above is parent.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "700baa6722586e3374a7fa8e36e44802c37a5183"
PARENT = "b1e9d955ff2956c4f9467a63e151beedf2a2a577"
SUBJECT = "work: push353, fuzz27, fuzz28, fuzz29, fuzz30, suitefix2-audit"
WHITELIST = ["PUSH353-AUDIT.md","scripts/test-push353.py","FUZZ27-AUDIT.md","FUZZFIX27-AUDIT.md","scripts/test-fuzzfix27.py","FUZZ28-AUDIT.md","FUZZFIX28-AUDIT.md","scripts/test-fuzzfix28.py","FUZZ29-AUDIT.md","FUZZFIX29-AUDIT.md","scripts/test-fuzzfix29.py","FUZZ30-AUDIT.md","FUZZFIX30-AUDIT.md","scripts/test-fuzzfix30.py","SUITEFIX2-AUDIT.md"]
PINS = {
 "scripts/check-acpi.py": "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000",
 "scripts/make-production-image.py": "24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7",
 "scripts/suite-report.py": "81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f",
 "scripts/run-host-tests.py": "e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538",
 "scripts/stage-drivers.py": "55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd",
 "scripts/pack-bootimg.py": "a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91",
}
LIVE_STEP0 = {
 "scripts/check-acpi.py": "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000",
 "scripts/make-production-image.py": "24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7",
 "scripts/suite-report.py": "aef92f901e38aa5fbe0eae3055f82b88ce87921de2a1ea42e7446b6a346a70c9",
 "scripts/run-host-tests.py": "728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e",
 "scripts/stage-drivers.py": "55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd",
 "scripts/pack-bootimg.py": "a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91",
}
CLEAN_STEP0 = ["scripts/check-acpi.py","scripts/make-production-image.py","scripts/test-suitefix2.py"]
ABSENT_STEP0 = ["FUZZ31-AUDIT.md","FUZZFIX31-AUDIT.md","scripts/test-fuzzfix31.py","FUZZ32-AUDIT.md","FUZZFIX32-AUDIT.md","scripts/test-fuzzfix32.py","FUZZ33-AUDIT.md","FUZZFIX33-AUDIT.md","scripts/test-fuzzfix33.py","HAKIOSORIG1-AUDIT.md","scripts/test-hakiosorig1.py"]
INFLIGHT = []
MODIFIED_NOT_STAGED_STEP0 = ["scripts/suite-report.py","scripts/run-host-tests.py"]
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | set(CLEAN_STEP0) | set(ABSENT_STEP0) | set(INFLIGHT) | set(MODIFIED_NOT_STAGED_STEP0) | {"acpi/ASSERTSCAN-AUDIT.md","scripts/fd-build-windows9.sh","scripts/test-winpe-image.py"}
EXCLUDED_DIFF_PREFIXES = ("vendor/", "out/", "tmp/", "logs/")
fails = []
def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
    if not ok: fails.append(name)
def git(*args, timeout=60, binary=False):
    r = subprocess.run(["git","-C",str(ROOT),*args], capture_output=True, timeout=timeout)
    return r.returncode, (r.stdout if binary else r.stdout.decode("utf-8","replace")), r.stderr.decode("utf-8","replace")
def seed_path_from(argv):
    for i,a in enumerate(argv):
        seed=None
        if a.startswith("--seed="): seed=a.split("=",1)[1]
        elif a=="--seed":
            nxt=argv[i+1] if i+1<len(argv) else ""
            seed=nxt if nxt and not nxt.startswith("--") else "config/a71.env"
        if seed is not None: return "config/a71.env" if seed in ("","config") else seed
    return None
def is_excluded_tree(p): return p in EXCLUDED_TREE_EXACT or p.startswith(EXCLUDED_TREE_PREFIXES)
def is_excluded_diff(p): return p in EXCLUDED_DIFF_EXACT or p.startswith(EXCLUDED_DIFF_PREFIXES) or "ASSERTSCAN" in p.upper()
def blob_sha(rp):
    rc,blob,_=git("show",rp,binary=True); return hashlib.sha256(blob).hexdigest() if rc==0 else ""
def main():
    seed=seed_path_from(sys.argv[1:])
    head=git("rev-parse","HEAD")[1].strip()
    check("commit-exists", git("cat-file","-e",COMMIT+"^{commit}")[0]==0, COMMIT)
    check("commit-parent", git("rev-parse",COMMIT+"^")[1].strip()==PARENT, PARENT[:12])
    check("commit-subject", git("log","-1","--format=%s",COMMIT)[1].strip()==SUBJECT, SUBJECT)
    check("commit-ancestor-of-HEAD", git("merge-base","--is-ancestor",COMMIT,head)[0]==0, head[:12])
    for path,want in PINS.items():
        for rev in ("HEAD",COMMIT):
            sha=blob_sha(f"{rev}:{path}"); check(f"{path}-sha-{rev}", sha==want, sha)
        livep=ROOT/path; live=hashlib.sha256(livep.read_bytes()).hexdigest() if livep.exists() else ""
        print(f"NOTE {path} LIVE={live} LIVE_STEP0={LIVE_STEP0[path]} pin={want}")
        check(f"{path}-live-note", True, live[:12])
    commit_tree=set(git("ls-tree","-r","--name-only",COMMIT)[1].splitlines())
    head_tree=set(git("ls-tree","-r","--name-only",head)[1].splitlines())
    for label,tree in (("commit-tree",commit_tree),("head-tree",head_tree)):
        missing=[p for p in WHITELIST if p not in tree]
        check(f"whitelist-in-{label}", not missing, f"{len(WHITELIST)-len(missing)}/{len(WHITELIST)}"+(f" missing={missing}" if missing else ""))
    shown=set(git("show","--name-only","--format=",COMMIT)[1].splitlines())
    check("show-eq-whitelist", shown==set(WHITELIST), f"{len(shown)} files")
    diff=set(git("diff","--name-only",PARENT,COMMIT)[1].splitlines())
    check("diff-eq-whitelist", diff==set(WHITELIST), f"{len(diff)} files"+(f" extra={sorted(diff-set(WHITELIST))} missing={sorted(set(WHITELIST)-diff)}" if diff!=set(WHITELIST) else ""))
    for p in CLEAN_STEP0+MODIFIED_NOT_STAGED_STEP0: check(f"step0-not-in-diff:{p}", p not in diff, "")
    for p in ABSENT_STEP0+INFLIGHT: check(f"absent/inflight-not-in-diff:{p}", p not in diff, "")
    tree=commit_tree
    if seed: tree=tree|{seed}; print(f"SEED {seed} injected")
    bad=sorted(p for p in tree if is_excluded_tree(p)); check("excluded-absent-tree", not bad, f"bad={bad}" if bad else "")
    bad=sorted(p for p in diff if is_excluded_diff(p)); check("excluded-absent-diff", not bad, f"bad={bad}" if bad else "")
    oversize=[]; total=0
    for p in sorted(diff):
        rc,sz,_=git("cat-file","-s",f"{COMMIT}:{p}"); size=int((sz or "0").strip() or 0) if rc==0 else 0; total+=size
        if rc!=0 or size>1024*1024: oversize.append(p)
    check("commit-blobs-le-1mib", not oversize, f"total={total}B oversize={oversize}" if oversize else f"total={total}B")
    check("commit-blobs-total-120023B", total==120023, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
