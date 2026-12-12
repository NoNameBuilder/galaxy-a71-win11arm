#!/usr/bin/env python3
"""STATUS194 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS194-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status194")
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
 ("STATUS193-AUDIT.md","6159405056"),("STATUS193-AUDIT.md","CLAIMS: 13"),("STATUS193-AUDIT.md","CHANGED: 2"),("STATUS193-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS193-AUDIT.md","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c"),("STATUS193-AUDIT.md","2026-12-12T10:41:51.504002+02:00"),("STATUS193-AUDIT.md","DISK-GATE FAIL"),("STATUS193-AUDIT.md","6159339520"),("STATUS193-AUDIT.md","6158860288"),
 ("RELEASE224-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE224-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE224-AUDIT.md","CHANGED: 0"),("RELEASE224-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE224-AUDIT.md","389"),
 ("RELEASE223-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE223-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE223-AUDIT.md","CHANGED: 0"),("RELEASE223-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE223-AUDIT.md","389"),
 ("acpi/HANGSYNTH179-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH179-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH179-AUDIT.md","67108864"),("acpi/HANGSYNTH179-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("acpi/HANGSYNTH178-AUDIT.md","READINESS-CHAIN: PASS-L5"),
 ("STOCKSESS48-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS48-AUDIT.md","CP-PRESENT: NO"),("STOCKSESS48-AUDIT.md","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5"),
 ("STOCKSESS47-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHOTOREC44-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC44-AUDIT.md","SPEC-CURRENT"),("PHOTOREC44-AUDIT.md","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c"),("PHOTOREC44-AUDIT.md","efb36023bb45727d245b83479d39736c3a5250cd"),
 ("PITGATE43-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE43-AUDIT.md","Flash STOP unchanged"),("PITGATE43-AUDIT.md","size=389"),
 ("PUSH290-AUDIT.md","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c"),("PUSH290-AUDIT.md","efb36023bb45727d245b83479d39736c3a5250cd"),("PUSH290-AUDIT.md","PUSH289"),
 ("PUSH289-AUDIT.md","efb36023bb45727d245b83479d39736c3a5250cd"),("PUSH289-AUDIT.md","90108f5aabf8acbd276bb27956e3c9510a58f085"),
 ("PUSH288-AUDIT.md","90108f5aabf8acbd276bb27956e3c9510a58f085"),("PUSH288-AUDIT.md","PUSH288"),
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
 "1e2bc1ae","1e2bc1a","1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","c4c2eedf","c4c2eed","c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c","efb36023","efb3602","efb36023bb45727d245b83479d39736c3a5250cd","90108f5a","90108f5","90108f5aabf8acbd276bb27956e3c9510a58f085","02b8b911","02b8b91","02b8b911b30f575552769d24127ce2cc0b00c618","16845090","1684509","168450908fcc009dd38e9354535186e448ae90c5","cf409d2e","cf409d2","cf409d2e149c0891a872f258aa3ba640863dab27","a054e7cb","a054e7c","a054e7cbd894af1e6326720647ec171a6dc00c55","e49d1e39","e49d1e3","e49d1e39c00f724de7ab3d487144a3ec11a6e409","50521830","5052183","5052183091236757247c70d546acdd4816f83e7a",
 "work: push290 record, status192, release191, health217, assets204, tmpimage192","work: push289 record, status191, release190, health216, assets203, tmpimage191","work: push288 record, status191, release189, health215, assets202, tmpimage190","12 files changed, 2337 insertions(+)","12 files changed, 2339 insertions(+)","10 files changed, 1695 insertions(+)",
 "STATUS193-AUDIT.md` PRESENT at snapshot","RELEASE224-AUDIT.md` PRESENT settled","HANGSYNTH180-AUDIT.md` ABSENT at snapshot","STOCKSESS48-AUDIT.md` PRESENT settled","PUSH291-AUDIT.md` ABSENT in-flight","PUSH292-AUDIT.md` ABSENT at snapshot","PUSH290-AUDIT.md` PRESENT in HEAD tree","ASSETS249-AUDIT.md` PRESENT settled","OUTCOME@HEAD","PITGATE43-AUDIT.md` PRESENT settled","HANGSYNTH179-AUDIT.md` PRESENT settled","PHOTOREC44-AUDIT.md` PRESENT settled",
 "OUTCOME-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","READINESS-CHAIN: PASS-L5","BOOT-SIZE-NOT-FOUND","Flash STOP unchanged",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","CHANGED: 0","ls-remote origin HEAD = 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5","0 0",
 "7048273920","-393646080","7048069120","-393850880","7047237632","-394682368","-204800","-1036288","-831488","888868864","888934400","889413632","888664064","888729600","889208832","887832576","887898112","888377344","-191815680","-191807488","-191959040","6159405056","-1282514944","6159339520","-1282580480","6158860288","-1283059712","-65536","7240089600","-201830400","7240081408","-201838592","7240232960","-201687040","-8192","6536937472","-904982528","6483742720","-958177280","6479499264","-962420736","7254343680","-187576320","7263412224","-178507776","7441920000","DISK-GATE FAIL","8111595520","8804466688","DF_FREE 7048273920","8414918276","8414713476","8413881988","972998276","972793476","971961988","1366644356",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","9.70","11.20","9:41","11:11","34903","34917","40318","9.7","11.2","9.75","11.25","9:44","11:14","35084","35098","40499","9.81","9.82","11.32","9:48","11:18","35323","35337","40738","9.86","9.87","11.37","9:51","11:21","35501","35515","40916",
 "2026-12-12T10:44:52.228930+02:00","2026-12-12T10:44:53.358219+02:00","2026-12-12T10:45:01.061536+02:00","2026-12-12T10:41:51.504002+02:00","2026-12-12T10:41:52.205710+02:00","2026-12-12T10:41:59.084619+02:00","2026-12-12T10:37:53.312306+02:00","2026-12-12T10:37:53.981861+02:00","2026-12-12T10:38:09.686903+02:00","2026-12-12T10:39:29.182896+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","164a9f1bf9bc0e9a28a6716861b3c332cae7de00","64a3f6bb3488aabe17a65ede97dee20dfbb6fc82","c1e4b2866d70ee48a71952cf18376cffee6376ec",
 "scripts/test-status194.py","scripts/test-status193.py","scripts/test-release224.py","scripts/test-release223.py","scripts/test-hangsynth180.py","scripts/test-hangsynth179.py","scripts/test-hangsynth178.py","scripts/test-photorec44.py","scripts/test-push291.py","scripts/test-push292.py","scripts/test-push290.py","scripts/test-pitgate43.py","scripts/test-assets249.py","scripts/test-stocksess48.py","tmp/phase-status194","tmp/phase-status193","tmp/phase-release224","tmp/phase-hangsynth180","tmp/phase-hangsynth179","tmp/phase-photorec44","tmp/phase-push291","tmp/phase-push292","tmp/phase-push290","tmp/phase-stocksess48",
 "59005","487","17038","29609","150","14375","29296","14355","69387","240","15514","70750","228","15353","12935","149","7767","4365","10553","9241","185","7935","46357","481","30466","15033","194","11961","4389","10642",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","token form as found `1e2bc1ae`","token form as found `c4c2eedf`","token form as found `efb36023`","token form as found `90108f5a`","token form as found `02b8b911`","token form as found `16845090`","token form as found `cf409d2e`","token form as found `a054e7cb`","token form as found `e49d1e39`","token form as found `50521830`",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS193-AUDIT.md","RELEASE224-AUDIT.md","acpi/HANGSYNTH180-AUDIT.md","STOCKSESS48-AUDIT.md","PUSH291-AUDIT.md","PUSH292-AUDIT.md","PUSH290-AUDIT.md"]}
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
            if in_tok(bi,tok): fails.append(f"live BISECT stale token present: {tok!r}")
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
def in_tok(s,t): return t in s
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
