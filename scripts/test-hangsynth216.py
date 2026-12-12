#!/usr/bin/env python3
"""test-hangsynth216.py — stdlib harness for acpi/HANGSYNTH216-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth216.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH216_AUDIT", ROOT/"acpi/HANGSYNTH216-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH215-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth216"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest photorec closure words at v216","fold newest phoneready closure words at v216","snapshot §0 only here, NOT a v216 delta row","NOT folded as boot cause",
 "PHOTOREC55-or-absent","PHONEREADY57-or-absent","STOCKREADY60-or-absent","RELEASE285-or-absent","PHOTOREC55-folded predecessor stated","PHONEREADY57-folded predecessor stated","STOCKREADY60-snapshot predecessor stated","RELEASE285-snapshot predecessor stated","PITGATE54-carried predecessor stated","DEVSESS57-carried predecessor stated","FUZZFIX1-carried predecessor stated","RELEASE283-carried predecessor stated","STOCKSESS58-carried predecessor stated","PHOTOREC55-carried predecessor stated","PHONEREADY57-carried predecessor stated","STOCKREADY59-carried predecessor stated","PITGATE53-carried predecessor stated",
 "host checker fix","check-acpi.py:825","VERDICT FIXED","4301 digits","dsl-int",
 "PHOTOREC55-FOLDED-V216-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY57-FOLDED-V216-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE54-FOLDED-V215-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS57-FOLDED-V215-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY60-FOLDED-V214-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS58-FOLDED-V214-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC55-FOLDED-V213-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY57-FOLDED-V213-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE54-FOLDED-V212-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS57-FOLDED-V212-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY59-FOLDED-V211-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS58-FOLDED-V211-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC54-FOLDED-V210-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY56-FOLDED-V210-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE53-FOLDED-V209-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS56-FOLDED-V209-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY58-FOLDED-V208-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS57-FOLDED-V208-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC53-FOLDED-V207-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY55-FOLDED-V207-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE52-FOLDED-V206-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS55-FOLDED-V206-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY57-FOLDED-V205-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS56-FOLDED-V205-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC52-FOLDED-V204-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY54-FOLDED-V204-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE51-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS54-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PHOTOREC55 at v216","version folded PHONEREADY57 at v216","versions folded PHOTOREC55-at-v216+PHONEREADY57-at-v216","version folded PITGATE54 at v215","version folded DEVSESS57 at v215","version folded STOCKREADY60 at v214","version folded STOCKSESS58 at v214","version folded PHOTOREC55 at v213","version folded PHONEREADY57 at v213","version folded PITGATE54 at v212","version folded DEVSESS57 at v212","version folded STOCKREADY59 at v211","version folded PHOTOREC54 at v210","version folded PHONEREADY56 at v210","version folded PITGATE53 at v209","version folded DEVSESS56 at v209",
 "PHOTOREC55 folded v216 D216-01","PHONEREADY57 folded v216 D216-02","D216-01","D216-02","D215-01","D215-02","D214-01","D214-02","D213-01","D213-02","PITGATE54 folded v212 D212-01","DEVSESS57 folded v212 D212-02","D212-01","D212-02","D211-01","D211-02","D210-01","D210-02","D209-01","D209-02","D208-01","D208-02","D207-01","D207-02","D206-01","D206-02","D205-01","D205-02","D204-01","D204-02","D203-01","D203-02","D202-01","D202-02",
 "PHOTOREC55-AUDIT.md","test-photorec55.py","PHOTOREC55-AUDIT.md` PRESENT at snapshot","12478 B","141 lines","6580 B","PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
 "PHONEREADY57-AUDIT.md","test-phoneready57.py","PHONEREADY57-AUDIT.md` PRESENT at snapshot","11091 B","133 lines","11832 B","RUNBOOK-CURRENT","RUNBOOK-STALE","52 lines","AP-PRESENT: YES","SUPPLY-SOURCE-FOUND",
 "STOCKREADY60-AUDIT.md","test-stockready60.py","STOCKREADY60-AUDIT.md` PRESENT at snapshot","8907 B","116 lines","6560 B","42 lines",
 "RELEASE285-AUDIT.md","test-release285.py","RELEASE285-AUDIT.md` PRESENT at snapshot","32066 B","159 lines","15271 B","PASS: 0 BLOCKED: 7",
 "PITGATE54-AUDIT.md","DEVSESS57-AUDIT.md","FUZZFIX1-AUDIT.md","RELEASE283-AUDIT.md",
 "79766 B","219 lines","11883 B","HANGSYNTH215-AUDIT.md","test-hangsynth215.py","HANGSYNTH216-AUDIT.md","test-hangsynth216.py",
 "16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","1564672","parsed_int","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected","no device photo evidence",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784","descriptor count 89","img-alone ≠ PASS",
 "count 0 `STALE`","count 0 `stale`","count 8 `STALE`","count 6 `stale`","count 9 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 1 `stale`","count 4 `STALE`","count 7 `stale`",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","TREE-LEAVES: 14",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "tmp/phase-hangsynth216","logs/phase-hangsynth216-*.log","logs/phase-hangsynth216-probe.log","tmp/phase-hangsynth215","logs/phase-hangsynth215-*",
 "PHOTOREC55-folded effect","PHONEREADY57-folded effect","STOCKREADY60 effect","RELEASE285 effect","PHOTOREC55-folded","PHONEREADY57-folded","STOCKREADY60-snapshot","RELEASE285-snapshot",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PHOTOREC55-folded-v216","PHONEREADY57-folded-v216","STOCKREADY60-snapshot-or-absent","RELEASE285-snapshot-or-absent","PITGATE54-folded-v215","DEVSESS57-folded-v215","FUZZFIX1-snapshot-or-absent","RELEASE283-snapshot-or-absent","STOCKREADY60-folded-v214","STOCKSESS58-folded-v214","PHOTOREC55-folded-v213","PHONEREADY57-folded-v213","PITGATE54-folded-v212-carried","DEVSESS57-folded-v212-carried","STOCKREADY59-folded-v211","STOCKSESS58-folded-v211","PHOTOREC54-folded-v210","PHONEREADY56-folded-v210","PITGATE53-folded-v209","DEVSESS56-folded-v209",
] + [f"DT-{i:02d}" for i in range(1,15)] + [f"LIVE-RESIDUALS-V{v}: 4" for v in range(216,172,-1)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["PHOTOREC55-FOLDED-V215","PHONEREADY57-FOLDED-V215","PITGATE54-FOLDED-V216","DEVSESS57-FOLDED-V216","STOCKREADY60-FOLDED-V216","RELEASE285-FOLDED-V216","FUZZFIX1-FOLDED-V216","PHOTOREC55-FOLDED-V214","PHONEREADY57-FOLDED-V214","STOCKREADY60-FOLDED-V215"]:
        if bad in t: errs.append(f"BAD token at v216: {bad}")
    if t.count("| D216-01 |")!=1: errs.append(f"D216-01 rows={t.count('| D216-01 |')} want 1")
    if t.count("| D216-02 |")!=1: errs.append(f"D216-02 rows={t.count('| D216-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    for name in ["PHOTOREC55","PHONEREADY57"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v215 §5 verbatim")
    seg=t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for hh in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{hh}" not in seg: errs.append(f"obsolete missing in 1a: {hh}")
    if seg.count("OBSOLETE-BY-DESIGN")<4: errs.append("obsolete rows <4")
    def livecheck(name,toks):
        p=ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent ABSENT: {name}"); return
        txt=p.read_text(encoding="utf-8",errors="replace")
        for tok in toks:
            if tok not in txt: errs.append(f"live {name} missing token: {tok}")
    if live:
        livecheck("PHOTOREC55-AUDIT.md",["PHOTO-CURRENT","48 lines","OUTCOME-CURRENT","BOOT-SIZE-NOT-FOUND","67108864","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"])
        livecheck("PHONEREADY57-AUDIT.md",["RUNBOOK-CURRENT","52 lines","AP-PRESENT: YES","SUPPLY-SOURCE-FOUND","PHOTO-CURRENT"])
        for nm in ["STOCKREADY60-AUDIT.md","RELEASE285-AUDIT.md"]:
            rp=ROOT/nm
            print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: {nm} (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)")
    return errs
def cleanup_scratch():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
def main():
    seed="--seed" in sys.argv
    if seed:
        SCRATCH.mkdir(parents=True,exist_ok=True)
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        copy=SCRATCH/AUDIT.name
        txt=AUDIT.read_text(encoding="utf-8").replace("PASS-L5","PASS-L9")
        copy.write_text(txt,encoding="utf-8")
        errs=validate(copy,live=False)
        after=hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        if before!=after: errs.append("production audit changed during seed")
        print(f"SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged={before==after}")
        cleanup_scratch()
        if errs:
            print(f"RESULT FAIL (expected seed): {len(errs)} checks failed")
            for e in errs[:20]: print("FAIL",e)
            return 1
        print("RESULT PASS seed-unexpected"); return 0
    errs=validate(AUDIT,live=True)
    cleanup_scratch()
    if errs:
        print(f"RESULT FAIL: {len(errs)} checks failed")
        for e in errs[:40]: print("FAIL",e)
        return 1
    print("RESULT PASS"); return 0
if __name__=="__main__":
    sys.exit(main())
