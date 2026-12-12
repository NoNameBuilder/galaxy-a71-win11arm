#!/usr/bin/env python3
"""test-hangsynth57.py — stdlib harness for acpi/HANGSYNTH57-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth57.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH57-AUDIT.md"; V56 = ROOT/"acpi/HANGSYNTH56-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth57"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
FD12_IMG_SHA="5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
PHONE_SHA="651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD9="9c16c7472f13bdea40eab67cb9bec95db2085b72"
HEAD5697="5697ab052c771dddb8291590d781476292344283"
HEAD5="5efe6ea39e8687e0f57edc74187e46877770c1e6"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_FORM="stock AP present (`AP-PRESENT: YES`)"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
GATE_LINE2="Gate: image size must be ≤ BOOT size else STOP — do not flash."
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[
 ('D57-01','PITGATE7 folded D55-01 at v55 and carried (not re-folded) at v56 (carried `PITGATE7-FOLDED-FLASH-STOP-UNCHANGED` + `Flash STOP unchanged:` 389B junk rc2 `BOOT-SIZE-NOT-FOUND` parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` is last pitgate fold at v56), no PITGATE7 delta row at v56','PITGATE7-REVALIDATED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH'),
 ('D57-02','OUTCOMERC4 not folded at v56 (no OUTCOMERC4 folded at v56; OUTCOMERC3-folded `OUTCOME-CURRENT` @`5697ab0` carried §0 is last outcomerc fold at v56), no OUTCOMERC4 folded at v56','OUTCOMERC4-FOLDED-OUTCOME-CURRENT-9C16C74-STALE0-FLASH-STOP-UNCHANGED'),
]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","OUTCOME-CURRENT","BOOT-SIZE-NOT-FOUND","67108864","snapshot-or-absent","boot-cause NONE","device effect: none","harness effect:","device-gate effect:",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 2","LIVE-RESIDUALS-V57: 4","TREE-LEAVES: 14",
 "PITGATE7-AUDIT.md","8034 B","170 lines","7673 B","test-pitgate7.py","Flash STOP unchanged:","389B","size=389","no `parsed_int`",PITPARSE_SHA,"mtime_ns=1797012606081462440","Entry # blocks: 0",HEAD5,"`5efe6ea`","measured-dump-governs","16384 × 4096 = 67108864","APPLICABLE-4096",GATE_LINE2,
 "OUTCOMERC4-AUDIT.md","6084 B","88 lines","5045 B","test-outcomerc4.py","OUTCOME-CURRENT","OUTCOME-STALE","0 stale items",HEAD9,"`9c16c74`","DECISION-ROWS: 27","R01–R27 intact","AMBIGUITY-ROWS: 8","NOFLASH-ROWS: 6","PRESENT (landed, 48 lines)","37 lines","out/Mu-a71-boot12-fd12.img",FD12_IMG_SHA,"5b82dc20…ae5db15","67108864` absent-and-correctly-absent",HEAD5697,"5697ab0",
 "RELEASE57-AUDIT.md","31805 B","282 lines","21494 B","test-release57.py","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","READINESS-CHAIN: PRESENT-L1-L5",
 "HANGSYNTH56-AUDIT.md","42846 B","461 lines","test-hangsynth56.py","D56-01","D56-02","D56-03","SPEC-CURRENT","STATUS63-CURRENT","RESULT PASS",
 "flash STOP unchanged","flash STOP unchanged all candidates","measured-dump-governs","gate line verbatim",GATE_LINE2,
 "1488896","1517568","1533952","1542144","1564672","BOOT `67108864` size-GO all","flash STOP pending","device print-pit+photo",
 "BOOT_bytes = parsed_int × F","8388608",FD_SHA,"descriptor count 89","img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS","335784",
 "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","fit UNKNOWN","+30720","protocol order, not pure size order",
 "OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "CONFIRMED same as v56","Unmodelled photo text","EL3 CNTVCR freeze","Live corruption","Joint memmap interaction outside modelled margins",
 "DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B","1366644356","Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect",
 "tmp/phase-hangsynth57","test-hangsynth57","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4",
 "Odin on Windows only","#502","NO-EVIDENCE","STOP-until-CP/CSC-supplied",CP_TOK,"STOP until supplied","stale quoted if any",
 "16384×4096","BOOT_bytes=67108864"]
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
        if re.match(r"\| D57-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==2 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D57 row")
    req(len(dlines)==2 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==2 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    req("flash STOP unchanged" in text and "flash STOP unchanged all candidates" in text,f"{label}: flash STOP unchanged")
    r1=dlines[0] if dlines else ""; r2=dlines[1] if len(dlines)>1 else ""
    req(all(x in r1 for x in ["PITGATE7-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","no `parsed_int`",PITPARSE_SHA,"measured-dump-governs",GATE_LINE2,"test-pitgate7.py","boot-cause NONE","stale quoted if any","size=389"]),f"{label}: D57-01 PITGATE7 token")
    req(all(x in r2 for x in ["OUTCOMERC4-AUDIT.md","OUTCOME-CURRENT","OUTCOME-STALE","DECISION-ROWS: 27","PRESENT (landed, 48 lines)","37 lines",FD12_IMG_SHA,"test-outcomerc4.py","boot-cause NONE","stale quoted if any","absent-and-correctly-absent"]),f"{label}: D57-02 OUTCOMERC4 token")
    req("PASS-L5" in text and "OUTCOME-CURRENT" in text,f"{label}: PASS-L5 + OUTCOME-CURRENT tokens")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by" in text and "PITGATE7-revalidated" in text,f"{label}: obsolete unchanged exact4 PITGATE7/OUTCOMERC4")
    if "| L5 FD12 PASS |" in text:
        ok=False; p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            t=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",t) and re.search(r"(descriptor|desc)\D{0,20}\d+",t,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    req("PITGATE7 (D57-01" in s2 and "OUTCOMERC4 (D57-02" in s2 and "PASS-L5" in s2,f"{label}: s2 fold no link PASS-L5")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","67108864","APPLICABLE-4096","web PIT is not a device dump","flash STOP pending","no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs","size=389","mtime_ns=1797012606081462440",PITPARSE_SHA,"measured-dump-governs",GATE_LINE2,"1488896","1517568","1533952","1542144","1564672","PITGATE7","Flash STOP unchanged:","OUTCOMERC4","OUTCOME-CURRENT","DECISION-ROWS: 27","67108864` absent-and-correctly-absent","RELEASE57","PASS: 0 BLOCKED: 7","CP-PRESENT: NO","slot readiness 2/4","STOP until supplied"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v56" in text and "LIVE-RESIDUALS-V57: 4" in text,f"{label}: residuals confirm/no-reorder vs v56")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(bool(re.search(r"TREE-LEAVES: (\d+)",text)) and re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14",f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V56.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH56 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v56 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect","Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied","Odin on Windows only","#502","slot readiness 2/4","STALE: 0","rollback STOP unchanged","SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed","PITGATE7","D57-01","OUTCOMERC4","D57-02","OUTCOME-CURRENT","BOOT-SIZE-NOT-FOUND","size=389",PITPARSE_SHA]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
    req("PITGATE7-REVALIDATED" in text and "OUTCOMERC4-FOLDED" in text and "PASS-L5" in text and "OUTCOME-CURRENT" in text,f"{label}: D57 folded + PASS-L5/OUTCOME-CURRENT tokens")
    return fails
def tok(p,*xs):
    try: t=p.read_text(errors="replace")
    except OSError: return False
    return all(x in t for x in xs)
def tokcount(p,s):
    try: return p.read_text(errors="replace").count(s)
    except OSError: return -1
def live():
    fails=[]
    def req(c,m):
        print(f"{'ok  ' if c else 'FAIL'}  live: {m}")
        if not c: fails.append(m)
    req(tok(ROOT/"PITGATE7-AUDIT.md","Flash STOP unchanged:","389B","BOOT-SIZE-NOT-FOUND","no `parsed_int`",PITPARSE_SHA,"size=389","mtime_ns=1797012606081462440","Entry # blocks: 0","measured-dump-governs","67108864","16384 × 4096 = 67108864",HEAD5,GATE_LINE2),"PITGATE7 folded tokens live (D57-01)")
    req((ROOT/"scripts/test-pitgate7.py").is_file(),"test-pitgate7.py present")
    req(tok(ROOT/"OUTCOMERC4-AUDIT.md","OUTCOME-CURRENT","OUTCOME-STALE","0 stale items","DECISION-ROWS: 27","PRESENT (landed, 48 lines)","37 lines",FD12_IMG_SHA,"5b82dc20…ae5db15",HEAD9,HEAD5697,"67108864"),"OUTCOMERC4 folded tokens live (D57-02)")
    req((ROOT/"scripts/test-outcomerc4.py").is_file(),"test-outcomerc4.py present")
    req(tok(ROOT/"OUTCOME-AUDIT.md","DECISION-ROWS: 27","PRESENT (landed, 48 lines)",FD12_IMG_SHA,"out/Mu-a71-boot12-fd12.img") and tokcount(ROOT/"OUTCOME-AUDIT.md","37 lines")==0 and tokcount(ROOT/"OUTCOME-AUDIT.md","67108864")==0,"OUTCOME live tokens + 37lines/67108864 absent")
    req(tok(ROOT/"RELEASE57-AUDIT.md","PASS: 0 BLOCKED: 7","CHANGED: 0","UNCHANGED: 7","OUTCOME-CURRENT"),"RELEASE57 snapshot tokens live (§0 only)")
    req((ROOT/"scripts/test-release57.py").is_file(),"test-release57.py present")
    req(tok(ROOT/"FD12BUILD-AUDIT.md",FD_SHA,"89"),"FD12BUILD sha/desc89 live")
    try:
        b=(ROOT/"BISECT-PROTOCOL.md").read_text(errors="replace")
        req(len(b.splitlines())==543 and b.count(AP_FORM)==1 and b.count(AP_META)==1 and GATE_LINE in b,"BISECT post-GUID45 live 543L")
    except OSError as e: req(False,f"BISECT read ({e})")
    try: req(len((ROOT/"PHOTO-INTAKE.md").read_text(errors="replace").splitlines())==48,"PHOTO-INTAKE live 48 lines")
    except OSError as e: req(False,f"PHOTO read ({e})")
    try:
        ptxt=(ROOT/"PHONE-READY.md").read_text(errors="replace")
        req(len(ptxt.splitlines())==52 and hashlib.sha256((ROOT/"PHONE-READY.md").read_bytes()).hexdigest()==PHONE_SHA,"PHONE-READY live 52L sha")
    except OSError as e: req(False,f"PHONE read ({e})")
    try:
        st=(ROOT/"STOCK-READY.md").read_text(errors="replace")
        req(len(st.splitlines())==42 and "SUPPLY-SOURCE-FOUND" in st and "slot readiness 2/4" in st and CP_TOK in st,"STOCK-READY live 42L")
    except OSError as e: req(False,f"STOCK-READY ({e})")
    try:
        d=ROOT/"tmp/phase-flash-pit.txt"; data=d.read_text(errors="replace")
        req(d.stat().st_size==389 and data.count("Entry #")==0,"live dump 389B 0 Entry #")
    except OSError as e: req(False,f"dump ({e})")
    try: req(hashlib.sha256((ROOT/"scripts/pit-parse.py").read_bytes()).hexdigest()==PITPARSE_SHA,"pit-parse sha MATCH")
    except OSError as e: req(False,f"pit-parse ({e})")
    req(tok(V56,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V56: 4"),"HANGSYNTH56 base PASS-L5 live")
    try:
        dl=Path.home()/"Downloads"; names=os.listdir(dl) if dl.is_dir() else []
        req(len([n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))])==0,"Downloads CP/CSC DXB1 0 live")
    except OSError as e: req(False,f"Downloads ({e})")
    print(f"snapshot-only: PITGATE7={os.path.lexists(ROOT/'PITGATE7-AUDIT.md')} tmp-pitgate7={os.path.lexists(ROOT/'tmp/phase-pitgate7')} OUTCOMERC4={os.path.lexists(ROOT/'OUTCOMERC4-AUDIT.md')} tmp-outcomerc4={os.path.lexists(ROOT/'tmp/phase-outcomerc4')} RELEASE57={os.path.lexists(ROOT/'RELEASE57-AUDIT.md')} tmp-release57={os.path.lexists(ROOT/'tmp/phase-release57')}")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH57-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
