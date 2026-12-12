#!/usr/bin/env python3
"""STATUS181 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS181-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status181")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
PHOTO=os.path.join(ROOT,"PHOTO-INTAKE.md")
DOWNLOADS="/home/signalss/Downloads"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
GATE=7441920000
SOURCES=[
 ("STATUS180-AUDIT.md","7380021248"),("STATUS180-AUDIT.md","CLAIMS: 13"),("STATUS180-AUDIT.md","CHANGED: 2"),("STATUS180-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS180-AUDIT.md","303e82028936ecff8c1f0aa0588822cfece1d4ce"),("STATUS180-AUDIT.md","2026-12-12T09:52:49.858624+02:00"),("STATUS180-AUDIT.md","DISK-GATE FAIL"),
 ("RELEASE202-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE202-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE202-AUDIT.md","CHANGED: 0"),("RELEASE202-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE202-AUDIT.md","389"),
 ("RELEASE201-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE201-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE201-AUDIT.md","CHANGED: 0"),("RELEASE201-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("RELEASE200-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE200-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE200-AUDIT.md","CHANGED: 0"),("RELEASE200-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH163-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH163-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH163-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH162-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH162-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH162-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("STOCKSESS42-AUDIT.md","SPEC-CURRENT"),("STOCKSESS42-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("STOCKSESS42-AUDIT.md","CP-PRESENT: NO"),("STOCKSESS42-AUDIT.md","b87a07d649c86db12d5c660d68a6fdccafe02101"),
 ("PUSH276-AUDIT.md","b87a07d649c86db12d5c660d68a6fdccafe02101"),("PUSH276-AUDIT.md","a46b3071d168a57264537c157d3ee805ef354f69"),("PUSH276-AUDIT.md","PUSH276"),
 ("PUSH275-AUDIT.md","303e82028936ecff8c1f0aa0588822cfece1d4ce"),("PUSH275-AUDIT.md","b87a07d649c86db12d5c660d68a6fdccafe02101"),("PUSH275-AUDIT.md","PUSH275"),
 ("PITGATE38-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE38-AUDIT.md","Flash STOP unchanged:"),
 ("PITGATE37-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE37-AUDIT.md","Flash STOP unchanged:"),
 ("PHONEREADY41-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY41-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY41-AUDIT.md","SPEC-CURRENT"),
 ("PHONEREADY40-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY40-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY40-AUDIT.md","SPEC-CURRENT"),
 ("DEVSESS40-AUDIT.md","SPEC-CURRENT"),("DEVSESS40-AUDIT.md","PHOTO-CURRENT"),("DEVSESS40-AUDIT.md","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502"),("DEVSESS40-AUDIT.md","67108864"),
 ("PUSH274-AUDIT.md","303e82028936ecff8c1f0aa0588822cfece1d4ce"),("PUSH274-AUDIT.md","PUSH274"),
 ("PUSH273-AUDIT.md","6fcbe888d16a76a77953317f0918697dbc47a608"),("PUSH273-AUDIT.md","PUSH273"),
 ("PHOTOREC38-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC38-AUDIT.md","SPEC-CURRENT"),
 ("PHOTOREC36-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC36-AUDIT.md","SPEC-CURRENT"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 "a46b3071","a46b307","a46b3071d168a57264537c157d3ee805ef354f69","b87a07d6","b87a07d","b87a07d649c86db12d5c660d68a6fdccafe02101","303e8202","303e820","303e82028936ecff8c1f0aa0588822cfece1d4ce","6fcbe888","6fcbe88","6fcbe888d16a76a77953317f0918697dbc47a608","665422da","665422d","665422da681519d4ce2d3dd39496efdf21e08213","046a34b9","046a34b","046a34b9228f93cce79e75a876f78657bfd7aa2c","cc7d3b72","cc7d3b7","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","45a46e7e","45a46e7","45a46e7e0153881456d57857bda42b5ddef50dfe","264f7b62","264f7b6","264f7b626ea32d810e3d61b95503499060a5b7e9","5f90a4ac","5f90a4a","5f90a4accbfacb0f80ce26c36d89a0763f912228","8aa079a3","8aa079a","8aa079a3f3e44afeeba4351f2322b1c39e68e6ea","feb60d10","feb60d1","feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","f84f38cf","f84f38c","f84f38cf356fcb10d8dc0ec121b129b1e02f12b5","9e99e450","9e99e45","9e99e450a89a692f4df4c74cdd0f9071b978b7bf","c2f0b33f","c2f0b33","c2f0b33ff3276807a9fe69e0d1c612009b6a37a1","0a1a50d0","0a1a50d","0a1a50d0490fe816f3232a587f84af70e4927d56","fc7953ca","fc7953c","fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","45cb0983","45cb098","45cb09838371c3630578f654411dc52fe5c5a62e","15b63f70","15b63f7","15b63f7062dd51c688103bc94a31935d64574298","284f6d29","284f6d2","284f6d29fdc953532a21600ef5806147f109bac4",
 "work: push275 record, status180, release176, health202, assets189, tmpimage177","work: push274 record, status179, release175, health201, assets188, tmpimage176","work: push273 record, status178, release174, health200, assets187, tmpimage175","12 files changed, 2463 insertions(+)","12 files changed, 2541 insertions(+)","12 files changed, 2474 insertions(+)",
 "STATUS180-AUDIT.md` PRESENT settled","RELEASE202-AUDIT.md` PRESENT at snapshot","RELEASE201-AUDIT.md` PRESENT settled","PUSH276-AUDIT.md` PRESENT at snapshot","HANGSYNTH163-AUDIT.md` PRESENT settled","HANGSYNTH162-AUDIT.md` PRESENT settled","STOCKSESS42-AUDIT.md` PRESENT at snapshot","PHONEREADY41-AUDIT.md` PRESENT settled","PHONEREADY40-AUDIT.md` PRESENT settled","PITGATE38-AUDIT.md` PRESENT settled","DEVSESS40-AUDIT.md` PRESENT settled","PUSH275-AUDIT.md` PRESENT in HEAD tree","PUSH274-AUDIT.md` PRESENT in HEAD tree","PUSH273-AUDIT.md` PRESENT in HEAD tree","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","READINESS-CHAIN: PASS-L5","BOOT-SIZE-NOT-FOUND","Flash STOP unchanged:","Flash STOP unchanged",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","CHANGED: 0","ls-remote origin HEAD = a46b3071d168a57264537c157d3ee805ef354f69","0 0",
 "7367811072","-74108928","7367790592","-74129408","7367958528","-73961472","-12210176","-20480","147456","167936","-12230656","-12201984","-12812288","-12062720","-12644352","-12181504","-12791808","7380021248","-61898752","7379992576","-61927424","7380602880","-61317120","-28672","7396315136","-45604864","7396233216","-45686784","7394459648","-47460352","-81920","7399264256","-42655744","7398735872","-43184128","7412232192","-29687808","7412031488","-29888512","7413968896","-27951104","7422681088","-19238912","7422644224","-19275776","7422521344","-19398656","7441920000","DISK-GATE FAIL","8111595520","8804466688","DF_FREE 7367811072","8734602884","8734455428","8734434948","1366644356",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","10.49","10.50","12.00","10:29","11:59","37772","37786","43187","10.56","10.57","12.07","10:33","10:34","12:04","38027","38041","43442","10.62","10.63","12.13","10:37","12:07","38239","38253","43654","10.68","12.18","10:40","12:10","38441","38455","43856","10.73","12.23","10:43","12:13","38617","38631","44032",
 "2026-12-12T09:57:03.635091+02:00","2026-12-12T09:57:04.449579+02:00","2026-12-12T09:58:12.904235+02:00","2026-12-12T09:52:49.858624+02:00","2026-12-12T09:52:50.915298+02:00","2026-12-12T09:53:13.600477+02:00","2026-12-12T09:49:18.013020+02:00","2026-12-12T09:49:18.959855+02:00","2026-12-12T09:49:38.872309+02:00","2026-12-12T09:45:54.438646+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","993cb5a9010c29906f622db23753f98838aa4858","cce37aec82d8c59b9d0b0596f5d2cc782fd7f48e","1df40fe8bc714aa72f847ba213bcb7c542b14b85","8b46c33b4aa181b759451a65e3b82be185330de0","aad45997d4f8263844d8b493c6d5d84443bf8725","8ad4adf837938e09e721c1f3f5a0a2434a4775b2","5f7bce5b288854e22eda228111ff5fc56d8220e6","197cb9d9aacdf3c7b06c36dad3bcc79ba1e6241b",
 "scripts/test-status181.py","scripts/test-status180.py","tmp/phase-status181","tmp/phase-status180","tmp/phase-push276","scripts/test-push276.py","scripts/test-release202.py","scripts/test-release201.py","scripts/test-release200.py","scripts/test-hangsynth163.py","scripts/test-hangsynth162.py","scripts/test-stocksess42.py","scripts/test-push275.py","scripts/test-pitgate38.py","scripts/test-phoneready41.py","scripts/test-phoneready40.py","scripts/test-devsess40.py","scripts/test-push274.py","scripts/test-push273.py","scripts/test-photorec38.py","tmp/phase-hangsynth163","tmp/phase-pitgate38","tmp/phase-push276","tmp/phase-release202","tmp/phase-release201","tmp/phase-stocksess42","tmp/phase-phoneready41",
 "55560","18861","512","30034","15267","153","69877","14694","259","14448","10941","186","4079","10149","29675","15119","152","31414","15868","164","64901","12999","245","63702","12098","235","9560","7987","189","11562","10804","140","11980","11027","145","4253","10389","4433","10546","4499","10650","4492","10636","13363","7869","19975","9165","52816","17728","487",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","token form as found `a46b3071`","token form as found `b87a07d6`","token form as found `303e8202`","token form as found `6fcbe888`","token form as found `665422da`",
 "FEEDHASH_VERDICT=HASH-EXPLAINED","U-gaps closed (8/8)","DECISION-ROWS: 27","VERIFY_PASS=True",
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
        gate_verdict="PASS" if free>=GATE else "FAIL"
        print(f"DISK_GATE_LIVE free={free} gate={GATE} margin={free-GATE} verdict={gate_verdict} (snapshot-only, not asserted; gate watch)")
        names=sorted(os.listdir(FEEDS)) if os.path.isdir(FEEDS) else []
        p8=os.path.join(FEEDS,"mu_basecore-8f10084c"); target=os.readlink(p8) if os.path.islink(p8) else "-"
        gf=os.path.join(p8,"BaseTools/Source/C/bin/GenFw")
        gfs=os.path.join(p8,"BaseTools/Source/Python/GenFds/FfsInfStatement.py"); sec=os.path.join(p8,"BaseTools/Source/Python/GenFds/Section.py")
        r09=os.path.join(OUT,"Mu-a71-boot-r09rev.img"); fd12=os.path.join(OUT,"Mu-a71-boot12-fd12.img")
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS180-AUDIT.md","RELEASE202-AUDIT.md","acpi/HANGSYNTH163-AUDIT.md","STOCKSESS42-AUDIT.md","PUSH276-AUDIT.md","PUSH275-AUDIT.md","RELEASE201-AUDIT.md","RELEASE200-AUDIT.md","acpi/HANGSYNTH162-AUDIT.md","PHONEREADY41-AUDIT.md","PUSH274-AUDIT.md","PUSH273-AUDIT.md"]}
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
        print(f"TESTGUIDE_LIVE stale_absent={tg.count('stock AP is absent')} 8388608={tg.count('8388608')}")
        sr=open(os.path.join(ROOT,"STOCK-READY.md"),encoding="utf-8",errors="replace").read() if os.path.lexists(os.path.join(ROOT,"STOCK-READY.md")) else ""
        for tok in ("SLOT-ORDER-PROVEN","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND","WEBSTOCK2"):
            if tok not in sr: fails.append(f"live STOCK-READY CP/CSC token missing: {tok!r}")
        ph=open(PHONE,encoding="utf-8",errors="replace").read() if os.path.lexists(PHONE) else ""
        print(f"PHONE_LIVE lines={len(ph.splitlines())} AP_YES={ph.count('AP-PRESENT: YES')}")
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
        photo=open(PHOTO,encoding="utf-8",errors="replace").read() if os.path.lexists(PHOTO) else ""
        print(f"PHOTO_LIVE lines={len(photo.splitlines())} N67108864={photo.count('67108864')}")
        if len(photo.splitlines())!=48: fails.append(f"live PHOTO-INTAKE expected 48 got {len(photo.splitlines())}")
        for tok in ("BOOT-SIZE-NOT-FOUND","MemoryBaseAddress=","Exception at"):
            if tok not in photo: fails.append(f"live PHOTO token missing: {tok!r}")
        if photo.count("67108864")!=0: fails.append("live PHOTO 67108864 expected absent")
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
