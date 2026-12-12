#!/usr/bin/env python3
"""STATUS199 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS199-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status199")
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
 ("STATUS198-AUDIT.md","6996197376"),("STATUS198-AUDIT.md","CLAIMS: 13"),("STATUS198-AUDIT.md","CHANGED: 2"),("STATUS198-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS198-AUDIT.md","1c025a60d27608f4427fccb4072dd4f9fe483401"),("STATUS198-AUDIT.md","2026-12-12T10:58:47.455670+02:00"),("STATUS198-AUDIT.md","DISK-GATE FAIL"),("STATUS198-AUDIT.md","6996193280"),("STATUS198-AUDIT.md","6994219008"),
 ("RELEASE233-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE233-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE233-AUDIT.md","CHANGED: 0"),("RELEASE233-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE233-AUDIT.md","389"),
 ("RELEASE232-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE232-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE232-AUDIT.md","CHANGED: 0"),("RELEASE232-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE232-AUDIT.md","389"),
 ("RELEASE231-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE231-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE231-AUDIT.md","CHANGED: 0"),("RELEASE231-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH183-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH183-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH183-AUDIT.md","67108864"),("acpi/HANGSYNTH183-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("acpi/HANGSYNTH182-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH182-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH182-AUDIT.md","67108864"),("acpi/HANGSYNTH182-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("DEVSESS48-AUDIT.md","SPEC-CURRENT"),("DEVSESS48-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("DEVSESS48-AUDIT.md","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2"),("DEVSESS48-AUDIT.md","size=389"),
 ("DEVSESS47-AUDIT.md","SPEC-CURRENT"),("DEVSESS47-AUDIT.md","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5"),("DEVSESS47-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHONEREADY48-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY48-AUDIT.md","SPEC-CURRENT"),("PHONEREADY48-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY48-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHONEREADY47-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY47-AUDIT.md","SPEC-CURRENT"),("PHONEREADY47-AUDIT.md","2651c077c5e64a976ab8f81b47167e13b2d0c94b"),
 ("STOCKSESS49-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS49-AUDIT.md","CP-PRESENT: NO"),("STOCKSESS49-AUDIT.md","SPEC-CURRENT"),("STOCKSESS49-AUDIT.md","052739acc5e0033be362b0cd9f55ceedf240a307"),
 ("STOCKSESS48-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS48-AUDIT.md","CP-PRESENT: NO"),
 ("PHOTOREC45-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC45-AUDIT.md","SPEC-CURRENT"),("PHOTOREC45-AUDIT.md","2651c077c5e64a976ab8f81b47167e13b2d0c94b"),
 ("PITGATE44-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE44-AUDIT.md","Flash STOP unchanged"),("PITGATE44-AUDIT.md","size=389"),
 ("PITGATE43-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE43-AUDIT.md","Flash STOP unchanged"),("PITGATE43-AUDIT.md","size=389"),
 ("PUSH295-AUDIT.md","1c025a60d27608f4427fccb4072dd4f9fe483401"),("PUSH295-AUDIT.md","PUSH295"),
 ("PUSH294-AUDIT.md","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2"),("PUSH294-AUDIT.md","PUSH294"),
 ("PUSH293-AUDIT.md","052739acc5e0033be362b0cd9f55ceedf240a307"),("PUSH293-AUDIT.md","PUSH293"),
 ("ASSETS249-AUDIT.md","6536937472"),("ASSETS249-AUDIT.md","6483742720"),("ASSETS249-AUDIT.md","6479499264"),("ASSETS249-AUDIT.md","7441920000"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 'e28abd0a','e28abd0','e28abd0a2b9e58a7cf0b262728c19a219999fe2e',
 '1c025a60','1c025a6','1c025a60d27608f4427fccb4072dd4f9fe483401',
 '83b26d76','83b26d7','83b26d76eb5294a1666d985582b7bcd3c1f9f8b2',
 '052739ac','052739a','052739acc5e0033be362b0cd9f55ceedf240a307',
 '2651c077','2651c07','2651c077c5e64a976ab8f81b47167e13b2d0c94b',
 '1e2bc1ae','1e2bc1a','1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5',
 'c4c2eedf','c4c2eed','c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c',
 'efb36023','efb3602','efb36023bb45727d245b83479d39736c3a5250cd',
 '90108f5a','90108f5','90108f5aabf8acbd276bb27956e3c9510a58f085',
 '02b8b911','02b8b91','02b8b911b30f575552769d24127ce2cc0b00c618',
 '16845090','1684509','168450908fcc009dd38e9354535186e448ae90c5',
 'cf409d2e','cf409d2','cf409d2e149c0891a872f258aa3ba640863dab27',
 'a054e7cb','a054e7c','a054e7cbd894af1e6326720647ec171a6dc00c55',
 'e49d1e39','e49d1e3','e49d1e39c00f724de7ab3d487144a3ec11a6e409',
 '50521830','5052183','5052183091236757247c70d546acdd4816f83e7a',
 'work: push295 record, status197, release196, health222, assets209, tmpimage197',
 'work: push294 record, status196, release195, health221, assets208, tmpimage196',
 'work: push293 record, status195, release194, health220, assets207, tmpimage195',
 '12 files changed, 2380 insertions(+)','12 files changed, 2430 insertions(+)',
 'STATUS198-AUDIT.md` PRESENT',
 'RELEASE233-AUDIT.md` PRESENT at snapshot','RELEASE232-AUDIT.md` PRESENT settled','RELEASE231-AUDIT.md` PRESENT settled',
 'HANGSYNTH184-AUDIT.md` ABSENT in-flight','HANGSYNTH183-AUDIT.md` PRESENT settled','HANGSYNTH182-AUDIT.md` PRESENT settled',
 'PHONEREADY48-AUDIT.md` PRESENT in-flight','PHONEREADY47-AUDIT.md` PRESENT settled',
 'PUSH296-AUDIT.md` ABSENT in-flight','PUSH295-AUDIT.md` PRESENT in HEAD tree','PUSH294-AUDIT.md` PRESENT in HEAD tree',
 'ASSETS249-AUDIT.md` PRESENT settled','PITGATE44-AUDIT.md` PRESENT settled','PITGATE43-AUDIT.md` PRESENT settled',
 'PHOTOREC45-AUDIT.md` PRESENT settled','OUTCOME@HEAD',
 'OUTCOME-CURRENT','SPEC-CURRENT','PHOTO-CURRENT','RUNBOOK-CURRENT','PASS-L5','CHAIN-STATE-CHANGED: 0',
 'PASS: 0 BLOCKED: 7','READINESS-CHAIN: PRESENT-L1-L5','READINESS-CHAIN: PASS-L5','BOOT-SIZE-NOT-FOUND','Flash STOP unchanged',
 'SLOT-ORDER-PROVEN','WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN','APPLICABLE-4096','BOOT_bytes=67108864','8388608',
 'e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb','v0.2.0-alpha-absent','https://github.com/NoNameBuilder/galaxy-a71-win11arm.git',
 'CLAIMS: 13','CHANGED: 2','UNCHANGED: 11','CHANGED: 0',
 'ls-remote origin HEAD = e28abd0a2b9e58a7cf0b262728c19a219999fe2e','0 0',
 '6987804672','-454115328','6987673600','-454246400','6986055680','-455864320','-131072','-1748992','-1617920',
 '-8392704','-8388608','-6414336','-8523776','-8519680','-6545408','-10141696','-10137600','-8163328',
 '6996197376','-445722624','6996193280','-445726720','6994219008','-447700992','-4096',
 '7007866880','-434053120','7007854592','-434065408','7006760960','-435159040',
 '7029686272','-412233728','7026036736','-415883264','7048273920','-393646080','6159405056','-1282514944','7240089600','-201830400',
 '6536937472','-904982528','6483742720','-958177280','6479499264','-962420736','7441920000','DISK-GATE FAIL',
 '8111595520','8804466688','DF_FREE 6987804672','8354449028','8354317956','8352700036','912529028','912397956','910780036','920921732','1366644356',
 '2026-12-12T20:26:37+02:00','2026-12-12T20:26:51+02:00','2026-12-12T21:56:52+02:00',
 '9.41','9.42','10.92','9:24','9:25','10:55','33889','33903','39304','9.45','10.95',
 '9.46','9.47','10.97','9:27','9:28','10:58','34069','34083','39484','9.51','11.02','9:30','11:00','34239','34253','39654',
 '2026-12-12T11:01:47.861003+02:00','2026-12-12T11:01:48.803527+02:00','2026-12-12T11:02:01.504039+02:00',
 '2026-12-12T10:58:47.455670+02:00','2026-12-12T10:58:48.149519+02:00','2026-12-12T10:59:04.149735+02:00',
 '2026-12-12T10:55:57.507023+02:00','2026-12-12T10:55:58.362675+02:00','2026-12-12T10:56:13.718577+02:00',
 '2026-12-12T10:53:10.816501+02:00','2026-12-12T10:53:11.378859+02:00','2026-12-12T10:53:42.985869+02:00',
 '2026-12-12T10:49:59.142630+02:00','2026-12-12T10:49:59.953611+02:00','2026-12-12T10:50:04.194508+02:00','2026-12-12T10:39:29.182896+02:00',
 'mu_basecore-8f10084c','mu_basecore-89034cbb','readlink=mu_basecore-89034cbb','lexists=True',
 'CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS','FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE','SYMLINK_CREATED=1','FETCH_ATTEMPT=0',
 'CHAIN-L5=PASS-BUILD','CHAIN-L4=PRESENT-BUILD','CHAIN-L5-FD12=PRESENT-PASS',
 'CP/CSC user-supply-needed','CP/CSC missing (source found)','no photo received/transcribed','size=389','mtime_ns=1797012606081462440','photo/PIT-device','size-GO ≠ flash GO',
 '1953befa2a331ecf11a21f11f513eff956205fe3','0c4f678d3deea7d79aa92280b68e416903f8e75c','a53d838467c59777db39af1beebf2a6fb5510557',
 'bdc8512f8e3482f7e1c735caa514d038946376c6','74611f380e021ed249bc37bda2df85a14659f77d',
 '408c390c65b77a0f8a4f97f17c7b78bace6c0d86','ea4b0b38da22162c5443b2a8297dd2d91b2c96e0',
 'scripts/test-status199.py','scripts/test-status198.py','scripts/test-release233.py','scripts/test-release232.py','scripts/test-release231.py',
 'scripts/test-hangsynth184.py','scripts/test-hangsynth183.py','scripts/test-hangsynth182.py','scripts/test-phoneready48.py','scripts/test-phoneready47.py',
 'scripts/test-photorec45.py','scripts/test-pitgate44.py','scripts/test-push296.py','scripts/test-push295.py','scripts/test-push294.py','scripts/test-push293.py','scripts/test-push292.py','scripts/test-pitgate43.py',
 'scripts/test-assets249.py','scripts/test-stocksess49.py','scripts/test-stocksess48.py','scripts/test-devsess48.py','scripts/test-devsess47.py',
 'tmp/phase-status199','tmp/phase-status198','tmp/phase-release233','tmp/phase-release232','tmp/phase-hangsynth184','tmp/phase-hangsynth183','tmp/phase-hangsynth182',
 'tmp/phase-phoneready48','tmp/phase-push296','tmp/phase-push295','tmp/phase-push294','tmp/phase-push293','tmp/phase-stocksess49','tmp/phase-stocksess48','tmp/phase-devsess48','tmp/phase-devsess47',
 '64631','508','19707','29478','149','14467','29422','150','14441','29629','14448','53539','207','13322','52106','206','14211','19986','158','6888','20252','161','6940',
 '16093','214','12087','12498','12471','11938','142','11503','4506','10663','4780','10933','10385','9480','190','8061','9241','185','7935','46357','481','30466','15033','194','11961','12482','140','7494',
 'CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'slot readiness 2/4','DL_CP_CSC_DXB1_COUNT=0','335784','56034','6664','1564672','1533952',
 'token form as found `e28abd0a`','token form as found `1c025a60`','token form as found `83b26d76`','token form as found `052739ac`','token form as found `2651c077`','token form as found `1e2bc1ae`','token form as found `c4c2eedf`',
 'FEEDHASH_VERDICT=HASH-EXPLAINED','U-gaps closed (8/8)','DECISION-ROWS: 27','VERIFY_PASS=True',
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
        if isinstance(c,str) and tok not in c: fails.append(f"source token missing {rel}: {tok!r}")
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS198-AUDIT.md","RELEASE233-AUDIT.md","acpi/HANGSYNTH184-AUDIT.md","acpi/HANGSYNTH183-AUDIT.md","PHONEREADY48-AUDIT.md","PUSH296-AUDIT.md","PUSH295-AUDIT.md"]}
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
