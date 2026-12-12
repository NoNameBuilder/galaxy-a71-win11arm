#!/usr/bin/env python3
"""STATUS64 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS64-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status64")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
DOWNLOADS="/home/signalss/Downloads"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
SOURCES=[
 ("STATUS63-AUDIT.md","8462823424"),("STATUS63-AUDIT.md","CHANGED: 2"),("STATUS63-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS63-AUDIT.md","c0e2c639188cbcc371b5e4228f37469c50739356"),("STATUS63-AUDIT.md","CLAIMS: 13"),
 ("RELEASE54-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE54-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE54-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE53-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE53-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE53-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE52-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE52-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE52-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE51-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE51-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE51-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE50-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE50-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE50-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELRC1-AUDIT.md","RELEASE49-CURRENT"),
 ("PUSH153-AUDIT.md","c0e2c639188cbcc371b5e4228f37469c50739356"),("PUSH153-AUDIT.md","work: push152 record, status62, release53, health81, assets66, tmpimage54"),
 ("PUSH152-AUDIT.md","e03038d972bb46fe2891ed22a5241445754d254d"),("PUSH152-AUDIT.md","ccc4109dce5d96328411ab428ec9b1c6d59e8169"),("PUSH152-AUDIT.md","work: push151 record, status61, release52, health80, assets65, tmpimage53"),
 ("PUSH151-AUDIT.md","ccc4109dce5d96328411ab428ec9b1c6d59e8169"),("PUSH151-AUDIT.md","3188f0d043262e27b0ffe9d49d43cc076e34fbf2"),("PUSH151-AUDIT.md","work: push150 record, status60, release51, health79, assets64, tmpimage52"),
 ("OUTCOMERC3-AUDIT.md","OUTCOME-CURRENT"),
 ("acpi/HANGSYNTH54-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH54-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH53-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH53-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH52-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH52-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH51-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH51-AUDIT.md","DELTA-ROWS: 2"),
 ("acpi/HANGSYNTH50-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH50-AUDIT.md","DELTA-ROWS: 1"),
 ("PHONEREADY8-AUDIT.md","RUNBOOK-CURRENT"),
 ("PHONEREADY7-AUDIT.md","PHONE-READY.md re-validated"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","SUPPLY-SOURCE-FOUND"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("PHONE-READY.md","_meta_OS13"),
 ("BISECT-PROTOCOL.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md",AP_META),("BISECT-PROTOCOL.md",GATE_LINE),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("FD12BUILD-AUDIT.md","853c87ce"),
 ("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","PRESENT (landed, 48 lines)"),("OUTCOME-AUDIT.md","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"),
]
AUDIT_TOKENS=[
 "5efe6ea3","5efe6ea","5efe6ea39e8687e0f57edc74187e46877770c1e6","c0e2c639","c0e2c63","c0e2c639188cbcc371b5e4228f37469c50739356","e03038d9","e03038d","e03038d972bb46fe2891ed22a5241445754d254d","ccc4109d","ccc4109","ccc4109dce5d96328411ab428ec9b1c6d59e8169","3188f0d0","3188f0d","3188f0d043262e27b0ffe9d49d43cc076e34fbf2",
 "work: push153 record, status63, release54, health82, assets67, tmpimage55","work: push152 record, status62, release53, health81, assets66, tmpimage54","work: push151 record, status61, release52, health80, assets65, tmpimage53","work: push150 record, status60, release51, health79, assets64, tmpimage52","12 files changed, 2698 insertions(+)","12 files changed, 2658 insertions(+)","12 files changed, 2737 insertions(+)","8 files changed, 1567 insertions(+)",
 "RELEASE54-AUDIT.md` PRESENT committed @HEAD settled","RELEASE55-AUDIT.md` PRESENT-in-flight","acpi/HANGSYNTH54-AUDIT.md` PRESENT","PITGATE7-AUDIT.md` ABSENT-in-flight","PUSH154-AUDIT.md` ABSENT-in-flight","PUSH153-AUDIT.md` PRESENT","RELEASE53-AUDIT.md` PRESENT","acpi/HANGSYNTH53-AUDIT.md` PRESENT","STATUS63-AUDIT.md` PRESENT","RELEASE52-AUDIT.md` PRESENT","OUTCOME-CURRENT","RUNBOOK-CURRENT","PASS-L5","DELTA-ROWS: 1","BLOCKER-REFINED: 0",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = 5efe6ea39e8687e0f57edc74187e46877770c1e6",
 "8449015808","1007095808","-13807616","-13811712","-13701120","-4096","8449011712","1007091712",
 "8462823424","1020903424","8462712832","1020792832",
 "8466264064","1024344064",
 "8466927616","1025007616","8467005440","1025085440","8479096832","1037176832","-17494016","8447025152","1005105152","8496590848","1054670848","8496586752","1054666752","8502562816","1060642816","8506040320","1064120320","8513593344","1071673344","8523255808","1081335808","8533143552","1091223552","8542076928","1100156928","8547127296","1105207296","8959873024","1517953024","8964255744","1522335744","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","16.16","17.66","16:09","17:39","58173","58187","63588",
 "2026-12-12T04:17:03.812472+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CP/CSC user-supply-needed","no photo received/transcribed","size=389",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d",
 "b36053d80730e277205c61f1959033fcb579f5fa","019136142b5eef4df532bb63c3a18cf3cd94ebe9","d72a0e12d874f6686ada30ee3a2732706d8192ce","3334d0a4d90d5b750c851044b66ec0803808d967","bd0afcfc1f7a87c04fa7d93b1e90a2e6431fd1aa","ad620151b432cdb50bf57d4f69c8ae58a7475831","4f3eec7880be071dbb780e8636f1099155b94b7a",
]
def check(path):
    fails=[]
    if not os.path.lexists(path): return [f"audit absent: {path}"]
    text=open(path,encoding="utf-8",errors="replace").read()
    for tok in AUDIT_TOKENS:
        if tok not in text: fails.append(f"audit token missing: {tok!r}")
    return fails
def source_checks():
    fails=[]; seen={}
    for rel,tok in SOURCES:
        p=os.path.join(ROOT,rel)
        if rel not in seen:
            if not os.path.lexists(p): seen[rel]=None
            elif os.path.getsize(p)>MAX: seen[rel]=("oversize",os.path.getsize(p))
            else: seen[rel]=open(p,encoding="utf-8",errors="replace").read()
        c=seen[rel]
        if c is None: fails.append(f"source absent {rel} token {tok!r}")
        elif isinstance(c,tuple): print(f"SOURCE_OVERSIZE_SKIP {rel} size={c[1]} token={tok!r}")
        elif tok not in c: fails.append(f"source token missing {rel}: {tok!r}")
    return fails
def live_checks():
    fails=[]
    try:
        free=shutil.disk_usage(ROOT).free
        names=sorted(os.listdir(FEEDS)) if os.path.isdir(FEEDS) else []
        p8=os.path.join(FEEDS,"mu_basecore-8f10084c"); target=os.readlink(p8) if os.path.islink(p8) else "-"
        gf=os.path.join(p8,"BaseTools/Source/C/bin/GenFw")
        gfs=os.path.join(p8,"BaseTools/Source/Python/GenFds/FfsInfStatement.py"); sec=os.path.join(p8,"BaseTools/Source/Python/GenFds/Section.py")
        r09=os.path.join(OUT,"Mu-a71-boot-r09rev.img"); fd12=os.path.join(OUT,"Mu-a71-boot12-fd12.img")
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS63-AUDIT.md","RELEASE55-AUDIT.md","RELEASE54-AUDIT.md","acpi/HANGSYNTH54-AUDIT.md","PITGATE7-AUDIT.md","PUSH154-AUDIT.md","PUSH153-AUDIT.md","acpi/HANGSYNTH53-AUDIT.md"]}
        pit_size=os.path.getsize(PIT) if os.path.lexists(PIT) else "-"; pit_entries="-"
        if os.path.lexists(PIT) and os.path.getsize(PIT)<=4096: pit_entries=open(PIT,encoding="utf-8",errors="replace").read(4096).count("Entry #")
        print(f"LIVE DF_FREE {free} (snapshot-only, not asserted) FEEDS_COUNT {len(names)} FEEDS {names} 8f_islink={os.path.islink(p8)} readlink={target} "
              f"GenFw_size={os.path.getsize(gf) if os.path.lexists(gf) else '-'} Ffs={os.path.getsize(gfs) if os.path.lexists(gfs) else '-'} Sec={os.path.getsize(sec) if os.path.lexists(sec) else '-'} "
              f"r09rev_size={os.path.getsize(r09) if os.path.lexists(r09) else '-'} boot12fd12_size={os.path.getsize(fd12) if os.path.lexists(fd12) else '-'} "
              f"PIT_GATE lexists={os.path.lexists(PIT)} size={pit_size} entry_count={pit_entries} SIBS_AT_SNAPSHOT_NOW {sibs} (snapshot-only, not asserted)")
        if names!=["mu_basecore-89034cbb","mu_basecore-8f10084c"]: fails.append(f"live feeds mismatch: {names!r}")
        if target!="mu_basecore-89034cbb": fails.append(f"live readlink mismatch: {target!r}")
        if not os.path.lexists(gf) or os.path.getsize(gf)!=335784: fails.append("live GenFw via expected path mismatch")
        for fp,want in [(gfs,56034),(sec,6664)]:
            if not os.path.lexists(fp) or os.path.getsize(fp)!=want: fails.append(f"live GenFds mismatch {fp}")
        for imgp,label in [(r09,"r09rev"),(fd12,"boot12-fd12")]:
            if not os.path.lexists(imgp): fails.append(f"live {label} img absent (listdir/stat)")
            elif os.path.getsize(imgp)!=1564672: fails.append(f"live {label} size mismatch: {os.path.getsize(imgp)}")
        if pit_size!=389 or pit_entries!=0: fails.append(f"live PIT gate expected size=389 entry_count=0 got size={pit_size} entry_count={pit_entries}")
        tg=open(GUIDE,encoding="utf-8",errors="replace").read() if os.path.lexists(GUIDE) else ""
        for tok in ("67108864","APPLICABLE-4096","BOOT_bytes=67108864"):
            if tok not in tg: fails.append(f"live TEST-GUIDE gate token missing: {tok!r}")
        sr=open(os.path.join(ROOT,"STOCK-READY.md"),encoding="utf-8",errors="replace").read() if os.path.lexists(os.path.join(ROOT,"STOCK-READY.md")) else ""
        for tok in ("SLOT-ORDER-PROVEN","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND","WEBSTOCK2"):
            if tok not in sr: fails.append(f"live STOCK-READY CP/CSC token missing: {tok!r}")
        ph=open(PHONE,encoding="utf-8",errors="replace").read() if os.path.lexists(PHONE) else ""
        print(f"PHONE_LIVE lines={len(ph.splitlines())} AP_YES={ph.count('AP-PRESENT: YES')} STALE={ph.count('It is not present locally yet')}")
        if len(ph.splitlines())!=52: fails.append(f"live PHONE-READY expected 52 got {len(ph.splitlines())}")
        for tok in ("SUPPLY-SOURCE-FOUND","WEBSTOCK2","AP-PRESENT: YES","_meta_OS13","5853721210","CP-PRESENT: NO"):
            if tok not in ph: fails.append(f"live PHONE-READY token missing: {tok!r}")
        if "It is not present locally yet" in ph: fails.append("live PHONE-READY stale token present")
        bi=open(BISECT,encoding="utf-8",errors="replace").read() if os.path.lexists(BISECT) else ""
        print(f"BISECT_LIVE lines={len(bi.splitlines())} AP_YES={bi.count('AP-PRESENT: YES')} STALE_ABSENT={bi.count('stock AP is absent')} META={bi.count(AP_META)}")
        if len(bi.splitlines())!=543: fails.append(f"live BISECT expected 543 got {len(bi.splitlines())}")
        for tok in ("AP-PRESENT: YES","stock AP present",AP_META,"5853721210",GATE_LINE):
            if tok not in bi: fails.append(f"live BISECT token missing: {tok!r}")
        for tok in ("stock AP is absent","present locally yet","Until it arrives"):
            if tok in bi: fails.append(f"live BISECT stale token present: {tok!r}")
        oc=open(OUTCOME,encoding="utf-8",errors="replace").read() if os.path.lexists(OUTCOME) else ""
        print(f"OUTCOME_LIVE lines={len(oc.splitlines())} DROWS={oc.count('DECISION-ROWS: 27')} N67108864={oc.count('67108864')}")
        if len(oc.splitlines())!=189: fails.append(f"live OUTCOME expected 189 got {len(oc.splitlines())}")
        for tok in ("PRESENT (landed, 48 lines)","DECISION-ROWS: 27","out/Mu-a71-boot12-fd12.img","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","1564672"):
            if tok not in oc: fails.append(f"live OUTCOME token missing: {tok!r}")
        if oc.count("67108864")!=0: fails.append("live OUTCOME 67108864 expected absent")
        dl=os.listdir(DOWNLOADS) if os.path.isdir(DOWNLOADS) else []
        cpcsc=[n for n in dl if n.startswith(("CP_","CSC_","HOME_CSC_")) and "A715FXXSBDXB1" in n]
        print(f"DL_CP_CSC_DXB1_COUNT={len(cpcsc)}")
        if cpcsc: fails.append(f"live Downloads CP/CSC unexpected: {cpcsc!r}")
    except Exception as e: fails.append(f"live check error: {e}")
    return fails
def main():
    seed="--seed" in sys.argv; target=AUDIT
    if seed:
        os.makedirs(SCRATCH,exist_ok=True); target=os.path.join(SCRATCH,"seed-audit.md")
        text=open(AUDIT,encoding="utf-8").read(); flipped=text.replace("SLOT-ORDER-PROVEN","SLOT-ORDER-UNKNOWN")
        assert flipped!=text; open(target,"w",encoding="utf-8").write(flipped)
        print(f"SEED flipped token SLOT-ORDER-PROVEN->SLOT-ORDER-UNKNOWN in {target}")
    fails=check(target)
    if not seed: fails+=source_checks(); fails+=live_checks()
    for f in fails: print(f"FAIL {f}")
    if seed: shutil.rmtree(SCRATCH,ignore_errors=True)
    if fails: print(f"RESULT FAIL ({len(fails)} fails)"); return 1
    print("RESULT PASS"); return 0
if __name__=="__main__": sys.exit(main())
