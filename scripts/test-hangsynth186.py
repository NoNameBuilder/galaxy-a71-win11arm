#!/usr/bin/env python3
"""test-hangsynth186.py — stdlib harness for acpi/HANGSYNTH186-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth186.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH186_AUDIT", ROOT/"acpi/HANGSYNTH186-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH185-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth186"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest photorec closure words at v186","fold newest phoneready closure words at v186","PHOTOREC46-or-absent","PHONEREADY48-or-absent","STOCKREADY51-or-absent","RELEASE236-or-absent","PITGATE45-or-absent","DEVSESS48-or-absent","PHOTOREC45-or-absent","PHONEREADY47-or-absent",
 "PHOTOREC46-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY48-FOLDED-V186-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE45-FOLDED-V185-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS48-FOLDED-V185-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY50-FOLDED-V184-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS49-FOLDED-V184-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC45-FOLDED-V183-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY47-FOLDED-V183-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE44-FOLDED-V182-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS47-FOLDED-V182-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY49-FOLDED-V181-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS48-FOLDED-V181-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC44-FOLDED-V180-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY46-FOLDED-V180-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE43-FOLDED-V179-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS46-FOLDED-V179-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "STOCKREADY48-FOLDED-V178-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY45-FOLDED-V178-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PHOTOREC43-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY44-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PHOTOREC46 at v186","version folded PHONEREADY48 at v186","versions folded PHOTOREC46-at-v186+PHONEREADY48-at-v186","version folded PITGATE45 at v185","version folded DEVSESS48 at v185","versions folded PITGATE45-at-v185+DEVSESS48-at-v185","version folded STOCKREADY50 at v184","version folded STOCKSESS49 at v184","versions folded STOCKREADY50-at-v184+STOCKSESS49-at-v184","version folded PHOTOREC45 at v183","version folded PHONEREADY47 at v183","version folded PITGATE44 at v182","version folded DEVSESS47 at v182",
 "PHOTOREC46 folded v186 D186-01","PHONEREADY48 folded v186 D186-02","D186-01","D186-02","PITGATE45 folded v185 D185-01","DEVSESS48 folded v185 D185-02","D185-01","D185-02","STOCKREADY50 folded v184 D184-01","STOCKSESS49 folded v184 D184-02","D184-01","D184-02","PHOTOREC45 folded v183 D183-01","PHONEREADY47 folded v183 D183-02","D183-01","D183-02","PITGATE44 folded v182 D182-01","DEVSESS47 folded v182 D182-02","D182-01","D182-02","D181-01","D181-02","D180-01","D180-02","D179-01","D179-02","D178-01","D178-02","D177-01","D177-02","D176-01","D176-02","D175-01","D175-02","D174-01","D174-02","D173-01","D173-02","D172-01","D172-02",
 "PHOTOREC46-AUDIT.md","test-photorec46.py","12891 B","147 lines","7681 B","PHOTO-STALE","gaps-not-stale","48 lines","OUTCOME-CURRENT","1c025a60d27608f4427fccb4072dd4f9fe483401","1c025a6","47-line","0 stale tokens","MemoryProtectionSupport.c(529)","Gcd.c(2791)",
 "PHONEREADY48-AUDIT.md","test-phoneready48.py","12672 B","151 lines","12492 B","e28abd0a2b9e58a7cf0b262728c19a219999fe2e","e28abd0","2651c077c5e64a976ab8f81b47167e13b2d0c94b","2651c07","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","lines <=52 (got 52)","AP-PRESENT: YES","RUNBOOK-STALE","STALE list: empty","STALE search","No STALE token found",
 "STOCKREADY51-AUDIT.md","test-stockready51.py","11025 B","155 lines","10188 B","STOCKREADY51-AUDIT.md` PRESENT at snapshot","STOCKREADY51-or-absent",
 "RELEASE236-AUDIT.md","test-release236.py","29302 B","152 lines","14562 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7","RELEASE236-AUDIT.md` PRESENT at snapshot",
 "PITGATE45-AUDIT.md","test-pitgate45.py","9941 B","198 lines","8260 B","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs",
 "DEVSESS48-AUDIT.md","test-devsess48.py","19986 B","158 lines","6888 B","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2","83b26d7","0 stale DEVSESS1 core tokens","SPEC-STALE",
 "STOCKREADY50-AUDIT.md","test-stockready50.py","10859 B","152 lines","10129 B","052739acc5e0033be362b0cd9f55ceedf240a307","052739a","RUNBOOK-STALE","STALE list: none","STALE: 0","42 lines","SLOT-ORDER-PROVEN","SUPPLY-SOURCE-FOUND",
 "STOCKSESS49-AUDIT.md","test-stocksess49.py","16093 B","214 lines","12087 B","No STALE token found","DL_CP_CSC_DXB1_COUNT=0","STOP until supplied",
 "PHOTOREC45-AUDIT.md","test-photorec45.py","12482 B","140 lines","2651c077c5e64a976ab8f81b47167e13b2d0c94b","2651c07","0 stale tokens",
 "PHONEREADY47-AUDIT.md","test-phoneready47.py","11938 B","142 lines","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","lines <=52 (got 52)","AP-PRESENT: YES","STALE list: empty",
 "PITGATE44-AUDIT.md","9480 B",
 "DEVSESS47-AUDIT.md","20252 B","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","1e2bc1a",
 "63586 B","249 lines","16667 B","HANGSYNTH185-AUDIT.md","test-hangsynth185.py","HANGSYNTH186-AUDIT.md","test-hangsynth186.py",
 "efb36023bb45727d245b83479d39736c3a5250cd","efb3602",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","No STALE item","No STALE token found",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","16384×4096","BOOT_bytes=67108864","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "out/Mu-a71-boot12-fd12.img","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","MemoryProtectionSupport.c(529)","Gcd.c(2791)",
 "count 0 `STALE`","count 0 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 4 `STALE`","count 5 `stale`","count 11 `STALE`","count 9 `STALE`","count 9 `stale`","count 1 `stale`","no stale token there to quote there","STALE search",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V186: 4","LIVE-RESIDUALS-V185: 4","LIVE-RESIDUALS-V184: 4","LIVE-RESIDUALS-V183: 4","LIVE-RESIDUALS-V182: 4","LIVE-RESIDUALS-V181: 4","LIVE-RESIDUALS-V180: 4","LIVE-RESIDUALS-V179: 4","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth186","logs/phase-hangsynth186-*.log","logs/phase-hangsynth186-probe.log",
 "PHOTOREC46-folded effect","PHONEREADY48-folded effect","PHOTOREC46 effect","PHONEREADY48 effect","STOCKREADY51 effect","RELEASE236 effect","PITGATE45-carried effect","DEVSESS48-carried effect","PHOTOREC45-carried effect","PHONEREADY47-carried effect","PITGATE44-carried effect","DEVSESS47-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PHOTOREC46-folded-v186","PHONEREADY48-folded-v186","STOCKREADY51-snapshot-or-absent","RELEASE236-snapshot-or-absent","PITGATE45-carried-v185","DEVSESS48-carried-v185","STOCKREADY50-carried-v184","STOCKSESS49-carried-v184","PHOTOREC45-carried-v183","PHONEREADY47-carried-v183","PITGATE44-carried-v182","DEVSESS47-carried-v182","PITGATE43-carried-v179","DEVSESS46-carried-v179","STOCKREADY48-carried-v178","PHONEREADY45-carried-v178",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["STOCKREADY51-FOLDED","RELEASE236-FOLDED","PHONEREADY48-FOLDED-V185","PITGATE45-FOLDED-V186","DEVSESS48-FOLDED-V186","PHOTOREC45-FOLDED-V186","PHONEREADY47-FOLDED-V186"]:
        if bad in t: errs.append(f"BAD token at v186 (snapshot/carried only): {bad}")
    # PHOTOREC46-FOLDED-V186 is the new correct token; PHOTOREC46-FOLDED-V185 would be bad
    if "PHOTOREC46-FOLDED-V185" in t: errs.append("BAD token PHOTOREC46-FOLDED-V185")
    if t.count("| D186-01 |")!=1: errs.append(f"D186-01 rows={t.count('| D186-01 |')} want 1")
    if t.count("| D186-02 |")!=1: errs.append(f"D186-02 rows={t.count('| D186-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "PHOTOREC46-AUDIT.md` PRESENT at snapshot" not in t: errs.append("PHOTOREC46 PRESENT statement missing")
    if "PHONEREADY48-AUDIT.md` PRESENT at snapshot" not in t: errs.append("PHONEREADY48 PRESENT statement missing")
    if "STOCKREADY51-AUDIT.md` PRESENT at snapshot" not in t: errs.append("STOCKREADY51 PRESENT statement missing")
    if "RELEASE236-AUDIT.md` PRESENT at snapshot" not in t: errs.append("RELEASE236 PRESENT statement missing")
    if "PITGATE45-AUDIT.md` PRESENT at snapshot" not in t: errs.append("PITGATE45 PRESENT statement missing")
    if "DEVSESS48-AUDIT.md` PRESENT at snapshot" not in t: errs.append("DEVSESS48 PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v185 §5 verbatim")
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
        livecheck("PHOTOREC46-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","SPEC-CURRENT","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2","83b26d7","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","gaps-not-stale","BOOT-SIZE-NOT-FOUND","67108864","MemoryBaseAddress=","Exception at","SEC era","DXE era","1c025a60d27608f4427fccb4072dd4f9fe483401","1c025a6"])
        livecheck("PHONEREADY48-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE list: empty","no STALE token found","PHOTO-CURRENT","SPEC-CURRENT","e28abd0a2b9e58a7cf0b262728c19a219999fe2e","e28abd0","1c025a60d27608f4427fccb4072dd4f9fe483401","2651c077c5e64a976ab8f81b47167e13b2d0c94b","052739acc5e0033be362b0cd9f55ceedf240a307","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","BOOT-SIZE-NOT-FOUND","67108864","1517568","size=389","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        rp=ROOT/"STOCKREADY51-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: STOCKREADY51-AUDIT.md (snapshot §0 only, never a delta row)")
        livecheck("STOCKREADY51-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","STALE list: none","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","SPEC-CURRENT","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","e28abd0a2b9e58a7cf0b262728c19a219999fe2e"])
        rp2=ROOT/"RELEASE236-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp2.exists() else 'ABSENT'}: RELEASE236-AUDIT.md (snapshot §0 only, never a delta row)")
        livecheck("RELEASE236-AUDIT.md",["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7","BOOT-SIZE-NOT-FOUND","67108864","389B","PHOTO-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT"])
        livecheck("PITGATE45-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","052739acc5e0033be362b0cd9f55ceedf240a307","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2"])
        livecheck("DEVSESS48-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2","83b26d7","2651c077c5e64a976ab8f81b47167e13b2d0c94b","2651c07","052739acc5e0033be362b0cd9f55ceedf240a307","052739a","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","1e2bc1a","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","1517568","0 stale DEVSESS1 core tokens","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        livecheck("STOCKREADY50-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","STALE list: none","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","SPEC-CURRENT","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","052739acc5e0033be362b0cd9f55ceedf240a307","2651c077c5e64a976ab8f81b47167e13b2d0c94b","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4"])
        livecheck("STOCKSESS49-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","STALE: 0","STALE list: none","No STALE token found","RUNBOOK-CURRENT","052739acc5e0033be362b0cd9f55ceedf240a307","2651c077c5e64a976ab8f81b47167e13b2d0c94b","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","STOP until supplied"])
        livecheck("PHOTOREC45-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","SPEC-CURRENT","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","gaps-not-stale","0 stale tokens","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","2651c077c5e64a976ab8f81b47167e13b2d0c94b"])
        livecheck("PHONEREADY47-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE list: empty","PHOTO-CURRENT","SPEC-CURRENT","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","2651c077c5e64a976ab8f81b47167e13b2d0c94b","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","BOOT-SIZE-NOT-FOUND","67108864","1517568","size=389","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        livecheck("PITGATE44-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5"])
        livecheck("DEVSESS47-AUDIT.md",["SPEC-CURRENT","PHOTO-CURRENT","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","389B","BOOT-SIZE-NOT-FOUND","67108864","1517568","AP-PRESENT: YES","5853721210","0 stale DEVSESS1 core tokens"])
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
