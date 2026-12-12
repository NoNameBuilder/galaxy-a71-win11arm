#!/usr/bin/env python3
"""test-hangsynth187.py — stdlib harness for acpi/HANGSYNTH187-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth187.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH187_AUDIT", ROOT/"acpi/HANGSYNTH187-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH186-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth187"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest stockready closure words at v187","fold newest stocksess closure words at v187","STOCKREADY51-or-absent","STOCKSESS50-or-absent","PITGATE46-or-absent","RELEASE238-or-absent","PHOTOREC46-or-absent","PHONEREADY48-or-absent",
 "STOCKREADY51-FOLDED-V187-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS50-FOLDED-V187-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE45-FOLDED-V185-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS48-FOLDED-V185-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY50-FOLDED-V184-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS49-FOLDED-V184-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY51 at v187","version folded STOCKSESS50 at v187","versions folded STOCKREADY51-at-v187+STOCKSESS50-at-v187","version folded PHOTOREC46 at v186","version folded PHONEREADY48 at v186","versions folded PHOTOREC46-at-v186+PHONEREADY48-at-v186",
 "STOCKREADY51 folded v187 D187-01","STOCKSESS50 folded v187 D187-02","D187-01","D187-02","PHOTOREC46 folded v186 D186-01","PHONEREADY48 folded v186 D186-02","D186-01","D186-02","D185-01","D185-02","D184-01","D184-02","D183-01","D183-02","D182-01","D182-02","D181-01","D181-02","D180-01","D180-02","D179-01","D179-02","D178-01","D178-02",
 "STOCKREADY51-AUDIT.md","test-stockready51.py","11025 B","155 lines","10188 B","RUNBOOK-STALE","STALE list: none","STALE: 0",
 "STOCKSESS50-AUDIT.md","test-stocksess50.py","16323 B","218 lines","10746 B","1da7ca692e6807399931b205906b8fea4625cb73","1da7ca6","SPEC-STALE","No STALE token found","STOP until supplied","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","SUPER-PRESENT","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND",
 "PITGATE46-AUDIT.md","test-pitgate46.py","10340 B","206 lines","8472 B","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs",
 "RELEASE238-AUDIT.md","test-release238.py","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7","RELEASE238-AUDIT.md` PRESENT at snapshot",
 "PHOTOREC46-AUDIT.md","test-photorec46.py","12891 B","147 lines","gaps-not-stale","48 lines","1c025a60d27608f4427fccb4072dd4f9fe483401","1c025a6","PHOTO-STALE",
 "PHONEREADY48-AUDIT.md","test-phoneready48.py","12672 B","151 lines","e28abd0a2b9e58a7cf0b262728c19a219999fe2e","e28abd0","lines <=52 (got 52)","STALE list: empty",
 "68940 B","259 lines","18899 B","HANGSYNTH186-AUDIT.md","test-hangsynth186.py","HANGSYNTH187-AUDIT.md","test-hangsynth187.py",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","052739acc5e0033be362b0cd9f55ceedf240a307","052739a","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","42 lines","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","16384×4096","BOOT_bytes=67108864","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
 "count 0 `STALE`","count 0 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 9 `STALE`","count 1 `stale`","no stale token there to quote there",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V187: 4","LIVE-RESIDUALS-V186: 4","LIVE-RESIDUALS-V185: 4","LIVE-RESIDUALS-V184: 4","LIVE-RESIDUALS-V183: 4","LIVE-RESIDUALS-V182: 4","LIVE-RESIDUALS-V181: 4","LIVE-RESIDUALS-V180: 4","LIVE-RESIDUALS-V179: 4","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth187","logs/phase-hangsynth187-*.log","logs/phase-hangsynth187-probe.log",
 "STOCKREADY51-folded effect","STOCKSESS50-folded effect","STOCKREADY51 effect","STOCKSESS50 effect","PITGATE46 effect","RELEASE238 effect","PHOTOREC46-carried effect","PHONEREADY48-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY51-folded-v187","STOCKSESS50-folded-v187","PITGATE46-snapshot-or-absent","RELEASE238-snapshot-or-absent","PHOTOREC46-carried-v186","PHONEREADY48-carried-v186","PITGATE45-carried-v185","DEVSESS48-carried-v185","STOCKREADY50-carried-v184","STOCKSESS49-carried-v184",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["STOCKREADY51-FOLDED-V186","STOCKSESS50-FOLDED-V186","PHOTOREC46-FOLDED-V187","PHONEREADY48-FOLDED-V187","PITGATE46-FOLDED","RELEASE238-FOLDED"]:
        if bad in t: errs.append(f"BAD token at v187 (snapshot/carried only): {bad}")
    if t.count("| D187-01 |")!=1: errs.append(f"D187-01 rows={t.count('| D187-01 |')} want 1")
    if t.count("| D187-02 |")!=1: errs.append(f"D187-02 rows={t.count('| D187-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    for name in ["STOCKREADY51","STOCKSESS50","PITGATE46","RELEASE238"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v186 §5 verbatim")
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
        livecheck("STOCKREADY51-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","STALE list: none","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","SPEC-CURRENT","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","e28abd0a2b9e58a7cf0b262728c19a219999fe2e","052739acc5e0033be362b0cd9f55ceedf240a307"])
        livecheck("STOCKSESS50-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","STALE: 0","STALE list: none","No STALE token found","RUNBOOK-CURRENT","1da7ca692e6807399931b205906b8fea4625cb73","1da7ca6","e28abd0a2b9e58a7cf0b262728c19a219999fe2e","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","STOP until supplied","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339"])
        livecheck("PITGATE46-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","1da7ca692e6807399931b205906b8fea4625cb73","1488896","1517568","1533952","1542144","1564672","PIT-BOOT-OVERSIZE"])
        rp=ROOT/"RELEASE238-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE238-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)")
        livecheck("RELEASE238-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND","67108864","389B","PHOTO-CURRENT","RUNBOOK-CURRENT"])
        livecheck("PHOTOREC46-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","SPEC-CURRENT","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","gaps-not-stale","BOOT-SIZE-NOT-FOUND","67108864","1c025a60d27608f4427fccb4072dd4f9fe483401"])
        livecheck("PHONEREADY48-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE list: empty","PHOTO-CURRENT","SPEC-CURRENT","e28abd0a2b9e58a7cf0b262728c19a219999fe2e","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","CP-PRESENT: NO","slot readiness 2/4","BOOT-SIZE-NOT-FOUND","67108864","size=389"])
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
