#!/usr/bin/env python3
"""test-release174.py — stdlib harness for RELEASE174-AUDIT.md (gate delta since RELEASE173).
Tokens PRESENT-L1-L5 + RUNBOOK-CURRENT + SPEC-CURRENT + BOOT-SIZE-NOT-FOUND; live PIT stat+parser rc2, chain L1-L5 stat, tags. NO img hashing. --seed flips PRESENT-L1-L5 in tmp copy (FAIL rc1). Exit 0 PASS, 1 FAIL, 2 BLOCKED."""
import hashlib, os, re, shutil, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE174-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release174"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
EXPECTED = {"G1":"BLOCKED-SNAPSHOT","G2":"STILL-BLOCKED","G3":"EVIDENCE-FORM-UNPRODUCIBLE-HERE","G4":"BLOCKED-SNAPSHOT","G5":"STILL-BLOCKED","G6":"STILL-BLOCKED","G7":"STILL-BLOCKED"}
TOKENS = [
 'GATE-CRITERIA: 7','HOST-GATES-CHECKED: 5','CLOSED-EVIDENCE-PRESENT: 0','STILL-BLOCKED: 4',
 'EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1','DEVICE-SNAPSHOT-BLOCKED: 2','PASS: 0 BLOCKED: 7',
 'CHANGED: 0','UNCHANGED: 7','BLOCKER-REFINED: 0','READINESS-CHAIN: PRESENT-L1-L5','CHAIN-STATE-CHANGED: 0','PRESENT-L1-L5','SPEC-CURRENT','PHOTO-CURRENT','RUNBOOK-CURRENT',
 'BOOT-SIZE-NOT-FOUND','v0.1.0-alpha','v0.2.0-alpha ABSENT','v0.2.0-alpha-absent',
 'readlink=mu_basecore-89034cbb',"['mu_basecore-89034cbb', 'mu_basecore-8f10084c']",'cfb93724a06ff86ff5ba971413368a7809ee42a5',
 '853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7','5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15',
 '10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d','36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa',
 'descriptor count 89 both methods','descriptor count 87 both methods','DXE Heap exact-name count 1','0x9A917000+0x012E9000',
 '1564672 B','3145728 B','BOOT_bytes = parsed_int × F','APPLICABLE-4096 line 528','BOOT_bytes=67108864','67108864','8388608','16384',
 'spec ≠ dump','30378 B 163 lines','8760 B 177 lines','PITGATE32-AUDIT.md','13435 B 168 lines','10640 B 129 lines','11402 B 158 lines','ABSENT at inventory snapshot this lane','STOP MATCH','389B',
 'STOCKSESS35-AUDIT.md','PHONEREADY34-AUDIT.md','STOCKREADY37-AUDIT.md','PITGATE32-AUDIT.md','STATUS158-AUDIT.md','RELEASE173-AUDIT.md','389 B','Flash STOP unchanged',
 'PRESENT at inventory snapshot this lane',
 'SLOT-ORDER-PROVEN','SUPPLY-SOURCE-FOUND',
 '4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0',
 '651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe',
 'snapshot-or-absent','size=389','mtime_ns=1797012606081462440','0 Entry #',PARSER_SHA,
 'G2-NOT-LANDED','PIT-BOOT-OVERSIZE','335784','evidence words only','measured-dump-governs',
 'CHAIN-L1-FEED-NAME=PRESENT-SYMLINK','CHAIN-L2-GENFW-BINARY=PRESENT','CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK',
 'CHAIN-L4-R09-RETRY=PRESENT-BUILD','CHAIN-L5-FD12=PRESENT-PASS','1564672 r09rev token',
 'Photo file + full transcription report (all visible lines, last line first); class letter recorded',
 'No photo received/transcribed, outcome class unrecorded','present + canonical script step line (grep token)',
 'No hang-fix patch landed in canonical script','apply_patch windows-acpi','apply_patch dwc3-host','embedded-only',
 'No DxeCore-pass photo with MemoryBaseAddress= line','MemoryBaseAddress=','Edited docs in tree + their harnesses pass',
 'TEST-GUIDE.md:522-526','stock AP is absent','Sweep rc log (per-script rc list, logs/phase-harnsweep-rc.log pattern)',
 '117/187 pass, 70 fail, 198 glob','803.2s','5853721210','e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00',
 'STOCKAP-AUDIT.md','Downloads CP/CSC DXB1 count 0','DL_CP_CSC_DXB1_COUNT=0','_meta_OS13','AP-PRESENT: YES',
 'counted once at G5 in RELEASE35','counted once at G5 in RELEASE33','counted once at G5 in RELEASE31','counted once at G7 in RELEASE28','SUPPLY-SOURCE-FOUND',
 'DECISION-ROWS: 27','passes=53','passes=100','STOP all','CP-PRESENT: NO','slot readiness 2/4','tmp/phase-release174/','test-release174','phase-release174',
 'RELEASE164','RELEASE165','RELEASE166','RELEASE167','RELEASE168','RELEASE169','RELEASE170','RELEASE171','RELEASE172','RELEASE173','PITGATE32','PHONEREADY34','STOCKREADY37','STATUS156','STATUS157','STATUS158','STOCKSESS35',
 
 'eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef','eb4e9d3','36925baae5644921d928475fb7de253ab37776fd','36925ba','STALE: 0','42 lines',
]
def head_via(p):
    h=(p/".git"/"HEAD").read_text(errors="replace").strip()
    return (p/".git"/h[4:].strip()).read_text(errors="replace").strip() if h.startswith("ref:") else h
def live_checks(chk):
    exp=FEEDS/"mu_basecore-8f10084c"; found=FEEDS/"mu_basecore-89034cbb"
    try: names=sorted(os.listdir(FEEDS))
    except OSError as e: chk(False,f"live feeds listdir ({e})"); return
    chk(names==["mu_basecore-89034cbb","mu_basecore-8f10084c"],f"live feeds listdir count 2 ({names})")
    chk(os.path.lexists(exp),"live L1 lexists=True"); chk(exp.is_symlink(),"live L1 islink=True")
    try: chk(os.readlink(exp)=="mu_basecore-89034cbb",f"live L1 readlink=mu_basecore-89034cbb ({os.readlink(exp)!r})")
    except OSError as e: chk(False,f"live L1 readlink ({e})")
    chk(exp.is_dir() and found.is_dir(),"live L1 resolves isdir via expected+found")
    try: chk(head_via(exp)=="cfb93724a06ff86ff5ba971413368a7809ee42a5",f"live L1 HEAD via expected ({head_via(exp)!r})")
    except Exception as e: chk(False,f"live L1 HEAD via expected ({e})")
    gf=exp/"BaseTools/Source/C/bin/GenFw"; ok=gf.exists() and gf.stat().st_size==335784
    chk(ok,"live L2 GenFw bin PRESENT 335784B via expected")
    if ok: chk(bool(gf.stat().st_mode & 0o111),"live L2 GenFw exec bit set")
    wrap=exp/"BaseTools/BinWrappers/PosixLike/GenFw"; chk(wrap.exists() and wrap.stat().st_size==43,"live L2 wrapper PRESENT 43B via expected")
    for fn,sz in [("FfsInfStatement.py",56034),("Section.py",6664)]:
        p=exp/f"BaseTools/Source/Python/GenFds/{fn}"; chk(p.exists() and p.stat().st_size==sz,f"live L3 {fn} PRESENT-VIA-SYMLINK {sz}B via expected")
    out_names=os.listdir(ROOT/"out") if (ROOT/"out").exists() else []
    r09=ROOT/"out"/"Mu-a71-boot-r09rev.img"; chk(os.path.lexists(r09) and "Mu-a71-boot-r09rev.img" in out_names,"live L4 r09rev PRESENT-BUILD in out/ listdir")
    if r09.exists(): chk(r09.stat().st_size==1564672,f"live L4 r09rev stat size 1564672 ({r09.stat().st_size})")
    fd12=ROOT/"out"/"Mu-a71-boot12-fd12.img"; chk(fd12.exists() and fd12.stat().st_size==1564672,f"live L5 boot12-fd12 PRESENT-PASS stat 1564672 no hash ({fd12.stat().st_size if fd12.exists() else 'ABSENT'})")
    tg=ROOT/"TEST-GUIDE.md"
    if tg.exists():
        tgl=tg.read_text(errors="replace").splitlines()
        chk(len(tgl)>=530 and tgl[521].startswith("BOOT_bytes = parsed_int × F"),"live TEST-GUIDE:522 gate-table token")
        chk(len(tgl)>=528 and "APPLICABLE-4096" in tgl[527],"live TEST-GUIDE:528 APPLICABLE-4096 token")
        chk(len(tgl)>=529 and "BOOT_bytes=67108864" in tgl[528] and "8388608" in tgl[528],"live TEST-GUIDE:529 BOOT_bytes=67108864 token")
        chk(len(tgl)>=530 and "Flash gate STOP pending same-session device print-pit" in tgl[529],"live TEST-GUIDE:530 flash-STOP token")
    else: chk(False,"live TEST-GUIDE exists")
    for gn in ("TEST-GUIDE.md","BISECT-PROTOCOL.md"):
        gp=ROOT/gn
        if gp.exists():
            gt=gp.read_text(errors="replace")
            chk(all(gt.count(t)==0 for t in ("WEBSTOCK1","SLOT-ORDER-PROVEN","STOCKAP-AUDIT.md","e965bdc6","RELEASE161","RELEASE162","RELEASE163","RELEASE164","RELEASE165","RELEASE166","RELEASE167","RELEASE168","RELEASE169","RELEASE170","RELEASE171","RELEASE172","RELEASE173","PITGATE32","DEVSESS32","DEVSESS33","DEVSESS34","STATUS150","STATUS151","STATUS152","STATUS154","STATUS155","STATUS156","STATUS157","STATUS158","STOCKSESS35","PHOTOREC30","PHOTOREC31","PHOTOREC32","PHONEREADY33","PHONEREADY34","STOCKREADY36","STOCKREADY35","STOCKREADY37","STOCKSESS33","PHOTO-CURRENT","SPEC-CURRENT","RUNBOOK-CURRENT")),f"live guide {gn} stable-zero counts 0")
            print(f"info live guide {gn} lines={len(gt.splitlines())} size585={gt.count('5853721210')} meta={gt.count('_meta_OS13')} APYES={gt.count('AP-PRESENT: YES')} stale={gt.count('stock AP is absent')}")
    tg_txt=(ROOT/"TEST-GUIDE.md").read_text(errors="replace") if (ROOT/"TEST-GUIDE.md").exists() else ""
    chk(len(tg_txt.splitlines())==661 and tg_txt.count("stock AP is absent")==1 and tg_txt.count("AP-PRESENT: YES")==0 and tg_txt.count("5853721210")==0 and tg_txt.count("_meta_OS13")==0,"live TEST-GUIDE 661 stale 1 APYES/size/meta 0")
    bp=ROOT/"BISECT-PROTOCOL.md"
    if bp.exists():
        bt=bp.read_text(errors="replace"); bl=bt.splitlines()
        chk(len(bl)==543 and bt.count("stock AP is absent")==0 and bt.count("AP-PRESENT: YES")==1 and bt.count("5853721210")==1 and bt.count("_meta_OS13")==1,"live BISECT 543 GUIDE45 AP fold")
    rp=ROOT/"RELEASE173-AUDIT.md"
    if rp.exists():
        t=rp.read_text(errors="replace"); chk("PASS: 0 BLOCKED: 7" in t and "READINESS-CHAIN: PRESENT-L1-L5" in t and "CHANGED: 0" in t and "UNCHANGED: 7" in t,f"live RELEASE173 PASS0 BLOCKED7 PRESENT-L1-L5 tokens")
        chk("BOOT-SIZE-NOT-FOUND" in t and "389 B" in t,f"live RELEASE173 PIT 389B rc2 token")
    else: chk(False,"live RELEASE173 exists")
    pr34=ROOT/"PHONEREADY34-AUDIT.md"
    if pr34.exists():
        t=pr34.read_text(errors="replace"); chk("RUNBOOK-CURRENT" in t and "eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef" in t and "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe" in t,f"live PHONEREADY34 RUNBOOK-CURRENT token")
    else: chk(False,"live PHONEREADY34 exists")
    ss35=ROOT/"STOCKSESS35-AUDIT.md"
    if ss35.exists():
        t=ss35.read_text(errors="replace"); chk("SPEC-CURRENT" in t and "STALE: 0" in t and "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0" in t and "42 lines" in t and "36925ba" in t,f"live STOCKSESS35 SPEC-CURRENT token")
    else: chk(False,"live STOCKSESS35 exists")
    sr37=ROOT/"STOCKREADY37-AUDIT.md"
    if sr37.exists():
        t=sr37.read_text(errors="replace"); chk("RUNBOOK-CURRENT" in t and "STALE: 0" in t and "4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0" in t and "42 lines" in t,f"live STOCKREADY37 RUNBOOK-CURRENT token")
    else: chk(False,"live STOCKREADY37 exists")
    pg32=ROOT/"PITGATE32-AUDIT.md"
    if pg32.exists():
        t=pg32.read_text(errors="replace"); chk("Flash STOP unchanged" in t and "389B" in t and "BOOT-SIZE-NOT-FOUND" in t,f"live PITGATE32 Flash STOP unchanged 389B rc2 token")
    else: chk(False,"live PITGATE32 exists")
    _s158=ROOT/"STATUS158-AUDIT.md"; print(f"info live STATUS158-AUDIT.md present={_s158.exists()} size={_s158.stat().st_size if _s158.exists() else 'ABSENT'} lines={len(_s158.read_text(errors='replace').splitlines()) if _s158.exists() else 'ABSENT'} (sibling snapshot-or-absent, printed only, never asserted live)")
    print(f"info live HEAD {(subprocess.run(['git','-C',str(ROOT),'rev-parse','HEAD'],capture_output=True,text=True).stdout.strip())} (volatile, printed not asserted)")
    pit=ROOT/"tmp"/"phase-flash-pit.txt"; chk(pit.exists() and pit.stat().st_size==389,f"live PIT dump stat 389B junk ({pit.stat().st_size if pit.exists() else 'ABSENT'})")
    if pit.exists():
        chk(pit.read_text(errors="replace").count("Entry #")==0,"live PIT 0 Entry # blocks")
        chk(pit.stat().st_mtime_ns==1797012606081462440,f"live PIT mtime_ns match ({pit.stat().st_mtime_ns})")
    try:
        r=subprocess.run([sys.executable,str(ROOT/"scripts"/"pit-parse.py"),str(pit)],capture_output=True,text=True,timeout=20)
        chk(r.returncode==2 and r.stdout.strip()=="BOOT-SIZE-NOT-FOUND" and r.stderr.strip()=="BOOT-SIZE-NOT-FOUND",f"live pit-parse rc2 BOOT-SIZE-NOT-FOUND ({r.returncode} {r.stdout.strip()!r})")
    except Exception as e: chk(False,f"live pit-parse ({e})")
    try:
        sha=hashlib.sha256((ROOT/"scripts"/"pit-parse.py").read_bytes()).hexdigest(); chk(sha==PARSER_SHA,f"live parser sha MATCH ({sha})")
    except Exception as e: chk(False,f"live parser sha ({e})")
    for nm,sz in (("Mu-a71-boot-bisect.img",1517568),("Mu-a71-boot-pristine.img",1488896)):
        im=ROOT/"out"/nm; chk(im.exists() and im.stat().st_size==sz,f"live {nm} stat {sz} no hash ({im.stat().st_size if im.exists() else 'ABSENT'})")
    canon=ROOT/"scripts/fd-build-windows11.sh"
    if canon.exists():
        ct=canon.read_text(errors="replace"); chk(ct.lower().count("fd12")==0,"live canonical fd12 count 0"); chk("apply_patch windows-acpi" in ct and "apply_patch dwc3-host" in ct,"live canonical apply_patch windows-acpi..dwc3-host")
    else: chk(False,"live canonical exists")
    patches=list((ROOT/"patches").glob("*.patch")) if (ROOT/"patches").exists() else []
    chk(len(patches)==54 and not [q for q in patches if "fd12" in q.name.lower()],f"live patches 54 none fd12 ({len(patches)})")
    dl=Path.home()/"Downloads"
    try:
        dl_names=os.listdir(dl) if dl.exists() else []; chk(len([n for n in dl_names if n.startswith(("CP_","CSC_","HOME_CSC_")) and "A715FXXSBDXB1" in n])==0,"live Downloads CP/CSC DXB1 count 0")
    except OSError as e: chk(False,f"live Downloads listdir ({e})")
    try:
        r=subprocess.run(["git","-C",str(ROOT),"tag","-l","v*"],capture_output=True,text=True,timeout=20)
        chk(r.returncode==0 and r.stdout.strip().splitlines()==["v0.1.0-alpha"],f"live tag list v0.1.0-alpha only ({r.stdout.strip()!r})")
    except Exception as e: chk(False,f"live git tag -l ({e})")
def verify(text):
    fails=[]
    def chk(c,m):
        print(f"{'ok  ' if c else 'FAIL'}  {m}")
        if not c: fails.append(m)
    def count_token(n): return re.findall(rf"^{re.escape(n)}: (\d+)$",text,flags=re.M)
    rows=re.findall(r"^\| (G\d) \|.*\| (UNCHANGED|CHANGED) \|.*\| ([A-Z][A-Z-]+) \|$",text,flags=re.M)
    ids=[r[0] for r in rows]; chk(ids==[f"G{i}" for i in range(1,8)],f"gate rows sequential {ids}")
    verdicts={g:v for g,_,v in rows}; chk(verdicts==EXPECTED,f"per-gate verdicts {verdicts} == {EXPECTED}")
    deltas={g:d for g,d,_ in rows}; chk(all(d=="UNCHANGED" for d in deltas.values()),f"per-gate deltas all UNCHANGED {deltas}")
    derived={"CLOSED-EVIDENCE-PRESENT":"CLOSED-EVIDENCE-PRESENT","STILL-BLOCKED":"STILL-BLOCKED","EVIDENCE-FORM-UNPRODUCIBLE-HERE":"EVIDENCE-FORM-UNPRODUCIBLE-HERE","DEVICE-SNAPSHOT-BLOCKED":"BLOCKED-SNAPSHOT"}
    for name,verd in derived.items():
        n=sum(1 for v in verdicts.values() if v==verd); found=count_token(name); chk(bool(found) and all(x==str(n) for x in found),f"summary token {name}: derived {n} == {found}")
    chk(count_token("GATE-CRITERIA")==["7"],"GATE-CRITERIA: 7"); chk(count_token("HOST-GATES-CHECKED")==["5"],"HOST-GATES-CHECKED: 5")
    nc=sum(1 for d in deltas.values() if d=="CHANGED"); nu=sum(1 for d in deltas.values() if d=="UNCHANGED")
    chk(count_token("CHANGED")==["0"] and nc==0,f"CHANGED derived {nc} == {count_token('CHANGED')}")
    chk(count_token("UNCHANGED")==[str(nu)],f"UNCHANGED derived {nu} == {count_token('UNCHANGED')}")
    chk(count_token("BLOCKER-REFINED")==["0"],"BLOCKER-REFINED: 0 token"); chk(count_token("CHAIN-STATE-CHANGED")==["0"],"CHAIN-STATE-CHANGED: 0 token")
    sm=re.findall(r"PASS: (\d+) BLOCKED: (\d+)",text); chk(bool(sm) and all(p=="0" and b=="7" for p,b in sm),f"all PASS: 0 BLOCKED: 7 ({sm})")
    for tok in TOKENS: chk(tok in text,f"token {tok[:70]!r} present")
    live_checks(chk); return fails
def main():
    if not AUDIT.exists(): print("RESULT BLOCKED (audit missing)"); return 2
    text=AUDIT.read_text()
    if "--seed" in sys.argv:
        before=AUDIT.read_bytes(); seeded=text.replace("PRESENT-L1-L5","PRESENT-L1-L4"); flipped=seeded!=text
        TMP.mkdir(parents=True,exist_ok=True); seed=TMP/"seed-RELEASE174-AUDIT.md"; seed.write_text(seeded)
        print(f"seed: flipped PRESENT-L1-L5 token in {seed}")
        try:
            fails=verify(seeded) if flipped else ["seed flip PRESENT-L1-L5 -> PRESENT-L1-L4 did not apply"]
            if AUDIT.read_bytes()!=before: fails.append("production audit changed during seed")
            if fails: print(f"RESULT FAIL (seed expected): {len(fails)} checks failed"); return 1
            print("RESULT PASS (seed UNEXPECTED)"); return 0
        finally:
            shutil.rmtree(TMP,ignore_errors=True)
    fails=verify(text); print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed"); return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
