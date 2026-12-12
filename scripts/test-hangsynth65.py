#!/usr/bin/env python3
"""test-hangsynth65.py — stdlib harness for acpi/HANGSYNTH65-AUDIT.md.
Usage: nice -n 10 python3 scripts/test-hangsynth64.py [--seed]
--seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""
import hashlib, os, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT/"acpi/HANGSYNTH65-AUDIT.md"; V64 = ROOT/"acpi/HANGSYNTH64-AUDIT.md"
TMP = ROOT/"tmp/phase-hangsynth65"
PITPARSE_SHA="d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
FD_SHA="853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
PHONE_SHA="651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
HEAD9="9c16c7472f13bdea40eab67cb9bec95db2085b72"
HEADC0="c0e2c639188cbcc371b5e4228f37469c50739356"
HEADCF="cfdbd53255a7923924e467483b7e52ccb9d1950f"
HEAD9C="9c3d5ffa410b84f2a90885fe2502bff4c666758b"
HEAD9CS="9c3d5ff"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
AP_FORM="stock AP present (`AP-PRESENT: YES`)"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
GATE_LINE2="Gate: image size must be ≤ BOOT size else STOP — do not flash."
CP_TOK="CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
EXPECTED=[
 ('D65-01','OUTCOMERC6 carried §0/§6 at v64 (OUTCOMERC5 folded predecessor carried there), no OUTCOMERC6 delta row at v64','OUTCOMERC6-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED'),
]
TOKENS=["READINESS-CHAIN: PASS-L5","PASS-L5","SPEC-CURRENT","BOOT-SIZE-NOT-FOUND","67108864","snapshot-or-absent","boot-cause NONE","device effect: none","harness effect:","device-gate effect:",
 "REGISTRY-CARRIED: 29 DEAD=27 LIVE=2","DELTA-ROWS: 1","LIVE-RESIDUALS-V65: 4","TREE-LEAVES: 14",
 "OUTCOMERC6-AUDIT.md","6319 B","90 lines","test-outcomerc6.py","5260 B","logs/phase-outcomerc6-*","tmp/phase-outcomerc6","OUTCOME-CURRENT","DECISION-ROWS: 27","0 stale items","R01–R27 intact","PRESENT (landed, 48 lines)","Stage 3 late flash candidate, device-gated; pit gate still required","stale quoted if any","No STALE item live","No new STALE verbatim found","389B","no `parsed_int`","BOOT_bytes` unknown","STOP all","spec-ready ≠ executed","flash STOP unchanged","flash STOP unchanged all","measured-dump-governs","16384 × 4096 = 67108864",PITPARSE_SHA,"CP-PRESENT: NO","slot readiness 2/4","STOP until supplied","SUPPLY-SOURCE-FOUND","PHOTOREC9-AUDIT.md","12025 B","126 lines","test-photorec9.py","7065 B","logs/phase-photorec9-*","tmp/phase-photorec9","PHOTO-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb",
 "RELEASE64-AUDIT.md","30019 B","279 lines","test-release64.py","16297 B","logs/phase-release64-*","tmp/phase-release64","PRESENT-L1-L5","READINESS-CHAIN: PRESENT-L1-L5",
 "HANGSYNTH64-AUDIT.md","40369 B","441 lines","test-hangsynth64.py","15827 B","D64-01","D63-01","D62-01","D61-01","D58-01","SPEC-CURRENT",HEADCF,"cfdbd53",HEAD9C,HEAD9CS,"Flash STOP unchanged:",
 "flash STOP unchanged all candidates","gate line verbatim",GATE_LINE2,
 "1488896","1517568","1533952","1542144","1564672","BOOT `67108864` size-GO all","flash STOP pending","device print-pit+photo",
 "BOOT_bytes = parsed_int × F","8388608",FD_SHA,"descriptor count 89","img-alone ≠ PASS","PRESENT-UNVERIFIED","FD12BUILD-AUDIT.md",
 "L1 exact-name dir PRESENT-SYMLINK","L2 GenFw binary PRESENT","L3 feed GenFds PRESENT-VIA-SYMLINK","L4 R09 retry PASS","L5 FD12 PASS","335784",
 "no PIT dump on host","no device photo evidence","MemoryBaseAddress=","fit UNKNOWN","+30720","protocol order, not pure size order",
 "OBSOLETE-BY-DESIGN","FAIL-by-design","scripts/test-guide36.py","scripts/test-guide34.py","scripts/test-photoform4.py",
 "scripts/test-guide35.py","scripts/test-outcome4.py","scripts/test-specx2.py","scripts/test-guide33.py",
 "CONFIRMED same as v64","Unmodelled photo text","EL3 CNTVCR freeze","Live corruption","Joint memmap interaction outside modelled margins",
 "DISK-RECLAIM-TOKEN","HOLD-now reclaimable 0 B","1366644356","Download mode","print-pit","pit-parse","PHOTO-INTAKE","heimdall detect",
 "tmp/phase-hangsynth64","test-hangsynth64","SUPPLY-SOURCE-FOUND","CP-PRESENT: NO","slot readiness 2/4",
 "Odin on Windows only","#502","NO-EVIDENCE","STOP-until-CP/CSC-supplied",CP_TOK,"STOP until supplied","stale quoted if any",
 "16384×4096","BOOT_bytes=67108864","OUTCOMERC6-folded-v65","PHOTOREC9-context","RELEASE64-snapshot","DEVSESS11-folded-v64","PITGATE9-folded-v63"]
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
        if re.match(r"\| D65-\d+ \|",line):
            c=[x.strip() for x in line.split("|")]; pairs.append((c[1],c[3],c[4])); dlines.append(line)
    m=re.search(r"DELTA-ROWS: (\d+)",text); req(m is not None,f"{label}: DELTA-ROWS token")
    if m: req(len(pairs)==int(m.group(1)),f"{label}: delta rows {len(pairs)} == token {m.group(1)}")
    req(pairs==EXPECTED,f"{label}: old/new verdict pairs match expected")
    if pairs!=EXPECTED: print(f"  got:{pairs}\n  exp:{EXPECTED}")
    req(len(dlines)==1 and all("boot-cause none" in d.lower() for d in dlines),f"{label}: boot-cause NONE every D65 row")
    req(len(dlines)==1 and all("device effect: none" in d for d in dlines),f"{label}: device effect none")
    req(len(dlines)==1 and all("harness effect:" in d and "device-gate effect:" in d for d in dlines),f"{label}: harness/device-gate effect stated")
    req("flash STOP unchanged" in text and "flash STOP unchanged all candidates" in text,f"{label}: flash STOP unchanged")
    r1=dlines[0] if dlines else ""
    req(all(x in r1 for x in ["OUTCOMERC6-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","0 stale items","PRESENT (landed, 48 lines)","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","1564672","absent-and-correctly-absent","BOOT-SIZE-NOT-FOUND","No STALE item live","No new STALE verbatim found","stale quoted if any","test-outcomerc6.py","boot-cause NONE","flash STOP unchanged","device-gated"]),f"{label}: D65-01 OUTCOMERC6 token")
    req("PASS-L5" in text and "BOOT-SIZE-NOT-FOUND" in text,f"{label}: PASS-L5 + BOOT-SIZE-NOT-FOUND tokens")
    for tok in TOKENS: req(tok in text,f"{label}: token {tok[:60]!r}")
    fixed=[]; obsolete=[]
    for line in text.splitlines():
        mm=re.match(r"\| `(scripts/test-[^`]+)` \| ([A-Z][^|]*) \|",line)
        if mm: (fixed if mm.group(2).strip().startswith("FIXED") else obsolete if "OBSOLETE-BY-DESIGN" in mm.group(2) else []).append(mm.group(1))
    req(fixed==FIXED3,f"{label}: fixed exact3 {fixed}"); req(obsolete==OBSOLETE4,f"{label}: obsolete exact4 {obsolete}")
    req(text.count("OBSOLETE-BY-DESIGN")>=4 and "exact 4" in text and "unchanged by" in text and "OUTCOMERC6-folded-v65" in text and "PHOTOREC9-context" in text and "RELEASE64-snapshot" in text,f"{label}: obsolete unchanged exact4 OUTCOMERC6-v65")
    if "| L5 FD12 PASS |" in text:
        ok=False; p=ROOT/"FD12BUILD-AUDIT.md"
        if p.is_file():
            t=p.read_text(errors="replace"); ok=bool(re.search(r"\b[0-9a-f]{64}\b",t) and re.search(r"(descriptor|desc)\D{0,20}\d+",t,re.I))
        req(ok,f"{label}: L5 PASS only with FD12BUILD sha+desc"); req(FD_SHA in text and "descriptor count 89" in text,f"{label}: FD sha+desc89 quoted")
    s2=sec(text,"## 2.","## 3."); pos=[s2.find(x) for x in LINKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos),f"{label}: chain L1..L5 order")
    req("OUTCOMERC6 (D65-01" in s2 and "PASS-L5" in s2 and "SPEC-CURRENT" in text,f"{label}: s2 fold no link PASS-L5 + SPEC-CURRENT token")
    s3=sec(text,"## 3.","## 4.")
    for tok in ["BOOT-SIZE-NOT-FOUND","BOOT_bytes = parsed_int × F","PIT-BOOT-OVERSIZE","fit UNKNOWN","67108864","APPLICABLE-4096","web PIT is not a device dump","flash STOP pending","no PIT dump on host","no device photo evidence","MemoryBaseAddress=","Measured dump governs","size=389","1488896","1517568","1533952","1542144","1564672","OUTCOMERC6","OUTCOME-CURRENT","DECISION-ROWS: 27","0 stale items","Stage 3 late flash candidate, device-gated; pit gate still required","PHOTOREC9","PHOTO-CURRENT","RELEASE64","PRESENT at snapshot","PRESENT-L1-L5","DEVSESS11","SPEC-CURRENT","389B","measured-dump-governs","DEVSESS10",HEADCF]:
        req(tok in s3,f"{label}: §3 gate token {tok[:50]!r}")
    dtok=[l for l in s3.splitlines() if l.startswith("DISK-RECLAIM-TOKEN:")]
    req(len(dtok)==1 and "HOLD" in dtok[0] and "1366644356" in dtok[0],f"{label}: reclaim HOLD one line §3")
    req("CONFIRMED same as v64" in text and "LIVE-RESIDUALS-V65: 4" in text,f"{label}: residuals confirm/no-reorder vs v64")
    s4=sec(text,"## 4.","## 5."); pos=[s4.find(r) for r in RANKS]
    req(all(p>=0 for p in pos) and pos==sorted(pos) and len(set(pos))==4,f"{label}: residual rank order")
    req(bool(re.search(r"TREE-LEAVES: (\d+)",text)) and re.search(r"TREE-LEAVES: (\d+)",text).group(1)=="14",f"{label}: TREE-LEAVES 14")
    leaves=re.findall(r"^\| DT-(\d+) \|",text,re.M)
    req(leaves==[f"{i:02d}" for i in range(1,15)],f"{label}: DT-01..14 ({leaves})")
    req("Tree-leaf count statement: TREE-LEAVES: 14" in text and "14 leaves unchanged" in text,f"{label}: tree count statement")
    dt=[l for l in text.splitlines() if re.match(r"\| DT-\d+ \|",l)]
    try:
        v=[l for l in V64.read_text().splitlines() if re.match(r"\| DT-\d+ \|",l)]
        req(dt==v,f"{label}: DT verbatim vs HANGSYNTH64 ({len(dt)}=={len(v)})")
        if dt!=v:
            for a,b in zip(dt,v):
                if a!=b: print(f"  DT got:{a}\n  DT exp:{b}"); break
    except OSError as e: req(False,f"{label}: DT vs v64 read ({e})")
    s6=sec(text,"## 6.","## 7.")
    for tok in ["Download mode","print-pit","pit-parse","R08→R11→R09","PHOTO-INTAKE","heimdall detect","Measured dump governs","adb absent expected","SPEC-CURRENT","67108864","STOP-until-CP/CSC-supplied","Odin on Windows only","#502","slot readiness 2/4","STALE: 0","rollback STOP unchanged","SUPPLY-SOURCE-FOUND",CP_TOK,"user download same-package needed","DEVSESS11","D64-01","SPEC-CURRENT",HEAD9C,"BOOT-SIZE-NOT-FOUND","389B",PITPARSE_SHA,"measured-dump-governs","spec-ready","CP-PRESENT: NO","DEVSESS10",HEADCF,"0 stale DEVSESS1 core tokens","OUTCOME-CURRENT","DECISION-ROWS: 27","PHOTO-CURRENT","RELEASE64","PRESENT at snapshot","PRESENT-L1-L5"]:
        req(tok in s6,f"{label}: §6 token {tok!r}")
    req("OUTCOMERC6-FOLDED" in text and "PASS-L5" in text and "SPEC-CURRENT" in text and "BOOT-SIZE-NOT-FOUND" in text,f"{label}: D65 folded + PASS-L5/SPEC-CURRENT/BOOT-SIZE tokens")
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
    req(tok(ROOT/"OUTCOMERC6-AUDIT.md","OUTCOME-CURRENT","DECISION-ROWS: 27","0 stale items",HEAD9C,HEAD9CS,"67108864","BOOT-SIZE-NOT-FOUND","No new STALE verbatim found"),"OUTCOMERC6 folded tokens live (D65-01)")
    req((ROOT/"scripts/test-outcomerc6.py").is_file(),"test-outcomerc6.py present")
    req(tok(ROOT/"PHOTOREC9-AUDIT.md","PHOTO-CURRENT","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"),"PHOTOREC9 carried tokens live")
    req((ROOT/"scripts/test-photorec9.py").is_file(),"test-photorec9.py present")
    print(f"snapshot-only: RELEASE64={os.path.lexists(ROOT/'RELEASE64-AUDIT.md')} tmp-release64={os.path.lexists(ROOT/'tmp/phase-release64')} (snapshot-or-absent, not asserted live)")
    req(tok(ROOT/"RELEASE64-AUDIT.md","RELEASE64","PRESENT-L1-L5"),"RELEASE64 snapshot tokens live (snapshot only)")
    req(tok(ROOT/"DEVSESS11-AUDIT.md","SPEC-CURRENT",HEAD9C,HEAD9CS,"0 stale DEVSESS1 core tokens"),"DEVSESS11 carried tokens live")
    req(tok(ROOT/"DEVSESS10-AUDIT.md","SPEC-CURRENT",HEADCF,"0 stale DEVSESS1 core tokens"),"DEVSESS10 carried tokens live")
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
    try: req(len((ROOT/"PHOTO-INTAKE.md").read_text(errors="replace").splitlines())==48,"PHOTO-INTAKE live 48 lines")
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
    req(tok(V64,"READINESS-CHAIN: PASS-L5","67108864","LIVE-RESIDUALS-V64: 4","DELTA-ROWS: 1"),"HANGSYNTH64 base PASS-L5 live")
    try:
        dl=Path.home()/"Downloads"; names=os.listdir(dl) if dl.is_dir() else []
        req(len([n for n in names if "DXB1" in n and (n.startswith("CP_") or n.startswith("CSC") or n.startswith("HOME_CSC"))])==0,"Downloads CP/CSC DXB1 0 live")
    except OSError as e: req(False,f"Downloads ({e})")
    print(f"snapshot-only: OUTCOMERC6={os.path.lexists(ROOT/'OUTCOMERC6-AUDIT.md')} tmp-outcomerc6={os.path.lexists(ROOT/'tmp/phase-outcomerc6')} PHOTOREC9={os.path.lexists(ROOT/'PHOTOREC9-AUDIT.md')} RELEASE64={os.path.lexists(ROOT/'RELEASE64-AUDIT.md')} tmp-release64={os.path.lexists(ROOT/'tmp/phase-release64')}")
    return fails
def main():
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=hashlib.sha256(AUDIT.read_bytes()).hexdigest(); TMP.mkdir(parents=True,exist_ok=True)
        seed=TMP/"seed-HANGSYNTH65-AUDIT.md"; seeded=text.replace("PASS-L5","PASS-L9"); flipped=seeded!=text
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
