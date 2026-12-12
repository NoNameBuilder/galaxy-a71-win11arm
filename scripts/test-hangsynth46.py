#!/usr/bin/env python3
"""test-hangsynth46.py — stdlib harness for acpi/HANGSYNTH46-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth46.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH46-AUDIT.md"; V45 = ROOT/"acpi/HANGSYNTH45-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth46"
HEAD21="21f52228c47fe68576884334584304d372cc4968"; PARENT21="ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PHONE_SHA="651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_NONMETA="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_FORM="stock AP present (`AP-PRESENT: YES`)"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
GATE_LINE2="Gate: image size must be ≤ BOOT size else STOP — do not flash."
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[
 ('D46-01','PITGATE3 dump/parser gate words carried at v45 (D42-01, 389B junk rc2 STOP, parser MATCH), no PITGATE4 folded at v45','PITGATE4-FOLDED-389B-RC2-PARSER-MATCH-FLASH-STOP-UNCHANGED'),
]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","67108864","snapshot-or-absent","boot-cause NONE",
 "device effect: none","harness effect:","device-gate effect:","REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1",
 "PITGATE4-AUDIT.md","DEVSESS6-AUDIT.md","RELEASE43-AUDIT.md","flash STOP unchanged","size=389","389 B junk",
 "no `parsed_int`",PITPARSE_SHA,"mtime_ns=1797012606081462440","APPLICABLE-4096","PIT-BOOT-OVERSIZE","measured-dump-governs",
 "16384 × 4096 = 67108864","gate line verbatim",GATE_LINE2,"1488896","1517568","1533952","1542144","1564672",
 "STATUS52-AUDIT.md","ABSENT at first lane-start check","PRESENT 45032 B","18344 B","4435 B",
 "PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0",
 "7765 B 164 lines","SPEC-CURRENT","STALE: 0","81c8971","CLAIMS: 13","CHANGED: 3",
 "SUPPLY-SOURCE-FOUND",CP_TOK,"CP-PRESENT: NO","slot readiness 2/4","Odin on Windows only","#502","NO-EVIDENCE",
 "STOP-until-CP/CSC-supplied","543 lines",GATE_LINE,"BOOT `67108864` size-GO all","flash STOP pending","device print-pit+photo",
 "BOOT_bytes = parsed_int × F","BOOT_bytes=67108864","16384×4096","8388608",FD_SHA,"descriptor count 89",
 "img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md","L1 exact-name dir PRESENT-SYMLINK",
 "L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS","335784",
 "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","fit UNKNOWN","+30720",
 "protocol order, not pure size order","OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py",
 "scripts/test-guide34.py","scripts/test-photoform4.py","scripts/test-guide35.py","scripts/test-outcome4.py",
 "scripts/test-specx2.py","scripts/test-guide33.py","LIVE-RESIDUALS-V46: 4","CONFIRMED same as v45",
 "PITGATE3-AUDIT.md","DEVSESS5-AUDIT.md","Unmodelled photo text","EL3 CNTVCR freeze","Live corruption",
 "Joint memmap interaction outside modelled margins","DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B","1366644356",
 "Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect","flash STOP unchanged if junk dump",
 "tmp/phase-hangsynth46","test-hangsynth46","OUTCOME-CURRENT","PHOTO-CURRENT","gaps-not-stale",HEAD21,PARENT21,
 "Measured dump governs","≤ BOOT","test-pitgate4.py","test-release43.py"]
LINKS=["L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS"]
RANKS=["Unmodelled photo text","EL3 CNTVCR freeze","Live corruption","Joint memmap interaction outside modelled margins"]
FIXED3=["scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py"]
OBSOLETE4=["scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py"]
def sec(t,a,b): return t.split(a,1)[1].split(b,1)[0] if a in t else ""
def check(text,label):
    fails=[]
    def req(c,m):
        print(f"{'ok  ' if c else 'FAIL'}  {m}")
        if not c: fails.append(m)
    pairs=[]; dlines=[]
    for line in text.splitlines():
        if re.match(r"\| D46-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==1 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D46 row")
    req(len(dlines)==1 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==1 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    r1=dlines[0] if dlines else ""
    req(all(x in r1 for x in ["PITGATE4-AUDIT.md","size=389","mtime_ns=1797012606081462440","BOOT-SIZE-NOT-FOUND","rc=2","stdout='BOOT-SIZE-NOT-FOUND","no `parsed_int`",PITPARSE_SHA,"MATCH","16384 × 4096 = 67108864","measured-dump-governs",GATE_LINE2,"1488896","1517568","1533952","1542144","1564672","STATUS52-AUDIT.md","ABSENT at first lane-start check","PRESENT 45032 B","test-pitgate4.py","boot-cause NONE","flash STOP unchanged","Entry #","Heimdall v2.2.2","ERROR: Protocol initialisation failed!"]),f"{label}: D46-01 PITGATE4 gate token")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by PITGATE4-folded" in text,f"{label}: obsolete unchanged exact4 PITGATE4")
    if "| L5 FD12 PASS |" in text:
        t=""; ok=False
        p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            t=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",t) and re.search(r"(descriptor|desc)\D{0,20}\d+",t,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    req("PITGATE4 (D46-01" in s2 and "PASS-L5" in s2,f"{label}: s2 PITGATE4 folds no link PASS-L5")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","8388608","67108864",
                "APPLICABLE-4096","BOOT_bytes=67108864","web PIT is not a device dump","flash STOP pending",
                "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs",
                "size=389","PITGATE3","PITGATE4","mtime_ns=1797012606081462440",PITPARSE_SHA,"measured-dump-governs",
                GATE_LINE2,"1488896","1517568","1533952","1542144","1564672","DEVSESS5",HEAD21,"RELEASE38","OUTCOMERC1","PHOTOREC4",
                "STOCKSESS5","STATUS51","81c8971","RELEASE42","RELEASE43","DEVSESS6","PASS: 0 BLOCKED: 7","BLOCKER-REFINED: 0","7765 B"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v45" in text and "LIVE-RESIDUALS-V46: 4" in text,f"{label}: residuals confirm/no-reorder vs v45")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(bool(re.search(r"TREE-LEAVES: (\d+)",text)) and re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14",f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V45.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH45 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v45 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect",
                "Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied",
                "Odin on Windows only","#502","slot readiness 2/4","STALE: 0","rollback STOP unchanged",
                "SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed",
                "RUNBOOK-CURRENT","OUTCOME-CURRENT","PHOTO-CURRENT","PITGATE4","DEVSESS6","RELEASE43",
                "mtime_ns=1797012606081462440","16384 × 4096 = 67108864",GATE_LINE2,"size=389","BOOT-SIZE-NOT-FOUND",
                "PITGATE3","STOCKSESS5","STATUS51"]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
    req("DEVSESS6 pending-at-first-check" in text and "ABSENT first" in text,f"{label}: DEVSESS6 pending-at-first-check snapshot-or-absent")
    return fails
def tok(p,*xs):
    try: t=p.read_text(errors="replace")
    except OSError: return False
    return all(x in t for x in xs)
def live():
    fails=[]
    def req(c,m):
        print(f"{'ok  ' if c else 'FAIL'}  live: {m}")
        if not c: fails.append(m)
    try:
        b=(ROOT/"BISECT-PROTOCOL.md").read_text(errors="replace")
        req(len(b.splitlines())==543 and b.count(AP_FORM)==1 and b.count(AP_META)==1 and b.count("stock AP is absent")==0 and b.count("67108864")==0 and GATE_LINE in b,"BISECT post-GUID45 live 543L stale0 gate")
    except OSError as e: req(False,f"BISECT read ({e})")
    req(tok(ROOT/"TEST-GUIDE.md",AP_NONMETA),"TEST-GUIDE non-meta carried live")
    try: req(len((ROOT/"PHOTO-INTAKE.md").read_text(errors="replace").splitlines())==48 and hashlib.sha256((ROOT/"PHOTO-INTAKE.md").read_bytes()).hexdigest()=="3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","PHOTO-INTAKE live 48 lines sha")
    except OSError as e: req(False,f"PHOTO read ({e})")
    req(tok(ROOT/"PITGATE4-AUDIT.md","Flash STOP unchanged","size=389","BOOT-SIZE-NOT-FOUND","mtime_ns=1797012606081462440",PITPARSE_SHA,"MATCH","STOP all","measured-dump-governs"),"PITGATE4 folded tokens live (D46-01)")
    req((ROOT/"scripts/test-pitgate4.py").is_file(),"test-pitgate4.py present")
    req(tok(ROOT/"RELEASE43-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0"),"RELEASE43 tokens live (carried §0)")
    req((ROOT/"scripts/test-release43.py").is_file(),"test-release43.py present")
    req(tok(ROOT/"STOCKSESS5-AUDIT.md","SPEC-CURRENT","STALE: 0","81c8971"),"STOCKSESS5 carried tokens live")
    req(tok(ROOT/"STATUS51-AUDIT.md","CLAIMS: 13","CHANGED: 3","UNCHANGED: 10","PASS-L5"),"STATUS51 carried tokens live")
    req(tok(ROOT/"DEVSESS5-AUDIT.md","SPEC-CURRENT",HEAD21,"BOOT-SIZE-NOT-FOUND",PITPARSE_SHA),"DEVSESS5 carried tokens live")
    req(tok(ROOT/"FD12BUILD-AUDIT.md",FD_SHA,"89"),"FD12BUILD sha/desc89 live")
    try:
        ptxt=(ROOT/"PHONE-READY.md").read_text(errors="replace")
        req(len(ptxt.splitlines())==52 and hashlib.sha256((ROOT/"PHONE-READY.md").read_bytes()).hexdigest()==PHONE_SHA and "SUPPLY-SOURCE-FOUND" in ptxt and ptxt.count("67108864")==0,"PHONE-READY live 52L sha SUPPLY")
    except OSError as e: req(False,f"PHONE read ({e})")
    try:
        st=(ROOT/"STOCK-READY.md").read_text(errors="replace")
        req(len(st.splitlines())==42 and "SUPPLY-SOURCE-FOUND" in st and "slot readiness 2/4" in st and st.count("≤ BOOT")>=2 and CP_TOK in st,"STOCK-READY live 42L L40 supply + gates")
    except OSError as e: req(False,f"STOCK-READY ({e})")
    try:
        d=ROOT/"tmp/phase-flash-pit.txt"; data=d.read_text(errors="replace")
        req(d.stat().st_size==389 and data.count("Entry #")==0,"live dump 389B 0 Entry #")
    except OSError as e: req(False,f"dump ({e})")
    try: req(hashlib.sha256((ROOT/"scripts/pit-parse.py").read_bytes()).hexdigest()==PITPARSE_SHA,"pit-parse sha MATCH")
    except OSError as e: req(False,f"pit-parse ({e})")
    req(tok(V45,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V45: 4"),"HANGSYNTH45 base PASS-L5 live")
    try:
        dl=Path.home()/"Downloads"; names=os.listdir(dl) if dl.is_dir() else []
        req(len([n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))])==0,"Downloads CP/CSC DXB1 0 live")
    except OSError as e: req(False,f"Downloads ({e})")
    print(f"snapshot-only: PITGATE4={os.path.lexists(ROOT/'PITGATE4-AUDIT.md')} tmp-pitgate4={os.path.lexists(ROOT/'tmp/phase-pitgate4')} DEVSESS6={os.path.lexists(ROOT/'DEVSESS6-AUDIT.md')} DEVSESS6script={os.path.lexists(ROOT/'scripts/test-devsess6.py')} tmp-devsess6={os.path.lexists(ROOT/'tmp/phase-devsess6')} RELEASE43={os.path.lexists(ROOT/'RELEASE43-AUDIT.md')} tmp-release43={os.path.lexists(ROOT/'tmp/phase-release43')}")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH46-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
        seed.write_text(seeded); print(f"seed: flipped PASS-L5->PASS-L9 in {seed} flipped={flipped}")
        fails=check(seeded,"seed")
        try: seed.unlink()
        except OSError: pass
        try: TMP.rmdir()
        except OSError: pass
        after=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); print(f"seed: production sha unchanged={before==after}")
        if fails: print(f"RESULT FAIL (seed expected): {len(fails)}"); return 1
        print("RESULT PASS (seed UNEXPECTED)"); return 0
    fails=check(text,"audit")+live()
    print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)}"); return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
