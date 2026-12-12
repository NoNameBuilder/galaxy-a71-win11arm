#!/usr/bin/env python3
"""test-hangsynth111.py — stdlib harness for acpi/HANGSYNTH111-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth111.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH111_AUDIT", ROOT/"acpi/HANGSYNTH111-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH110-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth111"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V111: 4","LIVE-RESIDUALS-V110: 4","TREE-LEAVES: 14",
 "DEAD 27 LIVE 2","boot-cause NONE","flash STOP unchanged","device effect: none",
 "DEVSESS24-CARRIED-V110-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS25-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS25-AUDIT.md","test-stocksess25.py","11644 B","138 lines","9440 B","9b82943028066302ccad63b343d586807c9932da","9b82943","version folded STOCKSESS25","version folded DEVSESS24","DEVSESS24-AUDIT.md","test-devsess24.py","18622 B","144 lines","3915 B","DEVSESS25-AUDIT.md","test-devsess25.py",
 "a978ebad7b1bcfffa6ca84c35cf84f5949951e99","a978eba","0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.",
 "PITGATE21-CARRIED-V109-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED","PITGATE21-AUDIT.md","test-pitgate21.py","8601 B","175 lines","7574 B",
 "STOCKSESS24-AUDIT.md","test-stocksess24.py","15293 B","13916 B","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510","ee6509f","test-stocksess25.py",
 "DEVSESS23-AUDIT.md","test-devsess23.py","18632 B","455ac0a32fe78e7f2d379f28f5c4575b286f9230","455ac0a",
 "PITGATE20-AUDIT.md","test-pitgate20.py","8543 B","7511 B","parser MATCH",
 "STOCKSESS23-AUDIT.md","test-stocksess23.py","14605 B","12870 B","ae81de85c30e2a5265484745f43c100df4dfb82a","ae81de8","version folded STOCKSESS23-carried",
 "RELEASE121-AUDIT.md","test-release121.py","28826 B","164 lines","15784 B","RELEASE121 effect","RELEASE120-AUDIT.md","test-release120.py","28540 B","163 lines","15663 B","RELEASE120 effect","RELEASE119-AUDIT.md","test-release119.py","27975 B","15558 B","RELEASE119 effect","54322 B","373 lines","10436 B","HANGSYNTH110-AUDIT.md",
 "count 0 `STALE`","count 0 `stale`",
 "STALE: 0","No STALE token found — nothing to quote verbatim as stale","no live-stale STOCKSESS1 token","no live-stale DEVSESS1 token",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO",
 "slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
 "user download same-package needed","Odin on Windows","NO-EVIDENCE",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "D111-01","D110-01","D109-01","D108-01","D107-01","D106-01","D105-01","D104-01","D103-01","D102-01","D101-01","D100-01",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","img-alone ≠ PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3",
 "Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","PIT-BOOT-OVERSIZE",
 "tmp/phase-hangsynth111","logs/phase-hangsynth111-*.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
 "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","snapshot-or-absent",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "DEVSESS25-FOLDED" in t: errs.append("BAD devsess25 folded token at v111 (absent)")
    if "RELEASE121-FOLDED" in t: errs.append("BAD release121 folded token at v111 (absent)")
    if "RELEASE120-FOLDED" in t: errs.append("BAD release120 folded token at v111 (absent)")
    if "PITGATE21-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED" in t and "PITGATE21-CARRIED" not in t: errs.append("BAD pitgate21 folded-current token at v111")
    if "DEVSESS24-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED" in t and "DEVSESS24-CARRIED" not in t: errs.append("BAD devsess24 folded-current token at v111")
    for row in ["D111-01","D110-01"]:
        if t.count(f"| {row} |") != 1: errs.append(f"{row} rows={t.count(f'| {row} |')} want 1")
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
        if basedt != mydt: errs.append("DT lines differ from v110 §5 verbatim")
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
    live("DEVSESS24-AUDIT.md", ["SPEC-CURRENT","a978ebad7b1bcfffa6ca84c35cf84f5949951e99","a978eba","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","size=389","1517568","67108864","455ac0a32fe78e7f2d379f28f5c4575b286f9230","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","SPEC-STALE","Execution stays gated (spec-ready ≠ executed)"])
    live("DEVSESS25-AUDIT.md", ["SPEC-CURRENT"], required=False)
    live("STOCKSESS25-AUDIT.md", ["SPEC-CURRENT","9b82943028066302ccad63b343d586807c9932da","9b82943","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","1517568","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510"])
    live("RELEASE121-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("RELEASE120-AUDIT.md", ["READINESS-CHAIN:"], required=False)
    live("RELEASE119-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    live("PITGATE21-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash.","1517568"])
    live("STOCKSESS24-AUDIT.md", ["SPEC-CURRENT","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510","ee6509f","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","1517568","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0"])
    live("DEVSESS23-AUDIT.md", ["SPEC-CURRENT","455ac0a32fe78e7f2d379f28f5c4575b286f9230","Stale count: 0 DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND","size=389","1517568"])
    live("PITGATE20-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","rc=2","67108864","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash.","1517568"])
    live("STOCKSESS23-AUDIT.md", ["SPEC-CURRENT","ae81de85c30e2a5265484745f43c100df4dfb82a","STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","1517568"])
    for s in ["test-devsess24.py","test-pitgate21.py","test-stocksess24.py","test-devsess23.py","test-hangsynth109.py","test-pitgate20.py","test-stocksess23.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-release121.py","test-release120.py","test-release119.py","test-devsess25.py","test-stocksess25.py","test-hangsynth110.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent)")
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
        copy = SCRATCH/"HANGSYNTH111-AUDIT.md"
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
    print("PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
