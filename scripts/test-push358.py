"""PUSH358 harness (stdlib): verify PUSH358 commit since PUSH357 (STEP0 actual).

COMMIT bd7ff7bf99beb8ad2469cbfc7055519b130d7538 parent
af4f5234a7ab9b39a766a535caa83e3b3d60900e subject
"work: push357, fuzzfix40, fuzz43, gpu1, wifi1, bootseq1, bootchk1, fd17patch".
STEP0: HEAD matched expected af4f5234a7ab9b39a766a535caa83e3b3d60900e.
Candidate universe 37 lane-expected paths (PUSH357 pair; FUZZ39 trio;
FUZZ40 trio; scripts/capture-pit.sh; FUZZ41 trio; DISPLAY1 pair; FUZZ42
trio; SILICIUMBUG1 pair; FUZZ43 trio; scripts/flash-a71-boot.sh; GPU1 pair;
WIFI1 pair; BOOTSEQ1 pair; FD17HAKIOS1 pair; SUITETRIAGE3 pair; MEMMAP1
pair; BOOTCHK1 pair) + patches/fd17-*.patch glob. Derived = present-on-disk
AND untracked-or-modified vs HEAD minus HARD EXCLUDE.
Pre-restart STEP0 polls0-4 (12s): polls0-3 stable 6 files/52956B
(PUSH357 pair, FUZZFIX40-AUDIT.md, scripts/capture-pit.sh, BOOTSEQ1 pair),
poll4 7/58784B (scripts/flash-a71-boot.sh changed clean 5825B
bbbe0cf70ac81f0c4703cc1a3fdfab504ef2b991c7702adb0f937e2b8c7be637 -> modified
5828B bbe231ae20bae3d592ef619dd46d707cb6ba97e12b570c921f7acf7c889d53d3);
HEAD af4f5234 unchanged. Server restart during lane; post-restart
re-derive (step0c) polls0-4 (12s): polls0-2 identical 17 files/143505B,
poll3 19/172866B (+SILICIUMBUG1-AUDIT.md, MEMMAP1-AUDIT.md landed),
poll4 20/178085B (+scripts/test-silicbug1.py landed; MEMMAP1-AUDIT.md
changed 13009B 2e0bb41a1c7fffdf22af5da9870e5e43378c0a1a298b8eee507c1b2e25b19225
-> 12993B 295410b4b72553a02208ae84f4c9120090ea85d8b80f3844493309836b054012).
Final whitelist = 17 files stable polls0-4, 143505B (<1MiB): PUSH357 pair,
FUZZFIX40-AUDIT.md, FUZZ43 trio, GPU1 pair, WIFI1 pair, BOOTSEQ1 pair,
BOOTCHK1 pair, patches/fd17-board-acpi-packages.patch (FD17 lane exported,
395B), scripts/capture-pit.sh, scripts/flash-a71-boot.sh (modified by
FUZZFIX43 stat -L one-line fix). Freeze recheck == polls for all 17;
staged blobs == LIVE freeze for all 17. scripts/test-memmap1.py landed
post-poll4 (absent at poll4) — excluded in-flight.
Clean-tracked vs HEAD at re-derive poll4 (already committed, not in diff, 2):
FUZZ40-AUDIT.md, scripts/test-fuzzfix40.py.
Absent at poll4 (16): FUZZ39 trio, FUZZ41 trio, DISPLAY1 pair, FUZZ42 trio,
FD17HAKIOS1 pair, SUITETRIAGE3 pair, scripts/test-memmap1.py (lanes still
running concurrently, not disturbed).
Unstable/in-flight excluded (3): MEMMAP1-AUDIT.md (changed poll3->4),
SILICIUMBUG1-AUDIT.md (landed poll3, only polls3-4), scripts/test-silicbug1.py
(landed poll4); plus scripts/test-memmap1.py post-poll4.
Hard exclusions present but not staged: config/a71.env (present 202B,
ignored/not tracked), acpi/ASSERTSCAN-AUDIT.md (modified),
scripts/fd-build-windows9.sh (modified), scripts/test-winpe-image.py
(modified); always excluded out/**, tmp/** (incl tmp/phase-fd17hakios1 FD17
clone scratch, present, state-excluded, no git ops on it by this lane),
logs/**, vendor/**, Downloads, gitignored acpi/*.aml, hakios/** (none
top-level at STEP0/freeze).
LIVE sha256 pins COMPUTED at re-derive STEP0 polls0-4 (quoted actuals,
stable all polls); committed pins asserted == HEAD+COMMIT blobs:
 scripts/capture-pit.sh LIVE=51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270 PIN=same (in whitelist, matches prompt expectation)
 scripts/flash-a71-boot.sh LIVE=bbe231ae20bae3d592ef619dd46d707cb6ba97e12b570c921f7acf7c889d53d3 PIN=same (in whitelist, FUZZFIX43 modified)
 scripts/check-acpi.py LIVE=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000 PIN=same (clean-tracked, not in diff)
 scripts/run-host-tests.py LIVE=32b7149c52f9a0093f170ed5e71c401e88c58cff9b68d8ca31ce24b9728569fc PIN=same (clean-tracked, not in diff)
 scripts/suite-report.py LIVE=1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c PIN=same (clean-tracked, not in diff)
 scripts/pit-parse.py LIVE=b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930 PIN=same (clean-tracked, not in diff)
Remote ls-remote==HEAD (retried <=3).
--seed [path] (default config/a71.env; bare "config" maps to it) injects
path into checked tree so excluded-absent must FAIL.
ZERO-candidate STOP-NO-WORK case does not apply (actual=17); HEAD token above is parent af4f5234a7ab9b39a766a535caa83e3b3d60900e.
"""
import hashlib, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
COMMIT = "bd7ff7bf99beb8ad2469cbfc7055519b130d7538"
PARENT = "af4f5234a7ab9b39a766a535caa83e3b3d60900e"
SUBJECT = "work: push357, fuzzfix40, fuzz43, gpu1, wifi1, bootseq1, bootchk1, fd17patch"
WHITELIST = ["BOOTCHK1-AUDIT.md","BOOTSEQ1-AUDIT.md","FUZZ43-AUDIT.md","FUZZFIX40-AUDIT.md","FUZZFIX43-AUDIT.md","GPU1-AUDIT.md","PUSH357-AUDIT.md","WIFI1-AUDIT.md","patches/fd17-board-acpi-packages.patch","scripts/capture-pit.sh","scripts/flash-a71-boot.sh","scripts/test-bootchk1.py","scripts/test-bootseq1.py","scripts/test-fuzzfix43.py","scripts/test-gpu1.py","scripts/test-push357.py","scripts/test-wifi1.py"]
PINS = {
 "scripts/capture-pit.sh": "51c38c40f1e14975dfb9a32edf28d6ae9301260afbedbd81ab0236315d8a0270",
 "scripts/flash-a71-boot.sh": "bbe231ae20bae3d592ef619dd46d707cb6ba97e12b570c921f7acf7c889d53d3",
 "scripts/check-acpi.py": "0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000",
 "scripts/run-host-tests.py": "32b7149c52f9a0093f170ed5e71c401e88c58cff9b68d8ca31ce24b9728569fc",
 "scripts/suite-report.py": "1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c",
 "scripts/pit-parse.py": "b09d0adbac8338c331a41252283bfa41dc00b10e8fb355cbe99ba7489183a930",
}
LIVE_STEP0 = dict(PINS)
CLEAN_STEP0 = ["FUZZ40-AUDIT.md","scripts/test-fuzzfix40.py"]
ABSENT_STEP0 = ["FUZZ39-AUDIT.md","FUZZFIX39-AUDIT.md","scripts/test-fuzzfix39.py","FUZZ41-AUDIT.md","FUZZFIX41-AUDIT.md","scripts/test-fuzzfix41.py","DISPLAY1-AUDIT.md","scripts/test-display1.py","FUZZ42-AUDIT.md","FUZZFIX42-AUDIT.md","scripts/test-fuzzfix42.py","FD17HAKIOS1-AUDIT.md","scripts/test-fd17hakios1.py","SUITETRIAGE3-AUDIT.md","scripts/test-suitetriage3.py","scripts/test-memmap1.py"]
INFLIGHT = ["MEMMAP1-AUDIT.md","SILICIUMBUG1-AUDIT.md","scripts/test-silicbug1.py"]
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
    check("commit-blobs-total-143505B", total==143505, f"total={total}B")
    remote=""; err=""
    for _ in range(3):
        rc,ls,err=git("ls-remote","origin","HEAD"); remote=ls.split()[0] if rc==0 and ls.split() else ""
        if remote: break
        time.sleep(2)
    check("remote-eq-HEAD", remote==head, f"remote={remote} HEAD={head} COMMIT={COMMIT} {err.strip()[:80]}".strip())
    print("OVERALL","FAIL" if fails else "PASS",f"({len(fails)} fail)")
    return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
