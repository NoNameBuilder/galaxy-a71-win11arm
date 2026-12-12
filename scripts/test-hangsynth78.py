#!/usr/bin/env python3
"""test-hangsynth78.py — stdlib harness for acpi/HANGSYNTH78-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth77.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH78-AUDIT.md"; V77 = ROOT/"acpi/HANGSYNTH77-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth78"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PHOTO_SHA="3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
HEAD093="093a3aec29c966d0f660da13fcca2df228e27078"; HEAD093S="093a3ae"
HEADD65="d658c63bb6397e1021b272e12fea61d62c19354b"; HEADD65S="d658c63"
HEADEE07="ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a"; HEADEE07S="ee07a9b"
HEAD32="32c1a8d8a76c0588da8f17704df887df88386cb4"; HEAD32S="32c1a8d"
HEADA98="a98e535f2469e7af21b3d5e37414e3c68392b586"; HEADA98S="a98e535"
MTIME_NS="1797012606081462440"
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[('D78-01','no STOCKSESS14 delta row at v77','STOCKSESS14-FOLDED-SPEC-CURRENT-A98E535-STALE0-FLASH-STOP-UNCHANGED')]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","PHOTO-CURRENT","BOOT-SIZE-NOT-FOUND","67108864","snapshot-or-absent","boot-cause NONE","device effect: none","harness effect:","device-gate effect:",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V78: 4","TREE-LEAVES: 14",
 "HANGSYNTH77-AUDIT.md","64952 B","521 lines","test-hangsynth77.py","21838 B","logs/phase-hangsynth77-*","tmp/phase-hangsynth77","D76-01","DEVSESS14-FOLDED-SPEC-CURRENT-EE07A9B-STALE0-FLASH-STOP-UNCHANGED",
 "STOCKSESS13-AUDIT.md","11673 B","139 lines","test-stocksess13.py","10548 B","logs/phase-stocksess13-*","tmp/phase-stocksess13","STOCKSESS13-FOLDED-SPEC-CURRENT-32C1A8D-STALE0-FLASH-STOP-UNCHANGED","STOCKSESS13-folded-v77","no STOCKSESS13 file in set","test-stocksess13.py` is not in the obsolete-4 set",HEAD32,HEAD32S,
 "STALE: 0","No STALE token found — nothing to quote verbatim as stale","STOP until supplied","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SLOT-ORDER-PROVEN","need same-package CP+CSC files for 4-slot load","user download same-package needed","CP/CSC user-supply-needed","map-proven-but-files-ABSENT","Odin fact (Windows only","Gate: bisect img 1517568 B must be ≤ BOOT size else STOP","Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP","42 lines",
 "STOCKSESS14-AUDIT.md","11837 B","142 lines","test-stocksess14.py","9955 B","logs/phase-stocksess14-*","tmp/phase-stocksess14","STOCKSESS14-FOLDED-SPEC-CURRENT-A98E535-STALE0-FLASH-STOP-UNCHANGED","STOCKSESS14-folded-v78","no STOCKSESS14 file in set","test-stocksess14.py` is not in the obsolete-4 set",HEADA98,HEADA98S,"WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","STOCKREADY13-AUDIT.md","8652 B","118 lines","test-stockready13.py","8903 B","logs/phase-stockready13-*","tmp/phase-stockready13","RUNBOOK-CURRENT","STOCKREADY13-snapshot","no STOCKREADY13 file in set","test-stockready13.py` is not in the obsolete-4 set",HEADA98,HEADA98S,
 "RELEASE80-AUDIT.md","28846 B","174 lines","test-release80.py","15472 B","logs/phase-release80-*","tmp/phase-release80","RELEASE80-snapshot","no RELEASE80 file in set","test-release80.py` is not in the obsolete-4 set","RELEASE79-AUDIT.md","28373 B","169 lines","test-release79.py","15388 B","logs/phase-release79-*","tmp/phase-release79","RELEASE79-snapshot","no RELEASE79 file in set","test-release79.py` is not in the obsolete-4 set","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "DEVSESS14-AUDIT.md","19408 B","153 lines","test-devsess14.py","5175 B","logs/phase-devsess14-*","tmp/phase-devsess14","DEVSESS14-folded-v76","no DEVSESS14 file in set","test-devsess14.py` is not in the obsolete-4 set",HEADEE07,HEADEE07S,
 "0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","not `SPEC-STALE`","Execution stays gated (spec-ready ≠ executed)",
 "is **not` + `present locally yet`","It is not present locally yet","stale quoted if any","Flash STOP unchanged:",PITPARSE_SHA,PHOTO_SHA,"PHOTO-INTAKE.md` 48 lines","PHOTO-CURRENT` cross-check","measured-dump-governs","size=389",MTIME_NS,"no `parsed_int`","BOOT_bytes` unknown","PIT-BOOT-OVERSIZE","APPLICABLE-4096","16384 × 4096 = 67108864","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "PITGATE12-AUDIT.md","8580 B","177 lines","test-pitgate12.py","7439 B","logs/phase-pitgate12-*","tmp/phase-pitgate12","PITGATE12-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND","PITGATE12-folded-v75","no PITGATE12 file in set","test-pitgate12.py` is not in the obsolete-4 set","count 0 `STALE`","count 0 `stale`","nothing live-stale to quote verbatim",
 "RELEASE78-AUDIT.md","28631 B","172 lines","test-release78.py","15385 B","logs/phase-release78-*","tmp/phase-release78","RELEASE78-snapshot","no RELEASE78 file in set","READINESS-CHAIN: PRESENT-L1-L5","PASS 0 BLOCKED 7",
 "RELEASE77-AUDIT.md","29592 B","181 lines","test-release77.py","15541 B","logs/phase-release77-*","tmp/phase-release77","RELEASE77-snapshot","no RELEASE77 file in set",
 "DEVSESS13-AUDIT.md","19317 B","151 lines","test-devsess13.py","5048 B","logs/phase-devsess13-*","tmp/phase-devsess13","DEVSESS13-folded-v73","no DEVSESS13 file in set","No STALE DEVSESS1 token to list",
 "PHOTOREC10-AUDIT.md","12158 B","129 lines","test-photorec10.py","6951 B","logs/phase-photorec10-*","tmp/phase-photorec10","0 stale tokens","No STALE item live against PHOTO-INTAKE.md","MISSING","gaps-not-stale",
 "PHONEREADY12-AUDIT.md","9463 B","114 lines","OUTCOMERC7-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","DEVSESS12-AUDIT.md","PITGATE11-AUDIT.md","PITGATE10-AUDIT.md","STOCKREADY10-AUDIT.md","STOCKSESS11-AUDIT.md","PHONEREADY11-AUDIT.md","OUTCOMERC6-AUDIT.md","D76-01","D75-01","D74-01","D73-01","D72-01","D71-01","D70-01","D69-01","D68-01","D67-01","D67-02","D66-01","D65-01",
 "flash STOP unchanged all candidates","BOOT `67108864` size-GO all","flash STOP pending","device print-pit+photo",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F","8388608",FD_SHA,"descriptor count 89","img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS","335784",
 "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","fit UNKNOWN","+30720","protocol order, not pure size order","16384×4096","BOOT_bytes=67108864",
 "OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "CONFIRMED same as v77","Unmodelled photo text","EL3 CNTVCR freeze","Live corruption","Joint memmap interaction outside modelled margins",
 "DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B","1366644356","Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect",
 "tmp/phase-hangsynth78","test-hangsynth78","Odin on Windows only","#502","NO-EVIDENCE","STOP-until-CP/CSC-supplied",CP_TOK,"slot readiness 2/4","CP-PRESENT: NO","SUPPLY-SOURCE-FOUND","STOP until supplied"]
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
        if re.match(r"\| D78-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==1 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D78 row")
    req(len(dlines)==1 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==1 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    req("flash STOP unchanged" in text and "flash STOP unchanged all candidates" in text,f"{label}: flash STOP unchanged")
    r1=dlines[0] if dlines else ""
    req(all(x in r1 for x in ["STOCKSESS14-AUDIT.md","SPEC-CURRENT",HEADA98,HEADA98S,"STALE: 0","No STALE token found — nothing to quote verbatim as stale","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","need same-package CP+CSC files for 4-slot load","user download same-package needed","Odin fact (Windows only","NO-EVIDENCE","Gate: bisect img 1517568 B must be ≤ BOOT size else STOP","42 lines","BOOT-SIZE-NOT-FOUND","measured-dump-governs","67108864",PITPARSE_SHA,"test-stocksess14.py","boot-cause NONE","flash STOP unchanged","device effect: none"]),f"{label}: D78-01 STOCKSESS14 token")
    req("PASS-L5" in text and "SPEC-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text and "STOCKSESS14" in text and "PITGATE12" in text,f"{label}: PASS-L5 + SPEC-CURRENT + BOOT-SIZE-NOT-FOUND tokens")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by" in text and "STOCKSESS14-folded-v78" in text and "RELEASE80-snapshot" in text and "STOCKSESS13-folded-v77" in text and "RELEASE79-snapshot" in text and "STOCKREADY13-snapshot" in text and "DEVSESS14-folded-v76" in text and "PITGATE12-folded-v75" in text and "RELEASE77-snapshot" in text and "DEVSESS13-folded-v73" in text,f"{label}: obsolete unchanged exact4 v77")
    if "| L5 FD12 PASS |" in text:
        ok=False; p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            tt=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",tt) and re.search(r"(descriptor|desc)\D{0,20}\d+",tt,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    req("STOCKSESS14 (D78-01 folded" in s2 and "RELEASE80 (§0 snapshot" in s2 and "STOCKSESS13 (D77-01 carried" in s2 and "RELEASE79 (§0 snapshot" in s2 and "STOCKREADY13 (§0 snapshot supporting" in s2 and "DEVSESS14 (D76-01 carried" in s2 and "PITGATE12 (D75-01 carried" in s2 and "DEVSESS13 (D73-01 carried" in s2 and "PASS-L5" in s2 and "SPEC-CURRENT" in text,f"{label}: s2 fold no link PASS-L5/SPEC-CURRENT token")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","67108864","APPLICABLE-4096","web PIT is not a device dump","flash STOP pending","no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs","size=389","1488896","1517568","1533952","1542144","1564672","STOCKSESS14","SPEC-CURRENT",HEADA98,HEADA98S,"STOCKSESS13","SPEC-CURRENT",HEAD32,"RELEASE80","28846 B","15472 B","STALE: 0","No STALE token found — nothing to quote verbatim as stale","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied",HEADA98,"RUNBOOK-CURRENT","is **not","present locally yet","It is not present locally yet",PITPARSE_SHA,"PITGATE12","Flash STOP unchanged:",MTIME_NS,"count 0 `STALE`","nothing live-stale to quote verbatim","RELEASE79","28373 B","15388 B","PRESENT-L1-L5","measured-dump-governs","CP-PRESENT: NO","slot readiness 2/4","DEVSESS14","DEVSESS13","PHOTOREC10","PHOTO-CURRENT"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v77" in text and "LIVE-RESIDUALS-V78: 4" in text,f"{label}: residuals confirm/no-reorder vs v77")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(bool(re.search(r"TREE-LEAVES: (\d+)",text)) and re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14",f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V77.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH77 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v76 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect","Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied","Odin on Windows only","#502","slot readiness 2/4","rollback STOP unchanged","SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed","BOOT-SIZE-NOT-FOUND","389B",PITPARSE_SHA,"measured-dump-governs","spec-ready","CP-PRESENT: NO","STOCKSESS14","D78-01",HEADA98,HEADA98S,"RELEASE80","STOCKSESS13","D77-01",HEAD32,HEAD32S,"STALE: 0","No STALE token found — nothing to quote verbatim as stale","RELEASE79","STOCKREADY13",HEADA98,"DEVSESS14","D76-01","is **not","present locally yet","It is not present locally yet","PITGATE12","D75-01","DEVSESS13","D73-01",HEADD65S,HEADEE07,HEADEE07S,"Stale count: 0 DEVSESS1 core tokens","PHOTOREC10","D72-01","PHOTO-CURRENT"]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
    req("STOCKSESS14-FOLDED" in text and "PASS-L5" in text and "SPEC-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text,f"{label}: D78 folded + PASS-L5/SPEC-CURRENT/BOOT-SIZE tokens")
    return fails
def tok(p,*xs):
    try: tt=p.read_text(errors="replace")
    except OSError: return False
    return all(x in tt for x in xs)
def live():
    fails=[]
    def req(c,m):
        print(f"{'ok  ' if c else 'FAIL'}  live: {m}")
        if not c: fails.append(m)
    req(tok(ROOT/"STOCKSESS14-AUDIT.md","SPEC-CURRENT",HEADA98,HEADA98S,"STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","need same-package CP+CSC files for 4-slot load","user download same-package needed","Odin fact (Windows only","NO-EVIDENCE","42 lines"),"STOCKSESS14 folded tokens live (D78-01)")
    req((ROOT/"scripts/test-stocksess14.py").is_file(),"test-stocksess14.py present")
    req((ROOT/"scripts/test-stocksess13.py").is_file(),"test-stocksess13.py present")
    req(tok(ROOT/"STOCKREADY13-AUDIT.md","RUNBOOK-CURRENT",HEADA98,HEADA98S,"STALE: 0","SPEC-CURRENT",HEAD32,"CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND","SLOT-ORDER-PROVEN","42 lines"),"STOCKREADY13 supporting tokens live (§0)")
    req((ROOT/"scripts/test-stockready13.py").is_file(),"test-stockready13.py present")
    req(tok(ROOT/"RELEASE80-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","PASS: 0 BLOCKED: 7"),"RELEASE80 snapshot tokens live (§0)")
    req(tok(ROOT/"RELEASE79-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","PASS: 0 BLOCKED: 7"),"RELEASE79 carried snapshot tokens live (§0)")
    req(tok(ROOT/"DEVSESS14-AUDIT.md","SPEC-CURRENT",HEADEE07,HEADEE07S,"0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","SPEC-STALE","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,MTIME_NS,"size=389","is **not","present locally yet","It is not present locally yet"),"DEVSESS14 carried tokens live (D76-01)")
    req((ROOT/"scripts/test-devsess14.py").is_file(),"test-devsess14.py present")
    req(tok(ROOT/"PITGATE12-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs",PITPARSE_SHA,"size=389",MTIME_NS,"no `parsed_int`","BOOT_bytes` unknown"),"PITGATE12 carried tokens live (D75-01)")
    try:
        _pt=(ROOT/"PITGATE12-AUDIT.md").read_text(errors="replace"); req(_pt.count("STALE")==0 and _pt.count("stale")==0,"PITGATE12 stale count 0 live (stale quoted if any)")
    except OSError as e: req(False,f"PITGATE12 stale live ({e})")
    req(tok(ROOT/"RELEASE78-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","PASS: 0 BLOCKED: 7"),"RELEASE78 carried snapshot tokens live (§0)")
    req(tok(ROOT/"DEVSESS13-AUDIT.md","SPEC-CURRENT",HEADD65,HEADD65S,"0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,MTIME_NS,"size=389","PHOTO-CURRENT",PHOTO_SHA),"DEVSESS13 carried tokens live (D73-01)")
    req((ROOT/"scripts/test-devsess13.py").is_file(),"test-devsess13.py present")
    req(tok(ROOT/"PITGATE11-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA),"PITGATE11 carried tokens live (D74-01)")
    req((ROOT/"scripts/test-pitgate12.py").is_file(),"test-pitgate12.py present")
    req((ROOT/"scripts/test-pitgate11.py").is_file(),"test-pitgate11.py present (carried)")
    req(tok(ROOT/"PHOTOREC10-AUDIT.md","PHOTO-CURRENT",HEAD093,HEAD093S,PHOTO_SHA,"48 lines","No STALE item live against `PHOTO-INTAKE.md`","gaps-not-stale","PRESENT (landed, 48 lines)"),"PHOTOREC10 carried tokens live (D72-01)")
    req(tok(ROOT/"PHONEREADY12-AUDIT.md","RUNBOOK-CURRENT",HEAD093,HEAD093S),"PHONEREADY12 carried tokens live (D71-01)")
    req(tok(ROOT/"DEVSESS12-AUDIT.md","SPEC-CURRENT",HEAD093,HEAD093S,"0 stale DEVSESS1 core tokens"),"DEVSESS12 carried tokens live (D69-01)")
    req(tok(ROOT/"PITGATE10-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND"),"PITGATE10 carried tokens live (D68-01)")
    try:
        import subprocess
        r=subprocess.run(["python3","scripts/pit-parse.py","tmp/phase-flash-pit.txt"],cwd=str(ROOT),capture_output=True,text=True,timeout=30)
        req(r.returncode==2 and r.stdout=="BOOT-SIZE-NOT-FOUND\n" and r.stderr=="BOOT-SIZE-NOT-FOUND\n","live parser rc2 BOOT-SIZE-NOT-FOUND")
    except OSError as e: req(False,f"parser live ({e})")
    req(tok(ROOT/"FD12BUILD-AUDIT.md",FD_SHA,"89"),"FD12BUILD sha/desc89 live")
    try: req(len((ROOT/"PHOTO-INTAKE.md").read_text(errors="replace").splitlines())==48 and hashlib.sha256((ROOT/"PHOTO-INTAKE.md").read_bytes()).hexdigest()==PHOTO_SHA,"PHOTO-INTAKE live 48 lines sha")
    except OSError as e: req(False,f"PHOTO read ({e})")
    try:
        d=ROOT/"tmp/phase-flash-pit.txt"; data=d.read_text(errors="replace")
        req(d.stat().st_size==389 and data.count("Entry #")==0,"live dump 389B 0 Entry #")
    except OSError as e: req(False,f"dump ({e})")
    try: req(hashlib.sha256((ROOT/"scripts/pit-parse.py").read_bytes()).hexdigest()==PITPARSE_SHA,"pit-parse sha MATCH")
    except OSError as e: req(False,f"pit-parse ({e})")
    req(tok(V77,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V77: 4","DELTA-ROWS: 1","D77-01","STOCKSESS13-AUDIT.md","SPEC-CURRENT"),"HANGSYNTH77 base PASS-L5 live")
    print(f"snapshot-only: STOCKSESS14={os.path.lexists(ROOT/'STOCKSESS14-AUDIT.md')} STOCKSESS13={os.path.lexists(ROOT/'STOCKSESS13-AUDIT.md')} test-stocksess13={os.path.lexists(ROOT/'scripts/test-stocksess13.py')} tmp-stocksess13={os.path.lexists(ROOT/'tmp/phase-stocksess13')} STOCKREADY13={os.path.lexists(ROOT/'STOCKREADY13-AUDIT.md')} tmp-stockready13={os.path.lexists(ROOT/'tmp/phase-stockready13')} RELEASE80={os.path.lexists(ROOT/'RELEASE80-AUDIT.md')} RELEASE79={os.path.lexists(ROOT/'RELEASE79-AUDIT.md')} test-release79={os.path.lexists(ROOT/'scripts/test-release79.py')} tmp-release79={os.path.lexists(ROOT/'tmp/phase-release79')} DEVSESS14={os.path.lexists(ROOT/'DEVSESS14-AUDIT.md')} tmp-devsess14={os.path.lexists(ROOT/'tmp/phase-devsess14')} PITGATE12={os.path.lexists(ROOT/'PITGATE12-AUDIT.md')} tmp-pitgate12={os.path.lexists(ROOT/'tmp/phase-pitgate12')} RELEASE78={os.path.lexists(ROOT/'RELEASE78-AUDIT.md')} tmp-release78={os.path.lexists(ROOT/'tmp/phase-release78')} DEVSESS13={os.path.lexists(ROOT/'DEVSESS13-AUDIT.md')} tmp-devsess13={os.path.lexists(ROOT/'tmp/phase-devsess13')} PHOTOREC10={os.path.lexists(ROOT/'PHOTOREC10-AUDIT.md')} tmp-photorec10={os.path.lexists(ROOT/'tmp/phase-photorec10')} (snapshot-or-absent, not asserted live for size)")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH78-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
