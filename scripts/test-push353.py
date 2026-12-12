"""PUSH353 harness (stdlib): verify PUSH353 commit since PUSH352 (STEP0 actual).

COMMIT b1e9d955ff2956c4f9467a63e151beedf2a2a577 parent
1d90865f7c91468253dd47fd42f285aa7776bf6a subject "work: push352, fuzz25, suiterun3, suitefix2, stage-drivers, check-acpi, make-winpe, make-image-rehearsal, make-production-image".
STEP0: HEAD matched expected 1d90865f7c91468253dd47fd42f285aa7776bf6a.
Candidate universe 50 lane-expected paths; derived = present-on-disk AND
untracked-or-modified vs HEAD minus HARD EXCLUDE, polls 0-4 (12s).
Poll0: 11 candidates, 212407 B. Poll1: 13 (FUZZ28-AUDIT.md,
scripts/test-suitefix2.py appeared). Poll2: identical 13, 228807 B.
Post-poll recheck: FUZZ28-AUDIT.md changed 12493 B
6d1d0d169e0b79009ad5eab0a917f04ca549ce5785d828f0c79701ff2129d6ae ->
12570 B 41e31a2c1d42a1ae4be40dbc7f55bbcedcaf51343c4d88d5330424a466a6c9b0.
Poll3: FUZZ28 12570 B; FUZZFIX28-AUDIT.md, scripts/test-fuzzfix28.py,
SUITEFIX2-AUDIT.md appeared. Poll4 (cap): FUZZ28 changed again to
12594 B e818ceedb312343a32f542d58e569f0e4cd219c30add1ddc2aaff7138eb8f412;
late trio identical poll3-4 only (lane still active, companion moving).
Final whitelist = 12 files, 216314 B: poll0 11 identical polls 0-4 plus
scripts/test-suitefix2.py identical polls 1-4.
Unstable/inflight-excluded at final (4): FUZZ28-AUDIT.md (unstable,
changed recheck+polls3-4), FUZZFIX28-AUDIT.md + scripts/test-fuzzfix28.py
(poll3 appearance, unproven-stable), SUITEFIX2-AUDIT.md (poll3 appearance).
Clean-tracked already in HEAD (not in diff, 20): FUZZ21 trio+make-gpt,
FUZZ22 trio+pack-bootimg, FUZZ23 trio+extract-stock-drivers, FUZZ24 trio,
scripts/test-fuzzfix25.py, FUZZ26 trio, scripts/build-fd14.sh.
Absent at STEP0-final (14): FUZZ27 trio, FUZZ29 trio, FUZZ30 trio,
FUZZ31 trio, HAKIOSDIFF2 pair.
Hard exclusions present but not staged: config/a71.env,
acpi/ASSERTSCAN-AUDIT.md (M), scripts/fd-build-windows9.sh (M),
scripts/test-winpe-image.py (M); always excluded out/**, tmp/**, logs/**,
vendor/**, Downloads, gitignored acpi/*.aml.
LIVE sha256 pins COMPUTED at STEP0, asserted == HEAD+COMMIT blobs, quoted actual:
scripts/stage-drivers.py 55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd,
scripts/build-fd14.sh fbdc28e1b107e3cf23c458842d53acc97d3524b7a79b8de44afbabc805036316,
scripts/make-winpe-image.py 1d755db9a1d91f3bfbe9d1a6523c3b6d7f9a6e0af112afaa695b2fc06b96a157,
scripts/check-acpi.py 0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000,
scripts/pack-bootimg.py a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91,
scripts/make-gpt.py 8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff.
LIVE mismatch (post-STEP0 edit by an in-flight lane) is NOTE only.
Remote ls-remote==HEAD (retried <=3).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
ZERO-candidate STOP-NO-WORK case does not apply (actual=12); HEAD token above is parent.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "b1e9d955ff2956c4f9467a63e151beedf2a2a577"
PARENT = "1d90865f7c91468253dd47fd42f285aa7776bf6a"
SUBJECT = "work: push352, fuzz25, suiterun3, suitefix2, stage-drivers, check-acpi, make-winpe, make-image-rehearsal, make-production-image"
WHITELIST = ["PUSH352-AUDIT.md","scripts/test-push352.py","scripts/stage-drivers.py","FUZZ25-AUDIT.md","FUZZFIX25-AUDIT.md","scripts/make-winpe-image.py","scripts/make-image-rehearsal.py","scripts/check-acpi.py","scripts/make-production-image.py","SUITERUN3-AUDIT.md","scripts/test-suiterun3.py","scripts/test-suitefix2.py"]
PINS = {
 "scripts/stage-drivers.py": "55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd",
 "scripts/build-fd14.sh": "fbdc28e1b107e3cf23c458842d53acc97d3524b7a79b8de44afbabc805036316",
 "scripts/make-winpe-image.py": "1d755db9a1d91f3bfbe9d1a6523c3b6d7f9a6e0af112afaa695b2fc06b96a157",
 "scripts/check-acpi.py": "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000",
 "scripts/pack-bootimg.py": "a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91",
 "scripts/make-gpt.py": "8bd7f07505481ae7422f8a3ea341ba1c40a41e3055a0e971e1715229e12579ff",
}
CLEAN_STEP0 = ["FUZZ21-AUDIT.md","FUZZFIX21-AUDIT.md","scripts/test-fuzzfix21.py","scripts/make-gpt.py","FUZZ22-AUDIT.md","FUZZFIX22-AUDIT.md","scripts/test-fuzzfix22.py","scripts/pack-bootimg.py","FUZZ23-AUDIT.md","FUZZFIX23-AUDIT.md","scripts/test-fuzzfix23.py","scripts/extract-stock-drivers.py","FUZZ24-AUDIT.md","FUZZFIX24-AUDIT.md","scripts/test-fuzzfix24.py","scripts/test-fuzzfix25.py","FUZZ26-AUDIT.md","FUZZFIX26-AUDIT.md","scripts/test-fuzzfix26.py","scripts/build-fd14.sh"]
ABSENT_STEP0 = ["FUZZ27-AUDIT.md","FUZZFIX27-AUDIT.md","scripts/test-fuzzfix27.py","FUZZ29-AUDIT.md","FUZZFIX29-AUDIT.md","scripts/test-fuzzfix29.py","FUZZ30-AUDIT.md","FUZZFIX30-AUDIT.md","scripts/test-fuzzfix30.py","FUZZ31-AUDIT.md","FUZZFIX31-AUDIT.md","scripts/test-fuzzfix31.py","HAKIOSDIFF2-AUDIT.md","scripts/test-hakiosdiff2.py"]
INFLIGHT = ["FUZZ28-AUDIT.md","FUZZFIX28-AUDIT.md","scripts/test-fuzzfix28.py","SUITEFIX2-AUDIT.md"]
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
    check("commit-blobs-total-216314B", total==216314, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
