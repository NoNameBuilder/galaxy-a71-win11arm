#!/usr/bin/env python3
"""STATUS185 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS185-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status185")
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
 ("STATUS184-AUDIT.md","7323852800"),("STATUS184-AUDIT.md","CLAIMS: 13"),("STATUS184-AUDIT.md","CHANGED: 2"),("STATUS184-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS184-AUDIT.md","48c0dff12bbf47398384741b8a6b48fd0dbf271b"),("STATUS184-AUDIT.md","2026-12-12T10:10:45.075459+02:00"),("STATUS184-AUDIT.md","DISK-GATE FAIL"),
 ("RELEASE209-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE209-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE209-AUDIT.md","CHANGED: 0"),("RELEASE209-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE209-AUDIT.md","389"),("RELEASE209-AUDIT.md","SPEC-CURRENT"),
 ("RELEASE208-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE208-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE208-AUDIT.md","CHANGED: 0"),("RELEASE208-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE208-AUDIT.md","389"),
 ("RELEASE207-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE207-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE207-AUDIT.md","CHANGED: 0"),("RELEASE207-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH169-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH169-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH169-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH169-AUDIT.md","67108864"),
 ("acpi/HANGSYNTH168-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH168-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH168-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH167-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH167-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH167-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS43-AUDIT.md","SPEC-CURRENT"),("DEVSESS43-AUDIT.md","PHOTO-CURRENT"),("DEVSESS43-AUDIT.md","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a"),("DEVSESS43-AUDIT.md","67108864"),("DEVSESS43-AUDIT.md","size=389"),
 ("DEVSESS42-AUDIT.md","SPEC-CURRENT"),("DEVSESS42-AUDIT.md","PHOTO-CURRENT"),
 ("PITGATE40-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE40-AUDIT.md","Flash STOP unchanged:"),
 ("PITGATE39-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE39-AUDIT.md","Flash STOP unchanged:"),
 ("PHOTOREC40-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC40-AUDIT.md","SPEC-CURRENT"),
 ("PHOTOREC38-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC38-AUDIT.md","SPEC-CURRENT"),
 ("STOCKREADY45-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY45-AUDIT.md","CP-PRESENT: NO"),
 ("PHONEREADY42-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY42-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY42-AUDIT.md","SPEC-CURRENT"),
 ("PUSH281-AUDIT.md","48c0dff12bbf47398384741b8a6b48fd0dbf271b"),("PUSH281-AUDIT.md","PUSH281"),("PUSH281-AUDIT.md","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a"),
 ("PUSH280-AUDIT.md","b8c0526d6b57ea861315a1d973c8a16d2bd278f4"),("PUSH280-AUDIT.md","PUSH280"),("PUSH280-AUDIT.md","48c0dff12bbf47398384741b8a6b48fd0dbf271b"),
 ("PUSH279-AUDIT.md","8b5323cad066a27b19a7bdfde76b8de566e48cd6"),("PUSH279-AUDIT.md","PUSH279"),("PUSH279-AUDIT.md","b8c0526d6b57ea861315a1d973c8a16d2bd278f4"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 "b8ef0e6e","b8ef0e6","b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","48c0dff1","48c0dff","48c0dff12bbf47398384741b8a6b48fd0dbf271b","b8c0526d","b8c0526","b8c0526d6b57ea861315a1d973c8a16d2bd278f4","8b5323ca","8b5323c","8b5323cad066a27b19a7bdfde76b8de566e48cd6","812d238c","812d238","812d238c0b2a8b1291003bcd96236df9684fac51","a46b3071","a46b307","a46b3071d168a57264537c157d3ee805ef354f69","b87a07d6","b87a07d","b87a07d649c86db12d5c660d68a6fdccafe02101","303e8202","303e820","303e82028936ecff8c1f0aa0588822cfece1d4ce","6fcbe888","6fcbe88","6fcbe888d16a76a77953317f0918697dbc47a608","665422da","665422d","665422da681519d4ce2d3dd39496efdf21e08213","046a34b9","046a34b","046a34b9228f93cce79e75a876f78657bfd7aa2c","cc7d3b72","cc7d3b7","cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502","45a46e7e","45a46e7","45a46e7e0153881456d57857bda42b5ddef50dfe","264f7b62","264f7b6","264f7b626ea32d810e3d61b95503499060a5b7e9","5f90a4ac","5f90a4a","5f90a4accbfacb0f80ce26c36d89a0763f912228","8aa079a3","8aa079a","8aa079a3f3e44afeeba4351f2322b1c39e68e6ea","feb60d10","feb60d1","feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","f84f38cf","f84f38c","f84f38cf356fcb10d8dc0ec121b129b1e02f12b5","9e99e450","9e99e45","9e99e450a89a692f4df4c74cdd0f9071b978b7bf","c2f0b33f","c2f0b33","c2f0b33ff3276807a9fe69e0d1c612009b6a37a1","0a1a50d0","0a1a50d","0a1a50d0490fe816f3232a587f84af70e4927d56","fc7953ca","fc7953c","fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","45cb0983","45cb098","45cb09838371c3630578f654411dc52fe5c5a62e","15b63f70","15b63f7","15b63f7062dd51c688103bc94a31935d64574298","284f6d29","284f6d2","284f6d29fdc953532a21600ef5806147f109bac4","602e99cc","602e99c","602e99cc7348bc19f929ecffda51e51e50c3ee0b",
 "work: push280 record, status183, release181, health207, assets194, tmpimage182","work: push279 record, status182, release180, health206, assets193, tmpimage181","work: push278 record, status181, release179, health205, assets192, tmpimage180","12 files changed, 2276 insertions(+)","12 files changed, 2287 insertions(+)","12 files changed, 2295 insertions(+)",
 "STATUS184-AUDIT.md` PRESENT settled","RELEASE209-AUDIT.md` PRESENT at snapshot","HANGSYNTH169-AUDIT.md` PRESENT at snapshot","DEVSESS43-AUDIT.md` PRESENT settled","PUSH282-AUDIT.md` ABSENT at snapshot","RELEASE208-AUDIT.md` PRESENT settled","HANGSYNTH168-AUDIT.md` PRESENT settled","HANGSYNTH167-AUDIT.md` PRESENT settled","STOCKREADY45-AUDIT.md` PRESENT settled","PHONEREADY42-AUDIT.md` PRESENT settled","DEVSESS42-AUDIT.md` PRESENT settled","PUSH281-AUDIT.md` PRESENT settled","PUSH280-AUDIT.md` PRESENT in HEAD tree","PUSH279-AUDIT.md` PRESENT in HEAD tree","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","READINESS-CHAIN: PASS-L5","BOOT-SIZE-NOT-FOUND","Flash STOP unchanged:","Flash STOP unchanged",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","CHANGED: 0","ls-remote origin HEAD = b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a","0 0",
 "7316209664","-125710336","7315722240","-126197760","7315185664","-126734336","-7643136","-487424","-1024000","-536576","-8130560","-8073216","-7749632","-8667136","-8609792","-8286208","-7585792","-7262208","7323852800","-118067200","7323795456","-118124544","7323471872","-118448128","-57344","7331414016","-110505984","7349268480","-92651520","7367811072","-74108928","7380021248","-61898752","7396315136","-45604864","7441920000","DISK-GATE FAIL","8111595520","8804466688","DF_FREE 7316209664","8681830020","8682854020","8682366596","1366644356",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","10.21","10.22","11.72","10:12","10:13","11:43","36766","36780","42181","10.26","11.77","10:15","11:46","36951","36965","42366","10.31","11.81","10:18","11:48","37118","37132","42533","10.36","11.86","10:21","11:51","37297","37311","42712","10.49","10.50","12.00","10:29","11:59","37772","37786","43187","10.56","10.57","12.07","10:33","10:34","12:04","38027","38041","43442",
 "2026-12-12T10:13:50.353016+02:00","2026-12-12T10:13:51.385420+02:00","2026-12-12T10:13:57.894544+02:00","2026-12-12T10:10:45.075459+02:00","2026-12-12T10:10:46.002978+02:00","2026-12-12T10:10:51.335221+02:00","2026-12-12T10:07:58.614983+02:00","2026-12-12T10:04:59.809156+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","112eaaefc98e25ff85bbadc9353628599e94ccfd","fe53d515b7ee089e5cd5bd3d40409f37980e5a58","55577f05aa3cd9cf927039dad09f91953f2f0fcb",
 "scripts/test-status185.py","scripts/test-status184.py","tmp/phase-status185","tmp/phase-status184","tmp/phase-push282","tmp/phase-release209","tmp/phase-hangsynth169","tmp/phase-devsess43","RELEASE209","PUSH282","HANGSYNTH169","DEVSESS43","scripts/test-release209.py","scripts/test-release208.py","scripts/test-hangsynth169.py","scripts/test-hangsynth168.py","scripts/test-devsess43.py","scripts/test-devsess42.py","scripts/test-push282.py","scripts/test-push281.py","scripts/test-push280.py","scripts/test-push279.py",
 "63064","19674","496","30647","152","15190","53382","210","31372","153","15289","68341","18102","247","60337","229","9593","128","12609","154","20497","166","7117","4361","10437","4394","10553","50","4345","10500","9719","12337","9517","8113","189","20015","6940","160","64232","19391","498",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","token form as found `b8ef0e6e`","token form as found `48c0dff1`","token form as found `b8c0526d`","token form as found `8b5323ca`","token form as found `812d238c`","token form as found `a46b3071`","token form as found `b87a07d6`","token form as found `303e8202`",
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
        else: print(f"SOURCE {rel} token={tok!r} present={tok in c}") if False else None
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS184-AUDIT.md","RELEASE209-AUDIT.md","RELEASE208-AUDIT.md","acpi/HANGSYNTH169-AUDIT.md","acpi/HANGSYNTH168-AUDIT.md","DEVSESS43-AUDIT.md","DEVSESS42-AUDIT.md","PUSH282-AUDIT.md","PUSH281-AUDIT.md","PUSH280-AUDIT.md","PUSH279-AUDIT.md","STOCKREADY45-AUDIT.md","PHONEREADY42-AUDIT.md"]}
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
