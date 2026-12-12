#!/usr/bin/env python3
"""STATUS192 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS192-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status192")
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
 ("STATUS191-AUDIT.md","7254343680"),("STATUS191-AUDIT.md","CLAIMS: 13"),("STATUS191-AUDIT.md","CHANGED: 2"),("STATUS191-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS191-AUDIT.md","90108f5aabf8acbd276bb27956e3c9510a58f085"),("STATUS191-AUDIT.md","2026-12-12T10:34:55.061206+02:00"),("STATUS191-AUDIT.md","DISK-GATE FAIL"),("STATUS191-AUDIT.md","7254298624"),("STATUS191-AUDIT.md","7253741568"),
 ("RELEASE221-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE221-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE221-AUDIT.md","CHANGED: 0"),("RELEASE221-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE221-AUDIT.md","389"),("RELEASE221-AUDIT.md","90108f5aabf8acbd276bb27956e3c9510a58f085"),
 ("RELEASE220-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE220-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE220-AUDIT.md","CHANGED: 0"),("RELEASE220-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE220-AUDIT.md","389"),
 ("acpi/HANGSYNTH176-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH176-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH176-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("acpi/HANGSYNTH176-AUDIT.md","67108864"),
 ("PHONEREADY45-AUDIT.md","SPEC-CURRENT"),("PHONEREADY45-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY45-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHONEREADY45-AUDIT.md","389"),("PHONEREADY45-AUDIT.md","90108f5aabf8acbd276bb27956e3c9510a58f085"),
 ("STOCKREADY47-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY47-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY47-AUDIT.md","SUPPLY-SOURCE-FOUND"),("STOCKREADY47-AUDIT.md","CP-PRESENT: NO"),
 ("PITGATE43-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE43-AUDIT.md","Flash STOP unchanged"),("PITGATE43-AUDIT.md","efb36023bb45727d245b83479d39736c3a5250cd"),("PITGATE43-AUDIT.md","90108f5aabf8acbd276bb27956e3c9510a58f085"),("PITGATE43-AUDIT.md","size=389"),
 ("PITGATE42-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE42-AUDIT.md","Flash STOP unchanged:"),
 ("PHOTOREC42-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC42-AUDIT.md","SPEC-CURRENT"),
 ("PUSH289-AUDIT.md","efb36023bb45727d245b83479d39736c3a5250cd"),("PUSH289-AUDIT.md","90108f5aabf8acbd276bb27956e3c9510a58f085"),("PUSH289-AUDIT.md","PUSH289"),
 ("PUSH288-AUDIT.md","90108f5aabf8acbd276bb27956e3c9510a58f085"),("PUSH288-AUDIT.md","PUSH288"),("PUSH288-AUDIT.md","PUSH287"),
 ("PUSH287-AUDIT.md","02b8b911b30f575552769d24127ce2cc0b00c618"),("PUSH287-AUDIT.md","PUSH287"),("PUSH287-AUDIT.md","PUSH286"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
 ("PHOTOREC41-AUDIT.md","PHOTO-CURRENT"),
]
AUDIT_TOKENS=[
 "efb36023","efb3602","efb36023bb45727d245b83479d39736c3a5250cd","90108f5a","90108f5","90108f5aabf8acbd276bb27956e3c9510a58f085","02b8b911","02b8b91","02b8b911b30f575552769d24127ce2cc0b00c618","16845090","1684509","168450908fcc009dd38e9354535186e448ae90c5","cf409d2e","cf409d2","cf409d2e149c0891a872f258aa3ba640863dab27","a054e7cb","a054e7c","a054e7cbd894af1e6326720647ec171a6dc00c55","e49d1e39","e49d1e3","e49d1e39c00f724de7ab3d487144a3ec11a6e409","50521830","5052183","5052183091236757247c70d546acdd4816f83e7a",
 "work: push288 record, status191, release189, health215, assets202, tmpimage190","work: push287 record, status190, release188, health214, assets201, tmpimage189","work: push286 record, status189, release187, health213, assets200, tmpimage188","10 files changed, 1695 insertions(+)","11 files changed, 2132 insertions(+)","12 files changed, 2284 insertions(+)",
 "STATUS191-AUDIT.md` PRESENT at snapshot","RELEASE221-AUDIT.md` PRESENT settled","HANGSYNTH178-AUDIT.md` PRESENT in-flight","PITGATE43-AUDIT.md` PRESENT settled","PUSH290-AUDIT.md` ABSENT in-flight","PUSH289-AUDIT.md` PRESENT settled","PUSH288-AUDIT.md` PRESENT in HEAD tree","PHONEREADY45-AUDIT.md` PRESENT settled","TMPIMAGE258-AUDIT.md` PRESENT settled","OUTCOME@HEAD","PHOTOREC42-AUDIT.md` PRESENT settled","PITGATE42-AUDIT.md` PRESENT settled",
 "OUTCOME-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","READINESS-CHAIN: PASS-L5","BOOT-SIZE-NOT-FOUND","Flash STOP unchanged",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","CHANGED: 0","ls-remote origin HEAD = efb36023bb45727d245b83479d39736c3a5250cd","0 0",
 "7240089600","-201830400","7240081408","-201838592","7240232960","-201687040","-8192","143360","151552","-14254080","-14209024","-13651968","-14262272","-14217216","-13660160","-14110720","-14065664","-13508608","7254343680","-187576320","7254298624","-187621376","7253741568","-188178432","-45056","7263412224","-178507776","7263158272","-178761728","7262523392","-179396608","-253952","7269679104","-172240896","7269523456","-172396544","7268790272","-173129728","-155648","7287611392","-154308608","7287619584","-154300416","7278080000","-163840000","7298789376","-143130624","7441920000","DISK-GATE FAIL","8111595520","8804466688","DF_FREE 7240089600","8606733956","8606725764","8606877316","1366644356",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","9.81","9.82","11.32","9:48","11:18","35323","35337","40738","9.86","9.87","11.37","9:51","11:21","35501","35515","40916","9.835","9.839","11.339","9.93","11.43","9:55","11:25","35742","35756","41157",
 "2026-12-12T10:37:53.312306+02:00","2026-12-12T10:37:53.981861+02:00","2026-12-12T10:38:09.686903+02:00","2026-12-12T10:34:55.061206+02:00","2026-12-12T10:34:55.685316+02:00","2026-12-12T10:35:04.301682+02:00","2026-12-12T10:30:53.843593+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","64a3f6bb3488aabe17a65ede97dee20dfbb6fc82","2ab5a7cca31c789c3e86df70f1ebbaf986885b16",
 "scripts/test-status192.py","scripts/test-status191.py","scripts/test-release221.py","scripts/test-release220.py","scripts/test-hangsynth177.py","scripts/test-phoneready45.py","scripts/test-push289.py","scripts/test-push288.py","scripts/test-push287.py","scripts/test-photorec42.py","scripts/test-pitgate43.py","scripts/test-pitgate42.py","scripts/test-tmpimage258.py","tmp/phase-status192","tmp/phase-status191","tmp/phase-release221","tmp/phase-hangsynth178","tmp/phase-pitgate43","tmp/phase-push290","tmp/phase-push289",
 "56268","474","17109","29653","150","14613","69265","228","9241","185","7935","4213","48","10619","20821","326","4098","58602","212","13589",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","token form as found `efb36023`","token form as found `90108f5a`","token form as found `02b8b911`","token form as found `16845090`","token form as found `cf409d2e`","token form as found `a054e7cb`","token form as found `e49d1e39`","token form as found `50521830`",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS191-AUDIT.md","RELEASE221-AUDIT.md","acpi/HANGSYNTH178-AUDIT.md","PITGATE43-AUDIT.md","PUSH290-AUDIT.md","PUSH289-AUDIT.md","PHONEREADY45-AUDIT.md"]}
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
