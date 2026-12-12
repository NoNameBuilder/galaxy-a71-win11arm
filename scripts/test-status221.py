#!/usr/bin/env python3
"""STATUS221 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS221-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status221")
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
 ("STATUS220-AUDIT.md","6455316480"),("STATUS220-AUDIT.md","CLAIMS: 13"),("STATUS220-AUDIT.md","CHANGED: 2"),("STATUS220-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS220-AUDIT.md","f48f69eda5f0bd8bddb9b263b6a54e5e35b54096"),("STATUS220-AUDIT.md","2026-12-12T13:33:54.506021+02:00"),("STATUS220-AUDIT.md","DISK-GATE FAIL"),("STATUS220-AUDIT.md","6452518912"),
 ("RELEASE275-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE275-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE275-AUDIT.md","CHANGED: 0"),("RELEASE275-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE275-AUDIT.md","389"),
 ("RELEASE274-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE274-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE274-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH208-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH208-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH208-AUDIT.md","67108864"),("acpi/HANGSYNTH208-AUDIT.md","Flash STOP unchanged"),
 ("acpi/HANGSYNTH207-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH207-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH207-AUDIT.md","67108864"),("acpi/HANGSYNTH206-AUDIT.md","READINESS-CHAIN: PASS-L5"),
 ("STOCKSESS57-AUDIT.md","SPEC-CURRENT"),("STOCKSESS57-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS57-AUDIT.md","SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY58-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY58-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY58-AUDIT.md","SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY57-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY57-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHOTOREC53-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC53-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHOTOREC52-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC51-AUDIT.md","PHOTO-CURRENT"),
 ("PHONEREADY54-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY54-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHONEREADY53-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY53-AUDIT.md","PHOTO-CURRENT"),
 ("PITGATE54-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE54-AUDIT.md","Flash STOP unchanged"),("PITGATE54-AUDIT.md","67108864"),
 ("PITGATE53-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE53-AUDIT.md","Flash STOP unchanged"),
 ("PITGATE52-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE52-AUDIT.md","Flash STOP unchanged"),
 ("PITGATE51-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS54-AUDIT.md","SPEC-CURRENT"),("DEVSESS54-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PUSH320-AUDIT.md","f48f69eda5f0bd8bddb9b263b6a54e5e35b54096"),("PUSH319-AUDIT.md","48c32e66559a0783056b7e75e84bec406b473792"),
 ("PUSH318-AUDIT.md","897e79cd00d160359fec77611728cadb8a8714a5"),("PUSH318-AUDIT.md","24345ae1435fedf1264af37af4244d9eeec4c22a"),("PUSH318-AUDIT.md","push317 record"),
 ("PUSH317-AUDIT.md","PUSH317"),("PUSH316-AUDIT.md","PUSH316"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 '2093a462','2093a46','2093a462536e7c0b38b2ed21b71738c9fe4962f7','token form as found `2093a462`',
 'f48f69ed','f48f69e','f48f69eda5f0bd8bddb9b263b6a54e5e35b54096','token form as found `f48f69ed`',
 'work: push320 record, status220, release221, health247, assets234, tmpimage222','12 files changed, 2306 insertions(+)',
 'work: push319 record, status219, release220, health246, assets233, tmpimage221','12 files changed, 1823 insertions(+), 216 deletions(-)','v0.1.0-alpha-323-gf48f69e','v0.1.0-alpha-324-g2093a46',
 'ls-remote origin HEAD = f48f69eda5f0bd8bddb9b263b6a54e5e35b54096','ls-remote origin HEAD = 2093a462536e7c0b38b2ed21b71738c9fe4962f7','1 0','0 0',
 '6414155776','-1027764224','-4874240','-3547136','6414225408','-1027694592','69632','7780800132','338860132','7780869764','338949764',
 '2026-12-12T13:38:56.991846+02:00','2026-12-12T13:38:57.663515+02:00','24459','24473','29874','6.79','6.80','8.30','6:47','8:17',
 '48c32e66','48c32e6','48c32e66559a0783056b7e75e84bec406b473792','token form as found `48c32e66`',
 '897e79cd','897e79c','897e79cd00d160359fec77611728cadb8a8714a5','token form as found `897e79cd`',
 '24345ae1','24345ae','24345ae1435fedf1264af37af4244d9eeec4c22a','token form as found `24345ae1`',
 '7dade916','7dade91','7dade916729b866e0e002ee50d21e131d666a44c','token form as found `7dade916`',
 '7564aa7e','7564aa7','7564aa7ec437ca04f751583c3fcf84a77c224c98','token form as found `7564aa7e`',
 '451ba728','451ba72','451ba728982b6820e2fc14e4eb093ed23d8ac89c','token form as found `451ba728`',
 '2dd786ee','2dd786e','2dd786ee093cd00cbae83662243f9d1343ab0442','token form as found `2dd786ee`',
 'work: push318 record, status220, release219, health245, assets232, tmpimage220',
 'work: push317 record, status219, release218, health244, assets231, tmpimage219',
 'work: push316 record, status218, release217, health243, assets230, tmpimage218',
 'work: push315 record, status217, release216, health242, assets229, tmpimage217',
 'work: push314 record, status216, release215, health241, assets228, tmpimage216',
 'work: push313 record, status215, release214, health240, assets227, tmpimage215',
 '10 files changed, 1598 insertions(+)','12 files changed, 2285 insertions(+)','12 files changed, 2281 insertions(+)','12 files changed, 2246 insertions(+)','12 files changed, 2268 insertions(+)','12 files changed, 2295 insertions(+)','12 files changed, 2302 insertions(+)',
 '80e00a34c4b9ea65436373a165ba4d80f75a8b8b','d9da0fff3ac66013311fd62ebff0d36cdaa857fc',
 'STATUS220-AUDIT.md` PRESENT at snapshot',
 'RELEASE275-AUDIT.md` PRESENT at snapshot','RELEASE274-AUDIT.md` PRESENT settled carried','acpi/HANGSYNTH209-AUDIT.md` ABSENT at snapshot','PITGATE54-AUDIT.md` PRESENT at snapshot','PUSH321-AUDIT.md` ABSENT at snapshot','acpi/HANGSYNTH208-AUDIT.md` PRESENT settled','STOCKSESS57-AUDIT.md` PRESENT settled',
 'STOCKREADY58-AUDIT.md` PRESENT',
 'PHOTOREC53-AUDIT.md` PRESENT settled','PHOTOREC52-AUDIT.md` PRESENT settled','PHOTOREC51-AUDIT.md` PRESENT settled carried',
 'PHONEREADY54-AUDIT.md` PRESENT','PHONEREADY53-AUDIT.md` PRESENT settled','PITGATE54-AUDIT.md` PRESENT at snapshot','PITGATE53-AUDIT.md` PRESENT settled','PITGATE52-AUDIT.md` PRESENT settled','PITGATE51-AUDIT.md` PRESENT settled',
 'PUSH321-AUDIT.md` ABSENT at snapshot','PUSH320-AUDIT.md` PRESENT at snapshot','PUSH319-AUDIT.md` PRESENT in HEAD-at-snapshot tree','PUSH318-AUDIT.md` PRESENT in HEAD-at-snapshot tree',
 'OUTCOME@HEAD','OUTCOME-CURRENT','SPEC-CURRENT','PHOTO-CURRENT','RUNBOOK-CURRENT','PASS-L5','CHAIN-STATE-CHANGED: 0','Flash STOP unchanged',
 'PASS: 0 BLOCKED: 7','READINESS-CHAIN: PRESENT-L1-L5','READINESS-CHAIN: PASS-L5','BOOT-SIZE-NOT-FOUND',
 'SLOT-ORDER-PROVEN','WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN','APPLICABLE-4096','BOOT_bytes=67108864','8388608',
 'e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb','v0.2.0-alpha-absent','v0.1.0-alpha-322-g48c32e6','https://github.com/NoNameBuilder/galaxy-a71-win11arm.git',
 'CLAIMS: 13','CHANGED: 2','UNCHANGED: 11','CHANGED: 0','CHANGED: 1',
 '6419030016','-1022889984','6417702912','-1024217088','-1327104','7785674372','7784347268','343754372','342427268',
 '6455316480','-986603520','6442135552','-999784448','-13180928','6452518912','-989401088','6451802112','-990117888','6555799552','-886120448','6529658880','-912261120','-26140672','6560739328','-881180672','-36286464','-23105536','-33488896','-32772096','-37613568','-136769536',
 '7441920000','DISK-GATE FAIL','8111595520','8804466688','DF_FREE 6419030016','380040836','366857908','377241268','912529028','1366644356',
 '2026-12-12T20:26:37+02:00','2026-12-12T20:26:51+02:00','2026-12-12T21:56:52+02:00',
 '6.81','8.31','6:48','8:18','24508','24522','29923','6.88','8.38','6:52','8:22','24760','24774','30175','7.08','8.58','7:04','8:34','25479','25493','30894','7.01','8.51',
 '2026-12-12T13:38:08.039646+02:00','2026-12-12T13:38:11.413118+02:00',
 '2026-12-12T13:33:54.506021+02:00','2026-12-12T13:33:56.013476+02:00','2026-12-12T13:34:19.357178+02:00',
 'mu_basecore-8f10084c','mu_basecore-89034cbb','readlink=mu_basecore-89034cbb','lexists=True',
 'CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS','FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE','SYMLINK_CREATED=1','FETCH_ATTEMPT=0',
 'CHAIN-L5=PASS-BUILD','CHAIN-L4=PRESENT-BUILD','CHAIN-L5-FD12=PRESENT-PASS',
 'CP/CSC user-supply-needed','CP/CSC missing (source found)','no photo received/transcribed','size=389','mtime_ns=1797012606081462440','photo/PIT-device','size-GO ≠ flash GO',
 '1953befa2a331ecf11a21f11f513eff956205fe3','0c4f678d3deea7d79aa92280b68e416903f8e75c','a53d838467c59777db39af1beebf2a6fb5510557',
 'bdc8512f8e3482f7e1c735caa514d038946376c6','74611f380e021ed249bc37bda2df85a14659f77d',
 'scripts/test-status221.py','scripts/test-status220.py','scripts/test-release275.py','scripts/test-release274.py',
 'scripts/test-hangsynth209.py','scripts/test-hangsynth208.py','scripts/test-hangsynth207.py','scripts/test-stockready58.py','scripts/test-stockready57.py','scripts/test-stocksess57.py','scripts/test-devsess54.py','scripts/test-pitgate54.py','scripts/test-pitgate53.py','scripts/test-pitgate52.py','scripts/test-pitgate51.py','scripts/test-push321.py','scripts/test-push320.py','scripts/test-push319.py','scripts/test-push318.py','scripts/test-phoneready54.py','scripts/test-phoneready53.py','scripts/test-photorec53.py','scripts/test-photorec52.py','scripts/test-photorec51.py',
 'tmp/phase-status221','tmp/phase-status220','tmp/phase-release275','tmp/phase-release274','tmp/phase-stockready58','tmp/phase-hangsynth209','tmp/phase-hangsynth208','tmp/phase-phoneready54','tmp/phase-pitgate54','tmp/phase-pitgate53','tmp/phase-pitgate52','tmp/phase-push321','tmp/phase-push320','tmp/phase-push319','tmp/phase-push318','tmp/phase-photorec53','tmp/phase-photorec52','tmp/phase-photorec51',
 '62847','499','19236','30724','152','14587','73817','229','15378','31032','14601','10025','194','8182','10016','198','8267','4569','50','10589','4566','48','10631','4390','10363','8845','112','6560','9406','189','8022','12174','6458',
 'CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'slot readiness 2/4','DL_CP_CSC_DXB1_COUNT=0','335784','56034','6664','1564672','1533952',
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS220-AUDIT.md","RELEASE275-AUDIT.md","acpi/HANGSYNTH209-AUDIT.md","PITGATE54-AUDIT.md","PUSH321-AUDIT.md","RELEASE274-AUDIT.md","acpi/HANGSYNTH208-AUDIT.md","PITGATE53-AUDIT.md","PUSH320-AUDIT.md","PUSH319-AUDIT.md"]}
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
