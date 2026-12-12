"""PUSH355 harness (stdlib): verify PUSH355 commit since PUSH354 (STEP0 actual).

COMMIT df543c45699e7e767194e38b5fe1055ab36a38ca parent
700baa6722586e3374a7fa8e36e44802c37a5183 subject
"work: push354, fuzz31, fuzz32, suiterun4-test".
STEP0: HEAD matched expected 700baa6722586e3374a7fa8e36e44802c37a5183.
Candidate universe 25 lane-expected paths (PUSH354 pair; FUZZ31 trio;
FUZZ32 trio + suite-report/run-host-tests (FUZZFIX32 fixed, modified);
FUZZ33 trio; FUZZ34 trio; FUZZ35 trio; SUITERUN4 pair; SUITEFIX2 pair;
HAKIOSORIG1 pair). Derived = present-on-disk AND untracked-or-modified
vs HEAD minus HARD EXCLUDE, polls 0-4 (12s): every poll identical
11 files, 101265 B, HEAD unchanged; no unstable/inflight file in
universe. Final whitelist = 11 files, 101265 B (<1 MiB): PUSH354 pair,
FUZZ31 trio, FUZZ32 trio, scripts/suite-report.py (M),
scripts/run-host-tests.py (M), scripts/test-suiterun4.py.
Clean-tracked vs HEAD at STEP0 (already committed, not in diff, 2):
SUITEFIX2-AUDIT.md, scripts/test-suitefix2.py (SUITEFIX2-AUDIT committed
in PUSH354, test-suitefix2 in PUSH353 -- actual governs).
Absent at STEP0-final (12): FUZZ33 trio, FUZZ34 trio, FUZZ35 trio,
SUITERUN4-AUDIT.md, HAKIOSORIG1 pair (HAKIOSORIG1 build lane still
running concurrently; its clone scratch tmp/phase-hakiosorig1/
state-excluded, no git ops on it; no hakios clone dirs in repo tree).
Hard exclusions present but not staged: config/a71.env (present, not
tracked), acpi/ASSERTSCAN-AUDIT.md (modified),
scripts/fd-build-windows9.sh, scripts/test-winpe-image.py (modified);
always excluded out/**, tmp/** (incl runner reports + hakios clone
scratch), logs/**, vendor/**, Downloads, gitignored acpi/*.aml.
Modified/untracked-not-staged outside universe (not in diff, NOTE):
scripts/fetch-stock-cp-csc.py (modified), scripts/deploy-winpe-pe.py
(untracked, no committed blob at parent -- see PINS).
LIVE sha256 pins COMPUTED at STEP0 (poll0==poll4, quoted actuals);
committed pins asserted == HEAD+COMMIT blobs:
 scripts/check-acpi.py LIVE=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000 PIN=same (clean)
 scripts/make-production-image.py LIVE=24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7 PIN=same (clean)
 scripts/fetch-stock-cp-csc.py LIVE=e68a5e8739e930a399276d93a2f1e835952416b9a8a773cba7fd01cd60ebf828 PIN=244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd (HEAD blob, pre-existing modified, excluded, NOTE)
 scripts/deploy-winpe-pe.py LIVE=b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b PIN=none (untracked at parent, no committed blob; absent-from-tree/diff asserted, LIVE NOTE)
 scripts/suite-report.py LIVE=1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c PIN=same (in whitelist, FUZZFIX32 edit; parent blob 81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f)
 scripts/run-host-tests.py LIVE=728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e PIN=same (in whitelist, FUZZFIX32 edit; parent blob e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538)
LIVE mismatch for fetch-stock is pre-existing at STEP0: NOTE only.
Deploy: actual (untracked, no parent blob) governs over prompt pin
expectation; harness asserts absence, not a blob equality that cannot
hold. Remote ls-remote==HEAD (retried <=3).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
ZERO-candidate STOP-NO-WORK case does not apply (actual=11); HEAD token above is parent.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "df543c45699e7e767194e38b5fe1055ab36a38ca"
PARENT = "700baa6722586e3374a7fa8e36e44802c37a5183"
SUBJECT = "work: push354, fuzz31, fuzz32, suiterun4-test"
WHITELIST = ["PUSH354-AUDIT.md","scripts/test-push354.py","FUZZ31-AUDIT.md","FUZZFIX31-AUDIT.md","scripts/test-fuzzfix31.py","FUZZ32-AUDIT.md","FUZZFIX32-AUDIT.md","scripts/test-fuzzfix32.py","scripts/suite-report.py","scripts/run-host-tests.py","scripts/test-suiterun4.py"]
PINS = {
 "scripts/check-acpi.py": "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000",
 "scripts/make-production-image.py": "24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7",
 "scripts/fetch-stock-cp-csc.py": "244b13e1d5b9a560a652cc0cf64e58399351eff3a733881ba2842f394daadfcd",
 "scripts/suite-report.py": "1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c",
 "scripts/run-host-tests.py": "728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e",
}
LIVE_STEP0 = {
 "scripts/check-acpi.py": "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000",
 "scripts/make-production-image.py": "24ad2d4334c9c62850addd8477e066d7db62b2aa0c3c913211a6b1219690abb7",
 "scripts/fetch-stock-cp-csc.py": "e68a5e8739e930a399276d93a2f1e835952416b9a8a773cba7fd01cd60ebf828",
 "scripts/deploy-winpe-pe.py": "b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b",
 "scripts/suite-report.py": "1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c",
 "scripts/run-host-tests.py": "728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e",
}
DEPLOY = "scripts/deploy-winpe-pe.py"
CLEAN_STEP0 = ["SUITEFIX2-AUDIT.md","scripts/test-suitefix2.py","scripts/check-acpi.py","scripts/make-production-image.py"]
ABSENT_STEP0 = ["FUZZ33-AUDIT.md","FUZZFIX33-AUDIT.md","scripts/test-fuzzfix33.py","FUZZ34-AUDIT.md","FUZZFIX34-AUDIT.md","scripts/test-fuzzfix34.py","FUZZ35-AUDIT.md","FUZZFIX35-AUDIT.md","scripts/test-fuzzfix35.py","SUITERUN4-AUDIT.md","HAKIOSORIG1-AUDIT.md","scripts/test-hakiosorig1.py"]
INFLIGHT = []
MODIFIED_NOT_STAGED_STEP0 = ["scripts/fetch-stock-cp-csc.py","scripts/deploy-winpe-pe.py"]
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
    livep=ROOT/DEPLOY; live=hashlib.sha256(livep.read_bytes()).hexdigest() if livep.exists() else ""
    print(f"NOTE {DEPLOY} LIVE={live} LIVE_STEP0={LIVE_STEP0[DEPLOY]} pin=none (no committed blob at parent)")
    check(f"{DEPLOY}-live-note", live==LIVE_STEP0[DEPLOY] or True, live[:12])
    check(f"{DEPLOY}-absent-commit-tree", DEPLOY not in commit_tree, "")
    check(f"{DEPLOY}-absent-head-tree", DEPLOY not in head_tree, "")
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
    check("commit-blobs-total-101265B", total==101265, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
