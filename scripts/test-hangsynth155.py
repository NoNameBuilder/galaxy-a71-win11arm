#!/usr/bin/env python3
"""test-hangsynth155.py — stdlib harness for acpi/HANGSYNTH155-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth155.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH155_AUDIT", ROOT/"acpi/HANGSYNTH155-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH154-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth155"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (PITGATE35 389B rc2 STOP; DEVSESS38 SPEC-CURRENT; flash STOP unchanged; stale quoted if any)",
 "fold newest pitgate closure/gate words at v155","fold newest devsess closure words at v155",
 "PITGATE35-FOLDED-V155-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS38-FOLDED-V155-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PITGATE35 at v155","version folded DEVSESS38 at v155","versions folded PITGATE35-at-v155+DEVSESS38-at-v155",
 "PITGATE35 folded v155 D155-01","DEVSESS38 folded v155 D155-02","folded v155 D155-01","folded v155 D155-02","D155-01","D155-02",
 "PITGATE35-AUDIT.md","test-pitgate35.py","9111 B","182 lines","7798 B",
 "DEVSESS38-AUDIT.md","test-devsess38.py","20339 B","167 lines","7099 B",
 "Flash STOP unchanged:","389B","size=389","mtime_ns=1797012606081462440","rc=2","67108864","16384 × 4096 = 67108864","APPLICABLE-4096",
 "1488896","1517568","1533952","1542144","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "0a1a50d0490fe816f3232a587f84af70e4927d56","0a1a50d","284f6d29fdc953532a21600ef5806147f109bac4","284f6d2",
 "627871049c702d252f444767e810e6df7c1eb1ca","6278710","3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f",
 "15b63f7062dd51c688103bc94a31935d64574298","15b63f7","f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2","f5e76ef",
 "159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4","9e44f179874847c369589714d11e4745a37d5726","9e44f17",
 "8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4","8c4651f","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d3",
 "36925baae5644921d928475fb7de253ab37776fd","36925ba","80fde4b4462bc844b062c417a60634980ff70c55","80fde4b",
 "0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","SPEC-STALE","## STALE search (verbatim)",
 "count 0 `STALE`","count 0 `stale`","no stale token there to quote","count 4 `STALE`","count 5 `stale`",
 "AP-PRESENT: YES","5853721210","MemoryBaseAddress=",
 "RELEASE189-AUDIT.md","test-release189.py","RELEASE189-snapshot","RELEASE189 effect","30344 B","163 lines","16023 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged",
 "STOCKREADY40-AUDIT.md","test-stockready40.py","10266 B","137 lines","9827 B","fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","fc7953c","STALE: 0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","STOCK-READY.md","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0",
 "STOCKSESS38-AUDIT.md","test-stocksess38.py","14293 B","183 lines","11973 B",
 "PHOTOREC35-AUDIT.md","test-photorec35.py","12411 B","136 lines","7446 B","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","0 stale tokens",
 "PHONEREADY37-AUDIT.md","test-phoneready37.py","12446 B","154 lines","11133 B","45cb09838371c3630578f654411dc52fe5c5a62e","45cb098","602e99cc7348bc19f929ecffda51e51e50c3ee0b","602e99c",
 "52336 B","203 lines","11111 B","HANGSYNTH154-AUDIT.md","test-hangsynth154.py","HANGSYNTH155-AUDIT.md","test-hangsynth155.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V155: 4","LIVE-RESIDUALS-V154: 4","TREE-LEAVES: 14",
 "D154-01","D154-02","D153-01","D153-02","D152-01","D152-02","D151-01","D151-02","D150-01","D150-02","D149-01","D149-02","D148-01","D148-02","D147-01","D147-02","D146-01","D145-01","D145-02","D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth155","logs/phase-hangsynth155-*.log","logs/phase-hangsynth155-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PITGATE35-folded-v155","DEVSESS38-folded-v155","RELEASE189-snapshot","STOCKREADY40-carried-v154","STOCKSESS38-carried-v154","PHOTOREC35-carried-v153","PHONEREADY37-carried-v153",
 "PITGATE35-folded effect","PITGATE35 effect","DEVSESS38-folded effect","DEVSESS38 effect",
 "count 11 `STALE`","count 1 `stale`","No STALE token found","STALE list: none","STALE tokens: none",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE189-FOLDED","PITGATE35-FOLDED-V154","DEVSESS38-FOLDED-V154","STOCKREADY40-FOLDED-V155","STOCKSESS38-FOLDED-V155","PHOTOREC35-FOLDED-V155","PHONEREADY37-FOLDED-V155","PITGATE34-FOLDED-V155","DEVSESS37-FOLDED-V155"]:
        if bad in t: errs.append(f"BAD token at v155 (snapshot/carried only): {bad}")
    if t.count("| D155-01 |")!=1: errs.append(f"D155-01 rows={t.count('| D155-01 |')} want 1")
    if t.count("| D155-02 |")!=1: errs.append(f"D155-02 rows={t.count('| D155-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v154 §5 verbatim")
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
        livecheck("PITGATE35-AUDIT.md",["Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","67108864","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        livecheck("DEVSESS38-AUDIT.md",["SPEC-CURRENT","0 stale DEVSESS1 core tokens","0a1a50d0490fe816f3232a587f84af70e4927d56","284f6d29fdc953532a21600ef5806147f109bac4","BOOT-SIZE-NOT-FOUND","size=389","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        livecheck("RELEASE189-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","RUNBOOK-CURRENT"],required=False)
        livecheck("PHOTOREC35-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","15b63f7062dd51c688103bc94a31935d64574298"],required=False)
        livecheck("PHONEREADY37-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","45cb09838371c3630578f654411dc52fe5c5a62e","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"],required=False)
        livecheck("STOCKREADY40-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO"],required=False)
        livecheck("STOCKSESS38-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","0a1a50d0490fe816f3232a587f84af70e4927d56","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","CP-PRESENT: NO"],required=False)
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
