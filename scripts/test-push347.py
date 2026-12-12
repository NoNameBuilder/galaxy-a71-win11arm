"""PUSH347 harness (stdlib): verify PUSH347 commit since PUSH346 (STEP0 actual).

COMMIT 057b8a7f855c25544038060bf991cb730a594ecd parent
589ed45890aa36628f86e57cc0f198e3d877bd37 subject "work: push346".
STEP0: HEAD matched expected 589ed45890aa36628f86e57cc0f198e3d877bd37.
Candidate universe 27 lane-expected paths; derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE = 17 files, 137641 B:
PUSH346-AUDIT.md, scripts/test-push346.py, FUZZ17-AUDIT.md,
scripts/test-fuzzfix17.py, FUZZ18-AUDIT.md, FUZZFIX18-AUDIT.md,
scripts/test-fuzzfix18.py, scripts/pit-parse.py (M), scripts/capture-pit.sh (M),
FUZZ21-AUDIT.md, FUZZFIX21-AUDIT.md, scripts/test-fuzzfix21.py,
scripts/make-gpt.py (M), FUZZ22-AUDIT.md, FUZZFIX22-AUDIT.md,
scripts/test-fuzzfix22.py, scripts/pack-bootimg.py (M).
Polls 1-25 (12s): transient FUZZ17/18/21/22 appearing; 17-file freeze set
hash-stable polls 18-24, HEAD unchanged; FUZZ19-AUDIT.md appeared poll25
after freeze (in-flight, excluded below).
Clean-tracked already in HEAD (not in diff): scripts/check-acpi.py,
scripts/test-suiterun2.py.
In-flight/absent at STEP0-final, excluded per file: FUZZFIX17-AUDIT.md
absent (FUZZ17 audit: NONE-FOUND), FUZZ19-AUDIT.md (appeared after freeze),
FUZZFIX19-AUDIT.md absent, scripts/test-fuzzfix19.py absent,
FUZZ20-AUDIT.md absent, FUZZFIX20-AUDIT.md absent,
scripts/test-fuzzfix20.py absent, SUITERUN2-AUDIT.md absent.
Hard exclusions present but not staged: config/a71.env,
acpi/ASSERTSCAN-AUDIT.md (M), scripts/fd-build-windows9.sh (M),
scripts/test-winpe-image.py (M); always excluded out/**, tmp/**, logs/**,
vendor/**, Downloads, gitignored acpi/*.aml.
LIVE sha256 pins COMPUTED at STEP0 (freeze polls), asserted == HEAD+COMMIT
blobs, quoted actual:
pit-parse b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930,
check-acpi 24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433,
make-gpt 8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff,
pack-bootimg a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91,
capture-pit 9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376,
run-host-tests e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538.
check-acpi + run-host-tests were clean vs HEAD at STEP0 (unchanged pins,
still asserted == committed blobs). LIVE mismatch (post-STEP0 edit by an
in-flight lane) is NOTE only, per PUSH346 rule.
Remote ls-remote==HEAD (retried <=3).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "057b8a7f855c25544038060bf991cb730a594ecd"
PARENT = "589ed45890aa36628f86e57cc0f198e3d877bd37"
SUBJECT = "work: push346"
WHITELIST = ["PUSH346-AUDIT.md","scripts/test-push346.py","FUZZ17-AUDIT.md","scripts/test-fuzzfix17.py","FUZZ18-AUDIT.md","FUZZFIX18-AUDIT.md","scripts/test-fuzzfix18.py","scripts/pit-parse.py","scripts/capture-pit.sh","FUZZ21-AUDIT.md","FUZZFIX21-AUDIT.md","scripts/test-fuzzfix21.py","scripts/make-gpt.py","FUZZ22-AUDIT.md","FUZZFIX22-AUDIT.md","scripts/test-fuzzfix22.py","scripts/pack-bootimg.py"]
PINS = {
 "scripts/pit-parse.py": "b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930",
 "scripts/check-acpi.py": "24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433",
 "scripts/make-gpt.py": "8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff",
 "scripts/pack-bootimg.py": "a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91",
 "scripts/capture-pit.sh": "9a3c57d92fee12897b2ebc256ec9156daeaa15feac136cafae7f67f5eacae376",
 "scripts/run-host-tests.py": "e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538",
}
CLEAN_STEP0 = ["scripts/check-acpi.py","scripts/test-suiterun2.py"]
ABSENT_STEP0 = ["SUITERUN2-AUDIT.md"]
INFLIGHT = ["FUZZFIX17-AUDIT.md","FUZZ19-AUDIT.md","FUZZFIX19-AUDIT.md","scripts/test-fuzzfix19.py","FUZZ20-AUDIT.md","FUZZFIX20-AUDIT.md","scripts/test-fuzzfix20.py"]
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
    check("commit-blobs-total-137641B", total==137641, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
