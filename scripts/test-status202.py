#!/usr/bin/env python3
"""STATUS202 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS202-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status202")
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
 ("STATUS201-AUDIT.md","6503727104"),("STATUS201-AUDIT.md","CLAIMS: 13"),("STATUS201-AUDIT.md","CHANGED: 2"),("STATUS201-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS201-AUDIT.md","5a9f9a653b970576cb4b732a6039686bdcc1090d"),("STATUS201-AUDIT.md","2026-12-12T12:10:51.998525+02:00"),("STATUS201-AUDIT.md","DISK-GATE FAIL"),("STATUS201-AUDIT.md","6503718912"),("STATUS201-AUDIT.md","6497648640"),
 ("RELEASE238-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE238-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE238-AUDIT.md","CHANGED: 0"),("RELEASE238-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE238-AUDIT.md","389"),
 ("RELEASE237-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE237-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE237-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE237-AUDIT.md","389"),
 ("acpi/HANGSYNTH187-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH187-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH187-AUDIT.md","67108864"),("acpi/HANGSYNTH187-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("acpi/HANGSYNTH186-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH186-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("STOCKREADY52-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY52-AUDIT.md","STALE: 0"),("STOCKREADY52-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY52-AUDIT.md","SUPPLY-SOURCE-FOUND"),
 ("STOCKREADY51-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY51-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("DEVSESS48-AUDIT.md","SPEC-CURRENT"),("DEVSESS48-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("DEVSESS48-AUDIT.md","83b26d76eb5294a1666d985582b7bcd3c1f9f8b2"),("DEVSESS48-AUDIT.md","size=389"),
 ("PHOTOREC47-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC47-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC47-AUDIT.md","SPEC-CURRENT"),
 ("PHOTOREC46-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC46-AUDIT.md","SPEC-CURRENT"),
 ("PITGATE45-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE45-AUDIT.md","Flash STOP unchanged"),("PITGATE45-AUDIT.md","size=389"),
 ("PUSH299-AUDIT.md","78804753edcc5090b748c4ad85ee2f88d1893a62"),("PUSH299-AUDIT.md","PUSH299"),("PUSH299-AUDIT.md","5a9f9a653b970576cb4b732a6039686bdcc1090d"),
 ("PUSH298-AUDIT.md","78804753"),("PUSH298-AUDIT.md","PUSH298"),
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
 '5a9f9a65','5a9f9a6','5a9f9a653b970576cb4b732a6039686bdcc1090d',
 '22f5a828','22f5a82','22f5a8287764be60913a0e1199ef5286bfdf9cb9',
 '78804753','7880475','78804753edcc5090b748c4ad85ee2f88d1893a62',
 '1da7ca69','1da7ca6','1da7ca692e6807399931b205906b8fea4625cb73',
 'e28abd0a','e28abd0','e28abd0a2b9e58a7cf0b262728c19a219999fe2e',
 '1c025a60','83b26d76','052739ac','2651c077',
 'work: push299 record, status201, release200, health226, assets213, tmpimage201',
 'work: push298 record, status200, release199, health225, assets212, tmpimage200',
 'work: push297 record, status199, release198, health224, assets211, tmpimage199',
 'work: push296 record, status198, release197, health223, assets210, tmpimage198',
 'work: push295 record, status197, release196, health222, assets209, tmpimage197',
 '12 files changed, 2453 insertions(+)','12 files changed, 2511 insertions(+)','12 files changed, 2713 insertions(+)',
 'STATUS201-AUDIT.md` PRESENT settled',
 'RELEASE238-AUDIT.md` PRESENT at snapshot','RELEASE237-AUDIT.md` PRESENT settled',
 'HANGSYNTH187-AUDIT.md` PRESENT settled','HANGSYNTH186-AUDIT.md` PRESENT settled',
 'STOCKREADY52-AUDIT.md` PRESENT at snapshot worktree','STOCKREADY51-AUDIT.md` PRESENT settled',
 'PHOTOREC47-AUDIT.md` PRESENT at snapshot worktree','PHOTOREC46-AUDIT.md` PRESENT settled',
 'PUSH300-AUDIT.md` ABSENT','PUSH299-AUDIT.md` PRESENT','PUSH298-AUDIT.md` PRESENT in HEAD',
 'ASSETS249-AUDIT.md` PRESENT settled','PITGATE45-AUDIT.md` PRESENT settled','OUTCOME@HEAD',
 'OUTCOME-CURRENT','SPEC-CURRENT','PHOTO-CURRENT','RUNBOOK-CURRENT','PASS-L5','CHAIN-STATE-CHANGED: 0',
 'PASS: 0 BLOCKED: 7','READINESS-CHAIN: PRESENT-L1-L5','READINESS-CHAIN: PASS-L5','BOOT-SIZE-NOT-FOUND','Flash STOP unchanged',
 'SLOT-ORDER-PROVEN','WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN','APPLICABLE-4096','BOOT_bytes=67108864','8388608',
 'e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb','v0.2.0-alpha-absent','v0.1.0-alpha-302-g5a9f9a6','v0.1.0-alpha-303-g22f5a82','https://github.com/NoNameBuilder/galaxy-a71-win11arm.git',
 'CLAIMS: 13','CHANGED: 2','UNCHANGED: 11','CHANGED: 0',
 'ls-remote origin HEAD = 5a9f9a653b970576cb4b732a6039686bdcc1090d','0 0','1 0',
 '6450642944','-991277056','6450638848','-991281152','6434578432','-1007341568','6447140864','-994779136','-4096','-16064512','-16060416','-3502080','-3497984','12562432',
 '-53084160','-53088256','-53080064','-69148672','-56586240',
 '6503727104','-938192896','6503718912','-938201088','6485250048','-956669952','6497648640','-944271360','-8192',
 '6536937472','-904982528','7441920000','DISK-GATE FAIL',
 '8111595520','8804466688','DF_FREE 6450642944','7817287300','7817283204','7801222788','7813785220','375367300','375363204','359302788','371865220','912529028','1366644356',
 '2026-12-12T20:26:37+02:00','2026-12-12T20:26:51+02:00','2026-12-12T21:56:52+02:00',
 '8.21','8.22','9.72','8:12','8:13','9:43','29571','29585','34986','8.25','9.76','8.26','8.27','9.77','8:15','9:45','29744','29758','35159',
 '2026-12-12T12:13:45.017851+02:00','2026-12-12T12:13:45.681036+02:00','2026-12-12T12:13:55.346943+02:00','2026-12-12T12:13:56.808638+02:00',
 '2026-12-12T12:10:51.998525+02:00','2026-12-12T12:10:52.915151+02:00','2026-12-12T12:11:06.153108+02:00','2026-12-12T12:11:06.699130+02:00',
 'mu_basecore-8f10084c','mu_basecore-89034cbb','readlink=mu_basecore-89034cbb','lexists=True',
 'CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS','FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE','SYMLINK_CREATED=1','FETCH_ATTEMPT=0',
 'CHAIN-L5=PASS-BUILD','CHAIN-L4=PRESENT-BUILD','CHAIN-L5-FD12=PRESENT-PASS',
 'CP/CSC user-supply-needed','CP/CSC missing (source found)','no photo received/transcribed','size=389','mtime_ns=1797012606081462440','photo/PIT-device','size-GO ≠ flash GO',
 '1953befa2a331ecf11a21f11f513eff956205fe3','0c4f678d3deea7d79aa92280b68e416903f8e75c','a53d838467c59777db39af1beebf2a6fb5510557',
 'bdc8512f8e3482f7e1c735caa514d038946376c6','74611f380e021ed249bc37bda2df85a14659f77d',
 'scripts/test-status202.py','scripts/test-status201.py','scripts/test-release238.py','scripts/test-release237.py',
 'scripts/test-hangsynth187.py','scripts/test-hangsynth186.py','scripts/test-stockready52.py','scripts/test-photorec47.py','scripts/test-photorec46.py',
 'scripts/test-push300.py','scripts/test-push299.py','scripts/test-push298.py','scripts/test-assets249.py','scripts/test-devsess48.py',
 'tmp/phase-status202','tmp/phase-status201','tmp/phase-release238','tmp/phase-hangsynth187','tmp/phase-stockready52','tmp/phase-push300','tmp/phase-push299',
 '60023','471','16672','30060','153','14700','57206','230','12716','11370','161','10365','4650','10600','29863','68940','9941','46357','481','30466',
 'CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5',
 'slot readiness 2/4','DL_CP_CSC_DXB1_COUNT=0','335784','56034','6664','1564672','1533952',
 'token form as found `5a9f9a65`','token form as found `22f5a828`','token form as found `78804753`','token form as found `1da7ca69`','token form as found `e28abd0a`','token form as found `1c025a60`','token form as found `83b26d76`',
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS201-AUDIT.md","RELEASE238-AUDIT.md","acpi/HANGSYNTH187-AUDIT.md","STOCKREADY52-AUDIT.md","PUSH300-AUDIT.md","PUSH299-AUDIT.md"]}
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
