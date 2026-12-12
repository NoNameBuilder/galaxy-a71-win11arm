#!/usr/bin/env python3
"""test-hangsynth181.py — stdlib harness for acpi/HANGSYNTH181-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth181.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH181_AUDIT", ROOT/"acpi/HANGSYNTH181-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH180-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth181"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","OUTCOME-CURRENT",
 "STOCKREADY49 `RUNBOOK-CURRENT` probe `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`",
 "STOCKSESS48 `SPEC-CURRENT` probe `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` short `1e2bc1a`",
 "fold newest stockready closure words at v181","fold newest stocksess closure words at v181","STOCKREADY49-or-absent","STOCKSESS48-or-absent","PITGATE44-or-absent","RELEASE228-or-absent",
 "STOCKREADY49-FOLDED-V181-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS48-FOLDED-V181-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC44-FOLDED-V180-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY46-FOLDED-V180-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE43-FOLDED-V179-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS46-FOLDED-V179-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "STOCKREADY48-FOLDED-V178-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY45-FOLDED-V178-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PHOTOREC43-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY44-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY49 at v181","version folded STOCKSESS48 at v181","versions folded STOCKREADY49-at-v181+STOCKSESS48-at-v181","version folded PHOTOREC44 at v180","version folded PHONEREADY46 at v180","versions folded PHOTOREC44-at-v180+PHONEREADY46-at-v180",
 "STOCKREADY49 folded v181 D181-01","STOCKSESS48 folded v181 D181-02","D181-01","D181-02","PHOTOREC44 folded v180 D180-01","PHONEREADY46 folded v180 D180-02","D180-01","D180-02","D179-01","D179-02","D178-01","D178-02","D177-01","D177-02","D176-01","D176-02","D175-01","D175-02","D174-01","D174-02","D173-01","D173-02","D172-01","D172-02",
 "STOCKREADY49-AUDIT.md","test-stockready49.py","10540 B","146 lines","9965 B","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c","c4c2eed","42 lines",
 "STOCKSESS48-AUDIT.md","test-stocksess48.py","15033 B","194 lines","11961 B","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","1e2bc1a","02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91","STOP until supplied",
 "PITGATE44-AUDIT.md","test-pitgate44.py","9480 B","190 lines","8061 B","RELEASE228-AUDIT.md","test-release228.py","14411 B","RELEASE228-AUDIT.md` PRESENT at snapshot",
 "PHOTOREC44-AUDIT.md","test-photorec44.py","12935 B","149 lines","7767 B","48 lines","PHONEREADY46-AUDIT.md","test-phoneready46.py","11430 B","135 lines","10949 B","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","lines <=52 (got 52)","52 lines",
 "80299 B","257 lines","17795 B","HANGSYNTH180-AUDIT.md","test-hangsynth180.py","HANGSYNTH181-AUDIT.md","test-hangsynth181.py",
 "efb36023bb45727d245b83479d39736c3a5250cd","efb3602","90108f5aabf8acbd276bb27956e3c9510a58f085","90108f5","168450908fcc009dd38e9354535186e448ae90c5","1684509","cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STALE: 0","RUNBOOK-STALE","SPEC-STALE","PHOTO-STALE","gaps-not-stale","0 stale tokens","No STALE item",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "out/Mu-a71-boot12-fd12.img","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","MemoryProtectionSupport.c(529)","Gcd.c(2791)",
 "count 0 `STALE`","count 0 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 9 `STALE`","count 1 `stale`","no stale token there to quote there","No STALE token found","STALE list: none","STALE list: empty",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V181: 4","LIVE-RESIDUALS-V180: 4","LIVE-RESIDUALS-V179: 4","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth181","logs/phase-hangsynth181-*.log","logs/phase-hangsynth181-probe.log",
 "STOCKREADY49-folded effect","STOCKSESS48-folded effect","PHOTOREC44-carried effect","PHONEREADY46-carried effect","PITGATE44 effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY49-folded-v181","STOCKSESS48-folded-v181","PITGATE44-snapshot-or-absent","RELEASE228-snapshot-or-absent","PHOTOREC44-carried-v180","PHONEREADY46-carried-v180","PITGATE43-carried-v179","DEVSESS46-carried-v179","STOCKREADY48-carried-v178","PHONEREADY45-carried-v178",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE228-FOLDED","PITGATE44-FOLDED","STOCKREADY49-FOLDED-V180","STOCKSESS48-FOLDED-V180","PHOTOREC44-FOLDED-V181","PHONEREADY46-FOLDED-V181","RELEASE224-FOLDED","STOCKREADY49-FOLDED-V179"]:
        if bad in t: errs.append(f"BAD token at v181 (snapshot/carried only): {bad}")
    if t.count("| D181-01 |")!=1: errs.append(f"D181-01 rows={t.count('| D181-01 |')} want 1")
    if t.count("| D181-02 |")!=1: errs.append(f"D181-02 rows={t.count('| D181-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "STOCKREADY49-AUDIT.md` PRESENT at snapshot" not in t: errs.append("STOCKREADY49 PRESENT statement missing")
    if "STOCKSESS48-AUDIT.md` PRESENT at snapshot" not in t: errs.append("STOCKSESS48 PRESENT statement missing")
    if "RELEASE228-AUDIT.md` PRESENT at snapshot" not in t and "RELEASE228-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot" not in t: errs.append("RELEASE228 ABSENT-at-snapshot statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v180 §5 verbatim")
    seg=t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN")<4: errs.append("obsolete rows <4")
    def livecheck(name,toks):
        p=ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent ABSENT: {name}")
            return
        txt=p.read_text(encoding="utf-8",errors="replace")
        for tok in toks:
            if tok not in txt: errs.append(f"live {name} missing token: {tok}")
    if live:
        livecheck("STOCKREADY49-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","SPEC-CURRENT","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c","efb36023bb45727d245b83479d39736c3a5250cd","90108f5aabf8acbd276bb27956e3c9510a58f085","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","STALE list: none"])
        livecheck("STOCKSESS48-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","RUNBOOK-CURRENT","STALE: 0","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","1e2bc1a","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c","efb36023bb45727d245b83479d39736c3a5250cd","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","STALE list: none"])
        livecheck("PITGATE44-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
        rp=ROOT/"RELEASE228-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE228-AUDIT.md (snapshot §0 only, never a delta row)")
        livecheck("PHOTOREC44-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","SPEC-CURRENT","efb36023bb45727d245b83479d39736c3a5250cd","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","BOOT-SIZE-NOT-FOUND","67108864","0 stale tokens"])
        livecheck("PHONEREADY46-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","PHOTO-CURRENT","SPEC-CURRENT","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","BOOT-SIZE-NOT-FOUND","67108864"])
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
