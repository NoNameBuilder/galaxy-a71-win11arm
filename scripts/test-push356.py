"""PUSH356 harness (stdlib): verify PUSH356 commit since PUSH355 (STEP0 actual).

COMMIT 34c8b0550ab993d14b27fee38086dc7a3a964b11 parent
df543c45699e7e767194e38b5fe1055ab36a38ca subject
"work: push355, fuzz34, fuzz35, fuzz36, hakiosorig1, deploy-winpe-pe, push-winpe-contents".
STEP0: HEAD matched expected df543c45699e7e767194e38b5fe1055ab36a38ca.
Candidate universe 32 lane-expected paths (PUSH355 pair; FUZZ30 trio;
deploy-winpe-pe; FUZZ31 trio; push-winpe-contents; FUZZ32 trio +
suite-report; FUZZ33 trio; FUZZ34 trio; FUZZ35 trio; FUZZ36 trio;
FUZZ37 trio; SUITERUN4-AUDIT; HAKIOSORIG1 pair). Derived = present-on-disk
AND untracked-or-modified vs HEAD minus HARD EXCLUDE, polls 0-4 (12s):
poll0 13 files/114740B, poll1 +HAKIOSORIG1-AUDIT 14/124425B,
polls2-4 identical 15 files/127011B, HEAD unchanged; transient arrivals
(HAKIOSORIG1 pair) stable polls2-4. Final whitelist = 15 files, 127011B
(<1MiB): PUSH355 pair, FUZZ34 trio, FUZZ35 trio, FUZZ36 trio,
HAKIOSORIG1 pair, scripts/deploy-winpe-pe.py, scripts/push-winpe-contents.py.
Clean-tracked vs HEAD at STEP0 (already committed, not in diff, 10):
FUZZ30 trio, FUZZ31 trio, FUZZ32 trio, scripts/suite-report.py.
Absent at STEP0-final poll4 (7): FUZZ33 trio, FUZZ37 trio,
SUITERUN4-AUDIT.md. Post-STEP0 (pre-commit recheck): FUZZ37 trio landed
and scripts/run-host-tests.py LIVE changed 120e4023...->32b7149c...;
in-flight at freeze, excluded unstable, not in diff (still absent/not
poll-stable within STEP0).
Hard exclusions present but not staged: config/a71.env (present, not
tracked), acpi/ASSERTSCAN-AUDIT.md (modified),
scripts/fd-build-windows9.sh, scripts/test-winpe-image.py (modified);
always excluded out/**, tmp/** (incl hakios clone scratch
tmp/phase-hakiosorig1/, present at lane start, absent at poll4-end --
its lane cleaned it, no git ops on it), logs/**, vendor/**, Downloads,
gitignored acpi/*.aml.
Modified-not-staged outside whitelist (pin/other, NOTE): 
scripts/run-host-tests.py, scripts/validate-photo-intake.py,
scripts/rehearse-flash.py (FUZZ35/36/37-lane edits, pin files),
scripts/wim-stage.py (FUZZ34-lane edit, outside universe/pins).
LIVE sha256 pins COMPUTED at STEP0 polls0-4 (quoted actuals); committed
pins asserted == HEAD+COMMIT blobs:
 scripts/deploy-winpe-pe.py LIVE=b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b PIN=same (in whitelist; no parent blob, untracked at parent)
 scripts/push-winpe-contents.py LIVE=0a1a38acd711c1026efe29be7c0b598af44e97217c8701871b3a8b9b6a83b9b8 PIN=same (in whitelist; parent blob b3de2539b38b3cedf7144b77d2742c24c320f9b9cf35ded8de379d3427f055ca)
 scripts/suite-report.py LIVE=1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c PIN=same (clean-tracked, not in diff)
 scripts/run-host-tests.py LIVE_STEP0=120e40236cbefb0f741f2c3a5f1750e3fb6c8d884f8eb9147c10f988ec61626e PIN=728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e (HEAD blob; pre-existing modified, FUZZ37 in-flight, excluded NOTE; post-STEP0 LIVE=32b7149c52f9a0093f170ed5e71c401e88c58cff9b68d8ca31ce24b9728569fc)
 scripts/validate-photo-intake.py LIVE=5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb PIN=32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f (HEAD blob; modified, FUZZ36-lane edit, outside whitelist NOTE)
 scripts/rehearse-flash.py LIVE=0b030ad4126a40421351c545388e6deb3919692051780372c7ff726958de6999 PIN=52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d (HEAD blob; modified, FUZZ35-lane edit, outside whitelist NOTE)
LIVE mismatches for run-host/validate/rehearse are pre-existing at STEP0
(modified vs HEAD, outside whitelist): NOTE only, committed pin asserted.
Actual governs over prompt pin expectation for those 3; harness asserts
committed==pin + absence from diff, quotes LIVE/LIVE_STEP0.
Remote ls-remote==HEAD (retried <=3).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
ZERO-candidate STOP-NO-WORK case does not apply (actual=15); HEAD token above is parent.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "34c8b0550ab993d14b27fee38086dc7a3a964b11"
PARENT = "df543c45699e7e767194e38b5fe1055ab36a38ca"
SUBJECT = "work: push355, fuzz34, fuzz35, fuzz36, hakiosorig1, deploy-winpe-pe, push-winpe-contents"
WHITELIST = ["FUZZ34-AUDIT.md","FUZZ35-AUDIT.md","FUZZ36-AUDIT.md","FUZZFIX34-AUDIT.md","FUZZFIX35-AUDIT.md","FUZZFIX36-AUDIT.md","HAKIOSORIG1-AUDIT.md","PUSH355-AUDIT.md","scripts/deploy-winpe-pe.py","scripts/push-winpe-contents.py","scripts/test-fuzzfix34.py","scripts/test-fuzzfix35.py","scripts/test-fuzzfix36.py","scripts/test-hakiosorig1.py","scripts/test-push355.py"]
PINS = {
 "scripts/deploy-winpe-pe.py": "b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b",
 "scripts/push-winpe-contents.py": "0a1a38acd711c1026efe29be7c0b598af44e97217c8701871b3a8b9b6a83b9b8",
 "scripts/suite-report.py": "1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c",
 "scripts/run-host-tests.py": "728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e",
 "scripts/validate-photo-intake.py": "32baaef4d5d02cbb5aadf65780f9d51f404b6241d9ca471456f506c9f150fe0f",
 "scripts/rehearse-flash.py": "52a994d9343713030477e2a221f1fcaa620c4e7ec549419df392f3bef0d48e3d",
}
LIVE_STEP0 = {
 "scripts/deploy-winpe-pe.py": "b7f676dfbbcf8ed57da80f22c042e042a381b60f3b72e3236049f59c0363be7b",
 "scripts/push-winpe-contents.py": "0a1a38acd711c1026efe29be7c0b598af44e97217c8701871b3a8b9b6a83b9b8",
 "scripts/suite-report.py": "1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c",
 "scripts/run-host-tests.py": "120e40236cbefb0f741f2c3a5f1750e3fb6c8d884f8eb9147c10f988ec61626e",
 "scripts/validate-photo-intake.py": "5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb",
 "scripts/rehearse-flash.py": "0b030ad4126a40421351c545388e6deb3919692051780372c7ff726958de6999",
}
CLEAN_STEP0 = ["FUZZ30-AUDIT.md","FUZZFIX30-AUDIT.md","scripts/test-fuzzfix30.py","FUZZ31-AUDIT.md","FUZZFIX31-AUDIT.md","scripts/test-fuzzfix31.py","FUZZ32-AUDIT.md","FUZZFIX32-AUDIT.md","scripts/test-fuzzfix32.py","scripts/suite-report.py"]
ABSENT_STEP0 = ["FUZZ33-AUDIT.md","FUZZFIX33-AUDIT.md","scripts/test-fuzzfix33.py","FUZZ37-AUDIT.md","FUZZFIX37-AUDIT.md","scripts/test-fuzzfix37.py","SUITERUN4-AUDIT.md"]
INFLIGHT = ["FUZZ37-AUDIT.md","FUZZFIX37-AUDIT.md","scripts/test-fuzzfix37.py"]
MODIFIED_NOT_STAGED_STEP0 = ["scripts/run-host-tests.py","scripts/validate-photo-intake.py","scripts/rehearse-flash.py","scripts/wim-stage.py"]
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
    check("commit-blobs-total-127011B", total==127011, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
