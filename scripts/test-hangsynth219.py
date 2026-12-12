#!/usr/bin/env python3
"""test-hangsynth219.py — stdlib harness for acpi/HANGSYNTH219-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth219.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH219_AUDIT", ROOT/"acpi/HANGSYNTH219-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH218-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth219"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest photorec closure words at v219","fold newest phoneready closure words at v219","snapshot §0 only here, NOT a v219 delta row","NOT folded as boot cause","NOT folded anew as boot cause",
 "PHOTOREC55-or-absent","PHONEREADY57-or-absent","RELEASE292-or-absent","PHOTOREC55-folded predecessor stated","PHONEREADY57-folded predecessor stated","RELEASE292-snapshot predecessor stated","PITGATE54-carried predecessor stated","DEVSESS57-carried predecessor stated","STOCKREADY60-carried predecessor stated","STOCKSESS58-carried predecessor stated","PITGATE53-carried predecessor stated",
 "pack/gpt host script fixes","host script bugs","host checker fix","check-acpi.py:825","VERDICT FIXED","pack_cases=110","violations_total=0","pack-bootimg.py","make-gpt.py","VERDICT VIOLATIONS-FOUND","violations_total=38",
 "PHOTOREC55-FOLDED-V219-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY57-FOLDED-V219-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE54-FOLDED-V218-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS57-FOLDED-V218-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY60-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS58-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC55-FOLDED-V216-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY57-FOLDED-V216-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE54-FOLDED-V215-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS57-FOLDED-V215-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PHOTOREC55 at v219","version folded PHONEREADY57 at v219","versions folded PHOTOREC55-at-v219+PHONEREADY57-at-v219","version folded PITGATE54 at v218","version folded DEVSESS57 at v218","version folded STOCKREADY60 at v217","version folded STOCKSESS58 at v217","version folded PHOTOREC55 at v216","version folded PHONEREADY57 at v216","version folded PITGATE54 at v215","version folded DEVSESS57 at v215",
 "PHOTOREC55 folded v219 D219-01","PHONEREADY57 folded v219 D219-02","D219-01","D219-02","D218-01","D218-02","D217-01","D217-02","D216-01","D216-02","D215-01","D215-02","D214-01","D214-02","D213-01","D213-02","D212-01","D212-02","D211-01","D211-02","D210-01","D210-02","D209-01","D209-02","D208-01","D208-02","D207-01","D207-02","D206-01","D206-02","D205-01","D205-02","D204-01","D204-02","D203-01","D203-02","D202-01","D202-02",
 "PHOTOREC55-AUDIT.md","test-photorec55.py","PHOTOREC55-AUDIT.md` PRESENT at snapshot","12478 B","141 lines","6580 B","PHOTO-STALE","48 lines","OUTCOME-CURRENT","67108864","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","2093a462536e7c0b38b2ed21b71738c9fe4962f7","2093a46",
 "PHONEREADY57-AUDIT.md","test-phoneready57.py","PHONEREADY57-AUDIT.md` PRESENT at snapshot","11091 B","133 lines","11832 B","RUNBOOK-STALE","52 lines","AP-PRESENT: YES","SUPPLY-SOURCE-FOUND","6c13e0a8b84fbf0df949b245a05cc0a40f798135","6c13e0a","48c32e66559a0783056b7e75e84bec406b473792","48c32e6","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
 "RELEASE292-AUDIT.md","test-release292.py","RELEASE292-AUDIT.md` PRESENT at snapshot","32365 B","158 lines","15355 B","PASS: 0 BLOCKED: 7",
 "PITGATE54-AUDIT.md","DEVSESS57-AUDIT.md","STOCKREADY60-AUDIT.md","STOCKSESS58-AUDIT.md","FUZZ2-AUDIT.md","RELEASE288-AUDIT.md","FUZZFIX1-AUDIT.md","RELEASE283-AUDIT.md","FUZZFIX2-AUDIT.md","RELEASE290-AUDIT.md",
 "104473 B","236 lines","10341 B","HANGSYNTH218-AUDIT.md","test-hangsynth218.py","HANGSYNTH219-AUDIT.md","test-hangsynth219.py",
 "16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","1564672","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected","no device photo evidence",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784","descriptor count 89","img-alone ≠ PASS",
 "count 0 `STALE`","count 0 `stale`","count 8 `STALE`","count 6 `stale`","count 2 `STALE`","count 7 `stale`","count 11 `STALE`","count 1 `stale`","count 4 `STALE`","count 9 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","TREE-LEAVES: 14",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "tmp/phase-hangsynth219","logs/phase-hangsynth219-*.log","logs/phase-hangsynth219-probe.log","tmp/phase-hangsynth218","logs/phase-hangsynth218-*",
 "PHOTOREC55-folded effect","PHONEREADY57-folded effect","RELEASE292 effect","PHOTOREC55-folded","PHONEREADY57-folded","RELEASE292-snapshot",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PHOTOREC55-folded-v219","PHONEREADY57-folded-v219","RELEASE292-snapshot-or-absent","PITGATE54-folded-v218","DEVSESS57-folded-v218","FUZZFIX2-snapshot-or-absent","RELEASE290-snapshot-or-absent","STOCKREADY60-folded-v217","STOCKSESS58-folded-v217","PHOTOREC55-folded-v216","PHONEREADY57-folded-v216","PITGATE54-folded-v215","DEVSESS57-folded-v215","FUZZFIX1-snapshot-or-absent","RELEASE283-snapshot-or-absent",
] + [f"DT-{i:02d}" for i in range(1,15)] + [f"LIVE-RESIDUALS-V{v}: 4" for v in range(219,172,-1)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["PHOTOREC55-FOLDED-V218","PHONEREADY57-FOLDED-V218","RELEASE292-FOLDED-V219","PITGATE54-FOLDED-V219","DEVSESS57-FOLDED-V219","PHOTOREC55-AUDIT.md` ABSENT at snapshot","PHONEREADY57-AUDIT.md` ABSENT at snapshot","RELEASE292-AUDIT.md` ABSENT at snapshot"]:
        if bad in t: errs.append(f"BAD token at v219: {bad}")
    if t.count("| D219-01 |")!=1: errs.append(f"D219-01 rows={t.count('| D219-01 |')} want 1")
    if t.count("| D219-02 |")!=1: errs.append(f"D219-02 rows={t.count('| D219-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    for name in ["PHOTOREC55","PHONEREADY57"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    if "RELEASE292-AUDIT.md` PRESENT at snapshot" not in t: errs.append("RELEASE292 PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v218 §5 verbatim")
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
        livecheck("PHONEREADY57-AUDIT.md",["RUNBOOK-CURRENT","52 lines","AP-PRESENT: YES","SUPPLY-SOURCE-FOUND","BOOT-SIZE-NOT-FOUND","67108864","6c13e0a"])
        rp=ROOT/"RELEASE292-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE292-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)")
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
