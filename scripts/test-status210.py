#!/usr/bin/env python3
"""STATUS210 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS210-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status210")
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
 ("STATUS209-AUDIT.md","6425878528"),("STATUS209-AUDIT.md","CLAIMS: 13"),("STATUS209-AUDIT.md","CHANGED: 2"),("STATUS209-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS209-AUDIT.md","675777aca4a5e95bbbb20a860ea43317ce3c2fcd"),("STATUS209-AUDIT.md","2026-12-12T12:38:57.889952+02:00"),("STATUS209-AUDIT.md","DISK-GATE FAIL"),("STATUS209-AUDIT.md","6423674880"),
 ("RELEASE252-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE252-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE252-AUDIT.md","CHANGED: 0"),("RELEASE252-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE252-AUDIT.md","389"),
 ("RELEASE253-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE253-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE253-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE253-AUDIT.md","389"),
 ("acpi/HANGSYNTH196-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH196-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH196-AUDIT.md","67108864"),("acpi/HANGSYNTH196-AUDIT.md","Flash STOP unchanged"),
 ("acpi/HANGSYNTH195-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH195-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH195-AUDIT.md","67108864"),("acpi/HANGSYNTH195-AUDIT.md","Flash STOP unchanged"),
 ("acpi/HANGSYNTH193-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH193-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH193-AUDIT.md","67108864"),("acpi/HANGSYNTH193-AUDIT.md","Flash STOP unchanged"),
 ("PITGATE49-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE49-AUDIT.md","Flash STOP unchanged"),
 ("PHONEREADY52-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY52-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY52-AUDIT.md","SPEC-CURRENT"),("PHONEREADY52-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHONEREADY52-AUDIT.md","084b8602c93b7afb3c05d294901737e15c15b150"),
 ("PHONEREADY51-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY51-AUDIT.md","31625b10a5c3c1c4945df1c90d28f764ba30c9ce"),("PHONEREADY51-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY51-AUDIT.md","SPEC-CURRENT"),
 ("PHOTOREC50-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC50-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC50-AUDIT.md","MemoryBaseAddress="),("PHOTOREC50-AUDIT.md","084b8602c93b7afb3c05d294901737e15c15b150"),
 ("PHOTOREC49-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC49-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC49-AUDIT.md","MemoryBaseAddress="),("PHOTOREC49-AUDIT.md","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"),
 ("PHOTOREC48-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC48-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC48-AUDIT.md","67108864"),
 ("PUSH307-AUDIT.md","675777aca4a5e95bbbb20a860ea43317ce3c2fcd"),
 ("DEVSESS50-AUDIT.md","SPEC-CURRENT"),("DEVSESS50-AUDIT.md","22f5a8287764be60913a0e1199ef5286bfdf9cb9"),
 ("STOCKREADY55-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY55-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKREADY54-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY54-AUDIT.md","STALE: 0"),("STOCKREADY54-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKSESS54-AUDIT.md","SPEC-CURRENT"),("STOCKSESS54-AUDIT.md","STALE: 0"),("STOCKSESS54-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS54-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
 ("ASSETS249-AUDIT.md","6536937472"),("ASSETS249-AUDIT.md","6483742720"),("ASSETS249-AUDIT.md","6479499264"),("ASSETS249-AUDIT.md","7441920000"),
 ("TMPIMAGE288-AUDIT.md","1366644356"),("TMPIMAGE288-AUDIT.md","7.840"),("TMPIMAGE288-AUDIT.md","9.340"),("TMPIMAGE288-AUDIT.md","2026-12-12T20:26:37+02:00"),
 ("TMPIMAGE285-AUDIT.md","1366644356"),("TMPIMAGE285-AUDIT.md","7.932"),("TMPIMAGE285-AUDIT.md","9.436"),("TMPIMAGE285-AUDIT.md","2026-12-12T20:26:37+02:00"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 '675777ac','675777a','675777aca4a5e95bbbb20a860ea43317ce3c2fcd',
 '084b8602','084b860','084b8602c93b7afb3c05d294901737e15c15b150',
 'b05a2014','b05a201','b05a20147283bc93b26ea093abdf3135f4655439',
 '23b1aab3','23b1aab','23b1aab30056216d645b9d2b0308b74334e4c622',
 'c9a00b1d','c9a00b1','c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea',
 '954e2cfb','954e2cf','954e2cfba64019f82c70ec0ead31e60fdf25ffc0',
 '31625b10','31625b1','31625b10a5c3c1c4945df1c90d28f764ba30c9ce',
 '22f5a828','22f5a82','22f5a8287764be60913a0e1199ef5286bfdf9cb9',
 '5a9f9a65','5a9f9a6','78804753','7880475','1da7ca69','1da7ca6','e28abd0a','1c025a60','83b26d76','052739ac','2651c077','1e2bc1ae',
 'work: push306 record, status208, release207, health233, assets220, tmpimage208',
 'work: push305 record, status207, release206, health232, assets219, tmpimage207',
 'work: push304 record, status206, release205, health231, assets218, tmpimage206',
 'work: push303 record, status205, release204, health230, assets217, tmpimage205',
 'work: push302 record, status204, release203, health229, assets216, tmpimage204',
 'work: push301 record, status203, release202, health228, assets215, tmpimage203',
 'work: push300 record, status202, release201, health227, assets214, tmpimage202',
 'work: push299 record, status201, release200, health226, assets213, tmpimage201',
 'work: push298 record, status200, release199, health225, assets212, tmpimage200',
 'work: push297 record, status199, release198, health224, assets211, tmpimage199',
 'work: push296 record, status198, release197, health223, assets210, tmpimage198',
 'work: push295 record, status197, release196, health222, assets209, tmpimage197',
 'work: push294 record, status196, release195, health221, assets208, tmpimage196',
 'work: push293 record, status195, release194, health220, assets207, tmpimage195',
 'work: push292 record, status194, release193, health219, assets206, tmpimage194',
 'work: push291 record, status193, release192, health218, assets205, tmpimage193',
 'work: push290 record, status192, release191, health217, assets204, tmpimage192',
 '12 files changed, 2262 insertions(+)','12 files changed, 2273 insertions(+)','12 files changed, 2268 insertions(+)','12 files changed, 2280 insertions(+)','12 files changed, 2410 insertions(+)',
 'STATUS209-AUDIT.md` PRESENT settled',
 'RELEASE253-AUDIT.md` PRESENT at snapshot','RELEASE252-AUDIT.md` PRESENT settled','RELEASE251-AUDIT.md` PRESENT settled',
 'HANGSYNTH197-AUDIT.md` ABSENT at snapshot','HANGSYNTH196-AUDIT.md` PRESENT settled','HANGSYNTH195-AUDIT.md` PRESENT settled','HANGSYNTH193-AUDIT.md` PRESENT settled',
 'STOCKSESS54-AUDIT.md` PRESENT at snapshot','STOCKREADY55-AUDIT.md` PRESENT settled','STOCKREADY54-AUDIT.md` PRESENT settled',
 'PITGATE49-AUDIT.md` PRESENT settled',
 'PHONEREADY52-AUDIT.md` PRESENT at snapshot','PHONEREADY51-AUDIT.md` PRESENT settled',
 'PHOTOREC50-AUDIT.md` PRESENT settled','PHOTOREC49-AUDIT.md` PRESENT settled','PHOTOREC48-AUDIT.md` PRESENT settled',
 'PUSH308-AUDIT.md` ABSENT at snapshot','PUSH307-AUDIT.md` PRESENT settled',
 'ASSETS249-AUDIT.md` PRESENT settled','TMPIMAGE288-AUDIT.md` PRESENT','TMPIMAGE285-AUDIT.md` PRESENT settled','OUTCOME@HEAD',
 'OUTCOME-CURRENT','SPEC-CURRENT','PHOTO-CURRENT','RUNBOOK-CURRENT','PASS-L5','CHAIN-STATE-CHANGED: 0','Flash STOP unchanged',
 'PASS: 0 BLOCKED: 7','READINESS-CHAIN: PRESENT-L1-L5','READINESS-CHAIN: PASS-L5','BOOT-SIZE-NOT-FOUND',
 'SLOT-ORDER-PROVEN','WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN','APPLICABLE-4096','BOOT_bytes=67108864','8388608',
 'e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb','v0.2.0-alpha-absent','v0.1.0-alpha-310-g675777a','https://github.com/NoNameBuilder/galaxy-a71-win11arm.git',
 'CLAIMS: 13','CHANGED: 1','UNCHANGED: 12','CHANGED: 0','CHANGED: 2',
 'ls-remote origin HEAD = 675777aca4a5e95bbbb20a860ea43317ce3c2fcd','0 0',
 '6390050816','-1051869184','24522752','532480','7756695172','314775172','2026-12-12T12:42:12.382503+02:00',
 '6365528064','-1076391936','-60350464','-36360192','-10199040','6389518336','-1052401664','23990272','-34156544','-35827712','-33624064',
 '6425878528','-1016041472','6399717376','-1042202624','6423674880','-1018245120','-26161152',
 '6492712960','-949207040','6472187904','-969732096',
 '6545960960','-895959040','6545829888','-896090112','6522650624','-919269376',
 '6574546944','-867373056','6548172800','-893747200','6545723392','-896196608',
 '6645444608','-796475392','6645022720','-796897280','6633721856','-808198144',
 '6706421760','-735498240',
 '6750117888','-691802112','6450642944','-991277056','6503727104','-938192896','6536937472','-904982528','6716620800','-725259200','7441920000','DISK-GATE FAIL',
 '8111595520','8804466688','DF_FREE 6365528064','7732172420','7756162692','290252420','314242692','912529028','1366644356',
 '2026-12-12T20:26:37+02:00','2026-12-12T20:26:51+02:00','2026-12-12T21:56:52+02:00',
 '7.74','7.75','9.25','7:44','9:14','27871','27885','33286','27873','27887','33288','27864','27878','33279','9.24','7.79','7.80','9.30','7:47','9:17','28058','28072','33473','7.840','9.340','7.836','7.84','9.34','7.89','9.39','7:53','9:23','28399','28413','33814','7.932','9.436','7.936','7.93','9.44','7.96','7.97','9.47','7:57','7:58','9:28','28671','28685','34086','8.00','9.50','7:59','9:29','28784','28798','34199','8.06','9.56','8:03','9:33','29002','29016','34417','8.13','9.63','8.11','9.62','8:06','9:36','29203','29217','34618',
 '2026-12-12T12:42:03.301922+02:00','2026-12-12T12:42:05.873801+02:00',
 '2026-12-12T12:38:57.889952+02:00','2026-12-12T12:38:58.911617+02:00','2026-12-12T12:39:12.542664+02:00',
 'mu_basecore-8f10084c','mu_basecore-89034cbb','readlink=mu_basecore-89034cbb','lexists=True',
 'CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS','FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE','SYMLINK_CREATED=1','FETCH_ATTEMPT=0',
 'CHAIN-L5=PASS-BUILD','CHAIN-L4=PRESENT-BUILD','CHAIN-L5-FD12=PRESENT-PASS',
 'CP/CSC user-supply-needed','CP/CSC missing (source found)','no photo received/transcribed','size=389','mtime_ns=1797012606081462440','photo/PIT-device','size-GO ≠ flash GO',
 '1953befa2a331ecf11a21f11f513eff956205fe3','0c4f678d3deea7d79aa92280b68e416903f8e75c','a53d838467c59777db39af1beebf2a6fb5510557',
 'bdc8512f8e3482f7e1c735caa514d038946376c6','74611f380e021ed249bc37bda2df85a14659f77d',
 'scripts/test-status210.py','scripts/test-status209.py','scripts/test-release252.py','scripts/test-release253.py',
 'scripts/test-hangsynth196.py','scripts/test-hangsynth197.py','scripts/test-hangsynth195.py','scripts/test-hangsynth193.py','scripts/test-pitgate49.py','scripts/test-stockready55.py','scripts/test-stockready54.py','scripts/test-stocksess54.py','scripts/test-push308.py','scripts/test-push307.py','scripts/test-phoneready52.py','scripts/test-phoneready51.py','scripts/test-assets249.py','scripts/test-tmpimage288.py','scripts/test-tmpimage285.py','scripts/test-photorec50.py',
 'tmp/phase-status210','tmp/phase-status209','tmp/phase-release253','tmp/phase-release252','tmp/phase-hangsynth197','tmp/phase-hangsynth196','tmp/phase-hangsynth195','tmp/phase-hangsynth193','tmp/phase-pitgate49','tmp/phase-stockready55','tmp/phase-stockready54','tmp/phase-stocksess54','tmp/phase-push308','tmp/phase-push307','tmp/phase-push306','tmp/phase-phoneready52','tmp/phase-phoneready51','tmp/phase-assets249','tmp/phase-tmpimage288','tmp/phase-tmpimage285','tmp/phase-photorec50',
 '64470','500','20965','30238','29901','152','14457','14406','94108','256','17982','84644','248','15725','17766','240','11291','7834','103','6375','11456','164','11795','9621','193','8059','11837','140','11637','12692','143','7564','11301','133','11524','4614','50','10620','4533','10592','20969','326','4314','21075','325','4220','10892','128','10823','12506','7501','12203','58997','73072','232','13165',
 'CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'slot readiness 2/4','DL_CP_CSC_DXB1_COUNT=0','335784','56034','6664','1564672','1533952',
 'token form as found `675777ac`','token form as found `084b8602`','token form as found `b05a2014`','token form as found `23b1aab3`','token form as found `c9a00b1d`','token form as found `954e2cfb`','token form as found `31625b10`','token form as found `22f5a828`','token form as found `5a9f9a65`','token form as found `78804753`','token form as found `1da7ca69`','token form as found `e28abd0a`','token form as found `1c025a60`','token form as found `83b26d76`',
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS209-AUDIT.md","RELEASE253-AUDIT.md","acpi/HANGSYNTH197-AUDIT.md","STOCKSESS54-AUDIT.md","PUSH308-AUDIT.md"]}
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
