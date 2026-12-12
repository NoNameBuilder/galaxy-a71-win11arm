#!/usr/bin/env python3
"""test-hangsynth178.py — stdlib harness for acpi/HANGSYNTH178-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth178.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH178_AUDIT", ROOT/"acpi/HANGSYNTH178-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH177-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth178"
TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","Flash STOP unchanged","boot-cause NONE","device effect: none",
 "SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","OUTCOME-CURRENT",
 "versions folded (STOCKREADY48 `RUNBOOK-CURRENT` probe `90108f5aabf8acbd276bb27956e3c9510a58f085`",
 "PHONEREADY45 `RUNBOOK-CURRENT` probe `90108f5aabf8acbd276bb27956e3c9510a58f085` short `90108f5`",
 "fold newest stockready closure words at v178","fold newest phoneready closure words at v178","STOCKREADY48-or-absent","PHONEREADY45-or-absent","RELEASE220-or-absent","STOCKSESS47-or-absent","RUNBOOK-CURRENT` if present",
 "STOCKREADY48-FOLDED-V178-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY45-FOLDED-V178-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PHOTOREC43-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY44-FOLDED-V177-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PITGATE42-FOLDED-V176-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS45-FOLDED-V176-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "STOCKREADY47-FOLDED-V175-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS45-FOLDED-V175-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "PHOTOREC42-FOLDED-V174-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY44-FOLDED-V174-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PITGATE41-FOLDED-V173-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","DEVSESS44-FOLDED-V173-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY48 at v178","version folded PHONEREADY45 at v178","versions folded STOCKREADY48-at-v178+PHONEREADY45-at-v178",
 "version folded PHOTOREC43 at v177","version folded PHONEREADY44 at v177",
 "version folded PITGATE42 at v176","version folded DEVSESS45 at v176","version folded STOCKREADY47 at v175","version folded STOCKSESS45 at v175","version folded PITGATE41 at v173","version folded DEVSESS44 at v173",
 "STOCKREADY48 folded v178 D178-01","PHONEREADY45 folded v178 D178-02","D178-01","D178-02",
 "PHOTOREC43 folded v177 D177-01","D177-01","D177-02",
 "PITGATE42 folded v176 D176-01","DEVSESS45 folded v176 D176-02","D176-01","D176-02","D175-01","D175-02","D174-01","D174-02","D173-01","D173-02","D172-01","D172-02",
 "STOCKREADY48-AUDIT.md","test-stockready48.py","10284 B","142 lines","9847 B",
 "PHONEREADY45-AUDIT.md","test-phoneready45.py","14197 B","176 lines","12488 B","90108f5aabf8acbd276bb27956e3c9510a58f085","90108f5","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","4724 B","52 lines",
 "RELEASE220-AUDIT.md","test-release220.py","29348 B","150 lines","14823 B","14803 B","190 lines","11835 B","efb36023bb45727d245b83479d39736c3a5250cd","efb3602","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHANGED: 0","UNCHANGED: 7",
 "STOCKSESS47-AUDIT.md","test-stocksess47.py","STOCKSESS47-AUDIT.md` sibling snapshot-or-absent: PRESENT at (re)snapshot",
 "PITGATE42-AUDIT.md","test-pitgate42.py","9177 B","184 lines","7935 B","DEVSESS45-AUDIT.md","test-devsess45.py","19504 B","153 lines","6775 B",
 "PHOTOREC43-AUDIT.md","test-photorec43.py","12687 B","PHONEREADY44-AUDIT.md","test-phoneready44.py","13241 B",
 "02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91","168450908fcc009dd38e9354535186e448ae90c5","1684509","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","b8ef0e6",
 "cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","5052183091236757247c70d546acdd4816f83e7a","5052183","093a3aec29c966d0f660da13fcca2df228e27078","093a3ae","8b5323cad066a27b19a7bdfde76b8de566e48cd6","8b5323c","812d238c0b2a8b1291003bcd96236df9684fac51","812d238","303e82028936ecff8c1f0aa0588822cfece1d4ce","303e820",
 "b8c0526d6b57ea861315a1d973c8a16d2bd278f4","b8c0526","b87a07d649c86db12d5c660d68a6fdccafe02101","b87a07d","a46b3071d168a57264537c157d3ee805ef354f69","a46b307","665422da681519d4ce2d3dd39496efdf21e08213","665422d","264f7b626ea32d810e3d61b95503499060a5b7e9","264f7b6","046a34b9228f93cce79e75a876f78657bfd7aa2c","046a34b","6fcbe888d16a76a77953317f0918697dbc47a608","6fcbe88","5f90a4accbfacb0f80ce26c36d89a0763f912228","5f90a4a","f84f38cf356fcb10d8dc0ec121b129b1e02f12b5","f84f38c",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","STALE: 0","RUNBOOK-STALE","SPEC-STALE","PHOTO-STALE","gaps-not-stale","0 stale tokens","No STALE item",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","389B","size=389","mtime_ns=1797012606081462440","rc=2","16384 × 4096 = 67108864","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","67108864","1564672","parsed_int","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","measured-dump-governs","8388608","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","heimdall print-pit > tmp/phase-flash-pit.txt","python3 scripts/pit-parse.py tmp/phase-flash-pit.txt","do not flash on an unstated conversion","adb absent expected",
 "out/Mu-a71-boot12-fd12.img","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","MemoryProtectionSupport.c(529)","Gcd.c(2791)","r08rev","r11rev","r09rev",
 "count 0 `STALE`","count 0 `stale`","count 4 `STALE`","count 5 `stale`","count 8 `STALE`","count 12 `stale`","count 10 `STALE`","count 3 `stale`","count 11 `STALE`","count 9 `STALE`","count 1 `stale`","no stale token there to quote there","No STALE token found","STALE list: none","no STALE token found","STALE list: empty",
 "58602 B","212 lines","13589 B","HANGSYNTH177-AUDIT.md","test-hangsynth177.py","HANGSYNTH178-AUDIT.md","test-hangsynth178.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V178: 4","LIVE-RESIDUALS-V177: 4","LIVE-RESIDUALS-V176: 4","LIVE-RESIDUALS-V175: 4","LIVE-RESIDUALS-V174: 4","LIVE-RESIDUALS-V173: 4","TREE-LEAVES: 14",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone ≠ PASS","36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4",
 "no device photo evidence","tmp/phase-hangsynth178","logs/phase-hangsynth178-*.log","logs/phase-hangsynth178-probe.log",
 "STOCKREADY48-folded effect","PHONEREADY45-folded effect","PHOTOREC43-carried effect","PHONEREADY44-carried effect","PITGATE42-carried effect","DEVSESS45-carried effect","STOCKREADY47-carried effect",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder","OBSOLETE-BY-DESIGN",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "STOCKREADY48-folded-v178","PHONEREADY45-folded-v178","RELEASE220-snapshot-or-absent","STOCKSESS47-snapshot-v178","PHOTOREC43-carried-v177","PHONEREADY44-carried-v177","PITGATE42-carried-v176","DEVSESS45-carried-v176","STOCKREADY47-carried-v175",
] + [f"DT-{i:02d}" for i in range(1,15)]
def dt_lines(text): return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]
def validate(path, live=True):
    errs=[]
    t=path.read_text(encoding="utf-8",errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    for bad in ["RELEASE220-FOLDED","STOCKSESS47-FOLDED","PHOTOREC43-FOLDED-V178","PHONEREADY44-FOLDED-V178","PITGATE42-FOLDED-V177","DEVSESS45-FOLDED-V177","STOCKREADY48-FOLDED-V177","PHONEREADY45-FOLDED-V177","RELEASE218-FOLDED"]:
        if bad in t: errs.append(f"BAD token at v178 (snapshot/carried only): {bad}")
    if t.count("| D178-01 |")!=1: errs.append(f"D178-01 rows={t.count('| D178-01 |')} want 1")
    if t.count("| D178-02 |")!=1: errs.append(f"D178-02 rows={t.count('| D178-02 |')} want 1")
    m=re.search(r"DELTA-ROWS: (\d+)",t)
    if not m or m.group(1)!="2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "STOCKREADY48-AUDIT.md` PRESENT at snapshot" not in t: errs.append("STOCKREADY48 PRESENT statement missing")
    if "PHONEREADY45-AUDIT.md` PRESENT at snapshot" not in t: errs.append("PHONEREADY45 PRESENT statement missing")
    if "RELEASE220-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot" not in t: errs.append("RELEASE220 PRESENT-at-snapshot statement missing")
    if "STOCKSESS47-AUDIT.md` sibling snapshot-or-absent: PRESENT at (re)snapshot" not in t: errs.append("STOCKSESS47 ABSENT statement missing")
    order=["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos=[t.find(o) for o in order]
    if -1 in pos or pos!=sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt=dt_lines(BASE.read_text(encoding="utf-8",errors="replace")); mydt=dt_lines(t)
        if len(mydt)!=14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt!=mydt: errs.append("DT lines differ from v177 §5 verbatim")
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
        livecheck("STOCKREADY48-AUDIT.md",["RUNBOOK-CURRENT","90108f5aabf8acbd276bb27956e3c9510a58f085","90108f5","cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","168450908fcc009dd38e9354535186e448ae90c5","1684509","e49d1e39c00f724de7ab3d487144a3ec11a6e409","e49d1e3","SPEC-CURRENT","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","BL-PRESENT: YES","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","DL_CP_CSC_ANY_COUNT=0","slot readiness 2/4","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","STALE: 0","STALE list: none","RUNBOOK-STALE"])
        livecheck("PHONEREADY45-AUDIT.md",["RUNBOOK-CURRENT","90108f5aabf8acbd276bb27956e3c9510a58f085","90108f5","cf409d2e149c0891a872f258aa3ba640863dab27","cf409d2","02b8b911b30f575552769d24127ce2cc0b00c618","02b8b91","5052183091236757247c70d546acdd4816f83e7a","5052183","a054e7cbd894af1e6326720647ec171a6dc00c55","a054e7c","168450908fcc009dd38e9354535186e448ae90c5","PHOTO-CURRENT","SPEC-CURRENT","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","50958440","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","lines <=52 (got 52)","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","4724 B","52 lines","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","size=389","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs","STALE list: empty","no STALE token found","RUNBOOK-STALE"])
        rp=ROOT/"RELEASE220-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if rp.exists() else 'ABSENT'}: RELEASE220-AUDIT.md (snapshot §0 only, never a delta row)")
        sp=ROOT/"STOCKSESS47-AUDIT.md"
        print(f"snapshot-or-absent {'PRESENT' if sp.exists() else 'ABSENT'}: STOCKSESS47-AUDIT.md (snapshot §0 only, never a delta row)")
        livecheck("STOCKSESS47-AUDIT.md",["SPEC-CURRENT","efb36023bb45727d245b83479d39736c3a5250cd","efb3602","90108f5aabf8acbd276bb27956e3c9510a58f085","90108f5","02b8b911b30f575552769d24127ce2cc0b00c618","168450908fcc009dd38e9354535186e448ae90c5","STALE: 0","SPEC-STALE","42 lines","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","slot readiness 2/4","STOP until supplied"])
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
