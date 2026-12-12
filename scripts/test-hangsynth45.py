#!/usr/bin/env python3
"""test-hangsynth45.py — stdlib harness for acpi/HANGSYNTH45-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth45.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH45-AUDIT.md"; V44 = ROOT/"acpi/HANGSYNTH44-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth45"
HEAD99="99f10af58291a209d548079b0be723a8c8e86e9a"; HEAD3E="3e1bd6fa3311565dfdea996cb86f5771c17e11ce"
HEAD36="d588535fab70649c2aecb8de506a7b6cf8a80d44"
HEAD21="21f52228c47fe68576884334584304d372cc4968"; PARENT21="ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618"
HEAD81="81c8971ca81dbc9c36ba66bb6abccfe7f995abc1"
HEAD64="64d04a4d8df5554e151c28472936edb837608dfd"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PHONE_SHA="651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
STATUS45_SHA="08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_NONMETA="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_FORM="stock AP present (`AP-PRESENT: YES`)"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[
 ('D45-01','STOCKSESS4 SPEC-CURRENT @`79b8ffe` carried (via STOCKSESS5 cross-check), STOCKSESS2 SPEC-CURRENT STALE: 0 carried at v44, no STOCKSESS5 folded at v44','STOCKSESS5-FOLDED-SPEC-CURRENT-81C8971-0-STALE-STOCK-WORDS-ONLY'),
 ('D45-02','STATUS50 CLAIMS: 13 CHANGED: 2 UNCHANGED: 11 HEAD `64d04a4d8df5554e151c28472936edb837608dfd` carried at v44 §0 via STATUS51-absent snapshot there','STATUS51-FOLDED-HEAD-81C8971C-CHANGED-3-STATUS-WORDS-ONLY'),
]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","STALE: 0","81c8971","81c8971c",HEAD81,HEAD64,
 "CLAIMS: 13","CHANGED: 3","UNCHANGED: 10","67108864","snapshot-or-absent","boot-cause NONE",
 "device effect: none","harness effect:","device-gate effect:","REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2",
 "WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SUPPLY-SOURCE-FOUND",CP_TOK,"50958440","5853721210",
 "CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","slot readiness 2/4",
 "SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339",
 "Odin on Windows only","#502","NO-EVIDENCE","STOP-until-CP/CSC-supplied","STOP until supplied",
 "CSC erases the phone, HOME_CSC keeps your data","user download same-package needed",
 "need same-package CP+CSC files for 4-slot load","8959873024","+1517953024","-4382720","7441920000",
 "RELEASE42-AUDIT.md","RELEASE41-AUDIT.md","RELEASE40-AUDIT.md","BLOCKER-REFINED: 0","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7",
 "READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","flash STOP unchanged","size=389","389 B junk",
 "BOOT-SIZE-NOT-FOUND","no `parsed_int`",PITPARSE_SHA,"APPLICABLE-4096","PIT-BOOT-OVERSIZE","AP-PRESENT: YES",
 AP_FORM,AP_META,"TEST-GUIDE context carried","543 lines",GATE_LINE,"BOOT `67108864` size-GO all",
 "flash STOP pending","device print-pit+photo","BOOT_bytes = parsed_int × F","BOOT_bytes=67108864","16384×4096","8388608",
 FD_SHA,"descriptor count 89","img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK",
 "L4 R09 retry PASS","L5 FD12 PASS","335784","no PIT dump on host","no device photo evidence","MemoryBaseAddress=",
 "fit UNKNOWN","+30720","protocol order, not pure size order",
 "STALE list: empty","OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py","scripts/test-guide34.py",
 "scripts/test-photoform4.py","scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py",
 "scripts/test-guide33.py","LIVE-RESIDUALS-V45: 4","CONFIRMED same as v44","PITGATE3-AUDIT.md","DEVSESS5-AUDIT.md","mtime_ns=1797012606081462440","Unmodelled photo text","EL3 CNTVCR freeze",
 "Live corruption","Joint memmap interaction outside modelled margins","DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B",
 "1366644356","Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect",
 "heimdall flash --BOOT out/Mu-a71-boot-bisect.img","BOOT upload successful","no reboot command","adb absent expected",
 "F = 4096","measured-dump-governs","Measured dump governs","flash STOP unchanged if junk dump",
 "tmp/phase-hangsynth45","test-hangsynth45","OUTCOME-CURRENT","PHOTO-CURRENT","gaps-not-stale","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","TRANSIENT-RACE",HEAD21,PARENT21,"0 stale DEVSESS1 core tokens","spec-ready ≠ executed","present locally yet","RESOLVED","RELEASE38-AUDIT.md","OUTCOMERC1-AUDIT.md","STOCKSESS5-AUDIT.md","STATUS51-AUDIT.md","scripts/test-stocksess5.py","scripts/test-status51.py","ALREADY-RESOLVED","no-edit","≤ BOOT"]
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
        if re.match(r"\| D45-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==2 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D45 row")
    req(len(dlines)==2 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==2 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    r1=dlines[0] if len(dlines)>0 else ""; r2=dlines[1] if len(dlines)>1 else ""
    req(all(x in r1 for x in ["STOCKSESS5-AUDIT.md","SPEC-CURRENT","STALE: 0","81c8971","79b8ffe","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","50958440","5853721210","CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND",CP_TOK,"SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","Odin fact (Windows only","#502","NO-EVIDENCE","≤ BOOT","42 lines","No STALE token found","test-stocksess5.py","boot-cause NONE","flash STOP unchanged","measured-dump-governs","BOOT-SIZE-NOT-FOUND"]),f"{label}: D45-01 STOCKSESS5 stock token")
    req(all(x in r2 for x in ["STATUS51-AUDIT.md","CLAIMS: 13","CHANGED: 3","UNCHANGED: 10","81c8971c",HEAD81,HEAD64,"8959873024","-4382720","1 0","photo outstanding","size=389","BOOT-SIZE-NOT-FOUND","67108864","PASS-L5","gen.py","tmp/phase-hangsynth44","PUSH139","test-status51.py","boot-cause NONE","flash STOP unchanged"]),f"{label}: D45-02 STATUS51 status token")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by STOCKSESS5-folded" in text,f"{label}: obsolete unchanged exact4")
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
                "1488896","1517568","1533952","1542144","1564672","PITGATE3","mtime_ns=1797012606081462440","STATUS46","ASSETS47","size-GO ≠ flash GO","RELEASE37","DEVSESS5",HEAD21,PARENT21,"spec-ready ≠ executed","RELEASE38","OUTCOMERC1","PHOTOREC4","gaps-not-stale","RELEASE41","RELEASE40","STOCKSESS5","STATUS51","81c8971","81c8971c","CHANGED: 3","CLAIMS: 13","8959873024","RELEASE42"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v44" in text and "LIVE-RESIDUALS-V45: 4" in text,f"{label}: residuals confirm/no-reorder vs v44")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14" if re.search(r"TREE-LEAVES: (\d+)",text) else False,f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V44.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH44 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v44 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect",
                "Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied",
                "Odin on Windows only","#502","slot readiness 2/4","STALE: 0","rollback STOP unchanged",
                "SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed","GUIDE44-AUDIT.md",
                "PHONE-READY.md:48-52","SHAFIX51-AUDIT.md","passes=100","DEVSESS3-AUDIT.md","PHONEREADY3-AUDIT.md",
                "RUNBOOK-CURRENT","BISECT3-AUDIT.md","spec-current ≠ flash GO","SHAFIX52-AUDIT.md","passes=53",
                "SHAFIX53-AUDIT.md","ALREADY-RESOLVED","NO EDIT","DEVSESS4-AUDIT.md",HEAD99,"0 stale",
                "OUTCOME2-AUDIT.md","27/27","DECISION-ROWS: 27","OUTCOME-STALE","OUTCOME3-AUDIT.md","OUTCOME-CURRENT","GUIDE46-AUDIT.md","PRESENT (landed, 48 lines)","PHONEREADY4","STOCKREADY2","SHAFIX54","TRANSIENT-RACE","≤ BOOT","PITGATE3","mtime_ns=1797012606081462440","RELEASE37",HEAD21,PARENT21,"DEVSESS5","OUTCOMERC1","spec-ready ≠ executed","PHOTOREC4","gaps-not-stale","STOCKSESS5","STATUS51","81c8971","81c8971c","CHANGED: 3","CLAIMS: 13"]:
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
    try: req(len((ROOT/"PHOTO-INTAKE.md").read_text(errors="replace").splitlines())==48 and hashlib.sha256((ROOT/"PHOTO-INTAKE.md").read_bytes()).hexdigest()=="3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb","PHOTO-INTAKE live 48 lines sha")
    except OSError as e: req(False,f"PHOTO read ({e})")
    req(tok(ROOT/"DEVSESS5-AUDIT.md","SPEC-CURRENT","0 stale DEVSESS1 core tokens",HEAD21,PARENT21,"389B","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,"spec-ready ≠ executed","present locally yet","RESOLVED"),"DEVSESS5 landed tokens live (carried)")
    req((ROOT/"scripts/test-devsess5.py").is_file(),"test-devsess5.py present")
    req(tok(ROOT/"STOCKSESS5-AUDIT.md","SPEC-CURRENT","STALE: 0","81c8971","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SUPPLY-SOURCE-FOUND",CP_TOK,"50958440","5853721210","CP-PRESENT: NO","slot readiness 2/4","SUPER-PRESENT: YES","super.img.lz4:4963065115","VBMETA-PRESENT: YES","vbmeta.img.lz4:3339","Odin fact (Windows only","No STALE token found"),"STOCKSESS5 folded tokens live (D45-01)")
    req((ROOT/"scripts/test-stocksess5.py").is_file(),"test-stocksess5.py present")
    req(tok(ROOT/"STATUS51-AUDIT.md","CLAIMS: 13","CHANGED: 3","UNCHANGED: 10","81c8971c","81c8971",HEAD81,HEAD64,"8959873024","-4382720","PASS-L5","RELEASE41-AUDIT.md"),"STATUS51 folded tokens live (D45-02)")
    req((ROOT/"scripts/test-status51.py").is_file(),"test-status51.py present")
    req(tok(ROOT/"RELEASE42-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0",HEAD81),"RELEASE42 tokens live (carried §0)")
    req((ROOT/"scripts/test-release42.py").is_file(),"test-release42.py present")
    req(tok(ROOT/"OUTCOMERC1-AUDIT.md","OUTCOME-CURRENT","0 stale items","DECISION-ROWS: 27","67108864"),"OUTCOMERC1 landed tokens live (carried D44-01)")
    req((ROOT/"scripts/test-outcomerc1.py").is_file(),"test-outcomerc1.py present")
    req(tok(ROOT/"PHOTOREC4-AUDIT.md","PHOTO-CURRENT","0 stale","MISSING","standalone `(A1)`","OUTCOME-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"),"PHOTOREC4 landed tokens live (carried D44-02)")
    req((ROOT/"scripts/test-photorec4.py").is_file(),"test-photorec4.py present")
    req(tok(ROOT/"RELEASE41-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0"),"RELEASE41 landed tokens live (carried §0)")
    req(tok(ROOT/"RELEASE40-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0"),"RELEASE40 landed tokens live (carried §0)")
    req(tok(ROOT/"PITGATE3-AUDIT.md","Flash STOP unchanged","size=389","BOOT-SIZE-NOT-FOUND","mtime_ns=1797012606081462440",PITPARSE_SHA,"MATCH","STOP all"),"PITGATE3 landed tokens live")
    req((ROOT/"scripts/test-pitgate3.py").is_file(),"test-pitgate3.py present")
    try:
        st=(ROOT/"STOCK-READY.md").read_text(errors="replace")
        req(len(st.splitlines())==42 and "SUPPLY-SOURCE-FOUND" in st and "slot readiness 2/4" in st and "CP-PRESENT: NO" in st and st.count("≤ BOOT")>=2 and CP_TOK in st,"STOCK-READY live 42L L40 supply + gates")
    except OSError as e: req(False,f"STOCK-READY ({e})")
    req(tok(ROOT/"DEVSESS4-AUDIT.md","SPEC-CURRENT","0 stale DEVSESS1 core tokens",HEAD99,HEAD3E,"present locally yet","RESOLVED","67108864"),"DEVSESS4 landed tokens live (carried)")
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
    req(tok(V44,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V44: 4"),"HANGSYNTH44 base PASS-L5 live")
    try:
        dl=Path.home()/"Downloads"; names=os.listdir(dl) if dl.is_dir() else []
        req(len([n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))])==0,"Downloads CP/CSC DXB1 0 live")
    except OSError as e: req(False,f"Downloads ({e})")
    print(f"snapshot-only: STOCKSESS5={os.path.lexists(ROOT/'STOCKSESS5-AUDIT.md')} tmp-stocksess5={os.path.lexists(ROOT/'tmp/phase-stocksess5')} STATUS51={os.path.lexists(ROOT/'STATUS51-AUDIT.md')} tmp-status51={os.path.lexists(ROOT/'tmp/phase-status51')} RELEASE42={os.path.lexists(ROOT/'RELEASE42-AUDIT.md')} RELEASE42script={os.path.lexists(ROOT/'scripts/test-release42.py')} tmp-release42={os.path.lexists(ROOT/'tmp/phase-release42')} "
          f"DEVSESS5={os.path.lexists(ROOT/'DEVSESS5-AUDIT.md')} tmp-devsess5={os.path.lexists(ROOT/'tmp/phase-devsess5')} OUTCOMERC1={os.path.lexists(ROOT/'OUTCOMERC1-AUDIT.md')} tmp-outcomerc1={os.path.lexists(ROOT/'tmp/phase-outcomerc1')} PHOTOREC4={os.path.lexists(ROOT/'PHOTOREC4-AUDIT.md')} tmp-photorec4={os.path.lexists(ROOT/'tmp/phase-photorec4')} RELEASE41={os.path.lexists(ROOT/'RELEASE41-AUDIT.md')} tmp-release41={os.path.lexists(ROOT/'tmp/phase-release41')} RELEASE40={os.path.lexists(ROOT/'RELEASE40-AUDIT.md')} tmp-release40={os.path.lexists(ROOT/'tmp/phase-release40')}")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH45-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
