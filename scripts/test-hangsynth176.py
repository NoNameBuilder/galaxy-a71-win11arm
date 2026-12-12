#!/usr/bin/env python3
"""test-hangsynth176.py — stdlib harness for acpi/HANGSYNTH176-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth176.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH176_AUDIT", ROOT/"acpi/HANGSYNTH176-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH175-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth176"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT",
 "versions folded (PITGATE42 `Flash STOP unchanged` probe `168450908fcc009dd38e9354535186e448ae90c5`",
 "DEVSESS45 `SPEC-CURRENT` probe `02b8b911b30f575552769d24127ce2cc0b00c618` short `02b8b91`",
 "fold newest pitgate closure words at v176","fold newest devsess closure words at v176","PITGATE42-or-absent","DEVSESS45-or-absent","RELEASE217-or-absent","SPEC-CURRENT` if present",
 "PITGATE42-FOLDED-V176-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS45-FOLDED-V176-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "STOCKREADY47-FOLDED-V175-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS45-FOLDED-V175-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PHOTOREC42-FOLDED-V174-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE41-FOLDED-V173-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS44-FOLDED-V173-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PITGATE42 at v176","version folded DEVSESS45 at v176","versions folded PITGATE42-at-v176+DEVSESS45-at-v176",
 "version folded STOCKREADY47 at v175","version folded STOCKSESS45 at v175","version folded PITGATE41 at v173","version folded DEVSESS44 at v173",
 "PITGATE42 folded v176 D176-01","DEVSESS45 folded v176 D176-02","D176-01","D176-02",
 "STOCKREADY47 folded v175 D175-01","STOCKSESS45 folded v175 D175-02","D175-01","D175-02","D174-01","D174-02","D173-01","D173-02","D172-01","D172-02",
 "PITGATE42-AUDIT.md","test-pitgate42.py","9177 B","184 lines","7935 B",
 "DEVSESS45-AUDIT.md","test-devsess45.py","19504 B","153 lines","6775 B","02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91","0 stale DEVSESS1 core tokens","No STALE DEVSESS1 token to list","not `SPEC-STALE`",
 "RELEASE217-AUDIT.md","29829 B","150 lines","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7",
 "168450908fcc009dd38e9354535186e448ae90c5","1684509","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6",
 "cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","5052183091236757247c70d546acdd4816f83e7a","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","CP-PRESENT: NO","slot readiness 2/4","STALE: 0","RUNBOOK-STALE","SPEC-STALE","PHOTO-STALE",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585","c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "count 0 `STALE`","count 0 `stale`","count 4 `STALE`","count 5 `stale`","count 11 `STALE`","count 9 `STALE`","count 1 `stale`","no stale token there to quote there","No STALE token found","STALE list: none",
 "79086 B","271 lines","20871 B","HANGSYNTH175-AUDIT.md","test-hangsynth175.py","HANGSYNTH176-AUDIT.md","test-hangsynth176.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth176","logs/phase-hangsynth176-*.log","logs/phase-hangsynth176-probe.log",
 "PITGATE42-folded effect","DEVSESS45-folded effect","PITGATE42 effect","DEVSESS45 effect","STOCKREADY47-carried effect","PITGATE41-carried effect","DEVSESS44-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PITGATE42-folded-v176","DEVSESS45-folded-v176","RELEASE217-snapshot-or-absent","STOCKREADY47-carried-v175","PITGATE41-carried-v173","DEVSESS44-carried-v173",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE217-FOLDED","PITGATE42-FOLDED-V175","DEVSESS45-FOLDED-V175","PITGATE41-FOLDED-V176-FOLDED","DEVSESS44-FOLDED-V176"]:
        if bad in t: errs.append(f"BAD token at v176 (snapshot/carried only): {bad}")
    if t.count("| D176-01 |")!=1: errs.append(f"D176-01 rows={t.count('| D176-01 |')} want 1")
    if t.count("| D176-02 |")!=1: errs.append(f"D176-02 rows={t.count('| D176-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "DEVSESS45-AUDIT.md` PRESENT at reprobe" not in t: errs.append("DEVSESS45 PRESENT-at-reprobe statement missing")
    if "PITGATE42-AUDIT.md` PRESENT at snapshot" not in t: errs.append("PITGATE42 PRESENT statement missing")
    if "RELEASE217-AUDIT.md` PRESENT at first probe" not in t: errs.append("RELEASE217 PRESENT-at-first-probe statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v175 §5 verbatim")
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
        livecheck("PITGATE42-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","SPEC-CURRENT","168450908fcc009dd38e9354535186e448ae90c5","1684509","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","PIT-BOOT-OVERSIZE","parsed_int","BOOT_bytes = parsed_int × F","1488896","1517568","1533952","1542144","1564672","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
        livecheck("DEVSESS45-AUDIT.md",["SPEC-CURRENT","SPEC-STALE","PHOTO-CURRENT","02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91","168450908fcc009dd38e9354535186e448ae90c5","1684509","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6","389B","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","67108864","APPLICABLE-4096","16384 × 4096 = 67108864","16384×4096","measured-dump-governs","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585","c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","MemoryBaseAddress=","Exception at","SEC era","DXE era"])
        rp=ROOT/"RELEASE217-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE217-AUDIT.md (snapshot §0 only, never folded)")
        livecheck("STOCKREADY47-AUDIT.md",["RUNBOOK-CURRENT","SPEC-CURRENT","cf409d2e149c0891a872f258aa3ba640863dab27","e49d1e39c00f724de7ab3d487144a3ec11a6e409","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","SUPPLY-SOURCE-FOUND","5853721210","STALE: 0"])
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
