#!/usr/bin/env python3
"""STATUS223 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS223-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status223")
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
 ("STATUS222-AUDIT.md","7907688448"),("STATUS222-AUDIT.md","CLAIMS: 13"),("STATUS222-AUDIT.md","CHANGED: 2"),("STATUS222-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS222-AUDIT.md","6c13e0a8b84fbf0df949b245a05cc0a40f798135"),("STATUS222-AUDIT.md","2026-12-12T13:43:33.630679+02:00"),("STATUS222-AUDIT.md","DISK-GATE PASS"),("STATUS222-AUDIT.md","49331458048"),("STATUS222-AUDIT.md","2093a462536e7c0b38b2ed21b71738c9fe4962f7"),
 ("RELEASE277-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE277-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE277-AUDIT.md","CHANGED: 0"),("RELEASE277-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE277-AUDIT.md","389"),
 ("RELEASE276-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE276-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE276-AUDIT.md","CHANGED: 0"),("RELEASE276-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH210-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH210-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH210-AUDIT.md","67108864"),("acpi/HANGSYNTH210-AUDIT.md","Flash STOP unchanged"),
 ("PITGATE54-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE54-AUDIT.md","Flash STOP unchanged"),("PITGATE54-AUDIT.md","67108864"),
 ("PUSH322-AUDIT.md","2093a462536e7c0b38b2ed21b71738c9fe4962f7"),("PUSH322-AUDIT.md","work: push321 record"),("PUSH322-AUDIT.md","6c13e0a8b84fbf0df949b245a05cc0a40f798135"),
 ("PUSH321-AUDIT.md","2093a462536e7c0b38b2ed21b71738c9fe4962f7"),("PUSH321-AUDIT.md","work: push320 record"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 '7e180a82','7e180a8','7e180a82417c24bff539a6f5d1c60d70e83d09c8','token form as found `7e180a82`',
 'work: push322 record, status222, release223, health249, assets236, tmpimage224','12 files changed, 2289 insertions(+)',
 '49230540800','41788620800','-61542400','-61607936','49230491648','41788571648','-49152',
 '2026-12-12T13:54:05.957647+02:00','2026-12-12T13:54:07.084212+02:00',
 '9856b7dc47c08f0a1f27efac35421f6a8505567c','35d4d9a5dc78a00e5fafb09d28af80e6bb6972f6','4464','10471','77407','14534',
 '6c13e0a8','6c13e0a','6c13e0a8b84fbf0df949b245a05cc0a40f798135','token form as found `6c13e0a8`',
 '2093a462','2093a46','2093a462536e7c0b38b2ed21b71738c9fe4962f7','token form as found `2093a462`',
 'f48f69ed','f48f69e','f48f69eda5f0bd8bddb9b263b6a54e5e35b54096','token form as found `f48f69ed`',
 '48c32e66','48c32e6','48c32e66559a0783056b7e75e84bec406b473792','token form as found `48c32e66`',
 '897e79cd','897e79c','897e79cd00d160359fec77611728cadb8a8714a5','token form as found `897e79cd`',
 'work: push321 record, status221, release222, health248, assets235, tmpimage223','12 files changed, 2317 insertions(+)',
 'work: push320 record, status220, release221, health247, assets234, tmpimage222','12 files changed, 2306 insertions(+)',
 'work: push319 record, status219, release220, health246, assets233, tmpimage221','12 files changed, 1823 insertions(+), 216 deletions(-)',
 'work: push318 record, status220, release219, health245, assets232, tmpimage220','10 files changed, 1598 insertions(+)',
 'v0.1.0-alpha-326-g7e180a8','v0.1.0-alpha-325-g6c13e0a','v0.1.0-alpha-324-g2093a46','v0.1.0-alpha-323-gf48f69e',
 'ls-remote origin HEAD = 6c13e0a8b84fbf0df949b245a05cc0a40f798135','ls-remote origin HEAD = 7e180a82417c24bff539a6f5d1c60d70e83d09c8','0 0',
 '49292083200','41850163200','49292148736','41850228736','65536','41384394752','41384427520','-39374848','-39596032','41384460288',
 '7907688448','465768448','7907655680','465735680','-32768','49331458048','41889538048','49331679232','41889759232',
 '6419030016','-1022889984','2026-12-12T13:45:16.712606+02:00','2026-12-12T13:45:17.494395+02:00',
 '7441920000','DISK-GATE PASS','DISK-GATE FAIL','8111595520','8804466688','DF_FREE 49292083200',
 '1367084995','1367084995B','7903002624','461082624','DELETED-BY-USER-ORDER','conditional reclaim 0B','1366644356','stockxbl keeper PRESENT',
 'phase-fd10','phase-drivers2','phase-pack10','phase-ipa','phase-muperfect','tmp/stockxbl','xbl.elf','4194304',
 '2026-12-12T20:26:37+02:00','2026-12-12T20:26:51+02:00','2026-12-12T21:56:52+02:00',
 '2026-12-12T13:49:06.638999+02:00','2026-12-12T13:49:07.716765+02:00',
 '2026-12-12T13:43:33.630679+02:00','2026-12-12T13:43:34.405366+02:00',
 '2026-12-12T13:38:08.039646+02:00',
 'STATUS222-AUDIT.md` PRESENT at snapshot','RELEASE277-AUDIT.md` PRESENT at snapshot','RELEASE276-AUDIT.md` PRESENT settled carried','acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried','acpi/HANGSYNTH211-AUDIT.md` ABSENT at snapshot','PITGATE54-AUDIT.md` PRESENT settled carried','PITGATE55-AUDIT.md` ABSENT at snapshot','PUSH322-AUDIT.md` PRESENT at snapshot','PUSH323-AUDIT.md` ABSENT at snapshot',
 'OUTCOME@HEAD','OUTCOME-CURRENT','PHOTO-CURRENT','PASS-L5','CHAIN-STATE-CHANGED: 0','Flash STOP unchanged',
 'PASS: 0 BLOCKED: 7','READINESS-CHAIN: PRESENT-L1-L5','READINESS-CHAIN: PASS-L5','BOOT-SIZE-NOT-FOUND',
 'SLOT-ORDER-PROVEN','WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN','APPLICABLE-4096','BOOT_bytes=67108864','8388608',
 'e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb','v0.2.0-alpha-absent','https://github.com/NoNameBuilder/galaxy-a71-win11arm.git',
 'CLAIMS: 13','CHANGED: 2','UNCHANGED: 11','CHANGED: 0',
 'mu_basecore-8f10084c','mu_basecore-89034cbb','readlink=mu_basecore-89034cbb','lexists=True',
 'CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS','FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE','SYMLINK_CREATED=1','FETCH_ATTEMPT=0',
 'CHAIN-L5=PASS-BUILD','CHAIN-L4=PRESENT-BUILD',
 'CP/CSC user-supply-needed','CP/CSC missing (source found)','no photo received/transcribed','size=389','mtime_ns=1797012606081462440','photo/PIT-device','size-GO ≠ flash GO',
 '1953befa2a331ecf11a21f11f513eff956205fe3','0c4f678d3deea7d79aa92280b68e416903f8e75c','a53d838467c59777db39af1beebf2a6fb5510557',
 'bdc8512f8e3482f7e1c735caa514d038946376c6','74611f380e021ed249bc37bda2df85a14659f77d',
 '56072e51e302ad420e370fe2a172b8c85b5b72c3','ed08e1df6046b136c817787b2fc47ef5a7bdbbab',
 'scripts/test-status223.py','scripts/test-status222.py','scripts/test-release277.py','scripts/test-release276.py','scripts/test-hangsynth210.py','scripts/test-hangsynth211.py','scripts/test-pitgate54.py','scripts/test-pitgate55.py','scripts/test-push322.py','scripts/test-push323.py',
 'tmp/phase-status223','tmp/phase-status222','tmp/phase-release277','tmp/phase-hangsynth211','tmp/phase-push323',
 '59181','473','16682','32366','161','15102','31220','152','14630','86567','241','17560','10025','194','8182','4509','10514','4075','10200',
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
        print(f"DISK_GATE_LIVE free={free} gate={GATE} margin={free-GATE} verdict={gate_verdict} (snapshot-only, not asserted; gate watch)")
        names=sorted(os.listdir(FEEDS)) if os.path.isdir(FEEDS) else []
        p8=os.path.join(FEEDS,"mu_basecore-8f10084c"); target=os.readlink(p8) if os.path.islink(p8) else "-"
        gf=os.path.join(p8,"BaseTools/Source/C/bin/GenFw")
        gfs=os.path.join(p8,"BaseTools/Source/Python/GenFds/FfsInfStatement.py"); sec=os.path.join(p8,"BaseTools/Source/Python/GenFds/Section.py")
        r09=os.path.join(OUT,"Mu-a71-boot-r09rev.img"); fd12=os.path.join(OUT,"Mu-a71-boot12-fd12.img")
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS222-AUDIT.md","RELEASE277-AUDIT.md","RELEASE276-AUDIT.md","acpi/HANGSYNTH210-AUDIT.md","acpi/HANGSYNTH211-AUDIT.md","PITGATE54-AUDIT.md","PITGATE55-AUDIT.md","PUSH322-AUDIT.md","PUSH323-AUDIT.md"]}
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
