"""PUSH348 harness (stdlib): verify PUSH348 commit since PUSH347 (STEP0 actual).

COMMIT b1f256994c4e1958ab804ff083ebc0df3f71a582 parent
057b8a7f855c25544038060bf991cb730a594ecd subject "work: push347".
STEP0: HEAD matched expected 057b8a7f855c25544038060bf991cb730a594ecd.
Candidate universe 34 lane-expected paths; derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE = 5 files, 40130 B:
PUSH347-AUDIT.md, scripts/test-push347.py, FUZZ19-AUDIT.md,
FUZZFIX19-AUDIT.md, scripts/test-fuzzfix19.py.
Polls 1-5 (12s): polls1-2 stable 5 files; test-fdscript1.py appeared poll3,
FDSCRIPT1-AUDIT.md poll4, SUITERUN2-AUDIT.md poll5 (transient, cap 5 polls).
Freeze set = 5 files identical (size+sha256) all 5 polls, HEAD unchanged.
Post-freeze check: scripts/test-fdscript1.py changed 4826 B
59e5fd9802ae992af4ad36d969a3453e3ce1d7183282e4f6600149ae53cc5ef8 ->
4809 B b8f8899254f16322d946caa0268e3238e3b3b4d57829df9bc1bd2eefc036f569
after poll5, before commit: FDSCRIPT1 pair excluded as in-flight unstable
(staged briefly, verified mismatch vs LIVE freeze, unstaged, not committed).
SUITERUN2-AUDIT.md first seen poll5: excluded in-flight (no stability interval).
Clean-tracked already in HEAD (not in diff): FUZZ18-AUDIT.md,
FUZZFIX18-AUDIT.md, scripts/test-fuzzfix18.py, scripts/pit-parse.py,
scripts/capture-pit.sh, FUZZ21-AUDIT.md, FUZZFIX21-AUDIT.md,
scripts/test-fuzzfix21.py, scripts/make-gpt.py, FUZZ22-AUDIT.md,
FUZZFIX22-AUDIT.md, scripts/test-fuzzfix22.py, scripts/pack-bootimg.py,
scripts/test-suiterun2.py.
Absent at STEP0-final, excluded per file: FUZZ20-AUDIT.md,
FUZZFIX20-AUDIT.md, scripts/test-fuzzfix20.py, FUZZ23-AUDIT.md,
FUZZFIX23-AUDIT.md, scripts/test-fuzzfix23.py, FUZZ24-AUDIT.md,
FUZZFIX24-AUDIT.md, scripts/test-fuzzfix24.py, FUZZ25-AUDIT.md,
FUZZFIX25-AUDIT.md, scripts/test-fuzzfix25.py.
Hard exclusions present but not staged: config/a71.env,
acpi/ASSERTSCAN-AUDIT.md (M), scripts/fd-build-windows9.sh (M),
scripts/test-winpe-image.py (M); always excluded out/**, tmp/**, logs/**,
vendor/**, Downloads, gitignored acpi/*.aml.
LIVE sha256 pins COMPUTED at STEP0 (freeze polls), asserted == HEAD+COMMIT
blobs, quoted actual:
scripts/pit-parse.py b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930,
scripts/pack-bootimg.py a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91,
scripts/make-gpt.py 8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff,
scripts/capture-pit.sh 9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376,
scripts/check-acpi.py 24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433,
scripts/run-host-tests.py e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538.
The first four were clean vs HEAD at STEP0 (already committed by PUSH347
with exactly these hashes, unchanged pins, still asserted == committed
blobs); check-acpi + run-host-tests also clean. LIVE mismatch (post-STEP0
edit by an in-flight lane) is NOTE only, per PUSH347 rule.
Remote ls-remote==HEAD (retried <=3).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "b1f256994c4e1958ab804ff083ebc0df3f71a582"
PARENT = "057b8a7f855c25544038060bf991cb730a594ecd"
SUBJECT = "work: push347"
WHITELIST = ["PUSH347-AUDIT.md","scripts/test-push347.py","FUZZ19-AUDIT.md","FUZZFIX19-AUDIT.md","scripts/test-fuzzfix19.py"]
PINS = {
 "scripts/pit-parse.py": "b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930",
 "scripts/pack-bootimg.py": "a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91",
 "scripts/make-gpt.py": "8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff",
 "scripts/capture-pit.sh": "9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376",
 "scripts/check-acpi.py": "24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433",
 "scripts/run-host-tests.py": "e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538",
}
CLEAN_STEP0 = ["FUZZ18-AUDIT.md","FUZZFIX18-AUDIT.md","scripts/test-fuzzfix18.py","scripts/pit-parse.py","scripts/capture-pit.sh","FUZZ21-AUDIT.md","FUZZFIX21-AUDIT.md","scripts/test-fuzzfix21.py","scripts/make-gpt.py","FUZZ22-AUDIT.md","FUZZFIX22-AUDIT.md","scripts/test-fuzzfix22.py","scripts/pack-bootimg.py","scripts/test-suiterun2.py"]
ABSENT_STEP0 = ["FUZZ20-AUDIT.md","FUZZFIX20-AUDIT.md","scripts/test-fuzzfix20.py","FUZZ23-AUDIT.md","FUZZFIX23-AUDIT.md","scripts/test-fuzzfix23.py","FUZZ24-AUDIT.md","FUZZFIX24-AUDIT.md","scripts/test-fuzzfix24.py","FUZZ25-AUDIT.md","FUZZFIX25-AUDIT.md","scripts/test-fuzzfix25.py"]
INFLIGHT = ["FDSCRIPT1-AUDIT.md","scripts/test-fdscript1.py","SUITERUN2-AUDIT.md"]
EXCLUDED_TREE_EXACT = {"config/a71.env"}
EXCLUDED_TREE_PREFIXES = ("vendor/", "out/", "tmp/")
EXCLUDED_DIFF_EXACT = EXCLUDED_TREE_EXACT | set(CLEAN_STEP0) | set(ABSENT_STEP0) | set(INFLIGHT) | {"acpi/ASSERTSCAN-AUDIT.md","scripts/fd-build-windows9.sh","scripts/test-winpe-image.py"}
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
        print(f"NOTE {path} LIVE={live} pin={want}")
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
    for p in CLEAN_STEP0: check(f"clean-step0-not-in-diff:{p}", p not in diff, "")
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
    check("commit-blobs-total-40130B", total==40130, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
