#!/usr/bin/env python3
"""STATUS216 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS216-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status216")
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
 ("STATUS215-AUDIT.md","6458937344"),("STATUS215-AUDIT.md","CLAIMS: 13"),("STATUS215-AUDIT.md","CHANGED: 2"),("STATUS215-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS215-AUDIT.md","2dd786ee093cd00cbae83662243f9d1343ab0442"),("STATUS215-AUDIT.md","2026-12-12T12:59:23.154272+02:00"),("STATUS215-AUDIT.md","DISK-GATE FAIL"),("STATUS215-AUDIT.md","6441934848"),
 ("RELEASE263-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE263-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE263-AUDIT.md","CHANGED: 0"),("RELEASE263-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE263-AUDIT.md","389"),
 ("RELEASE262-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE262-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE262-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH202-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH202-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH202-AUDIT.md","67108864"),
 ("acpi/HANGSYNTH201-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH201-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH201-AUDIT.md","67108864"),("acpi/HANGSYNTH201-AUDIT.md","Flash STOP unchanged"),
 ("STOCKSESS56-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS56-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("STOCKSESS56-AUDIT.md","SPEC-CURRENT"),("STOCKSESS56-AUDIT.md","2dd786ee093cd00cbae83662243f9d1343ab0442"),
 ("PHONEREADY54-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY54-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY54-AUDIT.md","SPEC-CURRENT"),("PHONEREADY54-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHONEREADY53-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY53-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY53-AUDIT.md","SPEC-CURRENT"),("PHONEREADY53-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PITGATE51-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PITGATE50-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE50-AUDIT.md","Flash STOP unchanged"),
 ("PHOTOREC52-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC52-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHOTOREC51-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC51-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHOTOREC50-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC50-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC50-AUDIT.md","MemoryBaseAddress="),
 ("DEVSESS54-AUDIT.md","SPEC-CURRENT"),("DEVSESS54-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PUSH312-AUDIT.md","51b5981fc18f32f29436e2dc46e14815040d69a4"),("PUSH312-AUDIT.md","62d86e9"),
 ("PUSH313-AUDIT.md","62d86e9520239bfe2eca67df3c2bf5b4b7cf298c"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 '451ba728','451ba72','451ba728982b6820e2fc14e4eb093ed23d8ac89c',
 '2dd786ee','2dd786e','2dd786ee093cd00cbae83662243f9d1343ab0442',
 '62d86e95','62d86e9','62d86e9520239bfe2eca67df3c2bf5b4b7cf298c',
 '51b5981f','51b5981','51b5981fc18f32f29436e2dc46e14815040d69a4',
 'e3a889c3','e3a889c','e3a889c3ea8739e3022764b65fe7e9b6d64bb15f',
 '5a3fd42a','5a3fd42','5a3fd42a9b6881da75b1e794daf1f53ade8be223',
 '7fe8a5e2','7fe8a5e','7fe8a5e2a3f1c98255cf861d20526f6ed666fa51',
 '675777ac','675777a','675777aca4a5e95bbbb20a860ea43317ce3c2fcd',
 '084b8602','084b860','084b8602c93b7afb3c05d294901737e15c15b150',
 'b05a2014','b05a201','b05a20147283bc93b26ea093abdf3135f4655439',
 '23b1aab3','23b1aab','23b1aab30056216d645b9d2b0308b74334e4c622',
 'work: push313 record, status215, release214, health240, assets227, tmpimage215',
 'work: push312 record, status214, release213, health239, assets226, tmpimage214',
 'work: push311 record, status213, release212, health238, assets225, tmpimage213',
 'work: push310 record, status212, release211, health237, assets224, tmpimage212',
 'work: push309 record, status211, release210, health236, assets223, tmpimage211',
 'work: push308 record, status210, release209, health235, assets222, tmpimage210',
 'work: push307 record, status209, release208, health234, assets221, tmpimage209',
 'work: push306 record, status208, release207, health233, assets220, tmpimage208',
 'work: push305 record, status207, release206, health232, assets219, tmpimage207',
 'work: push304 record, status206, release205, health231, assets218, tmpimage206',
 'work: push303 record, status205, release204, health230, assets217, tmpimage205',
 '12 files changed, 2295 insertions(+)','12 files changed, 2302 insertions(+)','12 files changed, 2292 insertions(+)','12 files changed, 2287 insertions(+)','12 files changed, 2264 insertions(+)',
 'STATUS215-AUDIT.md` PRESENT settled',
 'RELEASE263-AUDIT.md` PRESENT at snapshot','RELEASE262-AUDIT.md` PRESENT settled carried','RELEASE261-AUDIT.md` PRESENT settled carried','RELEASE260-AUDIT.md` PRESENT settled',
 'HANGSYNTH202-AUDIT.md` PRESENT at snapshot','HANGSYNTH201-AUDIT.md` PRESENT settled',
 'STOCKSESS56-AUDIT.md` PRESENT at snapshot',
 'PHONEREADY54-AUDIT.md` PRESENT at snapshot','PHONEREADY53-AUDIT.md` PRESENT settled',
 'PITGATE51-AUDIT.md` PRESENT settled',
 'PHOTOREC52-AUDIT.md` PRESENT settled','PHOTOREC51-AUDIT.md` PRESENT settled','PUSH314-AUDIT.md` ABSENT at snapshot','PUSH313-AUDIT.md` PRESENT','PUSH312-AUDIT.md` PRESENT',
 'OUTCOME@HEAD','OUTCOME-CURRENT','SPEC-CURRENT','PHOTO-CURRENT','RUNBOOK-CURRENT','PASS-L5','CHAIN-STATE-CHANGED: 0','Flash STOP unchanged',
 'PASS: 0 BLOCKED: 7','READINESS-CHAIN: PRESENT-L1-L5','READINESS-CHAIN: PASS-L5','BOOT-SIZE-NOT-FOUND',
 'SLOT-ORDER-PROVEN','WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN','APPLICABLE-4096','BOOT_bytes=67108864','8388608',
 'e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb','v0.2.0-alpha-absent','v0.1.0-alpha-316-g2dd786e','v0.1.0-alpha-317-g451ba72','https://github.com/NoNameBuilder/galaxy-a71-win11arm.git',
 'CLAIMS: 13','CHANGED: 2','UNCHANGED: 11','CHANGED: 0',
 'ls-remote origin HEAD = 2dd786ee093cd00cbae83662243f9d1343ab0442','ls-remote origin HEAD = 451ba728982b6820e2fc14e4eb093ed23d8ac89c','0 0',
 '6394589184','-1047330816','-4640768','7761233540','319313540','2026-12-12T13:02:56.844782+02:00',
 '6399229952','-1042690048','-59707392','-42704896','6411247616','-1030672384','12017664','-16658432','-59592704','7765874308','7777891972','323954308','335971972','6410747904','-1031172096','-47688728','7777392260','335592260',
 '6458937344','-982982656','-943579136','6441934848','-999985152','6498340864','6497169408','-944750592','6498160640','6458822656','-983097344','-114688','6557204480','-884715520',
 '7441920000','DISK-GATE FAIL','8111595520','8804466688','DF_FREE 6399229952','912529028','1366644356',
 '2026-12-12T20:26:37+02:00','2026-12-12T20:26:51+02:00','2026-12-12T21:56:52+02:00',
 '7.40','8.90','7:23','8:54','26633','26647','32048','26619','32034','7.39','8.53','7.44','8.95','7.45','8.96','7:27','8:57','26832','26846','32247',
 '2026-12-12T13:02:42.031630+02:00','2026-12-12T13:02:43.308192+02:00','2026-12-12T13:02:57.973072+02:00',
 '2026-12-12T12:59:23.154272+02:00','2026-12-12T12:59:24.107804+02:00','2026-12-12T12:59:38.375617+02:00',
 'mu_basecore-8f10084c','mu_basecore-89034cbb','readlink=mu_basecore-89034cbb','lexists=True',
 'CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS','FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE','SYMLINK_CREATED=1','FETCH_ATTEMPT=0',
 'CHAIN-L5=PASS-BUILD','CHAIN-L4=PRESENT-BUILD','CHAIN-L5-FD12=PRESENT-PASS',
 'CP/CSC user-supply-needed','CP/CSC missing (source found)','no photo received/transcribed','size=389','mtime_ns=1797012606081462440','photo/PIT-device','size-GO ≠ flash GO',
 '1953befa2a331ecf11a21f11f513eff956205fe3','0c4f678d3deea7d79aa92280b68e416903f8e75c','a53d838467c59777db39af1beebf2a6fb5510557',
 'bdc8512f8e3482f7e1c735caa514d038946376c6','74611f380e021ed249bc37bda2df85a14659f77d',
 'scripts/test-status216.py','scripts/test-status215.py','scripts/test-release263.py','scripts/test-release262.py','scripts/test-release261.py',
 'scripts/test-hangsynth201.py','scripts/test-hangsynth202.py','scripts/test-stocksess56.py','scripts/test-devsess54.py','scripts/test-pitgate51.py','scripts/test-pitgate50.py','scripts/test-push312.py','scripts/test-push313.py','scripts/test-phoneready53.py','scripts/test-phoneready54.py','scripts/test-photorec52.py','scripts/test-photorec51.py',
 'tmp/phase-status216','tmp/phase-status215','tmp/phase-release263','tmp/phase-release262','tmp/phase-hangsynth202','tmp/phase-hangsynth201','tmp/phase-stocksess56','tmp/phase-phoneready54','tmp/phase-phoneready53','tmp/phase-pitgate51','tmp/phase-push314','tmp/phase-push313','tmp/phase-push312','tmp/phase-photorec52','tmp/phase-photorec51',
 '58089','471','17963','30171','14522','30397','14532','87448','228','17746','18323','251','11701','4768','4611','10712','50','9406','189','8022','12174','134','6458','12901','146','6676',
 'CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'slot readiness 2/4','DL_CP_CSC_DXB1_COUNT=0','335784','56034','6664','1564672','1533952',
 'token form as found `451ba728`','token form as found `2dd786ee`','token form as found `62d86e95`','token form as found `51b5981f`','token form as found `e3a889c3`','token form as found `5a3fd42a`','token form as found `7fe8a5e2`','token form as found `675777ac`','token form as found `084b8602`','token form as found `b05a2014`','token form as found `23b1aab3`',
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS215-AUDIT.md","RELEASE263-AUDIT.md","acpi/HANGSYNTH202-AUDIT.md","STOCKSESS56-AUDIT.md","PUSH314-AUDIT.md"]}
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
