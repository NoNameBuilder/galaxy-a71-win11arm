"""PUSH346 harness (stdlib): verify PUSH346 commit since PUSH345 (STEP0 actual).

COMMIT 589ed45890aa36628f86e57cc0f198e3d877bd37 parent
42a1be348dd918aa4baf187feebc2277855f3bc9 subject "work: push345".
STEP0: HEAD matched expected 42a1be348dd918aa4baf187feebc2277855f3bc9.
Candidate universe 25 lane-expected paths; derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE = 2 files, 17748 B:
PUSH345-AUDIT.md (6281 B), scripts/test-push345.py (11467 B).
Polls 1-5 identical (2 files, 17748 B, same sizes/hashes, HEAD unchanged).
Clean-tracked already in HEAD (22, not in diff): FUZZFIX14-AUDIT.md,
FUZZ14-AUDIT.md, scripts/test-fuzzfix14.py, scripts/rehearse-production.py,
FUZZFIX16-AUDIT.md, FUZZ16-AUDIT.md, scripts/test-fuzzfix16.py,
scripts/suite-report.py, RUNNERSKIP1-AUDIT.md, scripts/test-runnerskip1.py,
scripts/run-host-tests.py, WEBHAKIOS7-AUDIT.md, scripts/test-webhakios7.py,
SUITEFIX1-AUDIT.md, scripts/test-suitefix1.py, scripts/test-muperfect.py,
scripts/test-chksum2.py, scripts/test-dwc3-hunt.py, scripts/test-hostguide.py,
scripts/test-uke-port2.py, scripts/test-guide12.py, scripts/test-suiterun2.py.
Absent expected: SUITERUN2-AUDIT.md.
In-flight unstable excluded (absent at STEP0-final): FUZZFIX17-AUDIT.md,
scripts/test-fuzzfix17.py, FUZZ17-AUDIT.md, FUZZFIX18-AUDIT.md,
scripts/test-fuzzfix18.py, FUZZ18-AUDIT.md, FUZZFIX19-AUDIT.md,
scripts/test-fuzzfix19.py, FUZZ19-AUDIT.md, FUZZFIX20-AUDIT.md,
scripts/test-fuzzfix20.py, FUZZ20-AUDIT.md, FUZZFIX21-AUDIT.md,
scripts/test-fuzzfix21.py, FUZZ21-AUDIT.md, FUZZFIX22-AUDIT.md,
scripts/test-fuzzfix22.py, FUZZ22-AUDIT.md.
Hard exclusions present but not staged: config/a71.env,
acpi/ASSERTSCAN-AUDIT.md (M), scripts/fd-build-windows9.sh (M),
scripts/test-winpe-image.py (M); always excluded out/**, tmp/**, logs/**,
vendor/**, Downloads, gitignored acpi/*.aml.
LIVE sha256 pins COMPUTED at STEP0 (polls 1-5 stable), asserted ==
HEAD+COMMIT blobs, quoted actual:
run-host-tests e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538,
suite-report 81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f,
rehearse-production 6d7a5be69734a5ed4b1f5193f8aa25651ca9c93644797239c21d666a1bc63f6f,
check-acpi 24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433,
make-production-image da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49,
flash-a71-boot 12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5.
Remote ls-remote==HEAD (retried <=3 on TLS flake).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "589ed45890aa36628f86e57cc0f198e3d877bd37"
PARENT = "42a1be348dd918aa4baf187feebc2277855f3bc9"
SUBJECT = "work: push345"
WHITELIST = ["PUSH345-AUDIT.md", "scripts/test-push345.py"]
PINS = {
 "scripts/run-host-tests.py": "e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538",
 "scripts/suite-report.py": "81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f",
 "scripts/rehearse-production.py": "6d7a5be69734a5ed4b1f5193f8aa25651ca9c93644797239c21d666a1bc63f6f",
 "scripts/check-acpi.py": "24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433",
 "scripts/make-production-image.py": "da27d31877dcfa6f8176043e6406a4232a326cea6f9ec12a3230f43dc551df49",
 "scripts/flash-a71-boot.sh": "12dcecb8f3e6b0d9deb1170167c913c7b658fa5cfc57a9668d0b3fbe565583a5",
}
CLEAN_STEP0 = ["FUZZFIX14-AUDIT.md","FUZZ14-AUDIT.md","scripts/test-fuzzfix14.py","scripts/rehearse-production.py","FUZZFIX16-AUDIT.md","FUZZ16-AUDIT.md","scripts/test-fuzzfix16.py","scripts/suite-report.py","RUNNERSKIP1-AUDIT.md","scripts/test-runnerskip1.py","scripts/run-host-tests.py","WEBHAKIOS7-AUDIT.md","scripts/test-webhakios7.py","SUITEFIX1-AUDIT.md","scripts/test-suitefix1.py","scripts/test-muperfect.py","scripts/test-chksum2.py","scripts/test-dwc3-hunt.py","scripts/test-hostguide.py","scripts/test-uke-port2.py","scripts/test-guide12.py","scripts/test-suiterun2.py"]
ABSENT_STEP0 = ["SUITERUN2-AUDIT.md"]
INFLIGHT = ["FUZZFIX17-AUDIT.md","scripts/test-fuzzfix17.py","FUZZ17-AUDIT.md","FUZZFIX18-AUDIT.md","scripts/test-fuzzfix18.py","FUZZ18-AUDIT.md","FUZZFIX19-AUDIT.md","scripts/test-fuzzfix19.py","FUZZ19-AUDIT.md","FUZZFIX20-AUDIT.md","scripts/test-fuzzfix20.py","FUZZ20-AUDIT.md","FUZZFIX21-AUDIT.md","scripts/test-fuzzfix21.py","FUZZ21-AUDIT.md","FUZZFIX22-AUDIT.md","scripts/test-fuzzfix22.py","FUZZ22-AUDIT.md"]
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
    check("commit-blobs-total-17748B", total==17748, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
