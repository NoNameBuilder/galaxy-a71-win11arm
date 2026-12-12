#!/usr/bin/env python3
"""STATUS227 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS227-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status227")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
PHOTO=os.path.join(ROOT,"PHOTO-INTAKE.md")
DOWNLOADS="/home/signalss/Downloads"
STOCKXBL=os.path.join(ROOT,"tmp","stockxbl")
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
GATE=7441920000
TRIO=["phase-fd10","phase-drivers2","phase-pack10","phase-ipa","phase-muperfect"]
SOURCES=[
 ("STATUS226-AUDIT.md","48818118656"),("STATUS226-AUDIT.md","CLAIMS: 13"),("STATUS226-AUDIT.md","CHANGED: 2"),("STATUS226-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS226-AUDIT.md","a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2"),("STATUS226-AUDIT.md","2026-12-12T14:05:08.268978+02:00"),("STATUS226-AUDIT.md","DISK-GATE PASS"),("STATUS226-AUDIT.md","48799387648"),("STATUS226-AUDIT.md","ae218326a120ab0f988219b8033d9b9945cfd6e2"),
 ("RELEASE282-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE282-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE282-AUDIT.md","CHANGED: 0"),("RELEASE282-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE282-AUDIT.md","389"),
 ("RELEASE281-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE281-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE281-AUDIT.md","CHANGED: 0"),("RELEASE281-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH214-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH214-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH214-AUDIT.md","67108864"),("acpi/HANGSYNTH214-AUDIT.md","Flash STOP unchanged"),
 ("acpi/HANGSYNTH213-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH213-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH213-AUDIT.md","67108864"),("acpi/HANGSYNTH213-AUDIT.md","Flash STOP unchanged"),
 ("PUSH325-AUDIT.md","a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2"),("PUSH325-AUDIT.md","work: push324 record"),("PUSH325-AUDIT.md","ae218326a120ab0f988219b8033d9b9945cfd6e2"),
 ("PUSH324-AUDIT.md","ae218326a120ab0f988219b8033d9b9945cfd6e2"),("PUSH324-AUDIT.md","work: push323 record"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 '9edaaec9','9edaaec','9edaaec91712d04cab09b27cff78703a10d0553f','token form as found `9edaaec9`',
 'work: push325 record, status225, release226, health252, assets239, tmpimage227','12 files changed, 2295 insertions(+)',
 'a0f01ec0','a0f01ec','a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2','token form as found `a0f01ec0`',
 'ae218326','ae21832','ae218326a120ab0f988219b8033d9b9945cfd6e2','token form as found `ae218326`',
 'work: push324 record, status224, release225, health251, assets238, tmpimage226','13 files changed, 2319 insertions(+)','10 deletions(-)',
 'work: push323 record, status223, release224, health250, assets237, tmpimage225','12 files changed, 2318 insertions(+)',
 'v0.1.0-alpha-329-g9edaaec','v0.1.0-alpha-328-ga0f01ec',
 'ls-remote origin HEAD = 9edaaec91712d04cab09b27cff78703a10d0553f','0 0',
 '48430174208','40988254208','48483909632','41041989632','53735424','-387944448','-369213440','-378413056','-375029760',
 '48432459776','40990539776','48431730688','40989810688','2285568','-729088','2026-12-12T14:09:59.953404+02:00','2026-12-12T14:10:02.091126+02:00',
 '48818118656','41376198656','48808587264','41366667264','-9531392','-80670720','48799387648','41357467648','-18731008','48805203968','41363283968','5816320',
 '48898789376','41456869376','7441920000','DISK-GATE PASS','DISK-GATE FAIL','8111595520','8804466688','DF_FREE 48430174208',
 '1367084995','1367084995B','7903002624','461082624','DELETED-BY-USER-ORDER','conditional reclaim 0B','1366644356','stockxbl keeper PRESENT',
 'phase-fd10','phase-drivers2','phase-pack10','phase-ipa','phase-muperfect','tmp/stockxbl','xbl.elf','4194304','719',
 '2026-12-12T20:26:37+02:00','2026-12-12T20:26:51+02:00','2026-12-12T21:56:52+02:00',
 '2026-12-12T14:09:15.506497+02:00','2026-12-12T14:09:19.300631+02:00',
 '2026-12-12T14:05:08.268978+02:00','2026-12-12T14:05:09.596564+02:00','2026-12-12T14:06:04.601356+02:00','2026-12-12T14:06:05.793339+02:00',
 '2026-12-12T14:01:52.592755+02:00',
 'STATUS226-AUDIT.md` PRESENT at snapshot','RELEASE282-AUDIT.md` PRESENT at snapshot','RELEASE281-AUDIT.md` PRESENT settled carried','acpi/HANGSYNTH214-AUDIT.md` PRESENT at snapshot','acpi/HANGSYNTH213-AUDIT.md` PRESENT settled carried','PITGATE55-AUDIT.md` ABSENT at snapshot','PITGATE56-AUDIT.md` ABSENT at snapshot','PITGATE57-AUDIT.md` ABSENT at snapshot','PUSH325-AUDIT.md` PRESENT at snapshot','PUSH326-AUDIT.md` PRESENT at snapshot',
 'OUTCOME@HEAD','OUTCOME-CURRENT','PHOTO-CURRENT','PASS-L5','CHAIN-STATE-CHANGED: 0','Flash STOP unchanged',
 'PASS: 0 BLOCKED: 7','READINESS-CHAIN: PRESENT-L1-L5','READINESS-CHAIN: PASS-L5','BOOT-SIZE-NOT-FOUND',
 'SLOT-ORDER-PROVEN','WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN','APPLICABLE-4096','BOOT_bytes=67108864','8388608',
 'e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb','v0.2.0-alpha-absent','https://github.com/NoNameBuilder/galaxy-a71-win11arm.git',
 'CLAIMS: 13','CHANGED: 2','UNCHANGED: 11',
 'mu_basecore-8f10084c','mu_basecore-89034cbb','readlink=mu_basecore-89034cbb','lexists=True',
 'CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS','FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE','SYMLINK_CREATED=1','FETCH_ATTEMPT=0',
 'CHAIN-L5=PASS-BUILD','CHAIN-L4=PRESENT-BUILD',
 'CP/CSC user-supply-needed','CP/CSC missing (source found)','no photo received/transcribed','size=389','mtime_ns=1797012606081462440','photo/PIT-device','size-GO ≠ flash GO',
 '1953befa2a331ecf11a21f11f513eff956205fe3','0c4f678d3deea7d79aa92280b68e416903f8e75c','a53d838467c59777db39af1beebf2a6fb5510557',
 'bdc8512f8e3482f7e1c735caa514d038946376c6','74611f380e021ed249bc37bda2df85a14659f77d',
 '7e6f7aea18f4b4222e9747208a5afe8c3f4f7c10','4f2e6a2f027505cc2dffa0cb262d86c29b91f91b',
 'scripts/test-status227.py','scripts/test-status226.py','scripts/test-release282.py','scripts/test-release281.py','scripts/test-hangsynth214.py','scripts/test-hangsynth213.py','scripts/test-push325.py','scripts/test-push326.py',
 'tmp/phase-status227','tmp/phase-status226','tmp/phase-release282','tmp/phase-hangsynth214','tmp/phase-push326',
 '61186','492','16654','31986','159','15180','32648','15124','84021','218','12325','85860','237','11684','5492','51','11047','4706','50','10626','216',
 'CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'slot readiness 2/4','DL_CP_CSC_DXB1_COUNT=0','335784','56034','6664','1564672','1533952',
 'FEEDHASH_VERDICT=HASH-EXPLAINED','U-gaps closed (8/8)','DECISION-ROWS: 27','VERIFY_PASS=True',
 'DISK-GATE PASS (prominent)',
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
        print(f"DISK_GATE_LIVE free={free} gate={GATE} margin={free-GATE} verdict={gate_verdict} DISK-GATE {gate_verdict} (snapshot-only, not asserted; gate watch)")
        names=sorted(os.listdir(FEEDS)) if os.path.isdir(FEEDS) else []
        p8=os.path.join(FEEDS,"mu_basecore-8f10084c"); target=os.readlink(p8) if os.path.islink(p8) else "-"
        gf=os.path.join(p8,"BaseTools/Source/C/bin/GenFw")
        gfs=os.path.join(p8,"BaseTools/Source/Python/GenFds/FfsInfStatement.py"); sec=os.path.join(p8,"BaseTools/Source/Python/GenFds/Section.py")
        r09=os.path.join(OUT,"Mu-a71-boot-r09rev.img"); fd12=os.path.join(OUT,"Mu-a71-boot12-fd12.img")
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS226-AUDIT.md","RELEASE282-AUDIT.md","RELEASE281-AUDIT.md","acpi/HANGSYNTH214-AUDIT.md","acpi/HANGSYNTH213-AUDIT.md","PITGATE55-AUDIT.md","PITGATE56-AUDIT.md","PITGATE57-AUDIT.md","PUSH325-AUDIT.md","PUSH326-AUDIT.md"]}
        pit_size=os.path.getsize(PIT) if os.path.lexists(PIT) else "-"; pit_entries="-"
        if os.path.lexists(PIT) and os.path.getsize(PIT)<=4096: pit_entries=open(PIT,encoding="utf-8",errors="replace").read(4096).count("Entry #")
        trio={n:os.path.lexists(os.path.join(ROOT,"tmp",n)) for n in TRIO}
        print(f"LIVE DF_FREE {free} (snapshot-only, not asserted) FEEDS_COUNT {len(names)} FEEDS {names} 8f_islink={os.path.islink(p8)} readlink={target} "
              f"GenFw_size={os.path.getsize(gf) if os.path.lexists(gf) else '-'} Ffs={os.path.getsize(gfs) if os.path.lexists(gfs) else '-'} Sec={os.path.getsize(sec) if os.path.lexists(sec) else '-'} "
              f"r09rev_size={os.path.getsize(r09) if os.path.lexists(r09) else '-'} boot12fd12_size={os.path.getsize(fd12) if os.path.lexists(fd12) else '-'} "
              f"PIT_GATE lexists={os.path.lexists(PIT)} size={pit_size} entry_count={pit_entries} TRIO {trio} STOCKXBL lexists={os.path.lexists(STOCKXBL)} SIBS_AT_SNAPSHOT_NOW {sibs} (snapshot-only, not asserted)")
        if names!=["mu_basecore-89034cbb","mu_basecore-8f10084c"]: fails.append(f"live feeds mismatch: {names!r}")
        if target!="mu_basecore-89034cbb": fails.append(f"live readlink mismatch: {target!r}")
        if not os.path.lexists(gf) or os.path.getsize(gf)!=335784: fails.append("live GenFw via expected path mismatch")
        for fp,want in [(gfs,56034),(sec,6664)]:
            if not os.path.lexists(fp) or os.path.getsize(fp)!=want: fails.append(f"live GenFds mismatch {fp}")
        for imgp,label in [(r09,"r09rev"),(fd12,"boot12-fd12")]:
            if not os.path.lexists(imgp): fails.append(f"live {label} img absent (listdir/stat)")
            elif os.path.getsize(imgp)!=1564672: fails.append(f"live {label} size mismatch: {os.path.getsize(imgp)}")
        if pit_size!=389 or pit_entries!=0: fails.append(f"live PIT gate expected size=389 entry_count=0 got size={pit_size} entry_count={pit_entries}")
        for n in TRIO:
            if os.path.lexists(os.path.join(ROOT,"tmp",n)): fails.append(f"live trio DELETED-BY-USER-ORDER expected ABSENT {n} present")
        if not os.path.isdir(STOCKXBL): fails.append("live stockxbl keeper expected PRESENT dir")
        else:
            xbl=os.path.join(STOCKXBL,"xbl.elf")
            if not os.path.lexists(xbl) or os.path.getsize(xbl)!=4194304: fails.append("live stockxbl xbl.elf size mismatch")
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
