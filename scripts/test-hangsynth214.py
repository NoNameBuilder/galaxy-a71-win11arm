#!/usr/bin/env python3
"""test-hangsynth214.py — stdlib harness for acpi/HANGSYNTH214-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth214.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH214_AUDIT", ROOT/"acpi/HANGSYNTH214-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH213-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth214"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","RUNBOOK-STALE","SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT","PHOTO-STALE",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest stockready closure words at v214","fold newest stocksess closure words at v214","STOCKREADY60-or-absent","STOCKSESS58-or-absent","FUZZ1-or-absent","RELEASE282-or-absent","STOCKREADY60-folded predecessor stated","STOCKSESS58-folded predecessor stated","FUZZ1-snapshot predecessor stated","RELEASE282-snapshot predecessor stated","PHOTOREC55-carried predecessor stated","PHONEREADY57-carried predecessor stated","PITGATE54-carried predecessor stated","DEVSESS57-carried predecessor stated","STOCKREADY59-carried predecessor stated","PITGATE53-carried predecessor stated",
 "snapshot §0 only here, NOT a v214 delta row, do NOT fold as boot cause","host checker bug","check-acpi.py:825","pit 120/0","acpi 110/5","pit_cases=120","acpi_cases=110","violations_pit=0","violations_acpi=5","VERDICT VIOLATIONS-FOUND","NOT folded as boot cause",
 "STOCKREADY60-FOLDED-V214-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS58-FOLDED-V214-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC55-FOLDED-V213-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY57-FOLDED-V213-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE54-FOLDED-V212-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS57-FOLDED-V212-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY59-FOLDED-V211-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS58-FOLDED-V211-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC54-FOLDED-V210-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY56-FOLDED-V210-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE53-FOLDED-V209-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS56-FOLDED-V209-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY58-FOLDED-V208-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS57-FOLDED-V208-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC53-FOLDED-V207-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY55-FOLDED-V207-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE52-FOLDED-V206-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS55-FOLDED-V206-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY57-FOLDED-V205-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS56-FOLDED-V205-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC52-FOLDED-V204-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY54-FOLDED-V204-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE51-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS54-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY60 at v214","version folded STOCKSESS58 at v214","versions folded STOCKREADY60-at-v214+STOCKSESS58-at-v214","version folded PHOTOREC55 at v213","version folded PHONEREADY57 at v213","version folded PITGATE54 at v212","version folded DEVSESS57 at v212","version folded STOCKREADY59 at v211","version folded PHOTOREC54 at v210","version folded PHONEREADY56 at v210","version folded PITGATE53 at v209","version folded DEVSESS56 at v209",
 "STOCKREADY60 folded v214 D214-01","STOCKSESS58 folded v214 D214-02","D214-01","D214-02","PHOTOREC55 folded v213 D213-01","PHONEREADY57 folded v213 D213-02","D213-01","D213-02","PITGATE54 folded v212 D212-01","DEVSESS57 folded v212 D212-02","D212-01","D212-02","D211-01","D211-02","D210-01","D210-02","D209-01","D209-02","D208-01","D208-02","D207-01","D207-02","D206-01","D206-02","D205-01","D205-02","D204-01","D204-02","D203-01","D203-02","D202-01","D202-02","D201-01","D201-02","D200-01","D200-02","D199-01","D199-02","D198-01","D198-02","D197-01","D197-02","D196-01","D196-02","D195-01","D195-02","D194-01","D194-02","D193-01","D193-02","D192-01","D192-02","D191-01","D191-02","D190-01","D190-02","D189-01","D189-02","D188-01","D188-02",
 "STOCKREADY60-AUDIT.md","test-stockready60.py","STOCKREADY60-AUDIT.md` PRESENT at snapshot","8907 B","116 lines","6560 B","42 lines","STALE: 0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","BL-PRESENT: YES","AP-PRESENT: YES","slot readiness 2/4","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","6c13e0a8b84fbf0df949b245a05cc0a40f798135","6c13e0a",
 "STOCKSESS58-AUDIT.md","test-stocksess58.py","STOCKSESS58-AUDIT.md` PRESENT at snapshot","15696 B","204 lines","11905 B","f48f69eda5f0bd8bddb9b263b6a54e5e35b54096","f48f69e",
 "FUZZ1-AUDIT.md","test-fuzz1.py","FUZZ1-AUDIT.md` PRESENT at snapshot","13967 B","97 lines","4308 B",
 "RELEASE282-AUDIT.md","RELEASE282-AUDIT.md` PRESENT at snapshot","31986 B","159 lines","15180 B","PASS: 0 BLOCKED: 7","389B",
 "85860 B","237 lines","11684 B","HANGSYNTH213-AUDIT.md","test-hangsynth213.py","HANGSYNTH214-AUDIT.md","test-hangsynth214.py",
 "16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","67108864","1564672","parsed_int","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected","no device photo evidence",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784","descriptor count 89","img-alone ≠ PASS",
 "count 0 `STALE`","count 0 `stale`","count 8 `STALE`","count 6 `stale`","count 9 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 1 `stale`","count 4 `STALE`","count 7 `stale`",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","TREE-LEAVES: 14",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "tmp/phase-hangsynth214","logs/phase-hangsynth214-*.log","logs/phase-hangsynth214-probe.log","tmp/phase-hangsynth213","logs/phase-hangsynth213-*",
 "STOCKREADY60-folded effect","STOCKSESS58-folded effect","FUZZ1 effect","RELEASE282 effect","STOCKREADY60-folded","STOCKSESS58-folded","FUZZ1-snapshot","RELEASE282-snapshot",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY60-folded-v214","STOCKSESS58-folded-v214","FUZZ1-snapshot-or-absent","RELEASE282-snapshot-or-absent","PHOTOREC55-folded-v213","PHONEREADY57-folded-v213","PITGATE54-folded-v212-carried","DEVSESS57-folded-v212-carried","STOCKREADY59-folded-v211","STOCKSESS58-folded-v211","PHOTOREC54-folded-v210","PHONEREADY56-folded-v210","PITGATE53-folded-v209","DEVSESS56-folded-v209",
] + [f"DT-{i:02d}" for i in range(1,15)] + [f"LIVE-RESIDUALS-V{v}: 4" for v in range(214,172,-1)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["STOCKREADY60-FOLDED-V213","STOCKSESS58-FOLDED-V213-CLOSURE","FUZZ1-FOLDED-V214","RELEASE282-FOLDED-V214","STOCKREADY60-FOLDED-V212","PHOTOREC55-FOLDED-V214","PHONEREADY57-FOLDED-V214"]:
        if bad in t: errs.append(f"BAD token at v214: {bad}")
    if t.count("| D214-01 |")!=1: errs.append(f"D214-01 rows={t.count('| D214-01 |')} want 1")
    if t.count("| D214-02 |")!=1: errs.append(f"D214-02 rows={t.count('| D214-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "check-acpi.py:825" not in t: errs.append("check-acpi.py:825 token missing")
    for name in ["STOCKREADY60","STOCKSESS58"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v213 §5 verbatim")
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
        livecheck("STOCKREADY60-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","42 lines","STALE: 0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","CP-PRESENT: NO","slot readiness 2/4","SPEC-CURRENT","6c13e0a8b84fbf0df949b245a05cc0a40f798135","6c13e0a","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
        livecheck("STOCKSESS58-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","42 lines","STALE: 0","RUNBOOK-CURRENT","f48f69eda5f0bd8bddb9b263b6a54e5e35b54096","f48f69e","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
        for nm in ["FUZZ1-AUDIT.md","RELEASE282-AUDIT.md"]:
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
