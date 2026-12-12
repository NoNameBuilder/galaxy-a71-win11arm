#!/usr/bin/env python3
"""test-hangsynth43.py — stdlib harness for acpi/HANGSYNTH43-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth43.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH43-AUDIT.md"; V42 = ROOT/"acpi/HANGSYNTH42-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth43"
HEAD99="99f10af58291a209d548079b0be723a8c8e86e9a"; HEAD3E="3e1bd6fa3311565dfdea996cb86f5771c17e11ce"
HEAD36="d588535fab70649c2aecb8de506a7b6cf8a80d44"
HEAD21="21f52228c47fe68576884334584304d372cc4968"; PARENT21="ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PHONE_SHA="651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD_PHONE4="6fddf1ff67c655cfd2b5851734c6d0db7f347e01"
STATUS45_SHA="08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_NONMETA="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_FORM="stock AP present (`AP-PRESENT: YES`)"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[
 ('D43-01','DEVSESS5 ABSENT at v42 snapshot (carried §0 there, no verdict quoted), DEVSESS4 `SPEC-CURRENT` @`99f10af58291a209d548079b0be723a8c8e86e9a` carried at v42','DEVSESS5-SPEC-CURRENT-21F52228-0-STALE-CLOSURE-WORDS-ONLY'),
]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","OUTCOME-CURRENT","PHOTO-CURRENT","67108864","snapshot-or-absent","boot-cause NONE",
 "device effect: none","harness effect:","device-gate effect:","REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1",
 "PHONEREADY4-AUDIT.md","STOCKREADY2-AUDIT.md","SHAFIX54-AUDIT.md","RELEASE37-AUDIT.md","RELEASE36-AUDIT.md","OUTCOME-CURRENT","PHOTO-CURRENT","GUIDE46-AUDIT.md","37 lines","PRESENT (landed, 48 lines)",
 "48 lines","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","1564672",
 "DECISION-ROWS: 27","absent-and-correctly-absent",
 "PHOTOREC3-AUDIT.md","PHOTO-CURRENT","0 stale tokens","MISSING","standalone `(A1)`",
 "RELEASE35-AUDIT.md","RELEASE36-AUDIT.md","RELEASE37","BLOCKER-REFINED: 0","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 1",
 "READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","flash STOP unchanged","size=389","389 B junk",
 "BOOT-SIZE-NOT-FOUND","no `parsed_int`",PITPARSE_SHA,"APPLICABLE-4096","PIT-BOOT-OVERSIZE","AP-PRESENT: YES",
 AP_FORM,AP_META,"5853721210","TEST-GUIDE context carried","543 lines",GATE_LINE,"BOOT `67108864` size-GO all",
 "flash STOP pending","device print-pit+photo","BOOT_bytes = parsed_int × F","BOOT_bytes=67108864","16384×4096","8388608",
 FD_SHA,"descriptor count 89","img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","335784","no PIT dump on host","no device photo evidence","MemoryBaseAddress=",
 "fit UNKNOWN","+30720","protocol order, not pure size order","SUPPLY-SOURCE-FOUND",CP_TOK,"slot readiness 2/4",
 "CP-PRESENT: NO","STOP-until-CP/CSC-supplied","Odin on Windows only","#502","NO-EVIDENCE","RUNBOOK-CURRENT",
 "STALE list: empty","SPEC-CURRENT","OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py","scripts/test-guide34.py",
 "scripts/test-photoform4.py","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py",
 "scripts/test-guide33.py","LIVE-RESIDUALS-V43: 4","CONFIRMED same as v42","PITGATE3-AUDIT.md","DEVSESS5-AUDIT.md","mtime_ns=1797012606081462440","PITGATE3-FLASH-STOP-UNCHANGED-389B-RC2-PARSER-MATCH","Unmodelled photo text","EL3 CNTVCR freeze",
 "Live corruption","Joint memmap interaction outside modelled margins","DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B",
 "1366644356","Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect",
 "heimdall flash --BOOT out/Mu-a71-boot-bisect.img","BOOT upload successful","no reboot command","adb absent expected",
 "STALE: 0","F = 4096","measured-dump-governs","Measured dump governs","flash STOP unchanged if junk dump",
 "tmp/phase-hangsynth43","test-hangsynth43","TRANSIENT-RACE",HEAD21,PARENT21,"21f52228","ce99d7d","0 stale DEVSESS1 core tokens","spec-ready ≠ executed","present locally yet","RESOLVED","RELEASE38-AUDIT.md","OUTCOMERC1-AUDIT.md","ALREADY-RESOLVED","no-edit"]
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
        if re.match(r"\| D43-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==1 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D43 row")
    req(len(dlines)==1 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==1 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    r=dlines[0] if dlines else ""
    req(all(x in r for x in ["DEVSESS5-AUDIT.md","SPEC-CURRENT",HEAD21,PARENT21,"0 stale DEVSESS1 core tokens","spec-ready ≠ executed","present locally yet","RESOLVED","TEST-GUIDE","non-meta","fd12","PHOTO-CURRENT","size=389","mtime_ns=1797012606081462440","Entry #","BOOT-SIZE-NOT-FOUND","parsed_int",PITPARSE_SHA,"MATCH","99f10af","111 files","boot-cause NONE","flash STOP unchanged","test-devsess5.py","measured-dump-governs","STOP all","67108864","APPLICABLE-4096"]),f"{label}: D43-01 DEVSESS5 closure token")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by DEVSESS5" in text,f"{label}: obsolete unchanged exact4")
    if "| L5 FD12 PASS |" in text:
        t=""; ok=False
        p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            t=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",t) and re.search(r"(descriptor|desc)\D{0,20}\d+",t,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","8388608","67108864",
                "APPLICABLE-4096","BOOT_bytes=67108864","web PIT is not a device dump","flash STOP pending",
                "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs",
                "size=389","DEVSESS4","SPEC-CURRENT","OUTCOME2","OUTCOME-STALE","RELEASE34","OUTCOME3","OUTCOME-CURRENT","GUIDE46","PHOTOREC3","PHOTO-CURRENT","RELEASE35","BLOCKER-REFINED: 1","PHONEREADY4","STOCKREADY2","SHAFIX54","RUNBOOK-CURRENT","TRANSIENT-RACE","RELEASE36","BLOCKER-REFINED: 0",
                "1488896","1517568","1533952","1542144","1564672","PITGATE3","mtime_ns=1797012606081462440","STATUS46","ASSETS47","size-GO ≠ flash GO","RELEASE37","DEVSESS5",HEAD21,PARENT21,"spec-ready ≠ executed","RELEASE38","OUTCOMERC1","OUTCOME-CURRENT"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v42" in text and "LIVE-RESIDUALS-V43: 4" in text,f"{label}: residuals confirm/no-reorder vs v42")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14" if re.search(r"TREE-LEAVES: (\d+)",text) else False,f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V42.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH42 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v41 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect",
                "Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied",
                "Odin on Windows only","#502","slot readiness 2/4","STALE: 0","rollback STOP unchanged",
                "SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed","GUIDE44-AUDIT.md",
                "PHONE-READY.md:48-52","SHAFIX51-AUDIT.md","passes=100","DEVSESS3-AUDIT.md","PHONEREADY3-AUDIT.md",
                "RUNBOOK-CURRENT","BISECT3-AUDIT.md","spec-current ≠ flash GO","SHAFIX52-AUDIT.md","passes=53",
                "SHAFIX53-AUDIT.md","ALREADY-RESOLVED","NO EDIT","DEVSESS4-AUDIT.md",HEAD99,"0 stale",
                "OUTCOME2-AUDIT.md","27/27","DECISION-ROWS: 27","OUTCOME-STALE","OUTCOME3-AUDIT.md","OUTCOME-CURRENT","GUIDE46-AUDIT.md","PRESENT (landed, 48 lines)","PHOTOREC3-AUDIT.md","PHOTO-CURRENT","standalone `(A1)`","PHONEREADY4","STOCKREADY2","SHAFIX54","TRANSIENT-RACE","≤ BOOT","PITGATE3","mtime_ns=1797012606081462440","RELEASE37",HEAD21,PARENT21,"DEVSESS5","OUTCOMERC1","spec-ready ≠ executed"]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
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
        b=(ROOT/"BISECT-PROTOCOL.md").read_text(errors="replace"); bl=b.splitlines()
        req(len(bl)==543 and b.count(AP_FORM)==1 and b.count(AP_META)==1 and b.count("locally now (5853721210 B)")==1
            and b.count("stock AP is absent")==0 and b.count("present locally yet")==0 and b.count("Until it arrives")==0
            and b.count(AP_NONMETA)==0 and b.count("67108864")==0 and GATE_LINE in b,"BISECT post-GUID45 live 543L stale0 gate")
    except OSError as e: req(False,f"BISECT read ({e})")
    req(tok(ROOT/"TEST-GUIDE.md",AP_NONMETA),"TEST-GUIDE non-meta carried live")
    try: req(len((ROOT/"PHOTO-INTAKE.md").read_text(errors="replace").splitlines())==48,"PHOTO-INTAKE live 48 lines")
    except OSError as e: req(False,f"PHOTO read ({e})")
    req(tok(ROOT/"DEVSESS4-AUDIT.md","SPEC-CURRENT","0 stale DEVSESS1 core tokens",HEAD99,HEAD3E,"present locally yet","RESOLVED","67108864"),"DEVSESS4 landed tokens live")
    req((ROOT/"scripts/test-devsess4.py").is_file(),"test-devsess4.py present")
    req(tok(ROOT/"DEVSESS5-AUDIT.md","SPEC-CURRENT","0 stale DEVSESS1 core tokens",HEAD21,PARENT21,"389B","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,"spec-ready ≠ executed","present locally yet","RESOLVED"),"DEVSESS5 landed tokens live")
    req((ROOT/"scripts/test-devsess5.py").is_file(),"test-devsess5.py present")
    req(tok(ROOT/"RELEASE38-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0"),"RELEASE38 landed tokens live (carried §0)")
    req((ROOT/"scripts/test-release38.py").is_file(),"test-release38.py present")
    req(tok(ROOT/"OUTCOMERC1-AUDIT.md","OUTCOME-CURRENT","0 stale items","DECISION-ROWS: 27","67108864"),"OUTCOMERC1 landed tokens live (carried §0)")
    req((ROOT/"scripts/test-outcomerc1.py").is_file(),"test-outcomerc1.py present")
    req(tok(ROOT/"OUTCOME2-AUDIT.md","OUTCOME-STALE","27/27","DECISION-ROWS: 27","37 lines","67108864","out/Mu-a71-boot12-fd12.img"),"OUTCOME2 landed tokens live")
    req((ROOT/"scripts/test-outcome2.py").is_file(),"test-outcome2.py present")
    req(tok(ROOT/"OUTCOME3-AUDIT.md","OUTCOME-CURRENT","0 stale items remain","GUIDE46","DECISION-ROWS: 27"),"OUTCOME3 landed tokens live")
    req((ROOT/"scripts/test-outcome3.py").is_file(),"test-outcome3.py present")
    req(tok(ROOT/"GUIDE46-AUDIT.md","PRESENT (landed, 48 lines)","out/Mu-a71-boot12-fd12.img","67108864"),"GUIDE46 landed tokens live")
    req((ROOT/"scripts/test-guide46.py").is_file(),"test-guide46.py present")
    req(tok(ROOT/"PHOTOREC3-AUDIT.md","PHOTO-CURRENT","0 stale tokens","MISSING","standalone `(A1)`","OUTCOME-CURRENT"),"PHOTOREC3 landed tokens live")
    req((ROOT/"scripts/test-photorec3.py").is_file(),"test-photorec3.py present")
    try:
        oc=(ROOT/"OUTCOME-AUDIT.md").read_text(errors="replace")
        req(oc.count("PRESENT (landed, 48 lines)")==1 and oc.count("37 lines")==0 and "DECISION-ROWS: 27" in oc and oc.count("67108864")==0 and "out/Mu-a71-boot12-fd12.img" in oc and "1564672" in oc,"OUTCOME live GUIDE46 fold tokens")
    except OSError as e: req(False,f"OUTCOME read ({e})")
    try:
        ph=(ROOT/"PHOTO-INTAKE.md").read_text(errors="replace")
        req(ph.count("fd12")==0 and ph.count("BOOT-SIZE-NOT-FOUND")>=1,"PHOTO live fd12-absent + gate token")
    except OSError as e: req(False,f"PHOTO fd12 ({e})")
    req(tok(ROOT/"PHONEREADY4-AUDIT.md","RUNBOOK-CURRENT","STALE list: empty","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",HEAD_PHONE4,"STALE"),"PHONEREADY4 landed tokens live")
    req((ROOT/"scripts/test-phoneready4.py").is_file(),"test-phoneready4.py present")
    req(tok(ROOT/"STOCKREADY2-AUDIT.md","RUNBOOK-CURRENT","STALE: 0","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","42 lines"),"STOCKREADY2 landed tokens live")
    req((ROOT/"scripts/test-stockready2.py").is_file(),"test-stockready2.py present")
    req(tok(ROOT/"SHAFIX54-AUDIT.md","ALREADY-RESOLVED","TRANSIENT-RACE","NO EDIT","STATUS43-AUDIT.md` PRESENT",STATUS45_SHA),"SHAFIX54 landed tokens live")
    try: req(hashlib.sha256((ROOT/"scripts/test-status45.py").read_bytes()).hexdigest()==STATUS45_SHA,"test-status45.py sha MATCH (SHAFIX54 no-edit)")
    except OSError as e: req(False,f"status45 sha ({e})")
    req(tok(ROOT/"PITGATE3-AUDIT.md","Flash STOP unchanged","size=389","BOOT-SIZE-NOT-FOUND","mtime_ns=1797012606081462440",PITPARSE_SHA,"MATCH","STOP all"),"PITGATE3 landed tokens live")
    req((ROOT/"scripts/test-pitgate3.py").is_file(),"test-pitgate3.py present")
    req(tok(ROOT/"RELEASE37-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0"),"RELEASE37 landed tokens live (carried §0)")
    req((ROOT/"scripts/test-release37.py").is_file(),"test-release37.py present")
    try:
        st=(ROOT/"STOCK-READY.md").read_text(errors="replace")
        req(len(st.splitlines())==42 and "STALE" not in st.split(":40")[0][:0] and "SUPPLY-SOURCE-FOUND" in st and "slot readiness 2/4" in st and st.count("≤ BOOT")>=2,"STOCK-READY live 42L L40 supply + gates")
    except OSError as e: req(False,f"STOCK-READY ({e})")
    req(tok(ROOT/"RELEASE36-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0"),"RELEASE36 landed tokens live (carried §0)")
    req(tok(ROOT/"RELEASE35-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 1","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0"),"RELEASE35 landed tokens live (carried §0)")
    req(tok(ROOT/"RELEASE34-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","BLOCKER-REFINED: 0"),"RELEASE34 carried tokens live")
    req(tok(ROOT/"DEVSESS3-AUDIT.md","SPEC-CURRENT","0 stale",HEAD36,"present locally yet"),"DEVSESS3 carried tokens live")
    req(tok(ROOT/"FD12BUILD-AUDIT.md",FD_SHA,"89"),"FD12BUILD sha/desc89 live")
    try:
        ptxt=(ROOT/"PHONE-READY.md").read_text(errors="replace")
        req(len(ptxt.splitlines())==52 and hashlib.sha256((ROOT/"PHONE-READY.md").read_bytes()).hexdigest()==PHONE_SHA
            and "SUPPLY-SOURCE-FOUND" in ptxt and "AP-PRESENT: YES" in ptxt and "It is not present locally yet" not in ptxt
            and ptxt.count("67108864")==0,"PHONE-READY post-GUID44 live 52L sha SUPPLY stale0")
    except OSError as e: req(False,f"PHONE read ({e})")
    try:
        d=ROOT/"tmp/phase-flash-pit.txt"; data=d.read_text(errors="replace")
        req(d.stat().st_size==389 and data.count("Entry #")==0,"live dump 389B 0 Entry #")
    except OSError as e: req(False,f"dump ({e})")
    try: req(hashlib.sha256((ROOT/"scripts/pit-parse.py").read_bytes()).hexdigest()==PITPARSE_SHA,"pit-parse sha MATCH")
    except OSError as e: req(False,f"pit-parse ({e})")
    req(tok(V42,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V42: 4"),"HANGSYNTH42 base PASS-L5 live")
    try:
        dl=Path.home()/"Downloads"; names=os.listdir(dl) if dl.is_dir() else []
        req(len([n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))])==0,"Downloads CP/CSC DXB1 0 live")
    except OSError as e: req(False,f"Downloads ({e})")
    print(f"snapshot-only: PITGATE3={os.path.lexists(ROOT/'PITGATE3-AUDIT.md')} PITGATE3script={os.path.lexists(ROOT/'scripts/test-pitgate3.py')} tmp-pitgate3={os.path.lexists(ROOT/'tmp/phase-pitgate3')} PHONEREADY4={os.path.lexists(ROOT/'PHONEREADY4-AUDIT.md')} tmp-phoneready4={os.path.lexists(ROOT/'tmp/phase-phoneready4')} "
          f"STOCKREADY2={os.path.lexists(ROOT/'STOCKREADY2-AUDIT.md')} tmp-stockready2={os.path.lexists(ROOT/'tmp/phase-stockready2')} "
          f"SHAFIX54={os.path.lexists(ROOT/'SHAFIX54-AUDIT.md')} tmp-shafix54={os.path.lexists(ROOT/'tmp/phase-shafix54')} "
          f"RELEASE37={os.path.lexists(ROOT/'RELEASE37-AUDIT.md')} RELEASE37script={os.path.lexists(ROOT/'scripts/test-release37.py')} tmp-release37={os.path.lexists(ROOT/'tmp/phase-release37')} "
          f"RELEASE36={os.path.lexists(ROOT/'RELEASE36-AUDIT.md')} tmp-release36={os.path.lexists(ROOT/'tmp/phase-release36')} DEVSESS5={os.path.lexists(ROOT/'DEVSESS5-AUDIT.md')} DEVSESS5script={os.path.lexists(ROOT/'scripts/test-devsess5.py')} tmp-devsess5={os.path.lexists(ROOT/'tmp/phase-devsess5')} RELEASE38={os.path.lexists(ROOT/'RELEASE38-AUDIT.md')} RELEASE38script={os.path.lexists(ROOT/'scripts/test-release38.py')} tmp-release38={os.path.lexists(ROOT/'tmp/phase-release38')} OUTCOMERC1={os.path.lexists(ROOT/'OUTCOMERC1-AUDIT.md')} OUTCOMERC1script={os.path.lexists(ROOT/'scripts/test-outcomerc1.py')} tmp-outcomerc1={os.path.lexists(ROOT/'tmp/phase-outcomerc1')}")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH43-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
