#!/usr/bin/env python3
"""test-hangsynth177.py — stdlib harness for acpi/HANGSYNTH177-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth177.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH177_AUDIT", ROOT/"acpi/HANGSYNTH177-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH176-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth177"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","OUTCOME-CURRENT",
 "versions folded (PHOTOREC43 `PHOTO-CURRENT` probe `02b8b911b30f575552769d24127ce2cc0b00c618`",
 "PHONEREADY44 `RUNBOOK-CURRENT` probe `cf409d2e149c0891a872f258aa3ba640863dab27` short `cf409d2`",
 "fold newest photorec closure words at v177","fold newest phoneready closure words at v177","PHOTOREC43-or-absent","PHONEREADY44-or-absent","RELEASE218-or-absent","PHOTO-CURRENT` if present","RUNBOOK-CURRENT` if present",
 "PHOTOREC43-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY44-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PITGATE42-FOLDED-V176-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS45-FOLDED-V176-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "STOCKREADY47-FOLDED-V175-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS45-FOLDED-V175-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PHOTOREC42-FOLDED-V174-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY44-FOLDED-V174-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE41-FOLDED-V173-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS44-FOLDED-V173-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded PHOTOREC43 at v177","version folded PHONEREADY44 at v177","versions folded PHOTOREC43-at-v177+PHONEREADY44-at-v177",
 "version folded PITGATE42 at v176","version folded DEVSESS45 at v176","version folded STOCKREADY47 at v175","version folded STOCKSESS45 at v175","version folded PITGATE41 at v173","version folded DEVSESS44 at v173",
 "PHOTOREC43 folded v177 D177-01","PHONEREADY44 folded v177 D177-02","D177-01","D177-02",
 "PITGATE42 folded v176 D176-01","DEVSESS45 folded v176 D176-02","D176-01","D176-02","D175-01","D175-02","D174-01","D174-02","D173-01","D173-02","D172-01","D172-02",
 "PHOTOREC43-AUDIT.md","test-photorec43.py","12687 B","142 lines","7586 B","PHONEREADY45-AUDIT.md","PHONEREADY45 at snapshot",
 "PHONEREADY44-AUDIT.md","test-phoneready44.py","13241 B","163 lines","11984 B","cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","4724 B","52 lines",
 "RELEASE218-AUDIT.md","test-release218.py","28733 B","150 lines","14546 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7",
 "PITGATE42-AUDIT.md","test-pitgate42.py","9177 B","184 lines","7935 B","DEVSESS45-AUDIT.md","test-devsess45.py","19504 B","153 lines","6775 B",
 "02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91","168450908fcc009dd38e9354535186e448ae90c5","1684509","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","3e1bd6fa3311565dfdea996cb86f5771c17e11ce","3e1bd6f","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6",
 "cf409d2e149c0891a872f258aa3ba640863dab27","5052183091236757247c70d546acdd4816f83e7a","5052183","093a3aec29c966d0f660da13fcca2df228e27078","093a3ae","8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","812d238c0b2a8b1291003bcd96236df9684fac51","812d238","303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STALE: 0","RUNBOOK-STALE","SPEC-STALE","PHOTO-STALE","gaps-not-stale","0 stale tokens","No STALE item",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "PRESENT (landed, 48 lines)","out/Mu-a71-boot12-fd12.img","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","5b82dc20…ae5db15","MemoryProtectionSupport.c(529)","Gcd.c(2791)","r08rev","r11rev","r09rev","10cd638f…99dd0d","(A2)","(A1a)","(A1b)","(B1)","(B2)","boot12-fd12 branches words-only, no next asset named",
 "count 0 `STALE`","count 0 `stale`","count 4 `STALE`","count 5 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 9 `STALE`","count 1 `stale`","no stale token there to quote there","No STALE token found","STALE list: none","no STALE token found","STALE list: empty",
 "56166 B","213 lines","11663 B","HANGSYNTH176-AUDIT.md","test-hangsynth176.py","HANGSYNTH177-AUDIT.md","test-hangsynth177.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth177","logs/phase-hangsynth177-*.log","logs/phase-hangsynth177-probe.log",
 "PHOTOREC43-folded effect","PHONEREADY44-folded effect","PHOTOREC43 effect","PHONEREADY44 effect","PITGATE42-carried effect","DEVSESS45-carried effect","STOCKREADY47-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "PHOTOREC43-folded-v177","PHONEREADY44-folded-v177","RELEASE218-snapshot-or-absent","PITGATE42-carried-v176","DEVSESS45-carried-v176","STOCKREADY47-carried-v175",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE218-FOLDED","PHOTOREC43-FOLDED-V176","PHONEREADY44-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED-REFOLD","PITGATE42-FOLDED-V177","DEVSESS45-FOLDED-V177","PHOTOREC42-FOLDED-V177"]:
        if bad in t: errs.append(f"BAD token at v177 (snapshot/carried only): {bad}")
    if t.count("| D177-01 |")!=1: errs.append(f"D177-01 rows={t.count('| D177-01 |')} want 1")
    if t.count("| D177-02 |")!=1: errs.append(f"D177-02 rows={t.count('| D177-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "PHOTOREC43-AUDIT.md` PRESENT at snapshot" not in t: errs.append("PHOTOREC43 PRESENT statement missing")
    if "PHONEREADY44-AUDIT.md` PRESENT at snapshot" not in t: errs.append("PHONEREADY44 PRESENT statement missing")
    if "RELEASE218-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot" not in t: errs.append("RELEASE218 PRESENT-at-snapshot statement missing")
    if "PHONEREADY45-AUDIT.md` ABSENT at snapshot" not in t: errs.append("PHONEREADY45 ABSENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v176 §5 verbatim")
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
        livecheck("PHOTOREC43-AUDIT.md",["PHOTO-CURRENT","OUTCOME-CURRENT","SPEC-CURRENT","02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91","a054e7cbd894af1e6326720647ec171a6dc00c55","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","0 stale tokens","48 lines","BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","67108864","gaps-not-stale","PHOTO-STALE","PRESENT (landed, 48 lines)","out/Mu-a71-boot12-fd12.img","5b82dc20…ae5db15","1564672","MemoryProtectionSupport.c(529)","Gcd.c(2791)","r08rev","r11rev","r09rev","10cd638f…99dd0d"])
        livecheck("PHONEREADY44-AUDIT.md",["RUNBOOK-CURRENT","cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","5052183091236757247c70d546acdd4816f83e7a","5052183","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","PHOTO-CURRENT","SPEC-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","4724 B","52 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","size=389","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs","STALE: 0","no STALE token found","STALE list: empty","RUNBOOK-STALE"])
        rp=ROOT/"RELEASE218-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE218-AUDIT.md (snapshot §0 only, never a delta row)")
        livecheck("PITGATE42-AUDIT.md",["Flash STOP unchanged","389B","size=389","mtime_ns=1797012606081462440","rc=2","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","168450908fcc009dd38e9354535186e448ae90c5","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"])
        livecheck("DEVSESS45-AUDIT.md",["SPEC-CURRENT","PHOTO-CURRENT","02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91","0 stale DEVSESS1 core tokens","389B","BOOT-SIZE-NOT-FOUND","67108864"])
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
