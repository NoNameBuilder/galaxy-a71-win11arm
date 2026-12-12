#!/usr/bin/env python3
"""test-hangsynth191.py — stdlib harness for acpi/HANGSYNTH191-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth191.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH191_AUDIT", ROOT/"acpi/HANGSYNTH191-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH190-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth191"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT","SPEC-STALE","PHOTO-STALE","RUNBOOK-STALE",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest pitgate closure words at v191","fold newest devsess closure words at v191","PITGATE47-or-absent","DEVSESS50-or-absent","PHOTOREC48-or-absent","RELEASE243-or-absent","STOCKREADY52-or-absent","STOCKSESS51-or-absent","PITGATE46-or-absent","DEVSESS49-or-absent",
 "PITGATE47-FOLDED-V191-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS50-FOLDED-V191-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY52-FOLDED-V190-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS51-FOLDED-V190-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC47-FOLDED-V189-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY49-FOLDED-V189-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE46-FOLDED-V188-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS49-FOLDED-V188-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PITGATE47 at v191","version folded DEVSESS50 at v191","versions folded PITGATE47-at-v191+DEVSESS50-at-v191","version folded STOCKREADY52 at v190","version folded STOCKSESS51 at v190","versions folded STOCKREADY52-at-v190+STOCKSESS51-at-v190","version folded PITGATE46 at v188","version folded DEVSESS49 at v188",
 "PITGATE47 folded v191 D191-01","DEVSESS50 folded v191 D191-02","D191-01","D191-02","D190-01","D190-02","D189-01","D189-02","D188-01","D188-02","D187-01","D187-02","D186-01","D186-02","D185-01","D185-02","D184-01","D184-02","D183-01","D183-02","D182-01","D182-02","D181-01","D181-02","D180-01","D180-02","D179-01","D179-02","D178-01","D178-02",
 "PITGATE47-AUDIT.md","test-pitgate47.py","10570 B","210 lines","8583 B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","389B","22f5a82",
 "DEVSESS50-AUDIT.md","test-devsess50.py","20804 B","169 lines","7165 B","22f5a8287764be60913a0e1199ef5286bfdf9cb9","78804753edcc5090b748c4ad85ee2f88d1893a62","7880475","F = 4096","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","≤ BOOT",
 "PHOTOREC48-AUDIT.md","test-photorec48.py","12203 B","135 lines","7412 B","gaps-not-stale","48 lines","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line",
 "RELEASE243-AUDIT.md","test-release243.py","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7","RELEASE243-AUDIT.md` PRESENT at snapshot",
 "PHOTOREC47-AUDIT.md","PHONEREADY49-AUDIT.md","STOCKREADY52-AUDIT.md","STOCKSESS51-AUDIT.md","PITGATE46-AUDIT.md","test-pitgate46.py","DEVSESS49-AUDIT.md","test-devsess49.py","10340 B","206 lines","20474 B","164 lines","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2","83b26d7",
 "65101 B","233 lines","16305 B","HANGSYNTH190-AUDIT.md","test-hangsynth190.py","HANGSYNTH191-AUDIT.md","test-hangsynth191.py",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5a9f9a653b970576cb4b732a6039686bdcc1090d","5a9f9a6","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","42 lines","SUPPLY-SOURCE-FOUND","STALE: 0",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","67108864","1564672","parsed_int","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7",
 "count 0 `STALE`","count 0 `stale`","count 8 `STALE`","count 12 `stale`","count 11 `STALE`","count 9 `STALE`","count 1 `stale`","count 4 `STALE`","count 5 `stale`","count 3 `STALE`","count 7 `stale`","no stale token there to quote there",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V191: 4","LIVE-RESIDUALS-V190: 4","LIVE-RESIDUALS-V189: 4","LIVE-RESIDUALS-V188: 4","LIVE-RESIDUALS-V187: 4","LIVE-RESIDUALS-V186: 4","LIVE-RESIDUALS-V185: 4","LIVE-RESIDUALS-V184: 4","LIVE-RESIDUALS-V183: 4","LIVE-RESIDUALS-V182: 4","LIVE-RESIDUALS-V181: 4","LIVE-RESIDUALS-V180: 4","LIVE-RESIDUALS-V179: 4","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth191","logs/phase-hangsynth191-*.log","logs/phase-hangsynth191-probe.log",
 "PITGATE47-folded effect","PITGATE47 effect","DEVSESS50-folded effect","DEVSESS50 effect","PHOTOREC48 effect","RELEASE243 effect","STOCKREADY52-carried effect","STOCKSESS51-carried effect","PITGATE46-carried effect","DEVSESS49-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PITGATE47-folded-v191","DEVSESS50-folded-v191","PHOTOREC48-snapshot-or-absent","RELEASE243-snapshot-or-absent","STOCKREADY52-folded-v190","STOCKSESS51-folded-v190","PHOTOREC47-folded-v189","PHONEREADY49-folded-v189","PITGATE46-folded-v188","DEVSESS49-folded-v188",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["PITGATE47-FOLDED-V190","DEVSESS50-FOLDED-V190","PHOTOREC48-FOLDED","RELEASE243-FOLDED","STOCKREADY52-FOLDED-V191","STOCKSESS51-FOLDED-V191"]:
        if bad in t: errs.append(f"BAD token at v191 (snapshot/carried only): {bad}")
    if t.count("| D191-01 |")!=1: errs.append(f"D191-01 rows={t.count('| D191-01 |')} want 1")
    if t.count("| D191-02 |")!=1: errs.append(f"D191-02 rows={t.count('| D191-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    for name in ["PITGATE47","DEVSESS50","PHOTOREC48","RELEASE243"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v190 §5 verbatim")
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
        livecheck("PITGATE47-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","1488896","1517568","1533952","1542144","1564672","PIT-BOOT-OVERSIZE"])
        livecheck("DEVSESS50-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","78804753edcc5090b748c4ad85ee2f88d1893a62","7880475","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","PIT-BOOT-OVERSIZE","PHOTO-CURRENT","F = 4096","BOOT_bytes = parsed_int × F"])
        livecheck("PHOTOREC48-AUDIT.md",["PHOTO-CURRENT","PHOTO-STALE","OUTCOME-CURRENT","SPEC-CURRENT","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","gaps-not-stale","BOOT-SIZE-NOT-FOUND","67108864","22f5a8287764be60913a0e1199ef5286bfdf9cb9","MemoryBaseAddress=","Exception at","SEC era","DXE era"])
        rp=ROOT/"RELEASE243-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE243-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)")
        if rp.exists():
            print("snapshot-or-absent PRESENT: RELEASE243-AUDIT.md (live tokens not asserted; snapshot-only)")
        livecheck("STOCKREADY52-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","SUPPLY-SOURCE-FOUND","SPEC-CURRENT","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5a9f9a653b970576cb4b732a6039686bdcc1090d","5a9f9a6","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4"])
        livecheck("STOCKSESS51-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","RUNBOOK-CURRENT","STALE: 0","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","5a9f9a653b970576cb4b732a6039686bdcc1090d","5a9f9a6","1da7ca692e6807399931b205906b8fea4625cb73","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","STOP until supplied","DL_CP_CSC_DXB1_COUNT=0","42 lines","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4"])
        livecheck("PITGATE46-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT"])
        livecheck("DEVSESS49-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","78804753edcc5090b748c4ad85ee2f88d1893a62","7880475","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2","83b26d7","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","PIT-BOOT-OVERSIZE","PHOTO-CURRENT","F = 4096","BOOT_bytes = parsed_int × F"])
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
