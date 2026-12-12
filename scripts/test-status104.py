#!/usr/bin/env python3
"""STATUS104 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS104-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status104")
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
 ("STATUS103-AUDIT.md","8105394176"),("STATUS103-AUDIT.md","CLAIMS: 13"),("STATUS103-AUDIT.md","CHANGED: 3"),("STATUS103-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS103-AUDIT.md","67566c6d297be3c4ddb700d1294692d533bcf411"),("STATUS103-AUDIT.md","2026-12-12T05:59:40.386009+02:00"),
 ("RELEASE101-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE101-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE101-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE101-AUDIT.md","CHANGED: 0"),("RELEASE101-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("RELEASE100-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE100-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE100-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE100-AUDIT.md","CHANGED: 0"),("RELEASE100-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("RELEASE99-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE99-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE99-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE99-AUDIT.md","CHANGED: 0"),("RELEASE99-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("acpi/HANGSYNTH94-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH94-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH94-AUDIT.md","SLOT-ORDER-PROVEN"),("acpi/HANGSYNTH94-AUDIT.md","Flash STOP unchanged:"),
 ("acpi/HANGSYNTH93-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH93-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH93-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("acpi/HANGSYNTH92-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH92-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH92-AUDIT.md","SLOT-ORDER-PROVEN"),("acpi/HANGSYNTH92-AUDIT.md","97793941"),
 ("acpi/HANGSYNTH91-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH91-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH91-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHOTOREC18-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC18-AUDIT.md","MemoryBaseAddress="),("PHOTOREC18-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC18-AUDIT.md","67566c6d297be3c4ddb700d1294692d533bcf411"),
 ("PHOTOREC17-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC17-AUDIT.md","MemoryBaseAddress="),
 ("PITGATE18-AUDIT.md","Flash STOP unchanged:"),("PITGATE18-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE18-AUDIT.md","measured-dump-governs"),("PITGATE18-AUDIT.md","67108864"),
 ("PITGATE17-AUDIT.md","Flash STOP unchanged:"),("PITGATE17-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE17-AUDIT.md","measured-dump-governs"),("PITGATE17-AUDIT.md","67108864"),
 ("STOCKSESS19-AUDIT.md","SPEC-CURRENT"),("STOCKSESS19-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHONEREADY19-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY19-AUDIT.md","SPEC-CURRENT"),("PHONEREADY19-AUDIT.md","977939417929662d845c80a97eacc12ce922d913"),
 ("DEVSESS19-AUDIT.md","SPEC-CURRENT"),("DEVSESS19-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS18-AUDIT.md","SPEC-CURRENT"),("DEVSESS18-AUDIT.md","APPLICABLE-4096"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),("OUTCOME-AUDIT.md","PRESENT (landed, 48 lines)"),
 ("PUSH193-AUDIT.md","67566c6d297be3c4ddb700d1294692d533bcf411"),("PUSH193-AUDIT.md","4eb0bd0302050585f76168a26bdf5b7940336770"),
]
AUDIT_TOKENS=[
 "afac6fd4","afac6fd","afac6fd4f94dd2ead073879c58c213d6e3fff67b","67566c6d","67566c6","67566c6d297be3c4ddb700d1294692d533bcf411","4eb0bd03","4eb0bd0","4eb0bd0302050585f76168a26bdf5b7940336770","97793941","9779394","977939417929662d845c80a97eacc12ce922d913","010b8177","010b817","010b8177d0ba24b3c1a23accaa5e1540a7774f51","734e6ab1","734e6ab","734e6ab1271e2e0bb0a49171027612666fdbaa8d","bab4323c","bab4323","bab4323c622dc8e8413d3308c8aab2bbf9b2e344","d89975f1","d89975f","d89975f1b3abdb7c7eabf63c33137f122be85991","6ba012e9","6ba012e","6ba012e9a1378bd96f3a83325801fcd8ab7e1f35","fd10e1ea","fd10e1e","fd10e1ea54a120cda0bdddc00d653707e3d911b4",
 "work: push193 record, status100, release94, health120, assets107, tmpimage95","work: push192 record, status99, release93, health119, assets106, tmpimage94","work: push191 record, status98, release92, health118, assets105, tmpimage93","work: push190 record, status97, release91, health117, assets104, tmpimage92","work: push189 record, status96, release90, health116, assets103, tmpimage91","work: push188 record, status95, release89, health115, assets102, tmpimage90","work: push187 record, status94, release88, health114, assets101, tmpimage89","work: push186 record, status93, release87, health113, assets100, tmpimage88","work: push185 record, status92, release86, health112, assets99, tmpimage87","work: push184 record, status91, release85, health111, assets98, tmpimage86","12 files changed, 2741 insertions(+)","12 files changed, 2625 insertions(+)","12 files changed, 2675 insertions(+)","12 files changed, 2710 insertions(+)","12 files changed, 2635 insertions(+)","12 files changed, 2734 insertions(+)","12 files changed, 2687 insertions(+)","12 files changed, 2692 insertions(+)","12 files changed, 2657 insertions(+)",
 "STATUS103-AUDIT.md` PRESENT settled","RELEASE101-AUDIT.md` PRESENT","HANGSYNTH95-AUDIT.md` ABSENT","PHOTOREC18-AUDIT.md` PRESENT settled","PUSH194-AUDIT.md` ABSENT","PUSH193-AUDIT.md` PRESENT landed","HANGSYNTH94-AUDIT.md` PRESENT settled","RELEASE100-AUDIT.md` PRESENT settled","RELEASE99-AUDIT.md` PRESENT settled","PITGATE18-AUDIT.md` PRESENT settled","PITGATE17-AUDIT.md` PRESENT settled","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","RUNBOOK-CURRENT","PASS-L5","DELTA-ROWS: 1","BLOCKER-REFINED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","BOOT-SIZE-NOT-FOUND","measured-dump-governs","PHOTO-CURRENT","Flash STOP unchanged:",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 3","UNCHANGED: 10","ls-remote origin HEAD = 67566c6d297be3c4ddb700d1294692d533bcf411","remote-equality-token-changed","1 0",
 "8101318656","659398656","8101269504","659349504","-4075520","-4124672","-49152","-12550144","-12308480","-252288","+11059200","8105394176","663474176","-8474624","-8232960","-6176768","+15134720","8113868800","671948800","8113627136","671707136","+2297856","+23609344","+2056192","+23367680","-241664","-21843968","-22118400","8111570944","669650944","8090259456","648339456","-24141824","-21311488","8135712768","693792768","8135987200","694067200","+274432","8139825152","697905152","8139411456","697491456","7441920000","8111595520","8804466688","8331321344","889401344",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","14.41","15.91","14:24","15:54","51867","51881","57282","14.45","15.95","14:26","14:27","15:57","52016","52030","57431","14.49","15.99","14:29","15:59","52166","52180","57581","14.54","16.04","14:32","16:02","52345","52359","57760","14.62","14.63","16.13","14:37","16:07","52639","52653","58054","14.66","14.67","16.17","14:39","14:40","16:10","52787","52801","58202","14.70","16.20","14:41","14:42","16:12","52907","52921","58322","14.74","14.75","16.25","14:44","16:14","53081","53095","58496","53193","58608",
 "2026-12-12T06:02:09.142199+02:00","2026-12-12T06:02:09.844658+02:00","2026-12-12T06:02:09.844789+02:00","2026-12-12T05:59:40.386009+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d",
 "scripts/test-status103.py","scripts/test-status104.py","tmp/phase-status104","tmp/phase-status103","scripts/test-release101.py","scripts/test-release100.py","scripts/test-release99.py","scripts/test-hangsynth94.py","scripts/test-hangsynth93.py","scripts/test-hangsynth92.py","scripts/test-hangsynth91.py","scripts/test-photorec18.py","scripts/test-pitgate18.py","scripts/test-pitgate17.py","scripts/test-devsess19.py","scripts/test-push193.py","scripts/test-phoneready19.py","scripts/test-stocksess19.py",
 "47490","17937","28275","16274","12608","7151","4402","10370","55283","11927","28594","16599","8670","7511","28418","16038","8675","7509","106085","14194","97533","13609","13238","10460","4425","9869","10951","17533","3894",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS103-AUDIT.md","RELEASE101-AUDIT.md","acpi/HANGSYNTH95-AUDIT.md","PHOTOREC18-AUDIT.md","PUSH194-AUDIT.md","acpi/HANGSYNTH94-AUDIT.md","RELEASE100-AUDIT.md","PITGATE18-AUDIT.md","PUSH193-AUDIT.md","PHONEREADY19-AUDIT.md","DEVSESS19-AUDIT.md"]}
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
        photo=open(PHOTO,encoding="utf-8",errors="replace").read() if os.path.lexists(PHOTO) else ""
        print(f"PHOTO_LIVE lines={len(photo.splitlines())} N67108864={photo.count('67108864')} Nfd12={photo.count('fd12')}")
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
