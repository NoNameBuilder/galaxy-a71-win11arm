#!/usr/bin/env python3
"""test-hangsynth82.py — stdlib harness for acpi/HANGSYNTH82-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth82.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH82-AUDIT.md"; V81 = ROOT/"acpi/HANGSYNTH81-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth82"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PHOTO_SHA="3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
EDF="edfd92234d65c254de5f243a84cb297ac6d8d1f9"; EDFS="edfd922"
HEAD093="093a3aec29c966d0f660da13fcca2df228e27078"; HEAD093S="093a3ae"
HEADD65="d658c63bb6397e1021b272e12fea61d62c19354b"; HEADD65S="d658c63"
HEADEE07="ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a"
HEADA98="a98e535f2469e7af21b3d5e37414e3c68392b586"; HEADA98S="a98e535"
MTIME_NS="1797012606081462440"
C10HEAD="c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2"; C10S="c10d4bc"
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[('D82-01','DEVSESS16 snapshot-only at v81, no DEVSESS16 delta row at v81','DEVSESS16-FOLDED-SPEC-CURRENT-C10D4BC-STALE0-FLASH-STOP-UNCHANGED')]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","PHOTO-CURRENT","BOOT-SIZE-NOT-FOUND","67108864","snapshot-or-absent","boot-cause NONE","device effect: none","harness effect:","device-gate effect:",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V82: 4","TREE-LEAVES: 14",
 "HANGSYNTH81-AUDIT.md","94257 B","690 lines","test-hangsynth81.py","23400 B","logs/phase-hangsynth81-*","tmp/phase-hangsynth81","D81-01","PITGATE14-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND",
  "RELEASE87-AUDIT.md","28775 B","169 lines","test-release87.py","15666 B","logs/phase-release87-*` count 0 at probe","tmp/phase-release87` PRESENT at probe","RELEASE87-snapshot","no RELEASE87 file in set","test-release87.py` is not in the obsolete-4 set","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED 0","UNCHANGED 7",
  "RELEASE86-AUDIT.md","29186 B","171 lines","test-release86.py","15650 B","logs/phase-release86-*` count 6 at probe","tmp/phase-release86","RELEASE86-snapshot","no RELEASE86 file in set","test-release86.py` is not in the obsolete-4 set",
 "DEVSESS15-AUDIT.md","19671 B","156 lines","test-devsess15.py","5313 B","logs/phase-devsess15-*","tmp/phase-devsess15","DEVSESS15-FOLDED-SPEC-CURRENT-EDFD922-STALE0-FLASH-STOP-UNCHANGED","DEVSESS15-folded-v80","no DEVSESS15 file in set","test-devsess15.py` is not in the obsolete-4 set",
  "PITGATE14-AUDIT.md","8674 B","178 lines","test-pitgate14.py","7412 B","logs/phase-pitgate14-*","tmp/phase-pitgate14","PITGATE14-folded-v81","D81-01 carried","no PITGATE14 file in set","test-pitgate14.py` is not in the obsolete-4 set",
  "DEVSESS16-AUDIT.md","19898 B","161 lines","test-devsess16.py","5536 B","logs/phase-devsess16-*","tmp/phase-devsess16","DEVSESS16-folded-v82","DEVSESS16-FOLDED-SPEC-CURRENT-C10D4BC-STALE0-FLASH-STOP-UNCHANGED","no DEVSESS16 file in set","test-devsess16.py` is not in the obsolete-4 set",C10HEAD,C10S,
  "RELEASE85-AUDIT.md","29693 B","178 lines","test-release85.py","15730 B","logs/phase-release85-*` count 5 at probe","tmp/phase-release85","RELEASE85-snapshot","no RELEASE85 file in set","test-release85.py` is not in the obsolete-4 set","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7","CHANGED 0","UNCHANGED 7",
  "RELEASE84-AUDIT.md","29567 B","173 lines","test-release84.py","15711 B","logs/phase-release84-*` count 5 at probe","tmp/phase-release84","RELEASE84-snapshot","no RELEASE84 file in set","test-release84.py` is not in the obsolete-4 set at probe",
  "RELEASE83-AUDIT.md","29088 B","170 lines","test-release83.py","15557 B","no RELEASE83 file in set",
  "PITGATE13-AUDIT.md","8790 B","180 lines","test-pitgate13.py","7475 B","logs/phase-pitgate13-*","tmp/phase-pitgate13","PITGATE13-folded-v79","no PITGATE13 file in set","test-pitgate13.py` is not in the obsolete-4 set",
 "DEVSESS15-AUDIT.md","19671 B","156 lines","test-devsess15.py","5313 B","logs/phase-devsess15-*","tmp/phase-devsess15","no DEVSESS15 file in set","test-devsess15.py` is not in the obsolete-4 set",EDF,"edfd922",
 "RELEASE82-AUDIT.md","28768 B","169 lines","test-release82.py","15439 B","logs/phase-release82-*","tmp/phase-release82","RELEASE82-snapshot","no RELEASE82 file in set","test-release82.py` is not in the obsolete-4 set","READINESS-CHAIN: PRESENT-L1-L5","PASS: 0 BLOCKED: 7",
 "RELEASE81-AUDIT.md","28360 B","168 lines","test-release81.py","15420 B","no RELEASE81 file in set",
 "STOCKSESS14-AUDIT.md","11837 B","142 lines","test-stocksess14.py","9955 B","D78-01 carried","STOCKSESS14-folded-v78","no STOCKSESS14 file in set",HEADA98,HEADA98S,
 "STALE: 0","No STALE token found — nothing to quote verbatim as stale","STOP until supplied","Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","SUPPLY-SOURCE-FOUND","slot readiness 2/4","CP-PRESENT: NO",
 "DEVSESS14-AUDIT.md","19408 B","153 lines","test-devsess14.py","5175 B","D76-01","DEVSESS14-FOLDED-SPEC-CURRENT-EE07A9B-STALE0-FLASH-STOP-UNCHANGED","DEVSESS14-folded-v76","no DEVSESS14 file in set",HEADEE07,"ee07a9b",
 "0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","not `SPEC-STALE`","Execution stays gated (spec-ready ≠ executed)",
 "is **not` + `present locally yet`","It is not present locally yet","stale quoted if any","Flash STOP unchanged:",PITPARSE_SHA,PHOTO_SHA,"PHOTO-INTAKE.md` 48 lines","measured-dump-governs","size=389",MTIME_NS,"no `parsed_int`","BOOT_bytes` unknown","PIT-BOOT-OVERSIZE","APPLICABLE-4096","16384 × 4096 = 67108864","Gate: image size must be ≤ BOOT size else STOP — do not flash.","count 0 `STALE`","count 0 `stale`","nothing live-stale to quote verbatim",
 "PITGATE12-AUDIT.md","8580 B","177 lines","test-pitgate12.py","7439 B","D75-01","PITGATE12-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND","PITGATE12-folded-v75","no PITGATE12 file in set",
 "DEVSESS13-AUDIT.md","19317 B","151 lines","test-devsess13.py","5048 B","D73-01","DEVSESS13-folded-v73","no DEVSESS13 file in set",HEADD65,HEADD65S,
 "PHOTOREC10-AUDIT.md","12158 B","129 lines","test-photorec10.py","6951 B","D72-01","0 stale tokens","No STALE item live against PHOTO-INTAKE.md","gaps-not-stale",
 "PHONEREADY12-AUDIT.md","OUTCOMERC7-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","DEVSESS12-AUDIT.md","PITGATE11-AUDIT.md","PITGATE10-AUDIT.md","STOCKREADY10-AUDIT.md","STOCKSESS11-AUDIT.md","PHONEREADY11-AUDIT.md","OUTCOMERC6-AUDIT.md","D77-01","D74-01","D71-01","D70-01","D69-01","D68-01","D67-01","D67-02","D66-01","D65-01",
 "flash STOP unchanged all candidates","BOOT `67108864` size-GO all","flash STOP pending","device print-pit+photo",
 "1488896","1517568","1533952","1542144","1564672","BOOT_bytes = parsed_int × F","8388608",FD_SHA,"descriptor count 89","img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS","335784",
 "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","fit UNKNOWN","+30720","16384×4096","BOOT_bytes=67108864",
 "OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "CONFIRMED same as v81","Unmodelled photo text","EL3 CNTVCR freeze","Live corruption","Joint memmap interaction outside modelled margins",
 "DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B","1366644356","Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect",
 "tmp/phase-hangsynth82","test-hangsynth81","Odin on Windows only","#502","NO-EVIDENCE","STOP-until-CP/CSC-supplied",CP_TOK]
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
        if re.match(r"\| D82-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==1 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D82 row")
    req(len(dlines)==1 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==1 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    req("flash STOP unchanged" in text and "flash STOP unchanged all candidates" in text,f"{label}: flash STOP unchanged")
    r1=dlines[0] if dlines else ""
    req(all(x in r1 for x in ["DEVSESS16-AUDIT.md","SPEC-CURRENT",C10HEAD,C10S,"0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","not `SPEC-STALE`","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND","size=389",MTIME_NS,"Entry #","measured-dump-governs",PITPARSE_SHA,"## STALE search (verbatim)","is **not","present locally yet","It is not present locally yet","test-devsess16.py","boot-cause NONE","flash STOP unchanged","device effect: none","harness effect:","device-gate effect:","PITGATE14-AUDIT.md","Flash STOP unchanged:","RELEASE87-AUDIT.md","28775 B","RELEASE86-AUDIT.md","29186 B","READINESS-CHAIN: PRESENT-L1-L5","DEVSESS15-AUDIT.md","PITGATE13-AUDIT.md"]),f"{label}: D82-01 DEVSESS16 token")
    req("PASS-L5" in text and "SPEC-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text and "DEVSESS16" in text and "PITGATE14" in text,f"{label}: PASS-L5 + SPEC-CURRENT + BOOT-SIZE-NOT-FOUND tokens")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by" in text and "DEVSESS16-folded-v82" in text and "RELEASE87-snapshot" in text and "RELEASE86-snapshot" in text and "PITGATE14-folded-v81" in text and "RELEASE85-snapshot" in text and "RELEASE84-snapshot" in text and "DEVSESS15-folded-v80" in text and "PITGATE13-folded-v79" in text and "RELEASE82-snapshot" in text and "STOCKSESS14-folded-v78" in text and "DEVSESS14-folded-v76" in text and "PITGATE12-folded-v75" in text,f"{label}: obsolete unchanged exact4 v81")
    if "| L5 FD12 PASS |" in text:
        ok=False; p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            tt=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",tt) and re.search(r"(descriptor|desc)\D{0,20}\d+",tt,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    req("DEVSESS16 (D82-01 folded" in s2 and "PITGATE14 (D81-01 carried" in s2 and "RELEASE87 (§0 snapshot" in s2 and "RELEASE86 (§0 snapshot" in s2 and "RELEASE85 (§0 snapshot" in s2 and "RELEASE84 (§0 snapshot" in s2 and "DEVSESS15 (D80-01 carried" in s2 and "PITGATE13 (D79-01 carried" in s2 and "STOCKSESS14 (D78-01 carried" in s2 and "PASS-L5" in s2,f"{label}: s2 fold no link PASS-L5 token")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","67108864","APPLICABLE-4096","web PIT is not a device dump","flash STOP pending","no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs","size=389","1488896","1517568","1533952","1542144","1564672","PITGATE13","Flash STOP unchanged:",MTIME_NS,"count 0 `STALE`","nothing live-stale to quote verbatim","DEVSESS15","SPEC-CURRENT",EDF,"edfd922","PITGATE14","RELEASE84","RELEASE83","29088 B","RELEASE82","RELEASE79","28373 B","15388 B","PRESENT-L1-L5","measured-dump-governs","STOCKSESS14","STALE: 0","No STALE token found — nothing to quote verbatim as stale","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","DEVSESS14","PITGATE12","DEVSESS13","PHOTOREC10","PHOTO-CURRENT","DEVSESS16",C10HEAD,C10S,"RELEASE87","28775 B","15666 B","RELEASE86","29186 B","15650 B","PRESENT-L1-L5","RELEASE85","29693 B","15730 B","PITGATE14"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v81" in text and "LIVE-RESIDUALS-V82: 4" in text,f"{label}: residuals confirm/no-reorder vs v81")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(bool(re.search(r"TREE-LEAVES: (\d+)",text)) and re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14",f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V81.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH81 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v81 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect","Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied","Odin on Windows only","#502","slot readiness 2/4","rollback STOP unchanged","SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed","BOOT-SIZE-NOT-FOUND","389B","D82-01","DEVSESS16",C10HEAD,C10S,"RELEASE87","28775 B","RELEASE86","29186 B","PITGATE14","D81-01","RELEASE85","DEVSESS15","RELEASE84","RELEASE83","PITGATE13","D79-01",EDF,"edfd922","RELEASE82","DEVSESS15","STOCKSESS14","D78-01",HEADA98,HEADA98S,"STALE: 0","No STALE token found — nothing to quote verbatim as stale","DEVSESS14","D76-01","is **not","present locally yet","It is not present locally yet","PITGATE12","D75-01","DEVSESS13","D73-01",HEADD65S,HEADEE07,"Stale count: 0 DEVSESS1 core tokens","PHOTOREC10","D72-01","PHOTO-CURRENT",PITPARSE_SHA,"measured-dump-governs","spec-ready","CP-PRESENT: NO"]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
    req("DEVSESS16-FOLDED" in text and "PASS-L5" in text and "SPEC-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text,f"{label}: D82 folded + PASS-L5/SPEC-CURRENT/BOOT-SIZE tokens")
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
    req(tok(ROOT/"PITGATE13-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs",PITPARSE_SHA,"size=389",MTIME_NS,"no `parsed_int`","BOOT_bytes` unknown","Gate: image size must be ≤ BOOT size else STOP — do not flash."),"PITGATE13 carried tokens live (D79-01)")
    try:
        _pt=(ROOT/"PITGATE13-AUDIT.md").read_text(errors="replace"); req(_pt.count("STALE")==0 and _pt.count("stale")==0,"PITGATE13 stale count 0 live (stale quoted if any)")
    except OSError as e: req(False,f"PITGATE13 stale live ({e})")
    req((ROOT/"scripts/test-pitgate13.py").is_file(),"test-pitgate13.py present")
    req(tok(ROOT/"PITGATE14-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","67108864","16384 × 4096 = 67108864","APPLICABLE-4096","measured-dump-governs",PITPARSE_SHA,"size=389",MTIME_NS,"no `parsed_int`","BOOT_bytes` unknown","Gate: image size must be ≤ BOOT size else STOP — do not flash."),"PITGATE14 carried tokens live (D81-01 carried)")
    try:
        _pt=(ROOT/"PITGATE14-AUDIT.md").read_text(errors="replace"); req(_pt.count("STALE")==0 and _pt.count("stale")==0,"PITGATE14 stale count 0 live (stale quoted if any)")
    except OSError as e: req(False,f"PITGATE14 stale live ({e})")
    req((ROOT/"scripts/test-pitgate14.py").is_file(),"test-pitgate14.py present")
    req(tok(ROOT/"DEVSESS16-AUDIT.md","SPEC-CURRENT",C10HEAD,C10S,"0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","SPEC-STALE","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,MTIME_NS,"size=389","is **not","present locally yet","It is not present locally yet",PHOTO_SHA),"DEVSESS16 folded tokens live (D82-01)")
    req((ROOT/"scripts/test-devsess16.py").is_file(),"test-devsess16.py present")
    req(tok(ROOT/"DEVSESS15-AUDIT.md","SPEC-CURRENT",EDF,"edfd922","0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","SPEC-STALE","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,MTIME_NS,"size=389","is **not","present locally yet","It is not present locally yet",PHOTO_SHA),"DEVSESS15 carried tokens live (D80-01)")
    req((ROOT/"scripts/test-devsess15.py").is_file(),"test-devsess15.py present")
    # RELEASE82/83/84/85 snapshot-or-absent: printed only below, not asserted live
    req(tok(ROOT/"STOCKSESS14-AUDIT.md","SPEC-CURRENT",HEADA98,HEADA98S,"STALE: 0","No STALE token found","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","need same-package CP+CSC files for 4-slot load","user download same-package needed","Odin fact (Windows only","NO-EVIDENCE","42 lines"),"STOCKSESS14 carried tokens live (D78-01)")
    req((ROOT/"scripts/test-stocksess14.py").is_file(),"test-stocksess14.py present")
    req(tok(ROOT/"DEVSESS14-AUDIT.md","SPEC-CURRENT",HEADEE07,"ee07a9b","0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No `STALE` DEVSESS1 token to list","SPEC-STALE","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,MTIME_NS,"size=389","is **not","present locally yet","It is not present locally yet"),"DEVSESS14 carried tokens live (D76-01)")
    req(tok(ROOT/"PITGATE12-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs",PITPARSE_SHA,"size=389",MTIME_NS,"no `parsed_int`","BOOT_bytes` unknown"),"PITGATE12 carried tokens live (D75-01)")
    try:
        _pt=(ROOT/"PITGATE12-AUDIT.md").read_text(errors="replace"); req(_pt.count("STALE")==0 and _pt.count("stale")==0,"PITGATE12 stale count 0 live (stale quoted if any)")
    except OSError as e: req(False,f"PITGATE12 stale live ({e})")
    req(tok(ROOT/"DEVSESS13-AUDIT.md","SPEC-CURRENT",HEADD65,HEADD65S,"0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,MTIME_NS,"size=389","PHOTO-CURRENT",PHOTO_SHA),"DEVSESS13 carried tokens live (D73-01)")
    req(tok(ROOT/"PHOTOREC10-AUDIT.md","PHOTO-CURRENT",HEAD093,HEAD093S,PHOTO_SHA,"48 lines","No STALE item live against `PHOTO-INTAKE.md`","gaps-not-stale","PRESENT (landed, 48 lines)"),"PHOTOREC10 carried tokens live (D72-01)")
    req(tok(ROOT/"PHONEREADY12-AUDIT.md","RUNBOOK-CURRENT",HEAD093,HEAD093S),"PHONEREADY12 carried tokens live (D71-01)")
    req(tok(ROOT/"DEVSESS12-AUDIT.md","SPEC-CURRENT",HEAD093,HEAD093S,"0 stale DEVSESS1 core tokens"),"DEVSESS12 carried tokens live (D69-01)")
    req(tok(ROOT/"PITGATE11-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA),"PITGATE11 carried tokens live (D74-01)")
    req((ROOT/"scripts/test-pitgate12.py").is_file(),"test-pitgate12.py present")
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
    req(tok(V81,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V81: 4","DELTA-ROWS: 1","D81-01","PITGATE14-AUDIT.md","SPEC-CURRENT"),"HANGSYNTH81 base PASS-L5 live")
    print(f"snapshot-only: DEVSESS16={os.path.lexists(ROOT/'DEVSESS16-AUDIT.md')} PITGATE14={os.path.lexists(ROOT/'PITGATE14-AUDIT.md')} RELEASE87={os.path.lexists(ROOT/'RELEASE87-AUDIT.md')} RELEASE86={os.path.lexists(ROOT/'RELEASE86-AUDIT.md')} RELEASE85={os.path.lexists(ROOT/'RELEASE85-AUDIT.md')} RELEASE84={os.path.lexists(ROOT/'RELEASE84-AUDIT.md')} RELEASE83={os.path.lexists(ROOT/'RELEASE83-AUDIT.md')} RELEASE82={os.path.lexists(ROOT/'RELEASE82-AUDIT.md')} tmp-release87={os.path.lexists(ROOT/'tmp/phase-release87')} tmp-release86={os.path.lexists(ROOT/'tmp/phase-release86')} tmp-release85={os.path.lexists(ROOT/'tmp/phase-release85')} tmp-release84={os.path.lexists(ROOT/'tmp/phase-release84')} (snapshot-or-absent, not asserted live for size)")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH82-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
