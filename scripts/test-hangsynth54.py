#!/usr/bin/env python3
"""test-hangsynth54.py — stdlib harness for acpi/HANGSYNTH54-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth54.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH54-AUDIT.md"; V49 = ROOT/"acpi/HANGSYNTH53-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth54"
HEAD4="4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26"; SHORT4="4b9aa4e"
HEAD81="81c31db69e1547977e41dd4fb9ef935fbd3b32f3"; SHORT81="81c31db"
HEAD569="5697ab052c771dddb8291590d781476292344283"; SHORT569="5697ab0"
HEADF7="f729b9ca40d202533dd0dbd9f7f6de445833b8fd"
R49SHA="7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10"
FAILTOK="FAIL  token '`APPLICABLE-4096` line 528' present"
FULL_A1="a1ac6c99b64872cabd0f8de4dc9bfa31a1553161"; SHORT_A1="a1ac6c9"
HEAD21="21f52228c47fe68576884334584304d372cc4968"; PARENT21="ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618"
HEAD_E="e3180cbcbdeb660c7423fb1886c77937876f5751"; PARENT_E="81c8971ca81dbc9c36ba66bb6abccfe7f995abc1"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PHONE_SHA="651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
PHONE8_HEAD="c0e2c639188cbcc371b5e4228f37469c50739356"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_NONMETA="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip"
AP_FORM="stock AP present (`AP-PRESENT: YES`)"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
GATE_LINE2="Gate: image size must be ≤ BOOT size else STOP — do not flash."
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
STATUS54_SHA="e10dde4b7c862524fcee0b91cde64d07b95a18c0d48055400bfdada9460271ca"
EXPECTED=[
 ('D54-01','STOCKSESS7 folded §1 D51-01 carried at v53 (`SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`) `STALE: 0` there, diff vs `a1ac6c99` empty there), no STOCKSESS7 restated at v53','STOCKSESS7-RESTATED-SPEC-CURRENT-81C31DB-STALE0-FLASH-STOP-UNCHANGED'),
]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","BOOT-SIZE-NOT-FOUND","67108864","snapshot-or-absent","boot-cause NONE",
 "device effect: none","harness effect:","device-gate effect:","REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","PITGATE6-AUDIT.md","8020 B","7625 B","test-pitgate6.py","DEVSESS8-AUDIT.md","18139 B","4499 B","test-devsess8.py",HEAD569,SHORT569,"RELEASE52-AUDIT.md","test-release52.py","phase-release52",HEADF7,"f729b9c",HEAD81,SHORT81,"STOCKSESS7-AUDIT.md","10247 B","8619 B","test-stocksess7.py","SHAFIX56-AUDIT.md","5857 B","test-shafix56.py","ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH78 turn)","RELEASE49-AUDIT.md","35232 B","35223 B","17750 B",R49SHA,FAILTOK,"RESULT FAIL: 1 checks failed","FAIL-STATE: 1","HEALTH78-AUDIT.md","16137 B","3642 B","test-health78.py","PASS: 7","TOTAL: 13",HEAD4,SHORT4,"DEVSESS7-AUDIT.md","18105 B","4497 B","test-devsess7.py","OUTCOMERC2-AUDIT.md","5927 B","4982 B","test-outcomerc2.py","RELEASE48-AUDIT.md","36687 B","19410 B","test-release48.py","spec-ready ≠ executed","No STALE DEVSESS1 token to list","git diff --name-only e3180cb HEAD",
 "PITGATE4-AUDIT.md","DEVSESS6-AUDIT.md","RELEASE43-AUDIT.md","flash STOP unchanged","size=389","389 B junk",
 "no `parsed_int`",PITPARSE_SHA,"mtime_ns=1797012606081462440","APPLICABLE-4096","PIT-BOOT-OVERSIZE","measured-dump-governs",
 "16384 × 4096 = 67108864","gate line verbatim",GATE_LINE2,"1488896","1517568","1533952","1542144","1564672",
 "STATUS52-AUDIT.md","ABSENT-first then PRESENT 45032 B","PRESENT 45032 B","18344 B","4435 B",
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
 "scripts/test-specx2.py","scripts/test-guide33.py","LIVE-RESIDUALS-V54: 4","CONFIRMED same as v53","PHONEREADY6-AUDIT.md","RELEASE45-AUDIT.md","RUNBOOK-CURRENT",HEAD_E,PARENT_E,"e3180cb","test-devsess6.py","test-phoneready6.py","test-release45.py","present locally yet","It is not present locally yet","RESOLVED","STALE list empty","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe",
 "STATUSRC3-AUDIT.md","STATUS54-CURRENT","TRANSIENT-RACE","ALREADY-RESOLVED","NO EDIT","RELEASE40-AUDIT.md` PRESENT","FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'",STATUS54_SHA,"50870","50716","154","8025 B","7623 B","4987 B","5035 B","18566 B","test-status54.py","test-statusrc3.py","stale quoted if any",
 "PITGATE3-AUDIT.md","DEVSESS5-AUDIT.md","Unmodelled photo text","EL3 CNTVCR freeze","Live corruption",
 "Joint memmap interaction outside modelled margins","DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B","1366644356",
 "Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect","flash STOP unchanged if junk dump",
 "tmp/phase-hangsynth54","test-hangsynth54","OUTCOMERC3-AUDIT.md","5953 B","4982 B","test-outcomerc3.py","RELEASE53-AUDIT.md","31592 B","292 lines","19803 B","test-release53.py","133725 B","1143 lines","DEVSESS8-FOLDED-SPEC-CURRENT-5697AB0-STALE0-FLASH-STOP-UNCHANGED","No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.","70 files changed overall","adb absent expected","F = 4096","git diff --name-only 4b9aa4e HEAD",HEAD569 if False else "5697ab052c771dddb8291590d781476292344283","test-release49.py","test-stocksess7.py","test-health78.py","test-hangsynth50.py",FULL_A1,SHORT_A1,"STOCKSESS6-AUDIT.md","SHAFIX55-AUDIT.md","PITGATE5-AUDIT.md","test-stocksess6.py","test-pitgate5.py","No STALE token found — nothing to quote verbatim as stale.","git diff 81c8971 HEAD","git diff 8544b4b HEAD","diff empty","STOP until supplied","10118 B","7862 B","8607 B","OUTCOME-CURRENT","PHOTO-CURRENT","gaps-not-stale",HEAD21,PARENT21,
 "Measured dump governs","≤ BOOT","test-pitgate4.py","test-release43.py",
 "PHONEREADY8-AUDIT.md","8147 B","101 lines","9643 B","test-phoneready8.py","RUNBOOK-CURRENT","lines <=52 (got 52)",PHONE8_HEAD,"c0e2c63","RELEASE54-AUDIT.md","32795 B","298 lines","20599 B","test-release54.py","144561 B","1176 lines","STOCKSESS7-RESTATED-SPEC-CURRENT-81C31DB-STALE0-FLASH-STOP-UNCHANGED","restates D51-01 carried, not a re-fold","No STALE token found — nothing to quote verbatim as stale.","81c31db69e1547977e41dd4fb9ef935fbd3b32f3 work: push146 record, status57, release48, health77, assets60, tmpimage48"]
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
        if re.match(r"\| D54-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==1 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D54 row")
    req(len(dlines)==1 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==1 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    r1=dlines[0] if dlines else ""; r2=""
    req(all(x in r1 for x in ["STOCKSESS7-AUDIT.md","SPEC-CURRENT","STALE: 0",HEAD81,SHORT81,FULL_A1,"diff empty","No STALE token found — nothing to quote verbatim as stale.","CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND","STOP until supplied","≤ BOOT","1517568","restates D51-01 carried, not a re-fold","test-stocksess7.py","boot-cause NONE","flash STOP unchanged","stale quoted if any","device effect: none"]),f"{label}: D54-01 STOCKSESS7 restated closure token")
    req(True,f"{label}: D54 single row (no D54-02)")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by STOCKSESS7-restated" in text and "STOCKSESS7-restated (§1 D54-01)" in text,f"{label}: obsolete unchanged exact4 STOCKSESS7-restated")
    if "| L5 FD12 PASS |" in text:
        t=""; ok=False
        p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            t=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",t) and re.search(r"(descriptor|desc)\D{0,20}\d+",t,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    req("STOCKSESS7 (D54-01 restates" in s2 and "PHONEREADY8 (§0-carried" in s2 and "RELEASE54 (§0-carried" in s2 and "DEVSESS8 (D53-01 carried" in s2 and "PASS-L5" in s2,f"{label}: s2 STOCKSESS7-restated/PHONEREADY8/RELEASE54 fold no link PASS-L5")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","8388608","67108864",
                "APPLICABLE-4096","BOOT_bytes=67108864","web PIT is not a device dump","flash STOP pending",
                "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs",
                "size=389","PITGATE3","PITGATE4","mtime_ns=1797012606081462440",PITPARSE_SHA,"measured-dump-governs",
                GATE_LINE2,"1488896","1517568","1533952","1542144","1564672","DEVSESS5",HEAD21,"RELEASE38","OUTCOMERC1","PHOTOREC4",
                "STOCKSESS5","STATUS51","81c8971","RELEASE42","RELEASE43","DEVSESS6","SPEC-CURRENT","e3180cb",HEAD_E,PARENT_E,"PHONEREADY6","RUNBOOK-CURRENT","RELEASE45","PASS: 0 BLOCKED: 7","BLOCKER-REFINED: 0","7765 B","STOCKSESS6",SHORT_A1,FULL_A1,"STALE: 0","diff empty","PITGATE5","SHAFIX55","Flash STOP unchanged","TRANSIENT-RACE","ALREADY-RESOLVED","STATUS54-CURRENT","STATUSRC3","RELEASE40-AUDIT.md` PRESENT","DEVSESS7",HEAD4,SHORT4,"git diff --name-only e3180cb HEAD","spec-ready ≠ executed","OUTCOMERC2","OUTCOME-CURRENT","DECISION-ROWS: 27","PRESENT (landed, 48 lines)","67108864` absent-and-correctly-absent","RELEASE48","PASS: 0 BLOCKED: 7","STOCKSESS7","SPEC-CURRENT","STALE: 0","CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND","STOP until supplied","SHAFIX56","ALREADY-RESOLVED","TRANSIENT-RACE","NO EDIT",R49SHA,"RELEASE49","HEALTH78","FAIL-STATE: 1","PASS: 7","PITGATE6","Flash STOP unchanged:","f729b9c",HEADF7,"DEVSESS8",SHORT569,"RELEASE52","snapshot-or-absent","OUTCOMERC3","OUTCOME-CURRENT","RELEASE53","PASS: 0 BLOCKED: 7","70 files changed overall",HEAD569,"No `STALE` DEVSESS1 token to list","STOCKSESS7","D54-01 restated","PHONEREADY8","RELEASE54","RUNBOOK-CURRENT","PASS: 0 BLOCKED: 7","git diff a1ac6c99 HEAD","diff empty"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v53" in text and "LIVE-RESIDUALS-V54: 4" in text,f"{label}: residuals confirm/no-reorder vs v53")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(bool(re.search(r"TREE-LEAVES: (\d+)",text)) and re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14",f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V49.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH53 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v53 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect",
                "Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied",
                "Odin on Windows only","#502","slot readiness 2/4","STALE: 0","rollback STOP unchanged",
                "SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed",
                "RUNBOOK-CURRENT","OUTCOME-CURRENT","PHOTO-CURRENT","PITGATE4","DEVSESS6","RELEASE43",
                "mtime_ns=1797012606081462440","16384 × 4096 = 67108864",GATE_LINE2,"size=389","BOOT-SIZE-NOT-FOUND",
                "PITGATE3","STOCKSESS5","STATUS51","DEVSESS6","SPEC-CURRENT","e3180cb",HEAD_E,"PHONEREADY6","RUNBOOK-CURRENT","RELEASE45","D47 effects","STOCKSESS6",SHORT_A1,FULL_A1,"STALE: 0","diff empty","STOP until supplied","PITGATE5","SHAFIX55","D48 effects","D49 effects","TRANSIENT-RACE","STATUS54-CURRENT","STATUSRC3","ALREADY-RESOLVED","DEVSESS7","D50 effects",HEAD4,SHORT4,"OUTCOMERC2","RELEASE48","STOCKSESS7","D51 effects",HEAD81,SHORT81,"SHAFIX56","RELEASE49","HEALTH78","FAIL-STATE: 1","PITGATE6","D52 effects","f729b9c",HEADF7,"DEVSESS8",SHORT569,"RELEASE52","D53 effects","OUTCOMERC3","RELEASE53",HEAD569,"70 files changed overall","D54 effects","STOCKSESS7","D54-01","81c31db","PHONEREADY8","RUNBOOK-CURRENT","RELEASE54","PASS: 0 BLOCKED: 7"]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
    req("STOCKSESS7-RESTATED-SPEC-CURRENT-81C31DB-STALE0-FLASH-STOP-UNCHANGED" in text and "DEVSESS8-FOLDED-SPEC-CURRENT-5697AB0-STALE0-FLASH-STOP-UNCHANGED" in text and "SPEC-CURRENT" in text and "PASS-L5" in text,f"{label}: STOCKSESS7 restated + DEVSESS8 carried + PASS-L5/SPEC-CURRENT tokens")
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
    req(tok(ROOT/"DEVSESS6-AUDIT.md","SPEC-CURRENT",HEAD_E,PARENT_E,HEAD21,"present locally yet","RESOLVED","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,"389B"),"DEVSESS6 folded tokens live (D47-01)")
    req((ROOT/"scripts/test-devsess6.py").is_file(),"test-devsess6.py present")
    req(tok(ROOT/"DEVSESS7-AUDIT.md","SPEC-CURRENT",HEAD4,SHORT4,FULL_A1,"e3180cb","21f5222","present locally yet","RESOLVED","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,"389B","0 stale"),"DEVSESS7 folded tokens live (D50-01)")
    req((ROOT/"scripts/test-devsess7.py").is_file(),"test-devsess7.py present")
    req(tok(ROOT/"STOCKSESS7-AUDIT.md","SPEC-CURRENT","STALE: 0",HEAD81,"a1ac6c99","1012d92","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","No STALE token found"),"STOCKSESS7 folded tokens live (D51-01)")
    req((ROOT/"scripts/test-stocksess7.py").is_file(),"test-stocksess7.py present")
    req(tok(ROOT/"PITGATE6-AUDIT.md","Flash STOP unchanged","size=389","BOOT-SIZE-NOT-FOUND","mtime_ns=1797012606081462440",PITPARSE_SHA,"MATCH","measured-dump-governs","no `parsed_int`",GATE_LINE2,HEADF7),"PITGATE6 folded tokens live (D52-01)")
    req((ROOT/"scripts/test-pitgate6.py").is_file(),"test-pitgate6.py present")
    req(tok(ROOT/"DEVSESS8-AUDIT.md","SPEC-CURRENT",HEAD569,SHORT569,"0 stale DEVSESS1 core tokens","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,"389B"),"DEVSESS8 folded tokens live (D53-01)")
    req(tok(ROOT/"PHONEREADY8-AUDIT.md","RUNBOOK-CURRENT",PHONE_SHA,"lines <=52 (got 52)",PHONE8_HEAD,"c0e2c63","PITGATE6"),"PHONEREADY8 §0-carried tokens live")
    req((ROOT/"scripts/test-phoneready8.py").is_file(),"test-phoneready8.py present")
    req(tok(ROOT/"RELEASE54-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","RUNBOOK-CURRENT","BOOT-SIZE-NOT-FOUND"),"RELEASE54 §0-carried tokens live")
    req((ROOT/"scripts/test-release54.py").is_file(),"test-release54.py present")
    req(tok(ROOT/"OUTCOMERC3-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","PRESENT (landed, 48 lines)","Stage 3 late flash candidate, device-gated; pit gate still required","67108864","SPEC-CURRENT",HEAD569),"OUTCOMERC3 §0-carried tokens live")
    req((ROOT/"scripts/test-outcomerc3.py").is_file(),"test-outcomerc3.py present")
    req(tok(ROOT/"RELEASE53-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","OUTCOME-CURRENT","SPEC-CURRENT",HEAD569,"BOOT-SIZE-NOT-FOUND"),"RELEASE53 §0-carried tokens live")
    req((ROOT/"scripts/test-release53.py").is_file(),"test-release53.py present")
    req((ROOT/"scripts/test-devsess8.py").is_file(),"test-devsess8.py present")
    print(f"snapshot-only: RELEASE52={os.path.lexists(ROOT/'RELEASE52-AUDIT.md')} tmp-release52={os.path.lexists(ROOT/'tmp/phase-release52')} OUTCOMERC3={os.path.lexists(ROOT/'OUTCOMERC3-AUDIT.md')} tmp-outcomerc3={os.path.lexists(ROOT/'tmp/phase-outcomerc3')} RELEASE53={os.path.lexists(ROOT/'RELEASE53-AUDIT.md')} tmp-release53={os.path.lexists(ROOT/'tmp/phase-release53')} PHONEREADY8={os.path.lexists(ROOT/'PHONEREADY8-AUDIT.md')} tmp-phoneready8={os.path.lexists(ROOT/'tmp/phase-phoneready8')} RELEASE54={os.path.lexists(ROOT/'RELEASE54-AUDIT.md')} tmp-release54={os.path.lexists(ROOT/'tmp/phase-release54')}")
    req(tok(ROOT/"SHAFIX56-AUDIT.md","ALREADY-RESOLVED","TRANSIENT-RACE","NO EDIT",FAILTOK,"RESULT FAIL: 1 checks failed",R49SHA,"35232","35223","RESULT PASS"),"SHAFIX56 folded tokens live (D51-02)")
    req((ROOT/"scripts/test-release49.py").is_file() and hashlib.sha256((ROOT/"scripts/test-release49.py").read_bytes()).hexdigest()==R49SHA,"test-release49.py untouched sha live")
    req(not (ROOT/"scripts/test-shafix56.py").exists(),"test-shafix56.py absent (no new harness)")
    req(tok(ROOT/"RELEASE49-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","`APPLICABLE-4096` line 528"),"RELEASE49 §0-carried tokens live")
    req(tok(ROOT/"HEALTH78-AUDIT.md","PASS: 7","FAIL-STATE: 1","OBSOLETE-BY-DESIGN: 0","TRANSIENT-RACE: 0","ABSENT: 5","TOTAL: 13",FAILTOK,"RESULT FAIL: 1 checks failed","ABSENT-SKIP"),"HEALTH78 §0-carried FAIL-noted tokens live")
    req((ROOT/"scripts/test-health78.py").is_file(),"test-health78.py present")
    req(tok(ROOT/"OUTCOMERC2-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","PRESENT (landed, 48 lines)","Stage 3 late flash candidate, device-gated; pit gate still required","67108864"),"OUTCOMERC2 §0-carried tokens live")
    req((ROOT/"scripts/test-outcomerc2.py").is_file(),"test-outcomerc2.py present")
    req(tok(ROOT/"RELEASE48-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","SPEC-CURRENT",HEAD4,"OUTCOME-CURRENT"),"RELEASE48 §0-carried tokens live")
    req((ROOT/"scripts/test-release48.py").is_file(),"test-release48.py present")
    req(tok(ROOT/"STOCKSESS6-AUDIT.md","SPEC-CURRENT","STALE: 0",SHORT_A1,"CP-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND","STOP until supplied","are empty"),"STOCKSESS6 folded tokens live (D48-01)")
    req((ROOT/"scripts/test-stocksess6.py").is_file(),"test-stocksess6.py present")
    req(tok(ROOT/"PITGATE5-AUDIT.md","BOOT-SIZE-NOT-FOUND","size=389",FULL_A1,"measured-dump-governs","Flash STOP unchanged","no `parsed_int`",PITPARSE_SHA,"MATCH","mtime_ns=1797012606081462440"),"PITGATE5 folded tokens live (D49-01)")
    req((ROOT/"scripts/test-pitgate5.py").is_file(),"test-pitgate5.py present")
    req(tok(ROOT/"SHAFIX55-AUDIT.md","TRANSIENT-RACE","ALREADY-RESOLVED","NO EDIT","RELEASE40-AUDIT.md` PRESENT",STATUS54_SHA,"RESULT PASS"),"SHAFIX55 folded tokens live (D49-02)")
    req((ROOT/"scripts/test-status54.py").is_file() and hashlib.sha256((ROOT/"scripts/test-status54.py").read_bytes()).hexdigest()==STATUS54_SHA,"test-status54.py untouched sha live")
    req(tok(ROOT/"STATUS54-AUDIT.md","RELEASE40-AUDIT.md` PRESENT"),"STATUS54 token live at :251")
    req(tok(ROOT/"STATUSRC3-AUDIT.md","STATUS54-CURRENT","CLAIMS: 13","CHANGED: 2","UNCHANGED: 11",STATUS54_SHA),"STATUSRC3 §0-carried tokens live")
    req((ROOT/"scripts/test-statusrc3.py").is_file(),"test-statusrc3.py present")
    req(tok(ROOT/"PHONEREADY6-AUDIT.md","RUNBOOK-CURRENT","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"),"PHONEREADY6 tokens live (carried §0)")
    req((ROOT/"scripts/test-phoneready6.py").is_file(),"test-phoneready6.py present")
    req(tok(ROOT/"RELEASE45-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","BLOCKER-REFINED: 0","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0"),"RELEASE45 tokens live (carried §0)")
    req((ROOT/"scripts/test-release45.py").is_file(),"test-release45.py present")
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
    req(tok(V49,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V53: 4"),"HANGSYNTH53 base PASS-L5 live")
    try:
        dl=Path.home()/"Downloads"; names=os.listdir(dl) if dl.is_dir() else []
        req(len([n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))])==0,"Downloads CP/CSC DXB1 0 live")
    except OSError as e: req(False,f"Downloads ({e})")
    print(f"snapshot-only: PITGATE6={os.path.lexists(ROOT/'PITGATE6-AUDIT.md')} tmp-pitgate6={os.path.lexists(ROOT/'tmp/phase-pitgate6')} DEVSESS8={os.path.lexists(ROOT/'DEVSESS8-AUDIT.md')} tmp-devsess8={os.path.lexists(ROOT/'tmp/phase-devsess8')} RELEASE52={os.path.lexists(ROOT/'RELEASE52-AUDIT.md')} tmp-release52={os.path.lexists(ROOT/'tmp/phase-release52')} STOCKSESS7={os.path.lexists(ROOT/'STOCKSESS7-AUDIT.md')} tmp-stocksess7={os.path.lexists(ROOT/'tmp/phase-stocksess7')} SHAFIX56={os.path.lexists(ROOT/'SHAFIX56-AUDIT.md')} tmp-shafix56={os.path.lexists(ROOT/'tmp/phase-shafix56')} RELEASE49={os.path.lexists(ROOT/'RELEASE49-AUDIT.md')} tmp-release49={os.path.lexists(ROOT/'tmp/phase-release49')} HEALTH78={os.path.lexists(ROOT/'HEALTH78-AUDIT.md')} tmp-health78={os.path.lexists(ROOT/'tmp/phase-health78')} DEVSESS7={os.path.lexists(ROOT/'DEVSESS7-AUDIT.md')} tmp-devsess7={os.path.lexists(ROOT/'tmp/phase-devsess7')} OUTCOMERC2={os.path.lexists(ROOT/'OUTCOMERC2-AUDIT.md')} tmp-outcomerc2={os.path.lexists(ROOT/'tmp/phase-outcomerc2')} RELEASE48={os.path.lexists(ROOT/'RELEASE48-AUDIT.md')} tmp-release48={os.path.lexists(ROOT/'tmp/phase-release48')} SHAFIX55={os.path.lexists(ROOT/'SHAFIX55-AUDIT.md')} tmp-shafix55={os.path.lexists(ROOT/'tmp/phase-shafix55')} STATUSRC3={os.path.lexists(ROOT/'STATUSRC3-AUDIT.md')} tmp-statusrc3={os.path.lexists(ROOT/'tmp/phase-statusrc3')} PITGATE5={os.path.lexists(ROOT/'PITGATE5-AUDIT.md')} tmp-pitgate5={os.path.lexists(ROOT/'tmp/phase-pitgate5')} STOCKSESS6={os.path.lexists(ROOT/'STOCKSESS6-AUDIT.md')} tmp-stocksess6={os.path.lexists(ROOT/'tmp/phase-stocksess6')} DEVSESS6={os.path.lexists(ROOT/'DEVSESS6-AUDIT.md')} tmp-devsess6={os.path.lexists(ROOT/'tmp/phase-devsess6')} PHONEREADY6={os.path.lexists(ROOT/'PHONEREADY6-AUDIT.md')} tmp-phoneready6={os.path.lexists(ROOT/'tmp/phase-phoneready6')} RELEASE45={os.path.lexists(ROOT/'RELEASE45-AUDIT.md')} tmp-release45={os.path.lexists(ROOT/'tmp/phase-release45')} PITGATE4={os.path.lexists(ROOT/'PITGATE4-AUDIT.md')}")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH54-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
