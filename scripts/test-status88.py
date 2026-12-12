#!/usr/bin/env python3
"""STATUS88 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS88-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status88")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
DOWNLOADS="/home/signalss/Downloads"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
SOURCES=[
 ("STATUS87-AUDIT.md","8242966528"),("STATUS87-AUDIT.md","CHANGED: 2"),("STATUS87-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS87-AUDIT.md","8f8701d67909d456afa73c868cc72b939420fab1"),("STATUS87-AUDIT.md","CLAIMS: 13"),("STATUS87-AUDIT.md","CHAIN-L5=PASS-BUILD"),("STATUS87-AUDIT.md","8242544640"),
 ("RELEASE82-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE82-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE82-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE82-AUDIT.md","CHANGED: 0"),("RELEASE82-AUDIT.md","SPEC-CURRENT"),("RELEASE82-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE82-AUDIT.md","G2-NOT-LANDED"),("RELEASE82-AUDIT.md","PIT-BOOT-OVERSIZE"),
 ("RELEASE81-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE81-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE81-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE81-AUDIT.md","CHANGED: 0"),("RELEASE81-AUDIT.md","RUNBOOK-CURRENT"),("RELEASE81-AUDIT.md","PHOTO-CURRENT"),
 ("STOCKREADY14-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY14-AUDIT.md","SPEC-CURRENT"),("STOCKREADY14-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY14-AUDIT.md","CP-PRESENT: NO"),
 ("PHOTOREC13-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC13-AUDIT.md","8f8701d67909d456afa73c868cc72b939420fab1"),("PHOTOREC13-AUDIT.md","8f8701d"),("PHOTOREC13-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC13-AUDIT.md","MemoryBaseAddress="),
 ("PITGATE13-AUDIT.md","Flash STOP unchanged:"),("PITGATE13-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE13-AUDIT.md","size=389"),("PITGATE13-AUDIT.md","measured-dump-governs"),("PITGATE13-AUDIT.md","edfd92234d65c254de5f243a84cb297ac6d8d1f9"),("PITGATE13-AUDIT.md","67108864"),
 ("PUSH180-AUDIT.md","8f7c5182865b59b64c8642c014e6b6817e86bc23"),("PUSH180-AUDIT.md","PUSH180-AUDIT"),
 ("PUSH179-AUDIT.md","8f8701d67909d456afa73c868cc72b939420fab1"),("PUSH179-AUDIT.md","edfd92234d65c254de5f243a84cb297ac6d8d1f9"),("PUSH179-AUDIT.md","work: push178 record, status85, release79, health105, assets92, tmpimage80"),("PUSH179-AUDIT.md","2578 insertions"),
 ("acpi/HANGSYNTH78-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH78-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH78-AUDIT.md","1366644356"),("acpi/HANGSYNTH78-AUDIT.md","2026-12-12T20:26:37+02:00"),("acpi/HANGSYNTH78-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH77-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH77-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH77-AUDIT.md","1366644356"),("acpi/HANGSYNTH77-AUDIT.md","2026-12-12T20:26:37+02:00"),("acpi/HANGSYNTH77-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH76-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH76-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH76-AUDIT.md","1366644356"),("acpi/HANGSYNTH76-AUDIT.md","2026-12-12T20:26:37+02:00"),
 ("acpi/HANGSYNTH75-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH75-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH75-AUDIT.md","1366644356"),("acpi/HANGSYNTH75-AUDIT.md","2026-12-12T20:26:37+02:00"),
 ("PHOTOREC12-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC12-AUDIT.md","OUTCOME-CURRENT"),("PHOTOREC12-AUDIT.md","SPEC-CURRENT"),("PHOTOREC12-AUDIT.md","af53e403713e7e749e434890088656a83caba748"),("PHOTOREC12-AUDIT.md","PRESENT (landed, 48 lines)"),("PHOTOREC12-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PITGATE12-AUDIT.md","Flash STOP unchanged:"),("PITGATE12-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE12-AUDIT.md","size=389"),("PITGATE12-AUDIT.md","measured-dump-governs"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","SUPPLY-SOURCE-FOUND"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("PHONE-READY.md","_meta_OS13"),
 ("BISECT-PROTOCOL.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md",AP_META),("BISECT-PROTOCOL.md",GATE_LINE),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("FD12BUILD-AUDIT.md","853c87ce"),
 ("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","PRESENT (landed, 48 lines)"),("OUTCOME-AUDIT.md","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"),
]
AUDIT_TOKENS=[
 "de394836","de39483","de3948362bd730439c2c831342b6714c22606d04","8f7c5182","8f7c518","8f7c5182865b59b64c8642c014e6b6817e86bc23","8f8701d6","8f8701d","8f8701d67909d456afa73c868cc72b939420fab1","edfd9223","edfd922","edfd92234d65c254de5f243a84cb297ac6d8d1f9","a98e535f","a98e535","a98e535f2469e7af21b3d5e37414e3c68392b586","af53e403","af53e40","af53e403713e7e749e434890088656a83caba748","ee07a9ba","ee07a9b","ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a","32c1a8d8","32c1a8d","32c1a8d8a76c0588da8f17704df887df88386cb4","43107844","4310784","43107844183c2db253e5dc80dbba13461bbedc7f","d658c63b","d658c63","d658c63bb6397e1021b272e12fea61d62c19354b","d4e3dd06","d4e3dd0","d4e3dd061f59b11c9003feb315d0917d55b0ca76","d6082534","d608253","d6082534691f6b80a3ef6f6f07087d28ff6b56cb","093a3aec","093a3ae","093a3aec29c966d0f660da13fcca2df228e27078","be06d14c","be06d14","be06d14c86055b5476bb9d2747a003d036633f9b","833de04f","833de04","833de04f4028ba68b1c5e0a9177dd7489f63cb5b","e2f0f378","e2f0f37","e2f0f378e48cb02227fdeff5a667e41b9a825358","091054c9","091054c","091054c9523f6d7ae5a0162f50cc8c838f351d98",
 "work: push180 record, status87, release81, health107, assets94, tmpimage82","work: push179 record, status86, release80, health106, assets93, tmpimage81","work: push178 record, status85, release79, health105, assets92, tmpimage80","work: push177 record, status84, release78, health104, assets91, tmpimage79","work: push176 record, status83, release77, health103, assets90, tmpimage78","work: push175 record, status82, release76, health102, assets89, tmpimage77","work: push174 record, status81, release74, health101, assets88, tmpimage76","work: push173 record, status80, release73, health100, assets87, tmpimage75","work: push172 record, status79, release72, health99, assets86, tmpimage74","12 files changed, 2638 insertions(+), 0 deletions(-)","12 files changed, 2578 insertions(+), 0 deletions(-)","12 files changed, 2553 insertions(+), 0 deletions(-)","12 files changed, 2528 insertions(+), 0 deletions(-)","12 files changed, 2682 insertions(+), 0 deletions(-)","12 files changed, 2630 insertions(+), 0 deletions(-)","12 files changed, 2629 insertions(+), 0 deletions(-)","12 files changed, 2667 insertions(+), 0 deletions(-)","12 files changed, 2782 insertions(+), 0 deletions(-)",
 "RELEASE82-AUDIT.md` PRESENT","acpi/HANGSYNTH79-AUDIT.md` ABSENT","STOCKREADY14-AUDIT.md` PRESENT","PUSH181-AUDIT.md` ABSENT","RELEASE81-AUDIT.md` PRESENT committed","acpi/HANGSYNTH78-AUDIT.md` PRESENT","PUSH180-AUDIT.md` PRESENT committed","STATUS87-AUDIT.md` PRESENT committed","STATUS86-AUDIT.md` PRESENT committed","RELEASE80-AUDIT.md` PRESENT committed","OUTCOME@HEAD",
 "OUTCOME-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT","PASS-L5","DELTA-ROWS: 1","BLOCKER-REFINED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","BOOT-SIZE-NOT-FOUND","measured-dump-governs","PHOTO-CURRENT","Flash STOP unchanged:",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 3","UNCHANGED: 10","ls-remote origin HEAD = 8f7c5182865b59b64c8642c014e6b6817e86bc23","1 0",
 "8217337856","775417856","-25628672","8217268224","775348224","-69632","-25206784","-25698304","-25276416","8242966528","801046528","-5816320","8242544640","800624640","-421888","-6238208","-6123520","-5701632","8248782848","806862848","-8351744","8248668160","806748160","-114688","-8466432","-8273920","-8159232","8257134592","815214592","-10215424","8256942080","815022080","-192512","-10407936","-10252288","-10059776","8267350016","825430016","-6418432","8267194368","825274368","-6508544","-6574080","-6352896","8273768448","831848448","-10358784","8273702912","831782912","-65536","-10424320","-10412032","-10346496","8284127232","842207232","-6340608","8284114944","842194944","-12288","-6180864","-6168576","8290467840","848547840","-13148160","8290295808","848375808","-172032","-13320192","-12423168","-12251136","8303616000","861696000","-897024","8316026880","874106880","8315568128","873648128","8320053248","878133248","8319918080","877998080","7441920000","8111595520","8804466688","8331321344","889401344",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","15.09","15.10","16.60","15:05","16:35","54338","54352","59753","15.16","16.66","15:09","16:39","54564","54578","59979","15.19","15.20","16.70","15:11","16:41","54690","54704","60105","15.23","16.73","15:13","16:43","54824","54838","60239","15.27","16.77","15:15","15:16","16:46","54956","54970","60371","15.31","15.32","16.82","15:18","15:19","16:49","55128","55142","60543",
 "2026-12-12T05:20:58.222520+02:00","2026-12-12T05:20:59.462762+02:00","2026-12-12T05:17:12.747636+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d",
 "7b70828602a3dac31f27ec8492a25db3e172f710","6ad5395962ed78cd09d421be550d528974305ce1","1f255d64814d55500c1d948f61b2e22b00007d0f","2041b86f1d5eec20a83aa014823c0ef985eba8b3","17a0ef91a86c250bc5fe68d9020729af75bbca4a",
 "scripts/test-status87.py","scripts/test-status88.py","52461","28768","9207","28360","72116","3896","17648","15439","9228","15420","23141","10077",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS87-AUDIT.md","RELEASE82-AUDIT.md","acpi/HANGSYNTH79-AUDIT.md","STOCKREADY14-AUDIT.md","PUSH181-AUDIT.md","RELEASE81-AUDIT.md","acpi/HANGSYNTH78-AUDIT.md","PUSH180-AUDIT.md"]}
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
