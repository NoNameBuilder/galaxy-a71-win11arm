#!/usr/bin/env python3
"""test-hangsynth211.py — stdlib harness for acpi/HANGSYNTH211-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth211.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH211_AUDIT", ROOT/"acpi/HANGSYNTH211-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH210-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth211"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","RUNBOOK-STALE","SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT","PHOTO-STALE",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest stockready closure words at v211","fold newest stocksess closure words at v211","STOCKREADY59-or-absent","STOCKSESS58-or-absent","PITGATE54-or-absent","RELEASE277-or-absent","DEVSESS56-carried predecessor stated","PITGATE53-carried predecessor stated","STOCKREADY58-or-absent","STOCKSESS57-or-absent",
 "STOCKREADY59-FOLDED-V211-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS58-FOLDED-V211-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC54-FOLDED-V210-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY56-FOLDED-V210-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE53-FOLDED-V209-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS56-FOLDED-V209-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY58-FOLDED-V208-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS57-FOLDED-V208-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC53-FOLDED-V207-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY55-FOLDED-V207-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE52-FOLDED-V206-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS55-FOLDED-V206-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY57-FOLDED-V205-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS56-FOLDED-V205-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC52-FOLDED-V204-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY54-FOLDED-V204-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE51-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS54-FOLDED-V203-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY56-FOLDED-V202-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS55-FOLDED-V202-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC51-FOLDED-V201-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY53-FOLDED-V201-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE50-FOLDED-V200-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS53-FOLDED-V200-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY52-FOLDED-V198-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY59 at v211","version folded STOCKSESS58 at v211","versions folded STOCKREADY59-at-v211+STOCKSESS58-at-v211","version folded PHOTOREC54 at v210","version folded PHONEREADY56 at v210","versions folded PHOTOREC54-at-v210+PHONEREADY56-at-v210","version folded PITGATE53 at v209","version folded DEVSESS56 at v209","version folded STOCKREADY58 at v208","version folded STOCKSESS57 at v208","version folded PHOTOREC53 at v207","version folded PHONEREADY55 at v207","version folded PITGATE52 at v206","version folded DEVSESS55 at v206","version folded STOCKREADY57 at v205","version folded STOCKSESS56 at v205","version folded PHOTOREC52 at v204","version folded PHONEREADY54 at v204","version folded PITGATE51-at-v203","version folded DEVSESS54-at-v203",
 "STOCKREADY59 folded v211 D211-01","STOCKSESS58 folded v211 D211-02","D211-01","D211-02","PHOTOREC54 folded v210 D210-01","PHONEREADY56 folded v210 D210-02","D210-01","D210-02","PITGATE53 folded v209 D209-01","DEVSESS56 folded v209 D209-02","D209-01","D209-02","STOCKREADY58 folded v208 D208-01","STOCKSESS57 folded v208 D208-02","D208-01","D208-02","PHOTOREC53 folded v207 D207-01","PHONEREADY55 folded v207 D207-02","D207-01","D207-02","PITGATE52 folded v206 D206-01","DEVSESS55 folded v206 D206-02","D206-01","D206-02","STOCKREADY57 folded v205 D205-01","STOCKSESS56 folded v205 D205-02","D205-01","D205-02","PHOTOREC52 folded v204 D204-01","PHONEREADY54 folded v204 D204-02","D204-01","D204-02","PITGATE51 folded v203 D203-01","DEVSESS54 folded v203 D203-02","D203-01","D203-02","D202-01","D202-02","D201-01","D201-02","D200-01","D200-02","D199-01","D199-02","D198-01","D198-02","D197-01","D197-02","D196-01","D196-02","D195-01","D195-02","D194-01","D194-02","D193-01","D193-02","D192-01","D192-02","D191-01","D191-02","D190-01","D190-02","D189-01","D189-02","D188-01","D188-02",
 "STOCKREADY59-AUDIT.md","test-stockready59.py","STOCKREADY59-AUDIT.md` PRESENT at snapshot","9606 B","118 lines","6737 B","42 lines","STALE: 0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","48c32e66559a0783056b7e75e84bec406b473792","48c32e6","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","slot readiness 2/4","CP-PRESENT: NO","1517568","≤ BOOT",
 "STOCKSESS58-AUDIT.md","test-stocksess58.py","STOCKSESS58-AUDIT.md` PRESENT at snapshot","15696 B","204 lines","11905 B","f48f69eda5f0bd8bddb9b263b6a54e5e35b54096","f48f69e","7564aa7ec437ca04f751583c3fcf84a77c224c98","7564aa7","451ba728982b6820e2fc14e4eb093ed23d8ac89c","451ba72",
 "PITGATE54-AUDIT.md","test-pitgate54.py","PITGATE54-AUDIT.md` PRESENT at snapshot","10025 B","194 lines","8182 B","389B","rc=2","size=389","mtime_ns=1797012606081462440","16384 × 4096 = 67108864","APPLICABLE-4096","PIT-BOOT-OVERSIZE","measured-dump-governs","389B rc2 STOP MATCH",
 "RELEASE277-AUDIT.md","RELEASE277-AUDIT.md` PRESENT at snapshot","32366 B","161 lines","scripts/test-release277.py` ABSENT at snapshot","PASS: 0 BLOCKED: 7","RELEASE275-AUDIT.md","PHOTOREC54-AUDIT.md","test-photorec54.py","12282 B","137 lines","PHONEREADY56-AUDIT.md","test-phoneready56.py","10945 B","131 lines","PITGATE53-AUDIT.md","test-pitgate53.py","10016 B","198 lines","DEVSESS56-AUDIT.md","test-devsess56.py","20705 B","175 lines","STOCKREADY58-AUDIT.md","test-stockready58.py","8845 B","112 lines","STOCKSESS57-AUDIT.md","test-stocksess57.py","15415 B","200 lines",
 "86567 B","241 lines","17560 B","HANGSYNTH210-AUDIT.md","test-hangsynth210.py","HANGSYNTH211-AUDIT.md","test-hangsynth211.py",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","67108864","1564672","parsed_int","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected","no device photo evidence",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784","descriptor count 89","img-alone ≠ PASS",
 "count 0 `STALE`","count 0 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 1 `stale`","count 9 `STALE`","count 2 `STALE`","count 8 `stale`",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","TREE-LEAVES: 14",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "tmp/phase-hangsynth211","logs/phase-hangsynth211-*.log","logs/phase-hangsynth211-probe.log","tmp/phase-hangsynth210","logs/phase-hangsynth210-*",
 "STOCKREADY59-folded effect","STOCKSESS58-folded effect","PITGATE54 effect","RELEASE277 effect","PHOTOREC54-carried effect","PHONEREADY56-carried effect","PITGATE53-carried effect","DEVSESS56-carried effect","STOCKREADY58-carried effect","STOCKSESS57-carried effect","PHOTOREC54 effect","PHONEREADY56 effect","STOCKREADY59 effect","STOCKSESS58 effect","PITGATE54-snapshot","RELEASE277-snapshot","RELEASE275-effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY59-folded-v211","STOCKSESS58-folded-v211","PITGATE54-snapshot-or-absent","RELEASE277-snapshot-or-absent","PHOTOREC54-folded-v210","PHONEREADY56-folded-v210","PITGATE53-folded-v209","DEVSESS56-folded-v209","STOCKREADY58-folded-v208","STOCKSESS57-folded-v208","PHOTOREC53-folded-v207","PHONEREADY55-folded-v207","PITGATE52-folded-v206","DEVSESS55-folded-v206","STOCKREADY57-folded-v205","STOCKSESS56-folded-v205","PHOTOREC52-folded-v204","PHONEREADY54-folded-v204","PITGATE51-folded-v203","DEVSESS54-folded-v203","STOCKREADY56-folded-v202","STOCKSESS55-folded-v202","PHOTOREC51-folded-v201","PHONEREADY53-folded-v201","RELEASE260-snapshot-or-absent","PITGATE50-folded-v200","DEVSESS53-folded-v200",
] + [f"DT-{i:02d}" for i in range(1,15)] + [f"LIVE-RESIDUALS-V{v}: 4" for v in range(211,172,-1)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["STOCKREADY59-FOLDED-V210","STOCKSESS58-FOLDED-V210","PITGATE54-FOLDED-V211","RELEASE277-FOLDED-V211","PHOTOREC54-FOLDED-V211","PHONEREADY56-FOLDED-V211","PITGATE53-FOLDED-V210","DEVSESS56-FOLDED-V210","PHOTOREC53-FOLDED-V210"]:
        if bad in t: errs.append(f"BAD token at v211 (folded/carried mislabel): {bad}")
    if t.count("| D211-01 |")!=1: errs.append(f"D211-01 rows={t.count('| D211-01 |')} want 1")
    if t.count("| D211-02 |")!=1: errs.append(f"D211-02 rows={t.count('| D211-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    for name in ["STOCKREADY59","STOCKSESS58","PITGATE54"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v210 §5 verbatim")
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
        livecheck("STOCKREADY59-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","42 lines","STALE: 0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","48c32e66559a0783056b7e75e84bec406b473792","48c32e6","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","1517568","SPEC-CURRENT","≤ BOOT","CP-PRESENT: NO","slot readiness 2/4"])
        livecheck("STOCKSESS58-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","STALE: 0","42 lines","RUNBOOK-CURRENT","f48f69eda5f0bd8bddb9b263b6a54e5e35b54096","f48f69e","48c32e66559a0783056b7e75e84bec406b473792","48c32e6","7564aa7ec437ca04f751583c3fcf84a77c224c98","7564aa7","451ba728982b6820e2fc14e4eb093ed23d8ac89c","451ba72","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","1517568","≤ BOOT","CP-PRESENT: NO","slot readiness 2/4","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
        livecheck("PITGATE54-AUDIT.md",["Flash STOP unchanged","389B","rc=2","BOOT-SIZE-NOT-FOUND","67108864","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","size=389","mtime_ns=1797012606081462440","measured-dump-governs","SPEC-CURRENT","f48f69e","f48f69eda5f0bd8bddb9b263b6a54e5e35b54096"])
        livecheck("PHOTOREC54-AUDIT.md",["PHOTO-CURRENT","48 lines"])
        livecheck("PHONEREADY56-AUDIT.md",["RUNBOOK-CURRENT","52 lines","AP-PRESENT: YES"])
        rp=ROOT/"RELEASE277-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE277-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)")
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
