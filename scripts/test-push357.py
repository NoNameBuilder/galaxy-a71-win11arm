"""PUSH357 harness (stdlib): verify PUSH357 commit since PUSH356 (STEP0 actual).

COMMIT af4f5234a7ab9b39a766a535caa83e3b3d60900e parent
34c8b0550ab993d14b27fee38086dc7a3a964b11 subject
"work: push356, hakiosprep1, fuzz33, fuzz37, fuzz38, fuzz40partial, suiterun4".
STEP0: HEAD matched expected 34c8b0550ab993d14b27fee38086dc7a3a964b11.
Candidate universe 47 lane-expected paths (PUSH356 pair; HAKIOSORIG1 pair;
HAKIOSPREP1 pair; scripts/flash-a71-boot.sh; TEST-GUIDE.md; FUZZ33 trio +
scripts/rehearse-winpe-deploy.py; FUZZ34 trio; scripts/wim-stage.py;
FUZZ35 trio; scripts/rehearse-flash.py; FUZZ36 trio +
scripts/validate-photo-intake.py; FUZZ37 trio; scripts/run-host-tests.py;
FUZZ38 trio; scripts/flash-plan.py; FUZZ39 trio; FUZZ40 trio; FUZZ41 trio;
FUZZ42 trio; SUITERUN4-AUDIT.md; SUITETRIAGE3 pair). Derived = present-on-disk
AND untracked-or-modified vs HEAD minus HARD EXCLUDE, polls 0-4 (12s):
poll0 23 files/210109B, poll1 +FUZZFIX38-AUDIT.md landed 24/214540B,
polls1-3 identical 24/214540B, poll4 24/214669B (FUZZFIX40-AUDIT.md changed
5110B 57408c696766609623cf93457e64becff3ff33c698c8fd87409a8b46e37df26a ->
5239B 7bf2cec55253b1d9f8927563cf7b62cf3b72c9c062bcac0fad907fa442bed21c),
HEAD unchanged throughout; transient FUZZFIX38-AUDIT.md landed poll1 and
stable polls1-4. FUZZFIX40-AUDIT.md unstable within STEP0 (changed poll3->4),
excluded per-file as in-flight: freeze still 5239B same hash, but not
poll-stable within STEP0, not staged. Final whitelist = 23 files, 209430B
(<1MiB): PUSH356 pair, HAKIOSPREP1 pair, FUZZ33 trio, FUZZ37 trio,
FUZZ38 trio, FUZZ40 pair (FUZZ40-AUDIT.md + scripts/test-fuzzfix40.py),
SUITERUN4-AUDIT.md, scripts/flash-a71-boot.sh, scripts/flash-plan.py,
scripts/rehearse-flash.py, scripts/rehearse-winpe-deploy.py,
scripts/run-host-tests.py, scripts/validate-photo-intake.py,
scripts/wim-stage.py. Pre-commit freeze recheck == polls for all 23;
staged blobs == LIVE freeze for all 23.
Clean-tracked vs HEAD at STEP0 (already committed, not in diff, 12):
HAKIOSORIG1 pair (landed PUSH356, verified clean), TEST-GUIDE.md,
FUZZ34 trio, FUZZ35 trio, FUZZ36 trio.
Absent at STEP0-final poll4 (11): FUZZ39 trio, FUZZ41 trio, FUZZ42 trio,
SUITETRIAGE3 pair (lanes still running concurrently, not disturbed).
Unstable excluded (1): FUZZFIX40-AUDIT.md (above).
Hard exclusions present but not staged: config/a71.env (present 202B,
ignored/not tracked), acpi/ASSERTSCAN-AUDIT.md (modified 18361B),
scripts/fd-build-windows9.sh (modified), scripts/test-winpe-image.py
(modified); always excluded out/**, tmp/**, logs/**, vendor/**, Downloads,
gitignored acpi/*.aml. Hakios clone dirs: none top-level, none in tmp/
at STEP0/freeze (state-excluded, no git ops on any by this lane).
LIVE sha256 pins COMPUTED at STEP0 polls0-4 (quoted actuals, stable all
polls); committed pins asserted == HEAD+COMMIT blobs:
 scripts/flash-a71-boot.sh LIVE=bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637 PIN=same (in whitelist)
 scripts/rehearse-winpe-deploy.py LIVE=e593f2d6e1f0800472f023a36535d2a857983a436b724cfe92516375b02edcc0 PIN=same (in whitelist)
 scripts/wim-stage.py LIVE=01e0453b0748a692297ca13058d680ced207ad174d35a55e538645d5058c0dc9 PIN=same (in whitelist)
 scripts/validate-photo-intake.py LIVE=5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb PIN=same (in whitelist)
 scripts/run-host-tests.py LIVE=32b7149c52f9a0093f170ed5e71c401e88c58cff9b68d8ca31ce24b9728569fc PIN=same (in whitelist)
 scripts/fd-build-windows11.sh LIVE=ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8 PIN=same (clean-tracked, not in diff)
Remote ls-remote==HEAD (retried <=3).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
ZERO-candidate STOP-NO-WORK case does not apply (actual=23); HEAD token above is parent.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "af4f5234a7ab9b39a766a535caa83e3b3d60900e"
PARENT = "34c8b0550ab993d14b27fee38086dc7a3a964b11"
SUBJECT = "work: push356, hakiosprep1, fuzz33, fuzz37, fuzz38, fuzz40partial, suiterun4"
WHITELIST = ["FUZZ33-AUDIT.md","FUZZ37-AUDIT.md","FUZZ38-AUDIT.md","FUZZ40-AUDIT.md","FUZZFIX33-AUDIT.md","FUZZFIX37-AUDIT.md","FUZZFIX38-AUDIT.md","HAKIOSPREP1-AUDIT.md","PUSH356-AUDIT.md","SUITERUN4-AUDIT.md","scripts/flash-a71-boot.sh","scripts/flash-plan.py","scripts/rehearse-flash.py","scripts/rehearse-winpe-deploy.py","scripts/run-host-tests.py","scripts/test-fuzzfix33.py","scripts/test-fuzzfix37.py","scripts/test-fuzzfix38.py","scripts/test-fuzzfix40.py","scripts/test-hakiosprep1.py","scripts/test-push356.py","scripts/validate-photo-intake.py","scripts/wim-stage.py"]
PINS = {
 "scripts/flash-a71-boot.sh": "bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637",
 "scripts/rehearse-winpe-deploy.py": "e593f2d6e1f0800472f023a36535d2a857983a436b724cfe92516375b02edcc0",
 "scripts/wim-stage.py": "01e0453b0748a692297ca13058d680ced207ad174d35a55e538645d5058c0dc9",
 "scripts/validate-photo-intake.py": "5ed9f29eb5c14461825aceb9b23ef876bd80cbfa8bf95ecdf3b3398f4d9305bb",
 "scripts/run-host-tests.py": "32b7149c52f9a0093f170ed5e71c401e88c58cff9b68d8ca31ce24b9728569fc",
 "scripts/fd-build-windows11.sh": "ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8",
}
LIVE_STEP0 = dict(PINS)
CLEAN_STEP0 = ["HAKIOSORIG1-AUDIT.md","scripts/test-hakiosorig1.py","TEST-GUIDE.md","FUZZ34-AUDIT.md","FUZZFIX34-AUDIT.md","scripts/test-fuzzfix34.py","FUZZ35-AUDIT.md","FUZZFIX35-AUDIT.md","scripts/test-fuzzfix35.py","FUZZ36-AUDIT.md","FUZZFIX36-AUDIT.md","scripts/test-fuzzfix36.py"]
ABSENT_STEP0 = ["FUZZ39-AUDIT.md","FUZZFIX39-AUDIT.md","scripts/test-fuzzfix39.py","FUZZ41-AUDIT.md","FUZZFIX41-AUDIT.md","scripts/test-fuzzfix41.py","FUZZ42-AUDIT.md","FUZZFIX42-AUDIT.md","scripts/test-fuzzfix42.py","SUITETRIAGE3-AUDIT.md","scripts/test-suitetriage3.py"]
INFLIGHT = ["FUZZFIX40-AUDIT.md"]
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | set(CLEAN_STEP0) | set(ABSENT_STEP0) | set(INFLIGHT) | {"acpi/ASSERTSCAN-AUDIT.md","scripts/fd-build-windows9.sh","scripts/test-winpe-image.py","scripts/fd-build-windows11.sh"}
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
    for p in CLEAN_STEP0: check(f"step0-not-in-diff:{p}", p not in diff, "")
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
    check("commit-blobs-total-209430B", total==209430, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
