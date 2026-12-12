#!/usr/bin/env python3
"""test-hangsynth163.py — stdlib harness for acpi/HANGSYNTH163-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth163.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH163_AUDIT", ROOT/"acpi/HANGSYNTH163-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH162-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth163"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (STOCKREADY43 RUNBOOK-CURRENT probe `665422da681519d4ce2d3dd39496efdf21e08213` short `665422d`; STOCKSESS41 SPEC-CURRENT probe `665422da681519d4ce2d3dd39496efdf21e08213` short `665422d`; flash STOP unchanged; stale quoted if any)",
 "fold newest stockready closure words at v163","fold newest stocksess closure words at v163",
 "STOCKREADY43-FOLDED-V163-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS41-FOLDED-V163-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC38-FOLDED-V162-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY40-FOLDED-V162-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE37-FOLDED-V161-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS40-FOLDED-V161-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY42-FOLDED-V160-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS40-FOLDED-V160-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC37-FOLDED-V159-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY39-FOLDED-V159-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE36-FOLDED-V158-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS39-FOLDED-V158-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY43 at v163","version folded STOCKSESS41 at v163","versions folded STOCKREADY43-at-v163+STOCKSESS41-at-v163","version folded PHOTOREC38 at v162","version folded PHONEREADY40 at v162","version folded PITGATE37 at v161","version folded DEVSESS40 at v161","version folded STOCKREADY42 at v160","version folded STOCKSESS40 at v160","version folded PHOTOREC37 at v159","version folded PHONEREADY39 at v159","version folded PITGATE36 at v158","version folded DEVSESS39 at v158",
 "STOCKREADY43 folded v163 D163-01","STOCKSESS41 folded v163 D163-02","folded v163 D163-01","folded v163 D163-02","D163-01","D163-02","PHOTOREC38 folded v162 D162-01","PHONEREADY40 folded v162 D162-02","D162-01","D162-02","PITGATE37 folded v161 D161-01","DEVSESS40 folded v161 D161-02","D161-01","D161-02",
 "STOCKREADY43-AUDIT.md","test-stockready43.py","11598 B","159 lines","10527 B",
 "STOCKSESS41-AUDIT.md","test-stocksess41.py","14526 B","187 lines","10874 B",
 "RELEASE201-AUDIT.md","test-release201.py","RELEASE201-snapshot","RELEASE201 effect","snapshot-or-absent","30041 B","153 lines","15240 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5",
 "PHOTOREC38-AUDIT.md","test-photorec38.py","13363 B","152 lines","7869 B",
 "PHONEREADY40-AUDIT.md","test-phoneready40.py","11562 B","140 lines","10804 B",
 "PITGATE37-AUDIT.md","test-pitgate37.py","9165 B","183 lines",
 "DEVSESS40-AUDIT.md","test-devsess40.py","19975 B","159 lines","6940 B",
 "STOCKREADY42-AUDIT.md","test-stockready42.py","11200 B","150 lines",
 "STOCKSESS40-AUDIT.md","test-stocksess40.py","13964 B","177 lines",
 "PHOTOREC37-AUDIT.md","test-photorec37.py","13012 B","146 lines","7726 B",
 "PHONEREADY39-AUDIT.md","test-phoneready39.py","11744 B","143 lines","11583 B",
 "PITGATE36-AUDIT.md","test-pitgate36.py","9156 B",
 "DEVSESS39-AUDIT.md","test-devsess39.py","19589 B","155 lines",
 "665422da681519d4ce2d3dd39496efdf21e08213","665422d","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","4742 B","046a34b9228f93cce79e75a876f78657bfd7aa2c","046a34b","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","cc7d3b7","5f90a4accbfacb0f80ce26c36d89a0763f912228","5f90a4a","feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","feb60d1","8aa079a3f3e44afeeba4351f2322b1c39e68e6ea","8aa079a","264f7b626ea32d810e3d61b95503499060a5b7e9","264f7b6",
 "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","OUTCOME-CURRENT","PRESENT (landed, 48 lines)","out/Mu-a71-boot12-fd12.img","5b82dc20…ae5db15","boot12-fd12 branches words-only, no next asset named","MemoryProtectionSupport.c(529)","Gcd.c(2791)","10cd638f…99dd0d","gaps-not-stale","4724 B","52 lines","lines <=52 (got 52)","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN",
 "SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","STALE: 0",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "Flash STOP unchanged:","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","BOOT_bytes` unknown",
 "0 stale DEVSESS1 core tokens","DEVSESS1 token to list","SPEC-STALE","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","heimdall flash --BOOT out/Mu-a71-boot-bisect.img","do not flash on an unstated conversion","AP-PRESENT: YES","5853721210","50958440",
 "count 0 `STALE`","count 0 `stale`","no stale token there to quote","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 4 `STALE`","count 5 `stale`","count 7 `STALE`","count 11 `STALE`","count 1 `stale`","count 9 `STALE`",
 "No STALE item live against","no STALE token found","STALE list: empty","No STALE token found","STALE list: none","not RUNBOOK-STALE","Not RUNBOOK-STALE","not SPEC-STALE","PHOTO-STALE","0 stale tokens",
 "64901 B","245 lines","12999 B","HANGSYNTH162-AUDIT.md","test-hangsynth162.py","HANGSYNTH163-AUDIT.md","test-hangsynth163.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V163: 4","LIVE-RESIDUALS-V162: 4","TREE-LEAVES: 14",
 "D163-01","D163-02","D162-01","D162-02","D161-01","D161-02","D160-01","D160-02","D159-01","D159-02","D158-01","D158-02","D157-01","D157-02","D156-01","D156-02","D155-01","D155-02","D154-01","D154-02","D153-01","D153-02","D152-01","D152-02","D151-01","D151-02","D150-01","D150-02","D149-01","D149-02","D148-01","D148-02","D147-01","D147-02","D146-01","D145-01","D145-02","D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth163","logs/phase-hangsynth163-*.log","logs/phase-hangsynth163-probe.log","STOCKREADY43-folded effect","STOCKSESS41-folded effect","STOCKREADY43 effect","STOCKSESS41 effect","PHOTOREC38-carried effect","PHONEREADY40-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY43-folded-v163","STOCKSESS41-folded-v163","RELEASE201-snapshot","PHOTOREC38-carried-v162","PHONEREADY40-carried-v162","PITGATE37-carried-v161","DEVSESS40-carried-v161","STOCKREADY42-carried-v160","STOCKSESS40-carried-v160","PHOTOREC37-carried-v159","PHONEREADY39-carried-v159","PITGATE36-carried-v158","DEVSESS39-carried-v158","PHOTOREC36-carried-v156","PHONEREADY38-carried-v156",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE201-FOLDED","STOCKREADY43-FOLDED-V162","STOCKSESS41-FOLDED-V162","PHOTOREC38-FOLDED-V163","PHONEREADY40-FOLDED-V163","PITGATE37-FOLDED-V163","DEVSESS40-FOLDED-V163","PHOTOREC37-FOLDED-V163","PHONEREADY39-FOLDED-V163","PITGATE36-FOLDED-V163","DEVSESS39-FOLDED-V163","STOCKREADY42-FOLDED-V163","STOCKSESS40-FOLDED-V163"]:
        if bad in t: errs.append(f"BAD token at v163 (snapshot/carried only): {bad}")
    if t.count("| D163-01 |")!=1: errs.append(f"D163-01 rows={t.count('| D163-01 |')} want 1")
    if t.count("| D163-02 |")!=1: errs.append(f"D163-02 rows={t.count('| D163-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v162 §5 verbatim")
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
        livecheck("STOCKREADY43-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","42 lines","665422da681519d4ce2d3dd39496efdf21e08213","665422d","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","No STALE token found","STALE list: none","not RUNBOOK-STALE"])
        livecheck("STOCKSESS41-AUDIT.md",["SPEC-CURRENT","STALE: 0","665422da681519d4ce2d3dd39496efdf21e08213","665422d","264f7b626ea32d810e3d61b95503499060a5b7e9","046a34b9228f93cce79e75a876f78657bfd7aa2c","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","No STALE token found","not SPEC-STALE"])
        livecheck("RELEASE201-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","67108864","RUNBOOK-CURRENT","SPEC-CURRENT"])
        livecheck("PHOTOREC38-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","SPEC-CURRENT","PRESENT (landed, 48 lines)","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","046a34b9228f93cce79e75a876f78657bfd7aa2c","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","67108864"])
        livecheck("PHONEREADY40-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","SPEC-CURRENT","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","046a34b9228f93cce79e75a876f78657bfd7aa2c","5f90a4accbfacb0f80ce26c36d89a0763f912228","SUPPLY-SOURCE-FOUND","size=389","BOOT-SIZE-NOT-FOUND","67108864","STALE list: empty","no STALE token found"])
        livecheck("PITGATE37-AUDIT.md",["Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","size=389","67108864","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","mtime_ns=1797012606081462440","measured-dump-governs","APPLICABLE-4096","feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","264f7b626ea32d810e3d61b95503499060a5b7e9"])
        livecheck("DEVSESS40-AUDIT.md",["SPEC-CURRENT","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","cc7d3b7","0 stale DEVSESS1 core tokens","389B","BOOT-SIZE-NOT-FOUND","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","45a46e7e0153881456d57857bda42b5ddef50dfe"])
        livecheck("PHOTOREC37-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","BOOT-SIZE-NOT-FOUND"])
        livecheck("PHONEREADY39-AUDIT.md",["RUNBOOK-CURRENT","PHOTO-CURRENT","SUPPLY-SOURCE-FOUND"])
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
