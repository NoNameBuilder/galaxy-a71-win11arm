#!/usr/bin/env python3
"""test-hangsynth73.py — stdlib harness for acpi/HANGSYNTH73-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth73.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH73-AUDIT.md"; V72 = ROOT/"acpi/HANGSYNTH72-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth73"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PHOTO_SHA="3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"
HEAD093="093a3aec29c966d0f660da13fcca2df228e27078"; HEAD093S="093a3ae"
HEADD65="d658c63bb6397e1021b272e12fea61d62c19354b"; HEADD65S="d658c63"
HEADD4E="d4e3dd061f59b11c9003feb315d0917d55b0ca76"; HEADD4ES="d4e3dd0"
MTIME_NS="1797012606081462440"
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[('D73-01','DEVSESS13 snapshot-only at v72, no DEVSESS13 delta row at v72','DEVSESS13-FOLDED-SPEC-CURRENT-D658C63-STALE0-FLASH-STOP-UNCHANGED')]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","PHOTO-CURRENT","BOOT-SIZE-NOT-FOUND","67108864","snapshot-or-absent","boot-cause NONE","device effect: none","harness effect:","device-gate effect:",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V73: 4","TREE-LEAVES: 14",
 "HANGSYNTH72-AUDIT.md","64943 B","640 lines","test-hangsynth72.py","24187 B","logs/phase-hangsynth72-*","tmp/phase-hangsynth72","PASS-L5","D72-01","PHOTOREC10-FOLDED-PHOTO-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED",
 "DEVSESS13-AUDIT.md","19317 B","151 lines","test-devsess13.py","5048 B","logs/phase-devsess13-*","tmp/phase-devsess13","DEVSESS13-FOLDED-SPEC-CURRENT-D658C63-STALE0-FLASH-STOP-UNCHANGED","DEVSESS13-folded-v73","no DEVSESS13 file in set","test-devsess13.py` is not in the obsolete-4 set","DEVSESS13-folded-v73 (D73-01)",HEADD65,HEADD65S,HEAD093,HEAD093S,HEADD4E,HEADD4ES,"0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No STALE DEVSESS1 token to list","not `SPEC-STALE`","is **not` + `present locally yet`","It is not present locally yet","nothing live-stale to quote verbatim","stale quoted if any","Execution stays gated (spec-ready ≠ executed)",PITPARSE_SHA,PHOTO_SHA,"PHOTO-INTAKE.md` 48 lines","PHOTO-CURRENT` cross-check","measured-dump-governs","size=389",MTIME_NS,"no `parsed_int`",
 "PITGATE11-AUDIT.md","8480 B","177 lines","test-pitgate11.py","7439 B","logs/phase-pitgate11-*","tmp/phase-pitgate11","PITGATE11-snapshot","no PITGATE11 file in set","Flash STOP unchanged:",
 "RELEASE74-AUDIT.md","28087 B","172 lines","test-release74.py` ABSENT","logs/phase-release74-*","tmp/phase-release74","RELEASE74-snapshot","no RELEASE74 file in set",
 "RELEASE73-AUDIT.md","28962 B","180 lines","test-release73.py","15907 B","logs/phase-release73-*","tmp/phase-release73","RELEASE73-snapshot","no RELEASE73 file in set","PASS 0 BLOCKED 7","CHANGED 0 there","UNCHANGED 7 there","PRESENT-L1-L5",
 "PHOTOREC10-AUDIT.md","12158 B","129 lines","test-photorec10.py","6951 B","logs/phase-photorec10-*","tmp/phase-photorec10","PHOTO-CURRENT","0 stale tokens","No STALE item live against PHOTO-INTAKE.md","MISSING","gaps-not-stale",
 "PHONEREADY12-AUDIT.md","9463 B","114 lines","OUTCOMERC7-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","DEVSESS12-AUDIT.md","PITGATE10-AUDIT.md","STOCKREADY10-AUDIT.md","STOCKSESS11-AUDIT.md","PHONEREADY11-AUDIT.md","OUTCOMERC6-AUDIT.md","D71-01","D70-01","D69-01","D68-01","D67-01","D67-02","D66-01","D65-01",
 "flash STOP unchanged all candidates","Gate: image size must be ≤ BOOT size else STOP — do not flash.",
 "1488896","1517568","1533952","1542144","1564672","BOOT `67108864` size-GO all","flash STOP pending","device print-pit+photo",
 "BOOT_bytes = parsed_int × F","8388608",FD_SHA,"descriptor count 89","img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS","335784",
 "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","fit UNKNOWN","+30720","protocol order, not pure size order","16384×4096","BOOT_bytes=67108864","APPLICABLE-4096","PIT-BOOT-OVERSIZE",
 "OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "CONFIRMED same as v72","Unmodelled photo text","EL3 CNTVCR freeze","Live corruption","Joint memmap interaction outside modelled margins",
 "DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B","1366644356","Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect",
 "tmp/phase-hangsynth73","test-hangsynth73","Odin on Windows only","#502","NO-EVIDENCE","STOP-until-CP/CSC-supplied",CP_TOK,"slot readiness 2/4","CP-PRESENT: NO","SUPPLY-SOURCE-FOUND","STOP until supplied","spec-ready ≠ executed"]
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
        if re.match(r"\| D73-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==1 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D73 row")
    req(len(dlines)==1 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==1 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    req("flash STOP unchanged" in text and "flash STOP unchanged all candidates" in text,f"{label}: flash STOP unchanged")
    r1=dlines[0] if dlines else ""
    req(all(x in r1 for x in ["DEVSESS13-AUDIT.md","SPEC-CURRENT","0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","No STALE DEVSESS1 token to list","PHOTO-CURRENT",HEADD65,HEADD65S,HEAD093S,HEADD4ES,"Execution stays gated (spec-ready ≠ executed)","size=389",MTIME_NS,"BOOT-SIZE-NOT-FOUND","measured-dump-governs","67108864",PITPARSE_SHA,PHOTO_SHA,"PHOTO-INTAKE.md` 48 lines","stale quoted if any","is **not` + `present locally yet`","It is not present locally yet","nothing live-stale to quote verbatim","PITGATE11-AUDIT.md","Flash STOP unchanged:","test-devsess13.py","boot-cause NONE","flash STOP unchanged","device effect: none"]),f"{label}: D73-01 DEVSESS13 token")
    req("PASS-L5" in text and "SPEC-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text and "DEVSESS13" in text,f"{label}: PASS-L5 + SPEC-CURRENT tokens")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by" in text and "DEVSESS13-folded-v73" in text and "PITGATE11-snapshot" in text and "RELEASE74-snapshot" in text and "PHOTOREC10-folded-v72" in text,f"{label}: obsolete unchanged exact4 v73")
    if "| L5 FD12 PASS |" in text:
        ok=False; p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            tt=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",tt) and re.search(r"(descriptor|desc)\D{0,20}\d+",tt,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    req("DEVSESS13 (D73-01" in s2 and "PHOTOREC10 (D72-01 carried" in s2 and "PASS-L5" in s2 and "SPEC-CURRENT" in text,f"{label}: s2 fold no link PASS-L5/SPEC-CURRENT token")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","67108864","APPLICABLE-4096","web PIT is not a device dump","flash STOP pending","no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs","size=389","1488896","1517568","1533952","1542144","1564672","DEVSESS13","SPEC-CURRENT",HEADD65,PITPARSE_SHA,"PITGATE11","Flash STOP unchanged:",MTIME_NS,"PHOTOREC10","PHOTO-CURRENT","RELEASE74","28087 B","RELEASE73","28962 B","PRESENT-L1-L5","measured-dump-governs","CP-PRESENT: NO","slot readiness 2/4"]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v72" in text and "LIVE-RESIDUALS-V73: 4" in text,f"{label}: residuals confirm/no-reorder vs v72")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(bool(re.search(r"TREE-LEAVES: (\d+)",text)) and re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14",f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V72.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH72 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v72 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect","Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied","Odin on Windows only","#502","slot readiness 2/4","rollback STOP unchanged","SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed","BOOT-SIZE-NOT-FOUND","389B",PITPARSE_SHA,"measured-dump-governs","spec-ready","CP-PRESENT: NO","DEVSESS13","D73-01",HEADD65S,"Stale count: 0 DEVSESS1 core tokens","No STALE DEVSESS1 token to list","PHOTOREC10","D72-01","PHOTO-CURRENT","PITGATE11","RELEASE74"]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
    req("DEVSESS13-FOLDED" in text and "PASS-L5" in text and "SPEC-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text,f"{label}: D73 folded + PASS-L5/SPEC-CURRENT/BOOT-SIZE tokens")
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
    req(tok(ROOT/"DEVSESS13-AUDIT.md","SPEC-CURRENT",HEADD65,HEADD65S,"0 stale DEVSESS1 core tokens","Stale count: 0 DEVSESS1 core tokens","Execution stays gated (spec-ready ≠ executed)","BOOT-SIZE-NOT-FOUND",PITPARSE_SHA,MTIME_NS,"size=389","PHOTO-CURRENT",PHOTO_SHA,"DEVSESS1 token to list"),"DEVSESS13 folded tokens live (D73-01)")
    req((ROOT/"scripts/test-devsess13.py").is_file(),"test-devsess13.py present")
    req(tok(ROOT/"PITGATE11-AUDIT.md","Flash STOP unchanged:","BOOT-SIZE-NOT-FOUND","67108864","measured-dump-governs",PITPARSE_SHA,"size=389",MTIME_NS),"PITGATE11 supporting tokens live (snapshot §0)")
    req((ROOT/"scripts/test-pitgate11.py").is_file(),"test-pitgate11.py present")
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
    req(tok(V72,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V72: 4","DELTA-ROWS: 1","D72-01","PHOTO-CURRENT"),"HANGSYNTH72 base PASS-L5 live")
    print(f"snapshot-only: DEVSESS13={os.path.lexists(ROOT/'DEVSESS13-AUDIT.md')} tmp-devsess13={os.path.lexists(ROOT/'tmp/phase-devsess13')} PITGATE11={os.path.lexists(ROOT/'PITGATE11-AUDIT.md')} tmp-pitgate11={os.path.lexists(ROOT/'tmp/phase-pitgate11')} RELEASE74={os.path.lexists(ROOT/'RELEASE74-AUDIT.md')} test-release74={os.path.lexists(ROOT/'scripts/test-release74.py')} tmp-release74={os.path.lexists(ROOT/'tmp/phase-release74')} RELEASE73={os.path.lexists(ROOT/'RELEASE73-AUDIT.md')} test-release73={os.path.lexists(ROOT/'scripts/test-release73.py')} tmp-release73={os.path.lexists(ROOT/'tmp/phase-release73')} PHOTOREC10={os.path.lexists(ROOT/'PHOTOREC10-AUDIT.md')} tmp-photorec10={os.path.lexists(ROOT/'tmp/phase-photorec10')} (snapshot-or-absent, not asserted live for size)")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH73-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
