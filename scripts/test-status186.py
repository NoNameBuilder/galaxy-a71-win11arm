#!/usr/bin/env python3
"""STATUS186 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS186-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status186")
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
 ("STATUS185-AUDIT.md","7316209664"),("STATUS185-AUDIT.md","CLAIMS: 13"),("STATUS185-AUDIT.md","CHANGED: 2"),("STATUS185-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS185-AUDIT.md","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a"),("STATUS185-AUDIT.md","2026-12-12T10:13:50.353016+02:00"),("STATUS185-AUDIT.md","DISK-GATE FAIL"),
 ("RELEASE210-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE210-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE210-AUDIT.md","CHANGED: 0"),("RELEASE210-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE210-AUDIT.md","389"),("RELEASE210-AUDIT.md","SPEC-CURRENT"),
 ("RELEASE209-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE209-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE209-AUDIT.md","CHANGED: 0"),("RELEASE209-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE209-AUDIT.md","389"),
 ("acpi/HANGSYNTH170-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH170-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH170-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH170-AUDIT.md","67108864"),
 ("acpi/HANGSYNTH169-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH169-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH169-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("STOCKREADY46-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY46-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY46-AUDIT.md","CP-PRESENT: NO"),("STOCKREADY46-AUDIT.md","5052183091236757247c70d546acdd4816f83e7a"),
 ("STOCKREADY45-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY45-AUDIT.md","CP-PRESENT: NO"),
 ("DEVSESS43-AUDIT.md","SPEC-CURRENT"),("DEVSESS43-AUDIT.md","PHOTO-CURRENT"),("DEVSESS43-AUDIT.md","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a"),("DEVSESS43-AUDIT.md","67108864"),("DEVSESS43-AUDIT.md","size=389"),
 ("DEVSESS42-AUDIT.md","SPEC-CURRENT"),("DEVSESS42-AUDIT.md","PHOTO-CURRENT"),
 ("PITGATE40-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE40-AUDIT.md","Flash STOP unchanged:"),
 ("PITGATE39-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE39-AUDIT.md","Flash STOP unchanged:"),
 ("PHOTOREC41-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC41-AUDIT.md","SPEC-CURRENT"),
 ("PHOTOREC40-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC40-AUDIT.md","SPEC-CURRENT"),
 ("PHONEREADY42-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY42-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY42-AUDIT.md","SPEC-CURRENT"),
 ("PUSH282-AUDIT.md","5052183091236757247c70d546acdd4816f83e7a"),("PUSH282-AUDIT.md","PUSH282"),("PUSH282-AUDIT.md","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a"),
 ("PUSH281-AUDIT.md","48c0dff12bbf47398384741b8a6b48fd0dbf271b"),("PUSH281-AUDIT.md","PUSH281"),("PUSH281-AUDIT.md","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a"),
 ("PUSH280-AUDIT.md","b8c0526d6b57ea861315a1d973c8a16d2bd278f4"),("PUSH280-AUDIT.md","PUSH280"),("PUSH280-AUDIT.md","48c0dff12bbf47398384741b8a6b48fd0dbf271b"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
 ("STATUS184-AUDIT.md","7323852800"),("STATUS184-AUDIT.md","CLAIMS: 13"),("STATUS184-AUDIT.md","CHANGED: 2"),("STATUS184-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS184-AUDIT.md","48c0dff12bbf47398384741b8a6b48fd0dbf271b"),("STATUS184-AUDIT.md","DISK-GATE FAIL"),
]
AUDIT_TOKENS=[
 "e49d1e39","e49d1e3","e49d1e39c00f724de7ab3d487144a3ec11a6e409","50521830","5052183","5052183091236757247c70d546acdd4816f83e7a","b8ef0e6e","b8ef0e6","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","48c0dff1","48c0dff","48c0dff12bbf47398384741b8a6b48fd0dbf271b","b8c0526d","b8c0526","b8c0526d6b57ea861315a1d973c8a16d2bd278f4",
 "work: push282 record, status185, release183, health209, assets196, tmpimage184","work: push281 record, status184, release182, health208, assets195, tmpimage183","work: push280 record, status183, release181, health207, assets194, tmpimage182","work: push279 record, status182, release180, health206, assets193, tmpimage181","work: push278 record, status181, release179, health205, assets192, tmpimage180","12 files changed, 2330 insertions(+)","12 files changed, 2293 insertions(+)","12 files changed, 2276 insertions(+)",
 "STATUS185-AUDIT.md` PRESENT in HEAD tree","RELEASE210-AUDIT.md` PRESENT settled","HANGSYNTH170-AUDIT.md` PRESENT settled","STOCKREADY46-AUDIT.md` PRESENT settled","PUSH283-AUDIT.md` ABSENT at snapshot","RELEASE209-AUDIT.md` PRESENT settled","HANGSYNTH169-AUDIT.md` PRESENT settled","DEVSESS43-AUDIT.md` PRESENT settled","PUSH282-AUDIT.md` PRESENT in HEAD tree","PUSH281-AUDIT.md` PRESENT in HEAD tree","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","READINESS-CHAIN: PASS-L5","BOOT-SIZE-NOT-FOUND","Flash STOP unchanged",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","CHANGED: 0","ls-remote origin HEAD = e49d1e39c00f724de7ab3d487144a3ec11a6e409","0 0",
 "7303778304","-138141696","7281745920","-160174080","7305224192","-136695808","-12431360","-22032384","1445888","3478272","-34463744","-33976320","-33442432","-10985472","-10950148","-10781472","-11943936","-11407360","7316209664","-125710336","7315722240","-126197760","7315185664","-126734336","-487424","7323852800","-118067200","7441920000","DISK-GATE FAIL","8111595520","8804466688","DF_FREE 7303778304","8671869548","8670422660","8648390276","1366644356",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","10.16","11.66","10:09","11:39","36571","36585","41986","10.21","10.22","11.72","10:12","10:13","11:43","36766","36780","42181","10.26","11.77","10:15","11:46","36951","36965","42366",
 "2026-12-12T10:17:05.524639+02:00","2026-12-12T10:17:06.403259+02:00","2026-12-12T10:17:10.158036+02:00","2026-12-12T10:13:50.353016+02:00","2026-12-12T10:13:51.385420+02:00","2026-12-12T10:13:57.894544+02:00","2026-12-12T10:10:45.075459+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","1e46fad97718346b9b387f81d8d95794298ef291","8594851944f624bd4e845c80e2f2696ce0f94d31","783b85abf3ffcb62c220a28f1a96e02348a40428",
 "scripts/test-status186.py","scripts/test-status185.py","scripts/test-release210.py","scripts/test-hangsynth170.py","scripts/test-stockready46.py","scripts/test-push283.py","scripts/test-release209.py","scripts/test-hangsynth169.py","scripts/test-devsess43.py","scripts/test-push282.py","scripts/test-push281.py","scripts/test-status184.py","tmp/phase-status186","tmp/phase-status185","tmp/phase-push283","tmp/phase-release210","tmp/phase-hangsynth170","tmp/phase-stockready46","RELEASE210","PUSH283","HANGSYNTH170","STOCKREADY46","DEVSESS43",
 "64058","19705","500","30323","153","15759","50260","196","12929","9594","130","9493","30647","152","15190","53651","210","14573","4374","10345","4361","10437","20497","166","7117","63064","496","19674",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","token form as found `e49d1e39`","token form as found `50521830`","token form as found `b8ef0e6e`","token form as found `48c0dff1`","token form as found `b8c0526d`",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS185-AUDIT.md","RELEASE210-AUDIT.md","RELEASE209-AUDIT.md","acpi/HANGSYNTH170-AUDIT.md","acpi/HANGSYNTH169-AUDIT.md","STOCKREADY46-AUDIT.md","DEVSESS43-AUDIT.md","PUSH283-AUDIT.md","PUSH282-AUDIT.md","PUSH281-AUDIT.md","PUSH280-AUDIT.md","STOCKREADY45-AUDIT.md","PHONEREADY42-AUDIT.md"]}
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
