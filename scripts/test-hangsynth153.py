#!/usr/bin/env python3
"""test-hangsynth153.py — stdlib harness for acpi/HANGSYNTH153-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth153.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH153_AUDIT", ROOT/"acpi/HANGSYNTH153-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH152-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth153"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (PHOTOREC35 PHOTO-CURRENT; PHONEREADY37 RUNBOOK-CURRENT; flash STOP unchanged; stale quoted if any)",
 "fold newest photorec closure words at v153","fold newest phoneready closure words at v153",
 "PHOTOREC35-FOLDED-V153-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY37-FOLDED-V153-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PHOTOREC35 at v153","version folded PHONEREADY37 at v153","versions folded PHOTOREC35-at-v153+PHONEREADY37-at-v153",
 "PHOTOREC35 folded v153 D153-01","PHONEREADY37 folded v153 D153-02","folded v153 D153-01","folded v153 D153-02","D153-01","D153-02",
 "PHOTOREC35-AUDIT.md","test-photorec35.py","12411 B","136 lines","7446 B",
 "PHONEREADY37-AUDIT.md","test-phoneready37.py","12446 B","154 lines","11133 B",
 "PHOTO-CURRENT","OUTCOME-CURRENT","SPEC-CURRENT","284f6d29fdc953532a21600ef5806147f109bac4","284f6d2",
 "15b63f7062dd51c688103bc94a31935d64574298","15b63f7","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
 "0 stale tokens","PRESENT (landed, 48 lines)","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line",
 "1564672","5b82dc20…ae5db15","10cd638f…99dd0d","gaps-not-stale","boot12-fd12 branches words-only, no next asset named",
 "RUNBOOK-CURRENT","45cb09838371c3630578f654411dc52fe5c5a62e","45cb098","627871049c702d252f444767e810e6df7c1eb1ca","6278710",
 "602e99cc7348bc19f929ecffda51e51e50c3ee0b","602e99c","52 lines","4724 B","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
 "SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","slot readiness 2/4","CP-PRESENT: NO",
 "size=389","mtime_ns=1797012606081462440","67108864","lines <=52 (got 52)",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs",
 "count 7 `STALE`","count 12 `stale`","No STALE item live against","count 10 `STALE`","count 3 `stale`",
 "no STALE token found","STALE list: empty","No STALE verbatim token to list","Not RUNBOOK-STALE","PHOTO-STALE",
 "RELEASE186-AUDIT.md","test-release186.py","RELEASE186-snapshot","RELEASE186 effect","30057 B","15797 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged",
 "PHOTOREC34-AUDIT.md","test-photorec34.py","12441 B","D150-01",
 "PHONEREADY36-AUDIT.md","test-phoneready36.py","11650 B","145 lines","10771 B","D150-02",
 "PITGATE34-AUDIT.md","test-pitgate34.py","8884 B","7735 B","D152-01","Flash STOP unchanged:","389B","rc=2",
 "DEVSESS37-AUDIT.md","test-devsess37.py","20098 B","6989 B","D152-02","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list",
 "56261 B","221 lines","9243 B","HANGSYNTH152-AUDIT.md","test-hangsynth152.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V153: 4","LIVE-RESIDUALS-V152: 4","TREE-LEAVES: 14",
 "D151-01","D151-02","D149-01","D149-02","D148-01","D148-02","D147-01","D147-02","D146-01","D145-01","D145-02","D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth153","logs/phase-hangsynth153-*.log","logs/phase-hangsynth153-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PHOTOREC35-folded-v153","PHONEREADY37-folded-v153","RELEASE186-snapshot","PITGATE34-carried-v152","DEVSESS37-carried-v152",
 "PHOTOREC35-folded effect","PHOTOREC35 effect","PHONEREADY37-folded effect","PHONEREADY37 effect",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE186-FOLDED","PHOTOREC35-FOLDED-V152","PHONEREADY37-FOLDED-V152","PITGATE34-FOLDED-V153","DEVSESS37-FOLDED-V153","PHOTOREC34-FOLDED-V153","PHONEREADY36-FOLDED-V153","HEALTH192-FOLDED"]:
        if bad in t: errs.append(f"BAD token at v153 (snapshot/carried only): {bad}")
    if t.count("| D153-01 |")!=1: errs.append(f"D153-01 rows={t.count('| D153-01 |')} want 1")
    if t.count("| D153-02 |")!=1: errs.append(f"D153-02 rows={t.count('| D153-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v152 §5 verbatim")
    seg=t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN")<4: errs.append("obsolete rows <4")
    def livecheck(name,toks,required=True):
        p=ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent ABSENT: {name}")
            if required: errs.append(f"live missing: {name}")
            return
        txt=p.read_text(encoding="utf-8",errors="replace")
        for tok in toks:
            if tok not in txt: errs.append(f"live {name} missing token: {tok}")
    if live:
        livecheck("PHOTOREC35-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","15b63f7062dd51c688103bc94a31935d64574298"])
        livecheck("PHONEREADY37-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","45cb09838371c3630578f654411dc52fe5c5a62e","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"])
        livecheck("PHOTOREC34-AUDIT.md",["PHOTO-CURRENT"],required=False)
        livecheck("PHONEREADY36-AUDIT.md",["RUNBOOK-CURRENT"],required=False)
        livecheck("PITGATE34-AUDIT.md",["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND"],required=False)
        livecheck("DEVSESS37-AUDIT.md",["SPEC-CURRENT"],required=False)
        livecheck("RELEASE186-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5"],required=False)
    return errs
def cleanup():
    if SCRATCH.exists(): shutil.rmtree(SCRATCH)
def main():
    seed="--seed" in sys.argv
    try:
        if seed:
            cleanup(); SCRATCH.mkdir(parents=True,exist_ok=True)
            before=hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            copy=SCRATCH/AUDIT.name
            txt=AUDIT.read_text(encoding="utf-8").replace("PASS-L5","PASS-L9")
            copy.write_text(txt,encoding="utf-8")
            errs=validate(copy,live=False)
            after=hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            if before!=after: errs.append("production audit changed during seed")
            print(f"SEED flip PASS-L5->PASS-L9 in tmp copy; production sha unchanged={before==after}")
            if errs:
                print(f"RESULT FAIL (expected seed): {len(errs)} checks failed")
                for e in errs[:20]: print("FAIL",e)
                return 1
            print("RESULT PASS seed-unexpected"); return 0
        errs=validate(AUDIT,live=True)
        if errs:
            print(f"RESULT FAIL: {len(errs)} checks failed")
            for e in errs[:40]: print("FAIL",e)
            return 1
        print("RESULT PASS"); return 0
    finally:
        cleanup()
if __name__=="__main__":
    sys.exit(main())
