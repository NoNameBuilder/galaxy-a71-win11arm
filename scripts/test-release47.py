#!/usr/bin/env python3
"""test-release47.py — stdlib harness for RELEASE47-AUDIT.md (gate delta since RELEASE46).
Asserts summary counts derived from G1-G7 table, tokens PRESENT-L1-L5 + SPEC-CURRENT + BOOT-SIZE-NOT-FOUND,
STOCKSESS6/PITGATE5/STATUS55 snapshot-or-absent, RELEASE46 carried tokens, measured-dump-governs,
chain L1-L5, live rechecks (feeds/GenFw/GenFds/out imgs stat only, PIT stat+parser rc2+sha,
guides, Downloads 0, tags). NO img hashing. --seed flips PRESENT-L1-L5 in tmp copy (FAIL rc1).
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib, os, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "RELEASE47-AUDIT.md"
TMP = ROOT / "tmp" / "phase-release47"
FEEDS = Path("/home/signalss/a71/UniXNU/out/feeds")
PARSER_SHA = "d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572"
PHONE_SHA = "651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"
AP_META = "AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
EXPECTED_VERDICTS = {"G1":"BLOCKED-SNAPSHOT","G2":"STILL-BLOCKED","G3":"EVIDENCE-FORM-UNPRODUCIBLE-HERE","G4":"BLOCKED-SNAPSHOT","G5":"STILL-BLOCKED","G6":"STILL-BLOCKED","G7":"STILL-BLOCKED"}
TOKENS = [
 'GATE-CRITERIA: 7','HOST-GATES-CHECKED: 5','CLOSED-EVIDENCE-PRESENT: 0','STILL-BLOCKED: 4',
 'EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1','DEVICE-SNAPSHOT-BLOCKED: 2','PASS: 0 BLOCKED: 7',
 'CHANGED: 0','UNCHANGED: 7','BLOCKER-REFINED: 0','READINESS-CHAIN: PRESENT-L1-L5','CHAIN-STATE-CHANGED: 0',
 'PRESENT-L1-L5','SPEC-CURRENT','BOOT-SIZE-NOT-FOUND','SUPPLY-SOURCE-FOUND',
 '21f52228c47fe68576884334584304d372cc4968','81c8971ca81dbc9c36ba66bb6abccfe7f995abc1','e3180cbcbdeb660c7423fb1886c77937876f5751','v0.1.0-alpha','v0.2.0-alpha ABSENT','v0.2.0-alpha-absent',
 'a1ac6c99b64872cabd0f8de4dc9bfa31a1553161',
 'readlink=mu_basecore-89034cbb',"['mu_basecore-89034cbb', 'mu_basecore-8f10084c']",
 'cfb93724a06ff86ff5ba971413368a7809ee42a5','lexists=True',
 '853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7','853c87ce',
 '5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15','5b82dc20',
 'descriptor count 89 both methods','`DXE Heap` exact-name count 1','0x9A917000+0x012E9000','1564672 B',
 '10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d',
 '36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa','descriptor count 87 both methods',
 '1564672 r09rev token','3145728 B','BOOT_bytes = parsed_int × F','`APPLICABLE-4096` line 528',
 'BOOT_bytes=67108864','rejected 512B candidate 8388608','67108864','8388608','16384','size-GO ≠','spec ≠ dump','spec ≠ evidence',
 '`RELEASE46-AUDIT.md` | PRESENT 36815 B 332 lines','evidence words only','gates preserved','measured-dump-governs',
 'PRESENT (landed, 48 lines)','Stage 3 late flash candidate, device-gated; pit gate still required',
 'counted once at G5 in RELEASE35',
 '`PITGATE3-AUDIT.md` carried','Flash STOP all','STOP all',
 '`STOCKSESS6-AUDIT.md` sibling | PRESENT complete at inventory snapshot','10118 B 108 lines','`scripts/test-stocksess6.py` PRESENT 8607 B at snapshot','`logs/phase-stocksess6-*` count 4 at snapshot','`tmp/phase-stocksess6` absent at snapshot','`STALE: 0`',
 '`PITGATE5-AUDIT.md` sibling | PRESENT at inventory snapshot','7862 B 167 lines','`scripts/test-pitgate5.py` PRESENT 7595 B at snapshot','`logs/phase-pitgate5-*` count 1 at snapshot','`tmp/phase-pitgate5` PRESENT with `parser-stderr.txt` at snapshot',
 '`STATUS55-AUDIT.md` sibling | PRESENT at inventory snapshot','46622 B 598 lines','`scripts/test-status55.py` PRESENT 12993 B at snapshot','`logs/phase-status55-*` count 5 at snapshot','`tmp/phase-status55` absent at snapshot','`CLAIMS: 13`','was ABSENT at RELEASE46 snapshot',
 '42 lines','STOCKSESS6/PITGATE5/STATUS55 = evidence words only at G3',
 'tmp/phase-release47/','test-release47','389 B junk','0 BOOT entries','mtime_ns=1797012606081462440',
 'BISECT AP fold `:62,67-69,74-75`','543 lines kept, BOOT gate untouched','passes=53','counted once at G5 in RELEASE33',
 'BISECT-PROTOCOL.md:62,67-69,74-75','651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe','4724 B','`LIVE-GUARD → FIXED`','passes=100',
 '`CP_A715FXXSBDXB1_CP26043001`','`CP-PRESENT: NO`','`CSC-PRESENT: NO`','slot readiness 2/4','counted once at G5 in RELEASE31',
 'G2-NOT-LANDED','PIT-BOOT-OVERSIZE','with G2 landed','335784',
 'CHAIN-L1-FEED-NAME=PRESENT-SYMLINK','CHAIN-L2-GENFW-BINARY=PRESENT','CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK',
 'CHAIN-L4-R09-RETRY=PRESENT-BUILD','CHAIN-L5-FD12=PRESENT-PASS',
 'PRESENT-SYMLINK','PRESENT-VIA-SYMLINK','PRESENT-BUILD','PRESENT-PASS',
 'Photo file + full transcription report (all visible lines, last line first); class letter recorded',
 'No photo received/transcribed, outcome class unrecorded','present + canonical script step line (grep token)',
 'script diff showing the step in the canonical file, not a tmp copy','apply_patch windows-acpi','apply_patch dwc3-host',
 'No hang-fix patch landed in canonical script','Build log + `sha256sum` of FD','3145728 B class','out/Mu-a71-boot*.img',
 'historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+','`with G2 landed` unmet','embedded-only',
 'Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded',
 'No DxeCore-pass photo with MemoryBaseAddress= line','Edited docs in tree + their harnesses pass (tokens for new sha/order present)',
 'TEST-GUIDE.md:522-526','stock AP is absent','Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern)',
 '117/187 pass, 70 fail, 198 glob','delta note naming any baseline-vs-new difference','803.2s',
 'Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead',
 '5853721210','e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00','STOCKAP-AUDIT.md',
 'Downloads CP/CSC DXB1 count 0','DL_CP_CSC_DXB1_COUNT=0','_meta_OS13','AP-PRESENT: YES','`It is not present locally yet`',
 'STOCKSESS6 `SPEC-CURRENT`','PITGATE5 STOP',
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
    binp=exp/"BaseTools/Source/C/bin"
    try: bin_names=sorted(os.listdir(binp)) if binp.is_dir() else None
    except OSError as e: bin_names=f"ERR {e}"
    print(f"info live L2 bin listdir via expected: {bin_names!r}")
    gf=binp/"GenFw"; ok=os.path.lexists(gf) and gf.exists() and gf.stat().st_size==335784
    chk(ok,"live L2 GenFw bin PRESENT 335784B via expected")
    if ok: chk(bool(gf.stat().st_mode & 0o111),"live L2 GenFw exec bit set")
    wrap=exp/"BaseTools/BinWrappers/PosixLike/GenFw"; chk(wrap.exists() and wrap.stat().st_size==43,"live L2 wrapper PRESENT 43B via expected")
    for fn,sz in [("FfsInfStatement.py",56034),("Section.py",6664)]:
        p=exp/f"BaseTools/Source/Python/GenFds/{fn}"; chk(p.exists() and p.stat().st_size==sz,f"live L3 {fn} PRESENT-VIA-SYMLINK {sz}B via expected")
    out_names=os.listdir(ROOT/"out") if (ROOT/"out").exists() else []
    r09=ROOT/"out"/"Mu-a71-boot-r09rev.img"; chk(os.path.lexists(r09) and "Mu-a71-boot-r09rev.img" in out_names,"live L4 r09rev PRESENT-BUILD in out/ listdir")
    if r09.exists(): chk(r09.stat().st_size==1564672,f"live L4 r09rev stat size 1564672 ({r09.stat().st_size})")
    fd12=ROOT/"out"/"Mu-a71-boot12-fd12.img"; chk(fd12.exists() and fd12.stat().st_size==1564672,f"live L5 boot12-fd12 PRESENT-PASS stat 1564672 no hash ({fd12.stat().st_size if fd12.exists() else 'ABSENT'})")
    for nm in ("STOCKSESS6-AUDIT.md","PITGATE5-AUDIT.md","STATUS55-AUDIT.md","PHONEREADY6-AUDIT.md","STATUS54-AUDIT.md"):
        print(f"info live {nm} present={(ROOT/nm).exists()} (snapshot-or-absent, printed only)")
    tg=ROOT/"TEST-GUIDE.md"
    if tg.exists():
        tgl=tg.read_text(errors="replace").splitlines()
        chk(len(tgl)>=530 and tgl[521].startswith("BOOT_bytes = parsed_int × F"),"live TEST-GUIDE:522 gate-table token")
        chk(len(tgl)>=528 and "APPLICABLE-4096" in tgl[527],"live TEST-GUIDE:528 APPLICABLE-4096 token")
        chk(len(tgl)>=529 and "BOOT_bytes=67108864" in tgl[528] and "8388608" in tgl[528],"live TEST-GUIDE:529 BOOT_bytes=67108864 token")
        chk(len(tgl)>=530 and "Flash gate STOP pending same-session device print-pit" in tgl[529],"live TEST-GUIDE:530 flash-STOP token")
    sr=ROOT/"STOCK-READY.md"
    if sr.exists():
        srl=sr.read_text(errors="replace").splitlines(); chk(len(srl)==42,f"live STOCK-READY 42 lines ({len(srl)})")
        chk(len(srl)>=40 and "CP-PRESENT: NO" in srl[39] and "CSC-PRESENT: NO" in srl[39] and "slot readiness 2/4" in srl[39],"live STOCK-READY L40 tokens")
    else: chk(False,"live STOCK-READY exists")
    pr=ROOT/"PHONE-READY.md"
    if pr.exists():
        prt=pr.read_text(errors="replace")
        chk(len(prt.splitlines())==52,f"live PHONE-READY 52 lines ({len(prt.splitlines())})")
        chk(prt.count("67108864")==0,"live PHONE-READY 67108864 count 0")
        chk(prt.count("SUPPLY-SOURCE-FOUND")>=1 and AP_META in prt and "AP-PRESENT: YES" in prt and "5853721210" in prt,"live PHONE-READY GUIDE44 S1/S2 tokens")
        chk("CP-PRESENT: NO" in prt and "slot readiness 2/4" in prt and "It is not present locally yet" not in prt,"live PHONE-READY CP/slot tokens, stale absent")
        try: chk(hashlib.sha256(pr.read_bytes()).hexdigest()==PHONE_SHA,"live PHONE-READY sha256 651c755c (PHONEREADY6 re-validation)")
        except OSError as e: chk(False,f"live PHONE-READY sha ({e})")
    else: chk(False,"live PHONE-READY exists")
    for gn in ("TEST-GUIDE.md","BISECT-PROTOCOL.md"):
        gp=ROOT/gn
        if gp.exists():
            gt=gp.read_text(errors="replace")
            chk(gt.count("WEBSTOCK1")==0 and gt.count("SLOT-ORDER-PROVEN")==0 and gt.count("STOCKAP-AUDIT.md")==0 and gt.count("e965bdc6")==0 and gt.count("DEVSESS1")==0 and gt.count("DEVSESS2")==0 and gt.count("DEVSESS3")==0 and gt.count("DEVSESS4")==0 and gt.count("DEVSESS5")==0 and gt.count("DEVSESS6")==0 and gt.count("STATUS53")==0 and gt.count("PHONEREADY6")==0 and gt.count("STOCKREADY5")==0 and gt.count("STATUS54")==0 and gt.count("RELEASE46")==0 and gt.count("RELEASE45")==0 and gt.count("STOCKSESS6")==0 and gt.count("STATUS55")==0 and gt.count("PITGATE5")==0 and gt.count("STOCKSESS1")==0 and gt.count("STOCKSESS2")==0 and gt.count("STOCKZIP1")==0 and gt.count("CP-PRESENT: NO")==0 and gt.count("slot readiness 2/4")==0 and gt.count("SUPPLY-SOURCE-FOUND")==0 and gt.count("WEBSTOCK2")==0 and gt.count("CP_A715FXXSBDXB1_CP26043001")==0,f"live guide {gn} stable-zero counts 0")
            print(f"info live guide {gn} lines={len(gt.splitlines())} size585={gt.count('5853721210')} meta={gt.count('_meta_OS13')} APYES={gt.count('AP-PRESENT: YES')} stale={gt.count('stock AP is absent')}")
    tg_txt=(ROOT/"TEST-GUIDE.md").read_text(errors="replace") if (ROOT/"TEST-GUIDE.md").exists() else ""
    chk(len(tg_txt.splitlines())==661 and tg_txt.count("stock AP is absent")==1 and tg_txt.count("AP-PRESENT: YES")==0 and tg_txt.count("5853721210")==0 and tg_txt.count("_meta_OS13")==0,"live TEST-GUIDE 661 stale 1 APYES/size/meta 0")
    bp=ROOT/"BISECT-PROTOCOL.md"
    if bp.exists():
        bt=bp.read_text(errors="replace"); bl=bt.splitlines()
        chk(len(bl)==543 and bt.count("stock AP is absent")==0 and bt.count("AP-PRESENT: YES")==1 and bt.count("5853721210")==1 and bt.count("_meta_OS13")==1,"live BISECT 543 GUIDE45 AP fold")
        chk("Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash." in bl[62],"live BISECT :63 gate intact")
    oc=ROOT/"OUTCOME-AUDIT.md"
    if oc.exists():
        ot=oc.read_text(errors="replace"); chk("PRESENT (landed, 48 lines)" in ot and "37 lines" not in ot and "Stage 3 late flash candidate, device-gated; pit gate still required" in ot and ot.count("67108864")==0 and "DECISION-ROWS: 27" in ot,"live OUTCOME GUIDE46 fold")
    photo=ROOT/"PHOTO-INTAKE.md"
    if photo.exists():
        pt=photo.read_text(errors="replace"); chk(len(pt.splitlines())==48 and pt.count("boot12-fd12")==0,"live PHOTO 48 lines boot12-fd12 absent")
    s5=ROOT/"STOCKSESS5-AUDIT.md"
    if s5.exists():
        s5t=s5.read_text(errors="replace"); chk("SPEC-CURRENT" in s5t and "STALE: 0" in s5t and "81c8971" in s5t and "No STALE token found" in s5t,"live STOCKSESS5 SPEC-CURRENT STALE:0 @81c8971 tokens")
    else: chk(False,"live STOCKSESS5 exists")
    r45=ROOT/"RELEASE46-AUDIT.md"
    if r45.exists():
        r45t=r45.read_text(errors="replace"); chk("PASS: 0 BLOCKED: 7" in r45t and "READINESS-CHAIN: PRESENT-L1-L5" in r45t,"live RELEASE46 PASS0 BLOCKED7 PRESENT-L1-L5 tokens")
    else: chk(False,"live RELEASE46 exists")
    ss6=ROOT/"STOCKSESS6-AUDIT.md"
    if ss6.exists():
        chk("SPEC-CURRENT" in ss6.read_text(errors="replace"),"live STOCKSESS6 SPEC-CURRENT token (printed sibling, token recheck)")
    pr6=ROOT/"PHONEREADY6-AUDIT.md"
    if pr6.exists():
        chk("RUNBOOK-CURRENT" in pr6.read_text(errors="replace"),"live PHONEREADY6 RUNBOOK-CURRENT token (printed sibling, token recheck)")
    sr5=ROOT/"STOCKREADY5-AUDIT.md"
    if sr5.exists():
        chk("RUNBOOK-CURRENT" in sr5.read_text(errors="replace"),"live STOCKREADY5 RUNBOOK-CURRENT token (printed sibling, token recheck)")
    print(f"info live HEAD {(subprocess.run(['git','-C',str(ROOT),'rev-parse','HEAD'],capture_output=True,text=True).stdout.strip())} (volatile, printed not asserted)")
    pit=ROOT/"tmp"/"phase-flash-pit.txt"; chk(pit.exists() and pit.stat().st_size==389,f"live PIT dump stat 389B junk ({pit.stat().st_size if pit.exists() else 'ABSENT'})")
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
    chk(len(patches)==54 and not [p for p in patches if "fd12" in p.name.lower()],f"live patches 54 none fd12 ({len(patches)})")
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
    verdicts={g:v for g,_,v in rows}; chk(verdicts==EXPECTED_VERDICTS,f"per-gate verdicts {verdicts} == {EXPECTED_VERDICTS}")
    deltas={g:d for g,d,_ in rows}; chk(all(d=="UNCHANGED" for d in deltas.values()),f"per-gate deltas all UNCHANGED {deltas}")
    derived={"CLOSED-EVIDENCE-PRESENT":"CLOSED-EVIDENCE-PRESENT","STILL-BLOCKED":"STILL-BLOCKED","EVIDENCE-FORM-UNPRODUCIBLE-HERE":"EVIDENCE-FORM-UNPRODUCIBLE-HERE","DEVICE-SNAPSHOT-BLOCKED":"BLOCKED-SNAPSHOT"}
    for name,verd in derived.items():
        n=sum(1 for v in verdicts.values() if v==verd); found=count_token(name); chk(bool(found) and all(x==str(n) for x in found),f"summary token {name}: derived {n} == {found}")
    chk(count_token("GATE-CRITERIA")==["7"],"GATE-CRITERIA: 7"); chk(count_token("HOST-GATES-CHECKED")==["5"],"HOST-GATES-CHECKED: 5")
    nc=sum(1 for d in deltas.values() if d=="CHANGED"); nu=sum(1 for d in deltas.values() if d=="UNCHANGED")
    chk(count_token("CHANGED")==[str(nc)],f"CHANGED derived {nc} == {count_token('CHANGED')}")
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
        TMP.mkdir(parents=True,exist_ok=True); seed=TMP/"seed-RELEASE47-AUDIT.md"; seed.write_text(seeded)
        print(f"seed: flipped PRESENT-L1-L5 token in {seed}")
        try:
            fails=verify(seed.read_text()) if flipped else ["seed flip PRESENT-L1-L5 -> PRESENT-L1-L4 did not apply"]
            if AUDIT.read_bytes()!=before: fails.append("production audit changed during seed")
            if fails: print(f"RESULT FAIL (seed expected): {len(fails)} checks failed"); return 1
            print("RESULT PASS (seed UNEXPECTED)"); return 0
        finally:
            seed.unlink(missing_ok=True)
    fails=verify(text); print("RESULT PASS" if not fails else f"RESULT FAIL: {len(fails)} checks failed"); return 1 if fails else 0
if __name__=="__main__": sys.exit(main())
