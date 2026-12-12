#!/usr/bin/env python3
"""STATUS219 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS219-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status219")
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
 ("STATUS218-AUDIT.md","6392897536"),("STATUS218-AUDIT.md","CLAIMS: 13"),("STATUS218-AUDIT.md","CHANGED: 1"),("STATUS218-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS218-AUDIT.md","7564aa7ec437ca04f751583c3fcf84a77c224c98"),("STATUS218-AUDIT.md","2026-12-12T13:08:30.343945+02:00"),("STATUS218-AUDIT.md","DISK-GATE FAIL"),("STATUS218-AUDIT.md","6391287808"),
 ("RELEASE270-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE270-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE270-AUDIT.md","CHANGED: 0"),("RELEASE270-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE270-AUDIT.md","389"),
 ("RELEASE269-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE269-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE269-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH205-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH205-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH205-AUDIT.md","67108864"),("acpi/HANGSYNTH205-AUDIT.md","Flash STOP unchanged"),
 ("acpi/HANGSYNTH204-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH204-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH204-AUDIT.md","67108864"),("acpi/HANGSYNTH203-AUDIT.md","READINESS-CHAIN: PASS-L5"),
 ("STOCKREADY58-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY58-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY58-AUDIT.md","SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY57-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY57-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHOTOREC53-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC53-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHOTOREC52-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC51-AUDIT.md","PHOTO-CURRENT"),
 ("PHONEREADY54-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY54-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHONEREADY53-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY53-AUDIT.md","PHOTO-CURRENT"),
 ("PITGATE53-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE53-AUDIT.md","Flash STOP unchanged"),("PITGATE53-AUDIT.md","67108864"),
 ("PITGATE52-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE52-AUDIT.md","Flash STOP unchanged"),
 ("PITGATE51-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS54-AUDIT.md","SPEC-CURRENT"),("DEVSESS54-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PUSH318-AUDIT.md","897e79cd00d160359fec77611728cadb8a8714a5"),("PUSH318-AUDIT.md","24345ae1435fedf1264af37af4244d9eeec4c22a"),("PUSH318-AUDIT.md","push317 record"),
 ("PUSH317-AUDIT.md","PUSH317"),("PUSH316-AUDIT.md","PUSH316"),("PUSH315-AUDIT.md","7564aa7ec437ca04f751583c3fcf84a77c224c98"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 '897e79cd','897e79c','897e79cd00d160359fec77611728cadb8a8714a5',
 '48c32e66','48c32e6','48c32e66559a0783056b7e75e84bec406b473792','work: push318 record, status220, release219, health245, assets232, tmpimage220','10 files changed, 1598 insertions(+)','v0.1.0-alpha-322-g48c32e6','ls-remote origin HEAD = 48c32e66559a0783056b7e75e84bec406b473792',
 '6560739328','-881180672','4939776','31080448','6547558400','-894361600','-13180928','7927383684','485463684','7914202756','472282756',
 '2026-12-12T13:24:09.253532+02:00','2026-12-12T13:24:10.242998+02:00','25346','25360','30761','7.04','8.54','7:02','8:32',
 'token form as found `48c32e66`',
 '24345ae1','24345ae','24345ae1435fedf1264af37af4244d9eeec4c22a',
 '7dade916','7dade91','7dade916729b866e0e002ee50d21e131d666a44c',
 '7564aa7e','7564aa7','7564aa7ec437ca04f751583c3fcf84a77c224c98',
 '451ba728','451ba72','451ba728982b6820e2fc14e4eb093ed23d8ac89c',
 '2dd786ee','2dd786e','2dd786ee093cd00cbae83662243f9d1343ab0442',
 '62d86e95','62d86e9','62d86e9520239bfe2eca67df3c2bf5b4b7cf298c',
 'work: push317 record, status219, release218, health244, assets231, tmpimage219',
 'work: push316 record, status218, release217, health243, assets230, tmpimage218',
 'work: push315 record, status217, release216, health242, assets229, tmpimage217',
 'work: push314 record, status216, release215, health241, assets228, tmpimage216',
 'work: push313 record, status215, release214, health240, assets227, tmpimage215',
 '12 files changed, 2285 insertions(+)','12 files changed, 2281 insertions(+)','12 files changed, 2246 insertions(+)','12 files changed, 2268 insertions(+)','12 files changed, 2295 insertions(+)','12 files changed, 2302 insertions(+)',
 'STATUS218-AUDIT.md` PRESENT at snapshot',
 'RELEASE270-AUDIT.md` PRESENT at snapshot','RELEASE269-AUDIT.md` PRESENT settled carried','acpi/HANGSYNTH205-AUDIT.md` PRESENT at snapshot','acpi/HANGSYNTH204-AUDIT.md` PRESENT settled',
 'STOCKREADY58-AUDIT.md` PRESENT at snapshot',
 'PHOTOREC53-AUDIT.md` PRESENT settled','PHOTOREC52-AUDIT.md` PRESENT settled','PHOTOREC51-AUDIT.md` PRESENT settled carried',
 'PHONEREADY54-AUDIT.md` PRESENT at snapshot','PHONEREADY53-AUDIT.md` PRESENT settled','PITGATE53-AUDIT.md` PRESENT at snapshot','PITGATE52-AUDIT.md` PRESENT settled','PITGATE51-AUDIT.md` PRESENT settled',
 'PUSH318-AUDIT.md` PRESENT at snapshot','PUSH317-AUDIT.md` PRESENT in HEAD-at-snapshot tree','PUSH316-AUDIT.md` PRESENT in HEAD-at-snapshot tree',
 'OUTCOME@HEAD','OUTCOME-CURRENT','SPEC-CURRENT','PHOTO-CURRENT','RUNBOOK-CURRENT','PASS-L5','CHAIN-STATE-CHANGED: 0','Flash STOP unchanged',
 'PASS: 0 BLOCKED: 7','READINESS-CHAIN: PRESENT-L1-L5','READINESS-CHAIN: PASS-L5','BOOT-SIZE-NOT-FOUND',
 'SLOT-ORDER-PROVEN','WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN','APPLICABLE-4096','BOOT_bytes=67108864','8388608',
 'e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb','v0.2.0-alpha-absent','v0.1.0-alpha-321-g897e79c','v0.1.0-alpha-318-g7564aa7','https://github.com/NoNameBuilder/galaxy-a71-win11arm.git',
 'CLAIMS: 13','CHANGED: 2','UNCHANGED: 11','CHANGED: 0','CHANGED: 1',
 'ls-remote origin HEAD = 897e79cd00d160359fec77611728cadb8a8714a5','0 0',
 '6555799552','-886120448','6529658880','-912261120','-26140672','7922443908','7896303236','480523908','454383236',
 '6392897536','-1049022464','6392451072','-1049468928','-446464','6391287808','-1050632192','6373842944','-1068077056','6373752832','-1068167168','164511744','163348480','162902016','136761344','6411247616',
 '7441920000','DISK-GATE FAIL','8111595520','8804466688','DF_FREE 6555799552','912529028','1366644356',
 '2026-12-12T20:26:37+02:00','2026-12-12T20:26:51+02:00','2026-12-12T21:56:52+02:00',
 '7.08','8.58','7:04','8:34','25479','25493','30894','7.30','8.81','7:18','8:48','26286','31701','7.23','8.73',
 '2026-12-12T13:21:56.880942+02:00','2026-12-12T13:21:57.864182+02:00',
 '2026-12-12T13:08:30.343945+02:00','2026-12-12T13:08:30.978403+02:00','2026-12-12T13:08:42.165572+02:00',
 'mu_basecore-8f10084c','mu_basecore-89034cbb','readlink=mu_basecore-89034cbb','lexists=True',
 'CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS','FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE','SYMLINK_CREATED=1','FETCH_ATTEMPT=0',
 'CHAIN-L5=PASS-BUILD','CHAIN-L4=PRESENT-BUILD','CHAIN-L5-FD12=PRESENT-PASS',
 'CP/CSC user-supply-needed','CP/CSC missing (source found)','no photo received/transcribed','size=389','mtime_ns=1797012606081462440','photo/PIT-device','size-GO ≠ flash GO',
 '1953befa2a331ecf11a21f11f513eff956205fe3','0c4f678d3deea7d79aa92280b68e416903f8e75c','a53d838467c59777db39af1beebf2a6fb5510557',
 'bdc8512f8e3482f7e1c735caa514d038946376c6','74611f380e021ed249bc37bda2df85a14659f77d',
 'scripts/test-status219.py','scripts/test-status218.py','scripts/test-release270.py','scripts/test-release269.py',
 'scripts/test-hangsynth205.py','scripts/test-hangsynth204.py','scripts/test-stockready58.py','scripts/test-stockready57.py','scripts/test-devsess54.py','scripts/test-pitgate53.py','scripts/test-pitgate52.py','scripts/test-pitgate51.py','scripts/test-push318.py','scripts/test-push317.py','scripts/test-push316.py','scripts/test-phoneready54.py','scripts/test-phoneready53.py','scripts/test-photorec53.py','scripts/test-photorec52.py','scripts/test-photorec51.py',
 'tmp/phase-status219','tmp/phase-status218','tmp/phase-release270','tmp/phase-release269','tmp/phase-stockready58','tmp/phase-hangsynth205','tmp/phase-hangsynth204','tmp/phase-phoneready54','tmp/phase-pitgate53','tmp/phase-pitgate52','tmp/phase-push318','tmp/phase-push317','tmp/phase-push316','tmp/phase-photorec53','tmp/phase-photorec52','tmp/phase-photorec51',
 '58653','492','18229','30394','152','14560','30070','14506','62008','221','14770','56434','213','14017','10016','198','8267','4390','50','10363','4547','10406','4577','10366','9406','189','8022','12174','6458',
 'CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'slot readiness 2/4','DL_CP_CSC_DXB1_COUNT=0','335784','56034','6664','1564672','1533952',
 'token form as found `897e79cd`','token form as found `24345ae1`','token form as found `7dade916`','token form as found `7564aa7e`','token form as found `451ba728`','token form as found `2dd786ee`','token form as found `62d86e95`',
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS218-AUDIT.md","RELEASE270-AUDIT.md","acpi/HANGSYNTH205-AUDIT.md","PITGATE53-AUDIT.md","PUSH318-AUDIT.md","PUSH317-AUDIT.md"]}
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
