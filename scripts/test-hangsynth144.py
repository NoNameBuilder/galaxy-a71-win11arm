#!/usr/bin/env python3
"""test-hangsynth144.py — stdlib harness for acpi/HANGSYNTH144-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth144.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = Path(os.environ.get("HANGSYNTH144_AUDIT", ROOT/"acpi/HANGSYNTH144-AUDIT.md"))
BASE = ROOT/"acpi/HANGSYNTH143-AUDIT.md"
SCRATCH = ROOT/"tmp/phase-hangsynth144"

TOKENS = [
 "READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","BOOT-SIZE-NOT-FOUND","flash STOP unchanged","boot-cause NONE","device effect: none",
 "versions folded (STOCKREADY37 RUNBOOK-CURRENT + STOCKSESS35 SPEC-CURRENT; flash STOP unchanged; stale quoted if any)","fold newest stockready/stocksess closure words",
 "PHOTOREC32-FOLDED-V143-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","PHONEREADY34-FOLDED-V143-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKREADY37-FOLDED-V144-CLOSURE-WORDS-FLASH-STOP-UNCHANGED","STOCKSESS35-FOLDED-V144-CLOSURE-WORDS-FLASH-STOP-UNCHANGED",
 "version folded STOCKREADY37 at v144","version folded STOCKSESS35 at v144","versions folded STOCKREADY37-at-v144 + STOCKSESS35-at-v144","version folded STOCKREADY37-at-v144","version folded STOCKSESS35-at-v144","version folded PHOTOREC32 at v143","version folded PHONEREADY34 at v143",
 "STOCKREADY37-AUDIT.md","test-stockready37.py","11402 B","158 lines","9759 B","D144-01","STOCKREADY36-carried","RUNBOOK-CURRENT","STALE: 0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","4742 B","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3","49b2ba07352a89f295970abaac9808fe93c69c1d","49b2ba0","43511cb63f493157bea60e95539d6c957073e8ad","43511cb","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","CP-PRESENT: NO","slot readiness 2/4","50958440","5853721210","1517568","count 11 `STALE`","count 1 `stale`","No STALE token found","STOCKREADY37 effect","STOCKREADY37-folded effect",
 "STOCKSESS35-AUDIT.md","test-stocksess35.py","13435 B","168 lines","11557 B","D144-02","STOCKSESS34-carried","SPEC-CURRENT","36925baae5644921d928475fb7de253ab37776fd","36925ba","count 7 `STALE`","STOCKSESS35 effect","STOCKSESS35-folded effect",
 "PHOTOREC32-AUDIT.md","test-photorec32.py","12253 B","133 lines","7383 B","D143-01","PHONEREADY33-carried",
 "PHOTO-CURRENT","0 stale tokens","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","48 lines","80fde4b4462bc844b062c417a60634980ff70c55","80fde4b","PHOTOREC32 effect","PHOTOREC32-folded effect","count 7 `STALE`","count 12 `stale`","No STALE item live against","gaps-not-stale","2 MISSING",
 "PHONEREADY34-AUDIT.md","test-phoneready34.py","10640 B","129 lines","9586 B","D143-02","RUNBOOK-CURRENT","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","52 lines","4724 B","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","CP-PRESENT: NO","slot readiness 2/4","5853721210","count 10 `STALE`","count 3 `stale`","No STALE verbatim token to list","STALE list: empty","no STALE token found","PHONEREADY34-folded effect",
 "DEVSESS34-AUDIT.md","test-devsess34.py","19588 B","160 lines","6959 B","D142-01",
 "ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d3","0 stale DEVSESS1 core tokens","count 4 `STALE`","count 5 `stale`","No `STALE` DEVSESS1 token to list",
 "49b2ba07352a89f295970abaac9808fe93c69c1d","49b2ba0","43511cb63f493157bea60e95539d6c957073e8ad","43511cb","d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae82",
 "67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","measured-dump-governs","1488896","1517568","1533952","1542144","1564672","size=389","mtime_ns=1797012606081462440","389B",
 "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","rc=2",
 "RELEASE171-AUDIT.md","test-release171.py","30682 B","163 lines","16014 B","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","RELEASE171 effect","snapshot-or-absent PRESENT",
 "RELEASE172-AUDIT.md","test-release172.py","30876 B","164 lines","16161 B","RELEASE172 effect",
 "RELEASE170-AUDIT.md","test-release170.py","30328 B","162 lines","15912 B","RELEASE170 effect",
 "RELEASE169-AUDIT.md","test-release169.py","29989 B","162 lines","15834 B","RELEASE169 effect",
 "STOCKSESS34-AUDIT.md","test-stocksess34.py","14860 B","192 lines","12171 B","D141-01","STALE: 0","50958440","count 7 `STALE`","count 1 `stale`","No STALE token found","nothing to quote verbatim as stale",
 "PITGATE31-AUDIT.md","test-pitgate31.py","8761 B","177 lines","7735 B","D141-02","PITGATE30-carried","Flash STOP unchanged:","count 0 `STALE`","count 0 `stale`",
 "DEVSESS33-AUDIT.md","test-devsess33.py","19296 B","155 lines","6757 B","D139-01",
 "PHONEREADY33-AUDIT.md","test-phoneready33.py","10698 B","130 lines","9536 B","D140-01",
 "STOCKREADY36-AUDIT.md","test-stockready36.py","11127 B","153 lines","9582 B","D140-02","count 11 `STALE`",
 "STOCKSESS33-AUDIT.md","test-stocksess33.py","14610 B","188 lines","11186 B","D139-03","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1",
 "PITGATE30-AUDIT.md","test-pitgate30.py","8782 B","7672 B","D139-02",
 "59084 B","384 lines","14565 B","HANGSYNTH143-AUDIT.md","HANGSYNTH144-AUDIT.md","test-hangsynth143.py","test-hangsynth144.py",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V144: 4","LIVE-RESIDUALS-V143: 4","TREE-LEAVES: 14",
 "D144-01","D144-02","D143-01","D143-02","D142-01","D141-01","D141-02","D140-01","D140-02","D139-01","D139-02","D139-03","D136-01","D135-01","D134-01","D133-01","D132-01","D131-01","D130-01","D129-01","D128-01","D127-01","D126-01","D125-01","D124-01","D123-01","D122-01","D121-01","D119-01","D112-01",
 "Gate: image size must be \u2264 BOOT size else STOP \u2014 do not flash.","BOOT_bytes = parsed_int \u00d7 F","PIT-BOOT-OVERSIZE","BOOT_bytes` unknown \u2192 STOP all",
 "OBSOLETE-BY-DESIGN","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7","descriptor count 89","img-alone \u2260 PASS",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","GENFW_SIZE=335784",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS",
 "Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4",
 "MemoryBaseAddress=","no device photo evidence","tmp/phase-hangsynth144","logs/phase-hangsynth144-*.log","logs/phase-hangsynth144-probe.log",
 "tree 14 verbatim-or-noted","confirm/no-reorder","Confirm/no-reorder",
] + [f"DT-{i:02d}" for i in range(1,15)]

def dt_lines(text):
    return [ln for ln in text.splitlines() if re.match(r"\| DT-\d\d \|", ln)]

def validate(path):
    errs = []
    t = path.read_text(encoding="utf-8", errors="replace")
    for tok in TOKENS:
        if tok not in t: errs.append(f"MISSING token: {tok}")
    if "RELEASE172-FOLDED" in t: errs.append("BAD release172 folded token at v144 (snapshot only)")
    if "RELEASE171-FOLDED" in t: errs.append("BAD release171 folded token at v144 (snapshot only)")
    if "STOCKREADY37-ABSENT-at-v144" in t or "STOCKSESS35-ABSENT-at-v144" in t: errs.append("BAD absent token at v144")
    if t.count("| D144-01 |") != 1: errs.append(f"D144-01 rows={t.count('| D144-01 |')} want 1")
    if t.count("| D144-02 |") != 1: errs.append(f"D144-02 rows={t.count('| D144-02 |')} want 1")
    m = re.search(r"DELTA-ROWS: (\d+)", t)
    if not m or m.group(1) != "2": errs.append("DELTA-ROWS != 2")
    if "READINESS-CHAIN: PASS-L5" not in t: errs.append("chain PASS-L5 missing")
    if "PASS-L5" not in t: errs.append("PASS-L5 token missing")
    if "PHOTO-CURRENT" not in t: errs.append("PHOTO-CURRENT token missing")
    if "RUNBOOK-CURRENT" not in t: errs.append("RUNBOOK-CURRENT token missing")
    if "SPEC-CURRENT" not in t: errs.append("SPEC-CURRENT token missing")
    if "BOOT-SIZE-NOT-FOUND" not in t: errs.append("BOOT-SIZE-NOT-FOUND missing")
    order = ["Unmodelled photo text \u2014 RANK 1","EL3 CNTVCR freeze \u2014 RANK 2","Live corruption \u2014 RANK 3","Joint memmap interaction outside modelled margins \u2014 RANK 4"]
    pos = [t.find(o) for o in order]
    if -1 in pos or pos != sorted(pos): errs.append(f"residual order bad {pos}")
    if BASE.exists():
        basedt = dt_lines(BASE.read_text(encoding="utf-8", errors="replace"))
        mydt = dt_lines(t)
        if len(mydt) != 14: errs.append(f"DT lines={len(mydt)} want 14")
        if basedt != mydt: errs.append("DT lines differ from v143 \u00a75 verbatim")
    seg = t.split("## 1a.",1)[1].split("## 2.",1)[0] if "## 1a." in t else ""
    for h in ["test-guide35.py","test-outcome4.py","test-specx2.py","test-guide33.py"]:
        if f"scripts/{h}" not in seg: errs.append(f"obsolete missing in 1a: {h}")
    if seg.count("OBSOLETE-BY-DESIGN") < 4: errs.append("obsolete rows <4")
    def live(name, toks, required=True):
        p = ROOT/name
        if not p.exists():
            print(f"snapshot-or-absent: {name} ABSENT")
            if required: errs.append(f"live absent: {name}")
            return None
        s = p.read_text(encoding="utf-8", errors="replace"); print(f"present: {name} {p.stat().st_size} B")
        for tok in toks:
            if tok not in s: errs.append(f"live {name} missing: {tok}")
        return s
    print(f"snapshot-or-absent: STOCKREADY37 logs count={len(list((ROOT/'logs').glob('phase-stockready37-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stockready37').exists() else 'ABSENT'}")
    sr37 = live("STOCKREADY37-AUDIT.md", ["RUNBOOK-CURRENT","STALE: 0","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","49b2ba07352a89f295970abaac9808fe93c69c1d","43511cb63f493157bea60e95539d6c957073e8ad","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","CP-PRESENT: NO","slot readiness 2/4","50958440","5853721210","1517568","No STALE token found","SPEC-CURRENT"])
    if sr37 is not None:
        if sr37.count("STALE") != 11: errs.append(f"live STOCKREADY37 STALE count={sr37.count('STALE')} want 11")
        if sr37.count("stale") != 1: errs.append(f"live STOCKREADY37 stale count={sr37.count('stale')} want 1")
    print(f"snapshot-or-absent: STOCKSESS35 logs count={len(list((ROOT/'logs').glob('phase-stocksess35-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-stocksess35').exists() else 'ABSENT'}")
    ss35 = live("STOCKSESS35-AUDIT.md", ["SPEC-CURRENT","STALE: 0","36925baae5644921d928475fb7de253ab37776fd","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","49b2ba07352a89f295970abaac9808fe93c69c1d","4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0","42 lines","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","CP-PRESENT: NO","slot readiness 2/4","50958440","5853721210","No STALE token found","RUNBOOK-CURRENT","nothing to quote verbatim as stale"])
    if ss35 is not None:
        if ss35.count("STALE") != 7: errs.append(f"live STOCKSESS35 STALE count={ss35.count('STALE')} want 7")
        if ss35.count("stale") != 1: errs.append(f"live STOCKSESS35 stale count={ss35.count('stale')} want 1")
    print(f"snapshot-or-absent: acpi/PHOTOREC32-AUDIT.md {'PRESENT' if (ROOT/'acpi/PHOTOREC32-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: PHOTOREC32 logs count={len(list((ROOT/'logs').glob('phase-photorec32-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-photorec32').exists() else 'ABSENT'}")
    pr = live("PHOTOREC32-AUDIT.md", ["PHOTO-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","48 lines","SPEC-CURRENT","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","BOOT-SIZE-NOT-FOUND","67108864","80fde4b4462bc844b062c417a60634980ff70c55","No STALE item live"])
    if pr is not None:
        if pr.count("STALE") != 7: errs.append(f"live PHOTOREC32 STALE count={pr.count('STALE')} want 7")
        if pr.count("stale") != 12: errs.append(f"live PHOTOREC32 stale count={pr.count('stale')} want 12")
    print(f"snapshot-or-absent: PHONEREADY34 logs count={len(list((ROOT/'logs').glob('phase-phoneready34-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-phoneready34').exists() else 'ABSENT'}")
    pr34 = live("PHONEREADY34-AUDIT.md", ["RUNBOOK-CURRENT","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe","43511cb63f493157bea60e95539d6c957073e8ad","49b2ba07352a89f295970abaac9808fe93c69c1d","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","No STALE verbatim token to list","PHOTO-CURRENT"])
    if pr34 is not None:
        if pr34.count("STALE") != 10: errs.append(f"live PHONEREADY34 STALE count={pr34.count('STALE')} want 10")
        if pr34.count("stale") != 3: errs.append(f"live PHONEREADY34 stale count={pr34.count('stale')} want 3")
    print(f"snapshot-or-absent: RELEASE172-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE172-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE172-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE172 logs count={len(list((ROOT/'logs').glob('phase-release172-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release172').exists() else 'ABSENT'}")
    live("RELEASE172-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864","RUNBOOK-CURRENT","PHOTO-CURRENT","STALE: 0"], required=False)
    print(f"snapshot-or-absent: RELEASE171-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE171-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE171-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE171 logs count={len(list((ROOT/'logs').glob('phase-release171-*.log')))} tmp={'PRESENT' if (ROOT/'tmp/phase-release171').exists() else 'ABSENT'}")
    live("RELEASE171-AUDIT.md", ["PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","67108864","SPEC-CURRENT","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","PHOTO-CURRENT"], required=False)
    d34 = live("DEVSESS34-AUDIT.md", ["SPEC-CURRENT","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d3","0 stale DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","1488896","1517568","1533952","1542144","1564672","size=389","mtime_ns=1797012606081462440","389B","d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572","BOOT-SIZE-NOT-FOUND","49b2ba07352a89f295970abaac9808fe93c69c1d","43511cb63f493157bea60e95539d6c957073e8ad","d7cae828732e1e0595b637fa171eeadd80a7375a"])
    if d34 is not None:
        if d34.count("STALE") != 4: errs.append(f"live DEVSESS34 STALE count={d34.count('STALE')} want 4")
        if d34.count("stale") != 5: errs.append(f"live DEVSESS34 stale count={d34.count('stale')} want 5")
    live("STOCKSESS34-AUDIT.md", ["SPEC-CURRENT","STALE: 0","49b2ba07352a89f295970abaac9808fe93c69c1d","CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND"])
    print(f"snapshot-or-absent: acpi/PITGATE31-AUDIT.md {'PRESENT' if (ROOT/'acpi/PITGATE31-AUDIT.md').exists() else 'ABSENT'}")
    live("PITGATE31-AUDIT.md", ["Flash STOP unchanged","BOOT-SIZE-NOT-FOUND","rc=2","size=389","mtime_ns=1797012606081462440","67108864","16384 \u00d7 4096 = 67108864","APPLICABLE-4096","1517568","SPEC-CURRENT"])
    live("DEVSESS33-AUDIT.md", ["SPEC-CURRENT","d7cae828732e1e0595b637fa171eeadd80a7375a","size=389","BOOT-SIZE-NOT-FOUND","67108864"])
    live("PHONEREADY33-AUDIT.md", ["RUNBOOK-CURRENT","43511cb63f493157bea60e95539d6c957073e8ad","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES"])
    print(f"snapshot-or-absent: RELEASE170-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE170-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE170-AUDIT.md').exists() else 'ABSENT'}")
    print(f"snapshot-or-absent: RELEASE169-AUDIT.md {'PRESENT '+str((ROOT/'RELEASE169-AUDIT.md').stat().st_size)+' B' if (ROOT/'RELEASE169-AUDIT.md').exists() else 'ABSENT'}")
    for s in ["test-stockready37.py","test-stocksess35.py","test-photorec32.py","test-phoneready34.py","test-devsess34.py","test-stocksess34.py","test-pitgate31.py","test-devsess33.py","test-phoneready33.py","test-hangsynth142.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'}")
        if not p.exists(): errs.append(f"harness absent: {s}")
    for s in ["test-release172.py","test-release171.py","test-release170.py","test-release169.py","test-release168.py","test-release167.py"]:
        p = ROOT/"scripts"/s
        print(f"harness {s}: {'PRESENT '+str(p.stat().st_size)+' B' if p.exists() else 'ABSENT'} (snapshot-or-absent, not required)")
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
        copy = SCRATCH/"HANGSYNTH144-AUDIT.md"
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
    print("PASS hangsynth144: chain PASS-L5, STOCKREADY37+STOCKSESS35 folded (DELTA-ROWS 2) closure words flash STOP unchanged, RUNBOOK-CURRENT, residuals/tree/obsolete confirmed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
