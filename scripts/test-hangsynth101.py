#!/usr/bin/env python3
"""test-hangsynth101.py — stdlib harness for acpi/HANGSYNTH101-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth101.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH101_AUDIT", ROOT/"acpi/HANGSYNTH101-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH100-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth101"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND",
 "Flash STOP unchanged:","size=389","mtime_ns=1797012606081462440","measured-dump-governs",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572",
 "16384 × 4096 = 67108864","APPLICABLE-4096","67108864",
 "Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V101: 4","LIVE-RESIDUALS-V100: 4","TREE-LEAVES: 14",
 "DEAD 27 LIVE 2","boot-cause NONE","flash STOP unchanged","device effect: none",
 "DEVSESS21-CARRIED-NO-NEW-DEVSPEC-CURRENT-329B31E-STALE0-FLASH-STOP-UNCHANGED","DEVSESS21-carried no-new-devsess","DEVSESS22-AUDIT.md` ABSENT","scripts/test-devsess22.py` ABSENT","version folded DEVSESS21-carried","DEVSESS21-carried (folded v98","PITGATE19-CARRIED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND","PITGATE19-AUDIT.md","test-pitgate19.py","8670 B","7511 B","version folded PITGATE19-carried","PITGATE19-carried","version folded PITGATE19-carried (folded v100","27718 B","15286 B","RELEASE108-AUDIT.md","test-release108.py","RELEASE108 effect","26744 B","14994 B","RELEASE107-AUDIT.md","test-release107.py","RELEASE107-carried effect","54921 B","12775 B","D101-01","STOCKSESS20-CARRIED-SPEC-CURRENT-329B31E-STALE0-FLASH-STOP-UNCHANGED","STOCKSESS20-AUDIT.md","test-stocksess20.py","13762 B","10680 B","version folded STOCKSESS20-carried","STOCKSESS20-carried","DEVSESS21-CARRIED-SPEC-CURRENT-329B31E-STALE0-FLASH-STOP-UNCHANGED","DEVSESS21-AUDIT.md","test-devsess21.py","17763 B","3894 B","version folded DEVSESS21-carried","DEVSESS20-AUDIT.md","test-devsess20.py","17498 B","version folded DEVSESS20-carried","329b31ec857478b29510eb0e336f76d547dc5f0b","329b31e","27701 B","15118 B","RELEASE106-AUDIT.md","test-release106.py","RELEASE106 effect","27107 B","14904 B","RELEASE105-AUDIT.md","test-release105.py","14763 B","RELEASE104-AUDIT.md","test-release104.py","RELEASE104 effect","2833b38d51106d1894d5cb548f5fa50b9e0f9c24","2833b38","STOCKREADY19-AUDIT.md","test-stockready19.py","9759 B","9523 B","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","No STALE token to list",
 "67566c6d297be3c4ddb700d1294692d533bcf411","67566c6",
 "Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)",
 "PITGATE18-AUDIT.md","test-pitgate18.py","version folded PITGATE18-carried","RELEASE103-AUDIT.md","test-release103.py","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "STOCKSESS19-CARRIED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED",
 "4eb0bd0302050585f76168a26bdf5b7940336770","4eb0bd0","STOCKSESS19-AUDIT.md","test-stocksess19.py","13238 B","10460 B",
 "version folded STOCKSESS19-carried","snapshot-or-absent",
 "RUNBOOK-CURRENT","977939417929662d845c80a97eacc12ce922d913","9779394","STOCKREADY18-AUDIT.md","test-stockready18.py","9370 B","9287 B",
 "count 0 `STALE`",
 "STALE: 0","No STALE token found — nothing to quote verbatim as stale","no live-stale STOCKSESS1 token",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0",
 "slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND",
 "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","need same-package CP+CSC files for 4-slot load",
 "user download same-package needed","Odin fact (Windows only","NO-EVIDENCE",
 "Gate: bisect img 1517568 B must be ≤ BOOT size else STOP",
 "Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "D101-01","D100-01","D99-01","D98-01","D97-01","D94-01","D93-01",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","img-alone ≠ PASS",
 "Unmodelled photo text — RANK 1","EL3 CNTVCR freeze — RANK 2","Live corruption — RANK 3",
 "Joint memmap interaction outside modelled margins — RANK 4",
 "MemoryBaseAddress=","no device photo evidence","PIT-BOOT-OVERSIZE",
 "tmp/phase-hangsynth101","logs/phase-hangsynth101-*.log","26530 B",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "PITGATE19-FOLDED-FLASH-STOP" in t: errs.append("BAD pitgate19 still folded token at v101")
    if "DEVSESS22-AUDIT.md` PRESENT" in t: errs.append("BAD devsess22 present token")
    if "STOCKSESS20-FOLDED-SPEC-CURRENT" in t: errs.append("BAD stocksess20 folded token at v101")
    if "PITGATE19 absent" in t: errs.append("BAD pitgate19 absent token")
    if "STOCKSESS19-FOLDED-SPEC-STALE" in t: errs.append("BAD stale stocksess19 verdict")
    for row in ["D101-01","D100-01","D99-01","D98-01"]:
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
        if basedt != mydt: errs.append("DT lines differ from v100 §5 verbatim")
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
    live("PITGATE19-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","67108864","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096","Gate: image size must be ≤ BOOT size else STOP — do not flash."])
    live("PITGATE18-AUDIT.md", ["Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","67108864","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","MATCH","measured-dump-governs"])
    live("STOCKSESS20-AUDIT.md", ["SPEC-CURRENT","329b31ec857478b29510eb0e336f76d547dc5f0b","329b31e","STALE: 0","No STALE token found","nothing to quote verbatim as stale","2833b38d51106d1894d5cb548f5fa50b9e0f9c24","2833b38","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","1517568","RUNBOOK-CURRENT"])
    live("STOCKREADY19-AUDIT.md", ["RUNBOOK-CURRENT","2833b38d51106d1894d5cb548f5fa50b9e0f9c24","2833b38","STALE: 0","CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND","1517568"])
    live("DEVSESS21-AUDIT.md", ["SPEC-CURRENT","329b31ec857478b29510eb0e336f76d547dc5f0b","329b31e","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","measured-dump-governs","PITGATE19"])
    live("DEVSESS20-AUDIT.md", ["SPEC-CURRENT","67566c6d297be3c4ddb700d1294692d533bcf411","67566c6","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND","size=389","mtime_ns=1797012606081462440","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","1517568","measured-dump-governs"])
    live("STOCKSESS19-AUDIT.md", ["SPEC-CURRENT","4eb0bd0302050585f76168a26bdf5b7940336770","4eb0bd0","STALE: 0","No STALE token found","nothing to quote verbatim as stale","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","1517568"])
    live("STOCKREADY18-AUDIT.md", ["RUNBOOK-CURRENT","977939417929662d845c80a97eacc12ce922d913","9779394","STALE: 0","CP-PRESENT: NO","slot readiness 2/4"])
    # DEVSESS22 snapshot-or-absent: must be ABSENT for DEVSESS21-carried claim
    p22 = ROOT/"DEVSESS22-AUDIT.md"
    if p22.exists():
        print(f"snapshot-or-absent: DEVSESS22-AUDIT.md PRESENT {p22.stat().st_size} B (BAD: re-fold required)")
        errs.append("DEVSESS22 present - DEVSESS21-carried claim stale, re-fold required")
    else:
        print("snapshot-or-absent: DEVSESS22-AUDIT.md ABSENT (DEVSESS21-carried no-new-devsess)")
    p22h = ROOT/"scripts/test-devsess22.py"
    print(f"harness test-devsess22.py: {'PRESENT '+str(p22h.stat().st_size)+' B' if p22h.exists() else 'ABSENT'}")
    if p22h.exists(): errs.append("test-devsess22.py present - re-fold required")
    live("RELEASE103-AUDIT.md", ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"], required=False)
    for rn,rs in [("RELEASE108-AUDIT.md","15286"),("RELEASE107-AUDIT.md","14994")]:
        pr = ROOT/rn
        if pr.exists():
            print(f"snapshot-or-absent: {rn} PRESENT {pr.stat().st_size} B (snapshot only, not folded v101)")
            sr = pr.read_text(encoding="utf-8", errors="replace")
            for tok in ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"]:
                if tok not in sr: errs.append(f"live {rn} missing: {tok}")
        else:
            print(f"snapshot-or-absent: {rn} ABSENT")
    # RELEASE106 snapshot-or-absent (tolerant print; audit tokens live-checked if present)
    p106 = ROOT/"RELEASE106-AUDIT.md"
    if p106.exists():
        print(f"snapshot-or-absent: RELEASE106-AUDIT.md PRESENT {p106.stat().st_size} B (carried snapshot, not folded v101)")
        s106 = p106.read_text(encoding="utf-8", errors="replace")
        for tok in ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"]:
            if tok not in s106: errs.append(f"live RELEASE106 missing: {tok}")
    else:
        print("snapshot-or-absent: RELEASE106-AUDIT.md ABSENT")
    p105 = ROOT/"RELEASE105-AUDIT.md"
    if p105.exists():
        print(f"snapshot-or-absent: RELEASE105-AUDIT.md PRESENT {p105.stat().st_size} B (carried snapshot, not folded v101)")
        s105 = p105.read_text(encoding="utf-8", errors="replace")
        for tok in ["READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","BOOT-SIZE-NOT-FOUND"]:
            if tok not in s105: errs.append(f"live RELEASE105 missing: {tok}")
    else:
        print("snapshot-or-absent: RELEASE105-AUDIT.md ABSENT")
    for s in ["test-pitgate18.py","test-pitgate19.py","test-stocksess19.py","test-stockready18.py","test-stockready19.py","test-stocksess20.py","test-hangsynth100.py","test-hangsynth99.py","test-hangsynth98.py","test-devsess20.py","test-devsess21.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-release108.py","test-release107.py","test-release106.py","test-release105.py","test-release104.py","test-release103.py"]:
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
        copy = SCRATCH/"HANGSYNTH101-AUDIT.md"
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
    print("PASS hangsynth101: chain PASS-L5, D101-01 DEVSESS21-carried no-new-devsess (DEVSESS22 ABSENT) flash STOP unchanged, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
