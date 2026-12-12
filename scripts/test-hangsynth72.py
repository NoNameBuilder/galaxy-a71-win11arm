#!/usr/bin/env python3
"""test-hangsynth72.py — stdlib harness for acpi/HANGSYNTH72-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth72.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH72-AUDIT.md"; V71 = ROOT/"acpi/HANGSYNTH71-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth72"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
FD12IMG_SHA="5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
PHONE_SHA="651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
PHOTO_SHA="3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
HEADCF="cfdbd53255a7923924e467483b7e52ccb9d1950f"
HEAD9C="9c3d5ffa410b84f2a90885fe2502bff4c666758b"
HEAD9CS="9c3d5ff"
HEADE2="e2f0f378e48cb02227fdeff5a667e41b9a825358"
HEADE2S="e2f0f37"
HEAD833="833de04f4028ba68b1c5e0a9177dd7489f63cb5b"
HEAD833S="833de04"
HEAD093="093a3aec29c966d0f660da13fcca2df228e27078"
HEAD093S="093a3ae"
HEADD65="d658c63bb6397e1021b272e12fea61d62c19354b"
HEADD65S="d658c63"
MTIME_NS="1797012606081462440"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_FORM="stock AP present (`AP-PRESENT: YES`)"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
GATE_LINE2="Gate: image size must be ≤ BOOT size else STOP — do not flash."
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[
 ('D72-01','PHOTOREC10 snapshot-only at v71, no PHOTOREC10 delta row at v71','PHOTOREC10-FOLDED-PHOTO-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED'),
]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","PHOTO-CURRENT","SPEC-CURRENT","RUNBOOK-CURRENT","BOOT-SIZE-NOT-FOUND","67108864","snapshot-or-absent","boot-cause NONE","device effect: none","harness effect:","device-gate effect:",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V72: 4","TREE-LEAVES: 14",
 "PHOTOREC10-AUDIT.md","12158 B","129 lines","test-photorec10.py","6951 B","logs/phase-photorec10-*","tmp/phase-photorec10","PHOTOREC10-FOLDED-PHOTO-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED","PHOTOREC10-folded-v72","no PHOTOREC10 file in set","test-photorec10.py` is not in the obsolete-4 set","PHOTOREC10-folded-v72 (D72-01)",PHOTO_SHA,"PHOTO-INTAKE.md` 48 lines","MISSING","gaps-not-stale","no dedicated fd12 §5 field","no standalone `(A1)`","0 stale tokens","not `PHOTO-STALE`","No STALE item live against PHOTO-INTAKE.md","nothing live-stale to quote verbatim","stale quoted if any","PRESENT (landed, 48 lines)","(A2)","(A1a)","(A1b)","(B1)","(B2)","r08rev","r11rev","r09rev","10cd638f…99dd0d","MemoryBaseAddress=","Exception at","SEC era","DXE era","47-line","67108864` correctly absent","measured-dump-governs",
 "DEVSESS13-AUDIT.md","19317 B","151 lines","test-devsess13.py","5048 B","logs/phase-devsess13-*","tmp/phase-devsess13","DEVSESS13-snapshot","no DEVSESS13 file in set",HEADD65,HEADD65S,"0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)",
 "RELEASE73-AUDIT.md","28607 B","177 lines","test-release73.py","15906 B","logs/phase-release73-*","tmp/phase-release73","RELEASE73-snapshot","no RELEASE73 file in set","PASS 0 BLOCKED 7","CHANGED 0 there","UNCHANGED 7 there",
 "DEVSESS12-AUDIT.md","19183 B","148 lines","test-devsess12.py","4930 B","logs/phase-devsess12-*","tmp/phase-devsess12",HEAD093,HEAD093S,"DEVSESS12-FOLDED-SPEC-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED","DEVSESS12-folded-v69","no DEVSESS12 file in set","It is not present locally yet","ABSENT live","nothing live-stale to quote verbatim in PHOTOREC10",
 "PITGATE10-AUDIT.md","8626 B","179 lines","test-pitgate10.py","7727 B","logs/phase-pitgate10-*","tmp/phase-pitgate10","Flash STOP unchanged:","size=389",MTIME_NS,"rc=2","no `parsed_int`","PIT-BOOT-OVERSIZE","16384 × 4096 = 67108864","APPLICABLE-4096","PITPARSE5-AUDIT.md","no `STALE` token","D68-01","PITGATE10-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND","PITGATE10-folded-v68",
 "PHONEREADY12-AUDIT.md","9463 B","114 lines","test-phoneready12.py","10017 B","logs/phase-phoneready12-*","tmp/phase-phoneready12","PHONEREADY12-FOLDED-RUNBOOK-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED","PHONEREADY12-folded-v71","no PHONEREADY12 file in set","PHONEREADY12-folded-v71 (D71-01)","STALE list empty","No STALE verbatim token to list","RUNBOOK-CURRENT — no STALE token found","lines <=52 (got 52)","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","5853721210","It is present locally now (5853721210 B)","non-meta AP name","PHONEREADY11 `RUNBOOK-CURRENT`",
 "RELEASE72-AUDIT.md","22016 B","110 lines","test-release72.py` ABSENT","logs/phase-release72-*","tmp/phase-release72","RELEASE72-snapshot","no RELEASE72 file in set",
 "OUTCOMERC7-AUDIT.md","6376 B","91 lines","test-outcomerc7.py","5323 B","logs/phase-outcomerc7-*","tmp/phase-outcomerc7","OUTCOME-CURRENT","DECISION-ROWS: 27","0 stale items","OUTCOMERC7-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED","OUTCOMERC7-folded-v70","no OUTCOMERC7 file in set","67108864` absent-and-correctly-absent",HEADCF,"cfdbd53","PRESENT (landed, 37 lines)","PRESENT (landed, 48 lines)",FD12IMG_SHA,"Stage 3 late flash candidate, device-gated; pit gate still required",
 "RELEASE69-AUDIT.md","30970 B","294 lines","test-release69.py","RELEASE69-snapshot","no RELEASE69 file in set","RELEASE70-AUDIT.md","RELEASE70-snapshot","no RELEASE70 file in set",
 "STOCKREADY10-AUDIT.md","8720 B","118 lines","test-stockready10.py","9494 B","STALE: 0","STALE list none","STOCK-READY.md","42 lines","SUPPLY-SOURCE-FOUND","slot readiness 2/4","CP-PRESENT: NO","DL_CP_CSC_DXB1_COUNT=0","≤ BOOT","Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash.","Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash.","GUIDE43",HEADE2,HEADE2S,
 "STOCKSESS11-AUDIT.md","11201 B","131 lines","test-stocksess11.py","8989 B","logs/phase-stocksess11-*","tmp/phase-stockready10","tmp/phase-stocksess11",HEAD833,HEAD833S,"STOP until supplied","GUIDE42 L40 current","not a STALE operational token","not a fresh dump, not flash-GO",
 "RELEASE66-AUDIT.md","30199 B","277 lines","test-release66.py",
 "HANGSYNTH71-AUDIT.md","61454 B","604 lines","test-hangsynth71.py","23177 B","logs/phase-hangsynth71-*","tmp/phase-hangsynth71","D72-01","D71-01","D70-01","D69-01","D68-01","D67-01","D67-02","D66-01","D65-01",HEAD9C,HEAD9CS,"PHONEREADY11-AUDIT.md","8472 B","106 lines","LIVE-RESIDUALS-V71: 4",
 "flash STOP unchanged all candidates","gate line verbatim",GATE_LINE2,
 "1488896","1517568","1533952","1542144","1564672","BOOT `67108864` size-GO all","flash STOP pending","device print-pit+photo",
 "BOOT_bytes = parsed_int × F","8388608",FD_SHA,"descriptor count 89","img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS","335784",
 "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","fit UNKNOWN","+30720","protocol order, not pure size order",
 "OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "CONFIRMED same as v71","Unmodelled photo text","EL3 CNTVCR freeze","Live corruption","Joint memmap interaction outside modelled margins",
 "DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B","1366644356","Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect",
 "tmp/phase-hangsynth72","test-hangsynth72",PHONE_SHA,"lines <=52 (got 52)","AP-PRESENT: YES",
 "Odin on Windows only","#502","NO-EVIDENCE","STOP-until-CP/CSC-supplied",CP_TOK,"stale quoted if any",
 "16384×4096","BOOT_bytes=67108864","STOCKREADY10-folded-v67","STOCKSESS11-folded-v67","RELEASE66-snapshot","PITGATE10-folded-v68","OUTCOMERC7-folded-v70","PHONEREADY11-folded-v66","no STOCKSESS11 file in set","no RELEASE66 file in set","no PHONEREADY11 file in set","spec-ready ≠ executed","measured-dump-governs","nothing live-stale to quote verbatim","stale-search"]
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
        if re.match(r"\| D72-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==1 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D72 row")
    req(len(dlines)==1 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==1 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    req("flash STOP unchanged" in text and "flash STOP unchanged all candidates" in text,f"{label}: flash STOP unchanged")
    r1=dlines[0] if len(dlines)>0 else ""
    req(all(x in r1 for x in ["PHOTOREC10-AUDIT.md","PHOTO-CURRENT","0 stale tokens","PHOTO-INTAKE.md` 48 lines",PHOTO_SHA,"gaps-not-stale","no dedicated fd12 §5 field","no standalone `(A1)`","67108864` correctly absent","BOOT-SIZE-NOT-FOUND","measured-dump-governs",HEAD093,"093a3ae",HEADD65S,"stale quoted if any","No STALE item live against PHOTO-INTAKE.md","nothing live-stale to quote verbatim","test-photorec10.py","boot-cause NONE","flash STOP unchanged","device effect: none","PRESENT (landed, 48 lines)"]),f"{label}: D72-01 PHOTOREC10 token")
    req("PASS-L5" in text and "PHOTO-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text and "PHOTOREC10" in text,f"{label}: PASS-L5 + PHOTO-CURRENT tokens")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by" in text and "PHOTOREC10-folded-v72" in text and "PHONEREADY12-folded-v71" in text and "OUTCOMERC7-folded-v70" in text and "DEVSESS12-folded-v69" in text and "PITGATE10-folded-v68" in text and "STOCKREADY10-folded-v67" in text and "STOCKSESS11-folded-v67" in text and "DEVSESS13-snapshot" in text and "RELEASE73-snapshot" in text,f"{label}: obsolete unchanged exact4 v72")
    if "| L5 FD12 PASS |" in text:
        ok=False; p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            tt=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",tt) and re.search(r"(descriptor|desc)\D{0,20}\d+",tt,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    req("PHOTOREC10 (D72-01" in s2 and "PHONEREADY12 (D71-01 carried" in s2 and "OUTCOMERC7 (D70-01 carried" in s2 and "DEVSESS12 (D69-01 carried" in s2 and "PITGATE10 (D68-01 carried" in s2 and "PASS-L5" in s2 and "PHOTO-CURRENT" in text,f"{label}: s2 fold no link PASS-L5 token")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","67108864","APPLICABLE-4096","web PIT is not a device dump","flash STOP pending","no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs","size=389","1488896","1517568","1533952","1542144","1564672","STOCKREADY10","RUNBOOK-CURRENT",HEADE2S,"STALE: 0","STOCKSESS11","SPEC-CURRENT",HEAD833S,"CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","OUTCOMERC6","OUTCOME-CURRENT","DECISION-ROWS: 27","RELEASE66","PRESENT at snapshot","PRESENT-L1-L5","DEVSESS11","PITGATE9","PITGATE10","Flash STOP unchanged:","size=389",MTIME_NS,"no `parsed_int`","DEVSESS12",HEAD093S,"Execution stays gated (spec-ready ≠ executed)","OUTCOMERC7","OUTCOME-CURRENT",FD12IMG_SHA,"Stage 3 late flash candidate, device-gated; pit gate still required","PHONEREADY12","RUNBOOK-CURRENT","9463 B",PHONE_SHA,"lines <=52 (got 52)","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","PHOTOREC10","PHOTO-CURRENT","12158 B","DEVSESS13","SPEC-CURRENT",HEADD65,"RELEASE73","28607 B","177 lines","RELEASE72","22016 B","110 lines","RELEASE70","32889 B","313 lines","RELEASE69","RELEASE68","measured-dump-governs","PHONEREADY11"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v71" in text and "LIVE-RESIDUALS-V72: 4" in text,f"{label}: residuals confirm/no-reorder vs v71")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(bool(re.search(r"TREE-LEAVES: (\d+)",text)) and re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14",f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V71.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH71 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v71 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect","Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied","Odin on Windows only","#502","slot readiness 2/4","STALE: 0","rollback STOP unchanged","SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed","RUNBOOK-CURRENT",HEADE2S,"STOCKREADY10","STOCKSESS11",HEAD833S,"PHONEREADY11","DEVSESS11","D64-01",HEAD9C,"BOOT-SIZE-NOT-FOUND","389B",PITPARSE_SHA,"measured-dump-governs","spec-ready","CP-PRESENT: NO","DEVSESS10",HEADCF,"0 stale DEVSESS1 core tokens","OUTCOME-CURRENT","DECISION-ROWS: 27","Stage 3 late flash candidate, device-gated; pit gate still required","RELEASE66","PRESENT at snapshot","PRESENT-L1-L5","DEVSESS12","D69-01",HEAD093S,"Execution stays gated (spec-ready ≠ executed)",MTIME_NS,"OUTCOMERC7","D70-01","OUTCOME-CURRENT","DECISION-ROWS: 27","R01–R27 intact","PRESENT (landed, 48 lines)","PHONEREADY12","D71-01","RUNBOOK-CURRENT","PHOTOREC10","D72-01","PHOTO-CURRENT","DEVSESS13",HEADD65S,"RELEASE73","RELEASE72","RELEASE70","RELEASE69","PITGATE10","D68-01","Flash STOP unchanged:","RELEASE68","lines <=52 (got 52)","AP-PRESENT: YES"]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
    req("PHOTOREC10-FOLDED" in text and "PASS-L5" in text and "PHOTO-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text,f"{label}: D72 folded + PASS-L5/PHOTO-CURRENT/BOOT-SIZE tokens")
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
    req(tok(ROOT/"PHOTOREC10-AUDIT.md","PHOTO-CURRENT",HEAD093,HEAD093S,PHOTO_SHA,"48 lines","No STALE item live against `PHOTO-INTAKE.md`","gaps-not-stale","PRESENT (landed, 48 lines)"),"PHOTOREC10 folded tokens live (D72-01)")
    req((ROOT/"scripts/test-photorec10.py").is_file(),"test-photorec10.py present")
    req(tok(ROOT/"PHONEREADY12-AUDIT.md","RUNBOOK-CURRENT",HEAD093,HEAD093S,PHONE_SHA,"lines <=52 (got 52)","SUPPLY-SOURCE-FOUND","AP-PRESENT: YES","No STALE verbatim token to list"),"PHONEREADY12 carried tokens live (D71-01)")
    req((ROOT/"scripts/test-phoneready12.py").is_file(),"test-phoneready12.py present")
    req(tok(ROOT/"OUTCOMERC7-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","0 stale items","67108864",FD12IMG_SHA,"PRESENT (landed, 48 lines)","No STALE item live against"),"OUTCOMERC7 carried tokens live (D70-01)")
    req((ROOT/"scripts/test-outcomerc7.py").is_file(),"test-outcomerc7.py present")
    req(tok(ROOT/"DEVSESS12-AUDIT.md","SPEC-CURRENT",HEAD093,HEAD093S,"0 stale DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,MTIME_NS),"DEVSESS12 carried tokens live (D69-01)")
    req((ROOT/"scripts/test-devsess12.py").is_file(),"test-devsess12.py present")
    req(tok(ROOT/"PITGATE10-AUDIT.md","Flash STOP unchanged:","389B","size=389","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs",PITPARSE_SHA,MTIME_NS),"PITGATE10 carried tokens live (D68-01)")
    req((ROOT/"scripts/test-pitgate10.py").is_file(),"test-pitgate10.py present")
    req(tok(ROOT/"STOCKREADY10-AUDIT.md","RUNBOOK-CURRENT",HEADE2,HEADE2S,"STALE: 0","42 lines","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO"),"STOCKREADY10 carried tokens live (D67-01)")
    req((ROOT/"scripts/test-stockready10.py").is_file(),"test-stockready10.py present")
    req(tok(ROOT/"STOCKSESS11-AUDIT.md","SPEC-CURRENT",HEAD833,HEAD833S,"STALE: 0","RUNBOOK-CURRENT","STOP until supplied"),"STOCKSESS11 carried tokens live (D67-02)")
    req((ROOT/"scripts/test-stocksess11.py").is_file(),"test-stocksess11.py present")
    req(tok(ROOT/"RELEASE66-AUDIT.md","RELEASE66","PRESENT-L1-L5","RUNBOOK-CURRENT","SPEC-CURRENT",HEAD833S),"RELEASE66 snapshot tokens live (snapshot only)")
    req((ROOT/"scripts/test-release66.py").is_file(),"test-release66.py present")
    req(tok(ROOT/"PHONEREADY11-AUDIT.md","RUNBOOK-CURRENT",HEADE2,HEADE2S),"PHONEREADY11 carried tokens live (D66-01)")
    req(tok(ROOT/"OUTCOMERC6-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","0 stale items"),"OUTCOMERC6 carried tokens live")
    req(tok(ROOT/"DEVSESS11-AUDIT.md","SPEC-CURRENT",HEAD9C,HEAD9CS,"0 stale DEVSESS1 core tokens"),"DEVSESS11 carried tokens live")
    try:
        import subprocess
        r=subprocess.run(["python3","scripts/pit-parse.py","tmp/phase-flash-pit.txt"],cwd=str(ROOT),capture_output=True,text=True,timeout=30)
        req(r.returncode==2 and r.stdout=="BOOT-SIZE-NOT-FOUND\n" and r.stderr=="BOOT-SIZE-NOT-FOUND\n","live parser rc2 BOOT-SIZE-NOT-FOUND")
    except OSError as e: req(False,f"parser live ({e})")
    req(tok(ROOT/"FD12BUILD-AUDIT.md",FD_SHA,"89"),"FD12BUILD sha/desc89 live")
    try:
        b=(ROOT/"BISECT-PROTOCOL.md").read_text(errors="replace")
        req(len(b.splitlines())==543 and b.count(AP_FORM)==1 and b.count(AP_META)==1 and GATE_LINE in b,"BISECT post-GUID45 live 543L")
    except OSError as e: req(False,f"BISECT read ({e})")
    try: req(len((ROOT/"PHOTO-INTAKE.md").read_text(errors="replace").splitlines())==48 and hashlib.sha256((ROOT/"PHOTO-INTAKE.md").read_bytes()).hexdigest()==PHOTO_SHA,"PHOTO-INTAKE live 48 lines sha")
    except OSError as e: req(False,f"PHOTO read ({e})")
    try:
        ptxt=(ROOT/"PHONE-READY.md").read_text(errors="replace")
        req(len(ptxt.splitlines())==52 and hashlib.sha256((ROOT/"PHONE-READY.md").read_bytes()).hexdigest()==PHONE_SHA,"PHONE-READY live 52L sha")
    except OSError as e: req(False,f"PHONE read ({e})")
    try:
        st=(ROOT/"STOCK-READY.md").read_text(errors="replace")
        req(len(st.splitlines())==42 and "SUPPLY-SOURCE-FOUND" in st and "slot readiness 2/4" in st and CP_TOK in st and "CP-PRESENT: NO" in st,"STOCK-READY live 42L")
    except OSError as e: req(False,f"STOCK-READY ({e})")
    try:
        d=ROOT/"tmp/phase-flash-pit.txt"; data=d.read_text(errors="replace")
        req(d.stat().st_size==389 and data.count("Entry #")==0,"live dump 389B 0 Entry #")
    except OSError as e: req(False,f"dump ({e})")
    try: req(hashlib.sha256((ROOT/"scripts/pit-parse.py").read_bytes()).hexdigest()==PITPARSE_SHA,"pit-parse sha MATCH")
    except OSError as e: req(False,f"pit-parse ({e})")
    req(tok(V71,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V71: 4","DELTA-ROWS: 1","D71-01","PHOTO-CURRENT"),"HANGSYNTH71 base PASS-L5 live")
    try:
        dl=Path.home()/"Downloads"; names=os.listdir(dl) if dl.is_dir() else []
        req(len([n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))])==0,"Downloads CP/CSC DXB1 0 live")
    except OSError as e: req(False,f"Downloads ({e})")
    print(f"snapshot-only: PHOTOREC10={os.path.lexists(ROOT/'PHOTOREC10-AUDIT.md')} tmp-photorec10={os.path.lexists(ROOT/'tmp/phase-photorec10')} DEVSESS13={os.path.lexists(ROOT/'DEVSESS13-AUDIT.md')} test-devsess13={os.path.lexists(ROOT/'scripts/test-devsess13.py')} tmp-devsess13={os.path.lexists(ROOT/'tmp/phase-devsess13')} RELEASE73={os.path.lexists(ROOT/'RELEASE73-AUDIT.md')} test-release73={os.path.lexists(ROOT/'scripts/test-release73.py')} tmp-release73={os.path.lexists(ROOT/'tmp/phase-release73')} PHONEREADY12={os.path.lexists(ROOT/'PHONEREADY12-AUDIT.md')} tmp-phoneready12={os.path.lexists(ROOT/'tmp/phase-phoneready12')} RELEASE72={os.path.lexists(ROOT/'RELEASE72-AUDIT.md')} tmp-release72={os.path.lexists(ROOT/'tmp/phase-release72')} OUTCOMERC7={os.path.lexists(ROOT/'OUTCOMERC7-AUDIT.md')} tmp-outcomerc7={os.path.lexists(ROOT/'tmp/phase-outcomerc7')} DEVSESS12={os.path.lexists(ROOT/'DEVSESS12-AUDIT.md')} PITGATE10={os.path.lexists(ROOT/'PITGATE10-AUDIT.md')} (snapshot-or-absent, not asserted live for size)")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH72-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
