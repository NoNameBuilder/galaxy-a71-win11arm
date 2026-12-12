#!/usr/bin/env python3
"""test-hangsynth152.py — stdlib harness for acpi/HANGSYNTH152-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth152.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH152_AUDIT", ROOT/"acpi/HANGSYNTH152-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH151-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth152"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (PITGATE34 389B rc2 STOP; DEVSESS37 SPEC-CURRENT; flash STOP unchanged; stale quoted if any)",
 "fold newest pitgate closure words at v152","fold newest devsess closure words at v152",
 "PITGATE34-FOLDED-V152-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS37-FOLDED-V152-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PITGATE34 at v152","version folded DEVSESS37 at v152","versions folded PITGATE34-at-v152+DEVSESS37-at-v152",
 "PITGATE34 folded v152 D152-01","DEVSESS37 folded v152 D152-02","folded v152 D152-01","folded v152 D152-02","D152-01","D152-02",
 "PITGATE34-AUDIT.md","test-pitgate34.py","8884 B","179 lines","7735 B",
 "DEVSESS37-AUDIT.md","test-devsess37.py","20098 B","164 lines","6989 B",
 "Flash STOP unchanged:","389B","rc=2","size=389","mtime_ns=1797012606081462440","67108864","16384 × 4096 = 67108864","APPLICABLE-4096",
 "1488896","1517568","1533952","1542144","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "SPEC-CURRENT","0 stale DEVSESS1 core tokens","284f6d29fdc953532a21600ef5806147f109bac4","284f6d2",
 "f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2","f5e76ef","627871049c702d252f444767e810e6df7c1eb1ca","6278710",
 "3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f","159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4",
 "9e44f179874847c369589714d11e4745a37d5726","9e44f17","8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4","8c4651f",
 "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d3","36925baae5644921d928475fb7de253ab37776fd","36925ba",
 "80fde4b4462bc844b062c417a60634980ff70c55","80fde4b","exit 2","PITGATE34",
 "count 0 `STALE`","count 0 `stale`","no stale token there to quote","count 4 `STALE`","count 5 `stale`","No `STALE` DEVSESS1 token to list","SPEC-STALE",
 "RELEASE185-AUDIT.md","test-release185.py","RELEASE185-snapshot","RELEASE185 effect","30459 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged",
 "STOCKREADY39-AUDIT.md","test-stockready39.py","9645 B","127 lines","9493 B","RUNBOOK-CURRENT","D151-01",
 "STOCKSESS37-AUDIT.md","test-stocksess37.py","14239 B","181 lines","11839 B","D151-02",
 "PITGATE33-AUDIT.md","test-pitgate33.py","8879 B","7735 B","D149-01",
 "DEVSESS36-AUDIT.md","test-devsess36.py","19731 B","159 lines","6879 B","D149-02",
 "RELEASE183-AUDIT.md","test-release183.py","RELEASE183-snapshot","30738 B","165 lines","16306 B",
 "115591 B","508 lines","37231 B","HANGSYNTH151-AUDIT.md","test-hangsynth151.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V152: 4","LIVE-RESIDUALS-V151: 4","TREE-LEAVES: 14",
 "D151-01","D151-02","D150-01","D150-02","D149-01","D149-02","D148-01","D148-02","D147-01","D147-02","D146-01","D145-01","D145-02","D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth152","logs/phase-hangsynth152-*.log","logs/phase-hangsynth152-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PITGATE34-folded-v152","DEVSESS37-folded-v152","RELEASE185-snapshot","STOCKREADY39-carried-v151","STOCKSESS37-carried-v151",
 "PITGATE34-folded effect","PITGATE34 effect","DEVSESS37-folded effect","DEVSESS37 effect",
 "PHOTO-CURRENT",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE185-FOLDED","PITGATE33-FOLDED-V152","DEVSESS36-FOLDED-V152","STOCKREADY39-FOLDED-V152","STOCKSESS37-FOLDED-V152","RELEASE183-FOLDED","HEALTH192-FOLDED"]:
        if bad in t: errs.append(f"BAD token at v152 (snapshot/carried only): {bad}")
    if t.count("| D152-01 |")!=1: errs.append(f"D152-01 rows={t.count('| D152-01 |')} want 1")
    if t.count("| D152-02 |")!=1: errs.append(f"D152-02 rows={t.count('| D152-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v151 §5 verbatim")
    seg=t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN")<4: errs.append("obsolete rows <4")
    def live(name,toks,required=True):
        p=ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent ABSENT: {name}")
            if required: errs.append(f"live missing: {name}")
            return
        txt=p.read_text(encoding="utf-8",errors="replace")
        for tok in toks:
            if tok not in txt: errs.append(f"live {name} missing token: {tok}")
    if live:
        live("PITGATE34-AUDIT.md",["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","389B","67108864","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        live("DEVSESS37-AUDIT.md",["SPEC-CURRENT","0 stale DEVSESS1 core tokens","284f6d29fdc953532a21600ef5806147f109bac4","BOOT-SIZE-NOT-FOUND","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        live("STOCKREADY39-AUDIT.md",["RUNBOOK-CURRENT"],required=False)
        live("STOCKSESS37-AUDIT.md",["SPEC-CURRENT"],required=False)
        live("RELEASE185-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5"],required=False)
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
