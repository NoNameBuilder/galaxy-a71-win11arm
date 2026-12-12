#!/usr/bin/env python3
"""test-hangsynth194.py — stdlib harness for acpi/HANGSYNTH194-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth194.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH194_AUDIT", ROOT/"acpi/HANGSYNTH194-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH193-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth194"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","RUNBOOK-CURRENT","SPEC-CURRENT","SPEC-STALE","PHOTO-STALE","RUNBOOK-STALE","PHOTO-CURRENT",
 "BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "fold newest pitgate closure words at v194","fold newest devsess closure words at v194","PITGATE48-or-absent","DEVSESS51-or-absent","PHOTOREC49-or-absent","RELEASE247-or-absent","STOCKREADY53-or-absent","STOCKSESS52-or-absent","PHOTOREC48-or-absent","PHONEREADY50-or-absent","PITGATE47-or-absent","STOCKREADY52-or-absent","STOCKSESS51-or-absent",
 "PITGATE48-FOLDED-V194-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS51-FOLDED-V194-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY53-FOLDED-V193-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS52-FOLDED-V193-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHOTOREC48-FOLDED-V192-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY50-FOLDED-V192-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE47-FOLDED-V191-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY52-FOLDED-V190-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS51-FOLDED-V190-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PITGATE48 at v194","version folded DEVSESS51 at v194","versions folded PITGATE48-at-v194+DEVSESS51-at-v194","version folded STOCKREADY53 at v193","version folded STOCKSESS52 at v193","versions folded STOCKREADY53-at-v193+STOCKSESS52-at-v193","version folded PHOTOREC48 at v192","version folded PHONEREADY50 at v192","versions folded PHOTOREC48-at-v192+PHONEREADY50-at-v192","version folded PITGATE47 at v191","version folded STOCKREADY52 at v190","version folded STOCKSESS51 at v190",
 "PITGATE48 folded v194 D194-01","DEVSESS51 folded v194 D194-02","D194-01","D194-02","D193-01","D193-02","D192-01","D192-02","D191-01","D190-01","D190-02","D189-01","D189-02","D188-01","D188-02",
 "PITGATE48-AUDIT.md","test-pitgate48.py","11293 B","223 lines","8848 B","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf",
 "DEVSESS51-AUDIT.md","test-devsess51.py","21298 B","175 lines","7337 B","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","31625b1","F = 4096","BOOT_bytes = parsed_int × F",
 "PHOTOREC49-AUDIT.md","test-photorec49.py","12506 B","140 lines","7501 B",
 "RELEASE247-AUDIT.md","test-release247.py","30383 B","152 lines","14561 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7","RELEASE247-AUDIT.md` PRESENT at snapshot",
 "STOCKREADY53-AUDIT.md","test-stockready53.py","14131 B","209 lines","11677 B","42 lines","SUPPLY-SOURCE-FOUND","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","5853721210","50958440","STALE: 0","STOP until supplied",
 "STOCKSESS52-AUDIT.md","test-stocksess52.py","17037 B","228 lines","11046 B",
 "PHOTOREC48-AUDIT.md","test-photorec48.py","12203 B","48 lines","gaps-not-stale","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
 "PHONEREADY50-AUDIT.md","test-phoneready50.py","10892 B","52 lines","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","AP-PRESENT: YES",
 "PITGATE47-AUDIT.md","test-pitgate47.py","10570 B","DEVSESS50-AUDIT.md","test-devsess50.py","PIT-BOOT-OVERSIZE","≤ BOOT",
 "73072 B","232 lines","13165 B","HANGSYNTH193-AUDIT.md","test-hangsynth193.py","HANGSYNTH194-AUDIT.md","test-hangsynth194.py",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","16384×4096","BOOT_bytes=67108864","1488896","1533952","1542144","67108864","1564672","parsed_int","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7",
 "count 0 `STALE`","count 0 `stale`","count 4 `STALE`","count 5 `stale`","count 8 `STALE`","count 12 `stale`","count 13 `stale`","count 11 `STALE`","count 9 `STALE`","count 1 `stale`","count 10 `STALE`","count 3 `stale`","no stale token there to quote there",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V194: 4","LIVE-RESIDUALS-V193: 4","LIVE-RESIDUALS-V192: 4","LIVE-RESIDUALS-V191: 4","LIVE-RESIDUALS-V190: 4","LIVE-RESIDUALS-V189: 4","LIVE-RESIDUALS-V188: 4","LIVE-RESIDUALS-V187: 4","LIVE-RESIDUALS-V186: 4","LIVE-RESIDUALS-V185: 4","LIVE-RESIDUALS-V184: 4","LIVE-RESIDUALS-V183: 4","LIVE-RESIDUALS-V182: 4","LIVE-RESIDUALS-V181: 4","LIVE-RESIDUALS-V180: 4","LIVE-RESIDUALS-V179: 4","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth194","logs/phase-hangsynth194-*.log","logs/phase-hangsynth194-probe.log",
 "PITGATE48-folded effect","PITGATE48 effect","DEVSESS51-folded effect","DEVSESS51 effect","PHOTOREC49 effect","RELEASE247 effect","STOCKREADY53-carried effect","STOCKREADY53 effect","STOCKSESS52-carried effect","STOCKSESS52 effect","PHOTOREC48-carried effect","PHONEREADY50-carried effect","PITGATE47-carried effect","DEVSESS50-carried effect","STOCKREADY52-carried effect","STOCKSESS51-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PITGATE48-folded-v194","DEVSESS51-folded-v194","PHOTOREC49-snapshot-or-absent","RELEASE247-snapshot-or-absent","STOCKREADY53-folded-v193","STOCKSESS52-folded-v193","PHOTOREC48-folded-v192","PHONEREADY50-folded-v192","PITGATE47-folded-v191","STOCKREADY52-folded-v190","STOCKSESS51-folded-v190",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["STOCKREADY53-FOLDED-V194","STOCKSESS52-FOLDED-V194","PHOTOREC49-FOLDED","RELEASE247-FOLDED","PHOTOREC48-FOLDED-V194","PHONEREADY50-FOLDED-V194","PITGATE48-FOLDED-V193","DEVSESS51-FOLDED-V193"]:
        if bad in t: errs.append(f"BAD token at v194 (folded/carried mislabel): {bad}")
    if t.count("| D194-01 |")!=1: errs.append(f"D194-01 rows={t.count('| D194-01 |')} want 1")
    if t.count("| D194-02 |")!=1: errs.append(f"D194-02 rows={t.count('| D194-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    for name in ["PITGATE48","DEVSESS51","PHOTOREC49","RELEASE247"]:
        if f"{name}-AUDIT.md` PRESENT at snapshot" not in t: errs.append(f"{name} PRESENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v193 §5 verbatim")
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
        livecheck("PITGATE48-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-CURRENT","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","1488896","1517568","1533952","1542144","1564672","PIT-BOOT-OVERSIZE"])
        livecheck("DEVSESS51-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea","c9a00b1","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","31625b1","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","F = 4096","BOOT_bytes = parsed_int × F","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","1564672","PIT-BOOT-OVERSIZE"])
        for snap in ["PHOTOREC49-AUDIT.md","RELEASE247-AUDIT.md"]:
            rp=ROOT/snap
            print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: {snap} (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)")
            if rp.exists():
                print(f"snapshot-or-absent PRESENT: {snap} (live tokens not asserted; snapshot-only)")
        livecheck("STOCKREADY53-AUDIT.md",["RUNBOOK-CURRENT","RUNBOOK-STALE","STALE: 0","SUPPLY-SOURCE-FOUND","SPEC-CURRENT","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","31625b1","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4"])
        livecheck("STOCKSESS52-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","RUNBOOK-CURRENT","STALE: 0","22f5a8287764be60913a0e1199ef5286bfdf9cb9","22f5a82","5a9f9a653b970576cb4b732a6039686bdcc1090d","5a9f9a6","954e2cfba64019f82c70ec0ead31e60fdf25ffc0","954e2cf","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","STOP until supplied","42 lines","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","5853721210","50958440"])
        livecheck("PHOTOREC48-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","SPEC-CURRENT","48 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","gaps-not-stale","BOOT-SIZE-NOT-FOUND","67108864","22f5a8287764be60913a0e1199ef5286bfdf9cb9"])
        livecheck("PHONEREADY50-AUDIT.md",["RUNBOOK-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","31625b10a5c3c1c4945df1c90d28f764ba30c9ce","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","52 lines","BOOT-SIZE-NOT-FOUND","67108864"])
        livecheck("PITGATE47-AUDIT.md",["Flash STOP unchanged","389B","size=389","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","SPEC-CURRENT"])
        livecheck("DEVSESS50-AUDIT.md",["SPEC-CURRENT","22f5a8287764be60913a0e1199ef5286bfdf9cb9","389B","BOOT-SIZE-NOT-FOUND","67108864","F = 4096","BOOT_bytes = parsed_int × F"])
        livecheck("STOCKREADY52-AUDIT.md",["RUNBOOK-CURRENT","STALE: 0","SUPPLY-SOURCE-FOUND","SPEC-CURRENT","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
        livecheck("STOCKSESS51-AUDIT.md",["SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","22f5a8287764be60913a0e1199ef5286bfdf9cb9","42 lines","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4"])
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
