#!/usr/bin/env python3
"""test-hangsynth95.py — stdlib harness for acpi/HANGSYNTH95-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth95.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH95_AUDIT", ROOT/"acpi/HANGSYNTH95-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH94-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth95"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V95: 4","LIVE-RESIDUALS-V94: 4","TREE-LEAVES: 14",
 "DEAD 27 LIVE 2","boot-cause NONE","flash STOP unchanged","device effect: none",
 "DEVSESS20-FOLDED-SPEC-CURRENT-67566C6-STALE0-FLASH-STOP-UNCHANGED",
 "67566c6d297be3c4ddb700d1294692d533bcf411","67566c6","DEVSESS20-AUDIT.md","test-devsess20.py","17498 B","3894 B",
 "version folded DEVSESS20","DEVSESS19 fallback",
 "PITGATE18-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND",
 "PITGATE18-AUDIT.md","test-pitgate18.py","8670 B","7511 B",
 "STOCKSESS19-FOLDED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED",
 "4eb0bd0302050585f76168a26bdf5b7940336770","4eb0bd0","STOCKSESS19-AUDIT.md","test-stocksess19.py","13238 B","10460 B",
 "version folded STOCKSESS19","STOCKSESS18 fallback",
 "STOCKSESS18-FOLDED-SPEC-CURRENT-010B817-STALE0-FLASH-STOP-UNCHANGED",
 "010b8177d0ba24b3c1a23accaa5e1540a7774f51","010b817","STOCKSESS18-AUDIT.md","test-stocksess18.py","13010 B",
 "DEVSESS19-FOLDED-SPEC-CURRENT-9779394-STALE0-FLASH-STOP-UNCHANGED",
 "977939417929662d845c80a97eacc12ce922d913","9779394","DEVSESS19-AUDIT.md","test-devsess19.py","17533 B","Stale count: 0 DEVSESS1 core tokens",
 "Execution stays gated (spec-ready ≠ executed)","No `STALE` DEVSESS1 token to list","## STALE search (verbatim)",
 "PITGATE17-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND","PITGATE17-AUDIT.md","test-pitgate17.py","8675 B","7509 B",
 "RELEASE101-AUDIT.md","test-release101.py","28227 B","16253 B",
 "RELEASE100-AUDIT.md","test-release100.py","28594 B","16599 B",
 "RELEASE99-AUDIT.md","test-release99.py","28418 B","16038 B","RELEASE98-AUDIT.md","test-release98.py","28264 B","15588 B",
 "READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "STALE: 0","No STALE token found — nothing to quote verbatim as stale",
 "count 0 `STALE`","count 0 `stale`",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0",
 "slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
 "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","need same-package CP+CSC files for 4-slot load",
 "user download same-package needed","Odin fact (Windows only","NO-EVIDENCE",
 "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP",
 "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "D95-01","D94-01","D93-01","D92-01","D91-01","D90-01",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","img-alone ≠ PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3",
 "Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","PIT-BOOT-OVERSIZE",
 "tmp/phase-hangsynth95","logs/phase-hangsynth95-*.log","55283 B","11927 B",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "DEVSESS20-FOLDED-SPEC-STALE" in t: errs.append("BAD stale devsess20 verdict")
    if "STOCKSESS19-FOLDED-SPEC-STALE" in t: errs.append("BAD stale stocksess19 verdict")
    if "STOCKSESS19-FOLDED-SPEC-CURRENT-010B817" in t: errs.append("BAD stocksess19 fallback mislabeled as folded")
    if "DEVSESS19-FOLDED-SPEC-STALE" in t: errs.append("BAD stale devsess19 verdict")
    if "version folded DEVSESS19" in t: errs.append("BAD devsess19 fallback mislabeled as folded")
    if "PITGATE18-FOLDED-FLASH-STOP-CHANGED" in t and "PITGATE18-FOLDED-FLASH-STOP-UNCHANGED" not in t: errs.append("BAD pitgate18 verdict")
    if "version folded PITGATE17" in t: errs.append("BAD pitgate17 fallback mislabeled as folded")
    if "STOCKSESS18-FOLDED-SPEC-STALE" in t: errs.append("BAD stale stocksess18 verdict")
    for row in ["D95-01","D94-01","D93-01","D92-01","D91-01","D90-01"]:
        prefix = row[:3]
        if t.count(f"| {prefix}-") != 1: errs.append(f"{prefix} rows={t.count(f'| {prefix}-')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "1": errs.append("DELTA-ROWS != 1")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT missing")
    order = ["Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3","Joint memmap interaction outside modelled margins — RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v94 §5 verbatim")
    seg = t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN") < 4: errs.append("obsolete rows <4")
    def live(name, toks, required=True):
        p = ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent: {name} ABSENT")
            if required: errs.append(f"live absent: {name}")
            return
        s = p.read_text(encoding="utf-8", errors="replace"); print(f"present: {name} {p.stat().st_size} B")
        for tok in toks:
            if tok not in s: errs.append(f"live {name} missing: {tok}")
    def live_devsess20():
        p20 = ROOT/"DEVSESS20-AUDIT.md"
        if p20.exists():
            print(f"present: DEVSESS20-AUDIT.md {p20.stat().st_size} B (folded version DEVSESS20)")
            s20 = p20.read_text(encoding="utf-8", errors="replace")
            for tok in ["SPEC-CURRENT","67566c6d297be3c4ddb700d1294692d533bcf411","67566c6","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","## STALE search (verbatim)","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND","67108864","1517568","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","BOOT_bytes = parsed_int × F"]:
                if tok not in s20: errs.append(f"live DEVSESS20-AUDIT.md missing: {tok}")
        else:
            print("snapshot-or-absent: DEVSESS20-AUDIT.md ABSENT (fallback DEVSESS19 SPEC-CURRENT 9779394)")
            live("DEVSESS19-AUDIT.md", ["SPEC-CURRENT","977939417929662d845c80a97eacc12ce922d913","9779394","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","67108864","1517568"])
    live_devsess20()
    live("PITGATE18-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
    live("STOCKSESS19-AUDIT.md", ["SPEC-CURRENT","4eb0bd0302050585f76168a26bdf5b7940336770","4eb0bd0","STALE: 0","No STALE token found","nothing to quote verbatim as stale","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","010b8177d0ba24b3c1a23accaa5e1540a7774f51","010b817"])
    live("DEVSESS19-AUDIT.md", ["SPEC-CURRENT","977939417929662d845c80a97eacc12ce922d913","9779394","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","67108864","1517568"])
    live("PITGATE17-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096"])
    live("STOCKSESS18-AUDIT.md", ["SPEC-CURRENT","010b8177d0ba24b3c1a23accaa5e1540a7774f51","010b817","STALE: 0","No STALE token found","nothing to quote verbatim as stale","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"])
    live("RELEASE101-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE100-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE99-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE98-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"])
    for s in ["test-stocksess18.py","test-devsess19.py","test-pitgate17.py","test-pitgate18.py","test-release98.py","test-hangsynth94.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists() and s != "test-pitgate18.py": errs.append(f"harness absent: {s}")
        if not p.exists() and s == "test-pitgate18.py" and (ROOT/"PITGATE18-AUDIT.md").exists(): errs.append(f"harness absent: {s}")
    for s in ["test-devsess20.py","test-stocksess19.py","test-release99.py","test-release100.py","test-release101.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent)")
        if not p.exists() and s == "test-devsess20.py" and (ROOT/"DEVSESS20-AUDIT.md").exists(): errs.append(f"harness absent: {s}")
    dump = ROOT/"tmp/phase-flash-pit.txt"
    if dump.exists() and dump.stat().st_size <= 10000000:
        ds = dump.read_text(encoding="utf-8", errors="replace")
        print(f"dump: {dump.stat().st_size} B Entry#={ds.count('Entry #')}")
        if dump.stat().st_size != 389: errs.append(f"dump size={dump.stat().st_size} want 389")
        if ds.count("Entry #") != 0: errs.append("dump Entry # nonzero")
    return errs

def main():
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        SCRATCH.mkdir(parents=True, exist_ok=True)
        copy = SCRATCH/"HANGSYNTH95-AUDIT.md"
        copy.write_text(AUDIT.read_text(encoding="utf-8").replace("PASS-L5","PASS-L9"), encoding="utf-8")
        errs = validate(copy)
        after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        shutil.rmtree(SCRATCH, ignore_errors=True)
        if before != after: print("FAIL production audit mutated"); return 1
        if errs:
            print(f"SEED FAIL rc1 as expected: seeded copy FAIL ({len(errs)} errs); first: {errs[0]}"); return 1
        print("SEED BAD: seeded copy unexpectedly passed"); return 1
    errs = validate(AUDIT)
    if errs:
        print("FAIL"); [print(" -", e) for e in errs]; return 1
    print("PASS hangsynth95: chain PASS-L5, D95-01 DEVSESS20 SPEC-CURRENT 67566c6 STALE0 flash STOP unchanged (version folded DEVSESS20; DEVSESS19 fallback SPEC-CURRENT carried), PITGATE18/STOCKSESS19/DEVSESS19/PITGATE17/STOCKSESS18 carried, RELEASE101/RELEASE100/RELEASE99/RELEASE98 snapshot, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
