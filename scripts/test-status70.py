#!/usr/bin/env python3
"""STATUS70 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS70-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status70")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
DOWNLOADS="/home/signalss/Downloads"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
SOURCES=[
 ("STATUS69-AUDIT.md","8403820544"),("STATUS69-AUDIT.md","CHANGED: 1"),("STATUS69-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS69-AUDIT.md","cfdbd53255a7923924e467483b7e52ccb9d1950f"),("STATUS69-AUDIT.md","CLAIMS: 13"),
 ("STATUS68-AUDIT.md","8410886144"),("STATUS68-AUDIT.md","CHANGED: 2"),("STATUS68-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS68-AUDIT.md","cfdbd53255a7923924e467483b7e52ccb9d1950f"),("STATUS68-AUDIT.md","CLAIMS: 13"),
 ("RELEASE61-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE61-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE61-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE61-AUDIT.md","SPEC-CURRENT"),("RELEASE61-AUDIT.md","OUTCOME-CURRENT"),
 ("RELEASE60-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE60-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE60-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE59-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE59-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE59-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE58-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE58-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE58-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE57-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE57-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE57-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE56-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE56-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE56-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE55-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE55-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE55-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE54-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE54-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE54-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELRC1-AUDIT.md","RELEASE49-CURRENT"),
 ("STATUSRC1-AUDIT.md","STATUS63-CURRENT"),
 ("PUSH161-AUDIT.md","d8f87e528cec20dd158bd5cbac672e2c0bd57567"),("PUSH161-AUDIT.md","cfdbd53255a7923924e467483b7e52ccb9d1950f"),("PUSH161-AUDIT.md","work: push160 record, status68, release60, health88, assets74, tmpimage62"),
 ("PUSH160-AUDIT.md","cfdbd53255a7923924e467483b7e52ccb9d1950f"),("PUSH160-AUDIT.md","88539c51d96bc075d0d8d3593b4fab2a32d5b63c"),
 ("PUSH159-AUDIT.md","88539c51d96bc075d0d8d3593b4fab2a32d5b63c"),("PUSH159-AUDIT.md","work: push158 record, status66, release58, health86, assets72, tmpimage60"),
 ("PUSH158-AUDIT.md","8c766bfb89689084da9d1e55b34c3a530088ac76"),("PUSH158-AUDIT.md","work: push157 record, status65, release57, health85, assets71, tmpimage59"),
 ("PUSH157-AUDIT.md","ac4bf5bff93ac13dc7669b9856747d065c78863f"),("PUSH157-AUDIT.md","work: push156 record, status65, release57, health84, assets70, tmpimage58"),
 ("PITGATE8-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE8-AUDIT.md","size=389"),("PITGATE8-AUDIT.md","cfdbd53255a7923924e467483b7e52ccb9d1950f"),("PITGATE8-AUDIT.md","measured-dump-governs"),
 ("PITGATE7-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("OUTCOMERC5-AUDIT.md","OUTCOME-CURRENT"),("OUTCOMERC5-AUDIT.md","DECISION-ROWS: 27"),
 ("OUTCOMERC4-AUDIT.md","OUTCOME-CURRENT"),("OUTCOMERC4-AUDIT.md","DECISION-ROWS: 27"),
 ("OUTCOMERC3-AUDIT.md","OUTCOME-CURRENT"),
 ("acpi/HANGSYNTH60-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH60-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH60-AUDIT.md","1366644356"),
 ("acpi/HANGSYNTH59-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH59-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH58-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH58-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH57-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH57-AUDIT.md","DELTA-ROWS: 2"),
 ("acpi/HANGSYNTH56-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH56-AUDIT.md","DELTA-ROWS: 3"),
 ("PHONEREADY10-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY10-AUDIT.md","d8f87e528cec20dd158bd5cbac672e2c0bd57567"),("PHONEREADY10-AUDIT.md","SUPPLY-SOURCE-FOUND"),
 ("PHONEREADY9-AUDIT.md","RUNBOOK-CURRENT"),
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
 "d8f87e52","d8f87e5","d8f87e528cec20dd158bd5cbac672e2c0bd57567","cfdbd532","cfdbd53","cfdbd53255a7923924e467483b7e52ccb9d1950f","88539c51","88539c5","88539c51d96bc075d0d8d3593b4fab2a32d5b63c","8c766bfb","8c766bf","8c766bfb89689084da9d1e55b34c3a530088ac76","ac4bf5bf","ac4bf5b","ac4bf5bff93ac13dc7669b9856747d065c78863f","45e85b69","45e85b69841dcbdc028d101bf7cfe6bd4cc573d9",
 "work: push160 record, status68, release60, health88, assets74, tmpimage62","work: push159 record, status67, release59, health87, assets73, tmpimage61","work: push158 record, status66, release58, health86, assets72, tmpimage60","work: push157 record, status65, release57, health85, assets71, tmpimage59","work: push156 record, status65, release57, health84, assets70, tmpimage58","work: push155 record, status64, release56, shafix57 race, assets69, tmpimage57","12 files changed, 2770 insertions(+)","12 files changed, 2746 insertions(+)","12 files changed, 2859 insertions(+)","12 files changed, 2783 insertions(+)","8 files changed, 1596 insertions(+)",
 "RELEASE61-AUDIT.md` PRESENT","acpi/HANGSYNTH60-AUDIT.md` PRESENT","PHONEREADY10-AUDIT.md` PRESENT","OUTCOMERC5-AUDIT.md` PRESENT","PUSH162-AUDIT.md` ABSENT","PUSH161-AUDIT.md` PRESENT","RELEASE60-AUDIT.md` PRESENT committed","acpi/HANGSYNTH59-AUDIT.md` PRESENT","OUTCOMERC4-AUDIT.md` PRESENT","PITGATE8-AUDIT.md` PRESENT","PUSH160-AUDIT.md` PRESENT committed","PUSH159-AUDIT.md` PRESENT committed","RELEASE59-AUDIT.md` PRESENT committed","RELEASE58-AUDIT.md` PRESENT committed","STATUS69-AUDIT.md` PRESENT","STATUS68-AUDIT.md` PRESENT committed","STATUS67-AUDIT.md` PRESENT committed","acpi/HANGSYNTH58-AUDIT.md` PRESENT","PHONEREADY9-AUDIT.md` PRESENT","OUTCOME-CURRENT","RUNBOOK-CURRENT","PASS-L5","DELTA-ROWS: 1","DELTA-ROWS: 2","DELTA-ROWS: 3","BLOCKER-REFINED: 0","STATUS63-CURRENT",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","45e85b69","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = d8f87e528cec20dd158bd5cbac672e2c0bd57567",
 "8396296192","954376192","-7524352","8396357632","954437632","-7462912","-7516160","61440","8403820544","961900544","-7065600","8403873792","961953792","-7012352","8410886144","968966144",
 "8416694272","974774272","8416686080","974766080",
 "8425762816","983842816","8425754624","983834624",
 "8433233920","991313920","8432971776","991051776",
 "8449015808","1007095808",
 "8462823424","1020903424","8466264064","1024344064","8466927616","1025007616","-17494016","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","15.87","15.88","17.38","15:52","17:22","57139","57153","62554","15.91","15.92","17.42","15:54","15:55","17:25","57286","57300","62701",
 "2026-12-12T04:34:17.063374+02:00","2026-12-12T04:34:18.124829+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CP/CSC user-supply-needed","no photo received/transcribed","size=389",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d",
 "fa86d39c785abf02293d6da82d15eecd95e31752","5a02621b47de3a5d7acf390f70d7da52c8a1b13d","31704079b2ea05981e6546e384db6b73dd27fe98","755bec9cb0f936dbfecdeb8314f2954a19408b25","63e06a0354178d9f3036e4db7bbdc2f89cfeba5e","d1db69f98c23bec46e27c42cd8673c3bc69e4f8e","443d196d12c0b306c27ef45bea28a8d470706111","4684f7fe406d16cf93ede5a4ab56defebf5dc992","59d279368c8b086db9a6e0a17b9d82e2c62b4e1d",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS69-AUDIT.md","RELEASE61-AUDIT.md","RELEASE60-AUDIT.md","acpi/HANGSYNTH60-AUDIT.md","acpi/HANGSYNTH59-AUDIT.md","PHONEREADY10-AUDIT.md","OUTCOMERC5-AUDIT.md","PUSH162-AUDIT.md","PUSH161-AUDIT.md","PUSH160-AUDIT.md","PITGATE8-AUDIT.md"]}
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
