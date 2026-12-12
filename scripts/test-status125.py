#!/usr/bin/env python3
"""STATUS125 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS125-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status125")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
PHOTO=os.path.join(ROOT,"PHOTO-INTAKE.md")
DOWNLOADS="/home/signalss/Downloads"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
SOURCES=[
 ("STATUS124-AUDIT.md","7921725440"),("STATUS124-AUDIT.md","CLAIMS: 13"),("STATUS124-AUDIT.md","CHANGED: 2"),("STATUS124-AUDIT.md","UNCHANGED: 11"),("STATUS124-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS124-AUDIT.md","009c477a449a1fbaadc9e71482cc885f16ab98ff"),("STATUS124-AUDIT.md","2026-12-12T06:52:14.976117+02:00"),("STATUS124-AUDIT.md","479805440"),
 ("RELEASE126-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE126-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE126-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE126-AUDIT.md","CHANGED: 0"),("RELEASE126-AUDIT.md","UNCHANGED: 7"),("RELEASE126-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("RELEASE125-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE125-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE125-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE125-AUDIT.md","CHANGED: 0"),("RELEASE125-AUDIT.md","UNCHANGED: 7"),
 ("RELEASE124-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE124-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE124-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE124-AUDIT.md","CHANGED: 0"),("RELEASE124-AUDIT.md","UNCHANGED: 7"),
 ("RELEASE123-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE123-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE123-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE123-AUDIT.md","CHANGED: 0"),("RELEASE123-AUDIT.md","UNCHANGED: 7"),
 ("acpi/HANGSYNTH113-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH113-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH112-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH112-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH111-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH111-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH110-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH110-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("acpi/HANGSYNTH109-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH109-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHOTOREC23-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC23-AUDIT.md","009c477a449a1fbaadc9e71482cc885f16ab98ff"),
 ("PHOTOREC22-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC22-AUDIT.md","a978ebad7b1bcfffa6ca84c35cf84f5949951e99"),
 ("DEVSESS25-AUDIT.md","SPEC-CURRENT"),("DEVSESS25-AUDIT.md","009c477a449a1fbaadc9e71482cc885f16ab98ff"),
 ("PITGATE22-AUDIT.md","Flash STOP unchanged:"),("PITGATE22-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE22-AUDIT.md","measured-dump-governs"),("PITGATE22-AUDIT.md","67108864"),("PITGATE22-AUDIT.md","size=389"),
 ("PITGATE21-AUDIT.md","Flash STOP unchanged:"),("PITGATE21-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE21-AUDIT.md","measured-dump-governs"),("PITGATE21-AUDIT.md","67108864"),("PITGATE21-AUDIT.md","size=389"),
 ("PITGATE20-AUDIT.md","Flash STOP unchanged:"),("PITGATE20-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE20-AUDIT.md","measured-dump-governs"),("PITGATE20-AUDIT.md","67108864"),
 ("STOCKSESS26-AUDIT.md","SPEC-CURRENT"),("STOCKSESS26-AUDIT.md","STALE: 0"),("STOCKSESS26-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS26-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("STOCKSESS26-AUDIT.md","9f1a63bbc616fb0cc4f5dc882052480826226c56"),
 ("STOCKSESS25-AUDIT.md","SPEC-CURRENT"),("STOCKSESS25-AUDIT.md","STALE: 0"),("STOCKSESS25-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS25-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),
 ("STOCKREADY27-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY27-AUDIT.md","STALE: 0"),("STOCKREADY27-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKREADY26-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY26-AUDIT.md","STALE: 0"),("STOCKREADY26-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKREADY25-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY25-AUDIT.md","STALE: 0"),("STOCKREADY25-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHOTOREC19-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC19-AUDIT.md","MemoryBaseAddress="),("PHOTOREC19-AUDIT.md","Exception at"),
 ("PHONEREADY25-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY25-AUDIT.md","STALE: 0"),("PHONEREADY25-AUDIT.md","9f1a63bbc616fb0cc4f5dc882052480826226c56"),
 ("PHONEREADY24-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY24-AUDIT.md","STALE: 0"),
 ("PHONEREADY23-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY23-AUDIT.md","STALE: 0"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
 ("PUSH214-AUDIT.md","9f1a63bbc616fb0cc4f5dc882052480826226c56"),("PUSH214-AUDIT.md","009c477a449a1fbaadc9e71482cc885f16ab98ff"),
 ("PUSH213-AUDIT.md","009c477a449a1fbaadc9e71482cc885f16ab98ff"),("PUSH213-AUDIT.md","437b933caa2ab39f2e68739c390f9240540a5a6b"),
 ("PUSH212-AUDIT.md","437b933caa2ab39f2e68739c390f9240540a5a6b"),("PUSH212-AUDIT.md","9b82943028066302ccad63b343d586807c9932da"),
 ("PUSH211-AUDIT.md","9b82943028066302ccad63b343d586807c9932da"),("PUSH211-AUDIT.md","253b0e49796818e2684e4449d04b18ab2a030281"),
 ("PUSH210-AUDIT.md","a978ebad7b1bcfffa6ca84c35cf84f5949951e99"),("PUSH210-AUDIT.md","253b0e49796818e2684e4449d04b18ab2a030281"),
]
AUDIT_TOKENS=[
 "9f1a63bb","9f1a63b","9f1a63bbc616fb0cc4f5dc882052480826226c56","009c477a","009c477","009c477a449a1fbaadc9e71482cc885f16ab98ff","437b933c","437b933","437b933caa2ab39f2e68739c390f9240540a5a6b","9b829430","9b82943","9b82943028066302ccad63b343d586807c9932da","253b0e49","253b0e4","253b0e49796818e2684e4449d04b18ab2a030281","a978ebad","a978eba","a978ebad7b1bcfffa6ca84c35cf84f5949951e99","fba9b95d","fba9b95","fba9b95da71113e90fa38c6813ecdde2b51949cd","ee6509f2","ee6509f","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510","8418d2bc","8418d2b","8418d2bc6359b623c503d46559228c1565f6ea1f","455ac0a3","455ac0a","455ac0a32fe78e7f2d379f28f5c4575b286f9230","ae81de85","ae81de8","ae81de85c30e2a5265484745f43c100df4dfb82a",
 "work: push213 record, status120, release114, health140, assets127, tmpimage115","work: push212 record, status119, release113, health139, assets126, tmpimage114","work: push211 record, status118, release112, health138, assets125, tmpimage113","work: push210 record, status117, release111, health137, assets124, tmpimage112","work: push209 record, status116, release110, health136, assets123, tmpimage111","work: push208 record, status115, release109, health135, assets122, tmpimage110","work: push207 record, status114, release108, health134, assets121, tmpimage109","work: push206 record, status113, release107, health133, assets120, tmpimage108","work: push205 record, status112, release106, health132, assets119, tmpimage107","work: push204 record, status111, release105, health131, assets118, tmpimage106","work: push203 record, status110, release104, health130, assets117, tmpimage105","12 files changed, 2982 insertions(+)","12 files changed, 2923 insertions(+)",
 "STATUS124-AUDIT.md` PRESENT settled","RELEASE127-AUDIT.md` ABSENT at snapshot","RELEASE126-AUDIT.md` PRESENT settled","RELEASE125-AUDIT.md` PRESENT settled","HANGSYNTH113-AUDIT.md` PRESENT settled","HANGSYNTH112-AUDIT.md` PRESENT settled","STOCKSESS26-AUDIT.md` PRESENT at snapshot","STOCKSESS25-AUDIT.md` PRESENT settled","PUSH215-AUDIT.md` ABSENT at snapshot","PUSH214-AUDIT.md` PRESENT settled","DEVSESS25-AUDIT.md` PRESENT settled","PITGATE22-AUDIT.md` PRESENT settled","PHOTOREC23-AUDIT.md` PRESENT settled","PHONEREADY25-AUDIT.md` PRESENT settled","STOCKREADY27-AUDIT.md` PRESENT settled","STOCKREADY26-AUDIT.md` PRESENT settled","RELEASE124-AUDIT.md` PRESENT settled","RELEASE123-AUDIT.md` PRESENT settled","STOCKREADY25-AUDIT.md` PRESENT settled","PHOTOREC22-AUDIT.md` PRESENT settled","PITGATE21-AUDIT.md` PRESENT settled","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","measured-dump-governs","PHOTO-CURRENT","Flash STOP unchanged:",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = 9f1a63bbc616fb0cc4f5dc882052480826226c56","0 0",
 "7886700544","444780544","7918305280","476385280","-35024896","-3420160","-34693120","-3088384","31604736","7921725440","479805440","7921393664","479473664","-331776","7932395520","490475520","7932284928","490364928","-5718016","-5828608","-110592","7938113536","496193536","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","13.53","15.03","13:31","15:01","48695","48709","54110","13.57","13.58","15.08","13:34","15:04","48862","48876","54277","13.61","13.62","15.12","13:36","13:37","15:07","49010","49024","54425","13.64","13.65","15.15","13:38","15:08","49116","49130","54531","13.68","15.18","13:40","15:10","49241","49255","54656",
 "2026-12-12T06:55:01.632765+02:00","2026-12-12T06:55:02.856713+02:00","2026-12-12T06:52:14.976117+02:00","2026-12-12T06:52:16.661344+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","5307aee09c0905ab434762f46d5adbdee70317ff","bfd5ba6c95748365f0600f304e924dd9b7601881",
 "scripts/test-status124.py","scripts/test-status125.py","tmp/phase-status125","tmp/phase-status124","scripts/test-release127.py","scripts/test-release126.py","scripts/test-release125.py","scripts/test-release124.py","scripts/test-release123.py","scripts/test-hangsynth113.py","scripts/test-hangsynth112.py","scripts/test-hangsynth111.py","scripts/test-devsess25.py","scripts/test-push215.py","scripts/test-push214.py","scripts/test-push213.py","scripts/test-pitgate22.py","scripts/test-stockready27.py","scripts/test-stockready26.py","scripts/test-phoneready25.py","scripts/test-phoneready24.py","scripts/test-photorec23.py","scripts/test-phoneready23.py","scripts/test-stocksess26.py","scripts/test-stocksess25.py","scripts/test-push212.py","scripts/test-push211.py","scripts/test-stockready25.py",
 "tmp/phase-release127","tmp/phase-release126","tmp/phase-release125","tmp/phase-release124","tmp/phase-release123","tmp/phase-hangsynth113","tmp/phase-hangsynth112","tmp/phase-hangsynth111","tmp/phase-devsess25","tmp/phase-push215","tmp/phase-push214","tmp/phase-push213","tmp/phase-pitgate22","tmp/phase-stocksess26","tmp/phase-stocksess25","tmp/phase-photorec23","tmp/phase-photorec22","tmp/phase-pitgate21","tmp/phase-stockready27","tmp/phase-stockready26","tmp/phase-stockready25","tmp/phase-phoneready25","tmp/phase-phoneready24",
 "54135","18788","28794","15458","28731","14730","28617","15983","50109","9845","45793","9735","18638","4025","4505","10770","4878","10988","8601","7574","28629","15995","62400","11564","4557","10883","8814","9052","9020","9111","10027","10848","10742","12133","7033","12001","7092","11845","10146","11644","9440","12145","9574",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","brief-expected start token `9f1a63bb`",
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
        names=sorted(os.listdir(FEEDS)) if os.path.isdir(FEEDS) else []
        p8=os.path.join(FEEDS,"mu_basecore-8f10084c"); target=os.readlink(p8) if os.path.islink(p8) else "-"
        gf=os.path.join(p8,"BaseTools/Source/C/bin/GenFw")
        gfs=os.path.join(p8,"BaseTools/Source/Python/GenFds/FfsInfStatement.py"); sec=os.path.join(p8,"BaseTools/Source/Python/GenFds/Section.py")
        r09=os.path.join(OUT,"Mu-a71-boot-r09rev.img"); fd12=os.path.join(OUT,"Mu-a71-boot12-fd12.img")
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS124-AUDIT.md","RELEASE127-AUDIT.md","RELEASE126-AUDIT.md","acpi/HANGSYNTH113-AUDIT.md","STOCKSESS26-AUDIT.md","PUSH215-AUDIT.md","PUSH214-AUDIT.md"]}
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
