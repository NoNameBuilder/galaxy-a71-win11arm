#!/usr/bin/env python3
"""STATUS121 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS121-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status121")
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
 ("STATUS120-AUDIT.md","7962058752"),("STATUS120-AUDIT.md","CLAIMS: 13"),("STATUS120-AUDIT.md","CHANGED: 2"),("STATUS120-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS120-AUDIT.md","253b0e49796818e2684e4449d04b18ab2a030281"),("STATUS120-AUDIT.md","2026-12-12T06:43:28.010887+02:00"),("STATUS120-AUDIT.md","7962034176"),
 ("RELEASE121-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE121-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE121-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE121-AUDIT.md","CHANGED: 0"),("RELEASE121-AUDIT.md","UNCHANGED: 7"),("RELEASE121-AUDIT.md","PHOTO-CURRENT"),
 ("RELEASE120-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE120-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE120-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE120-AUDIT.md","CHANGED: 0"),("RELEASE120-AUDIT.md","UNCHANGED: 7"),
 ("RELEASE119-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE119-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE119-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE119-AUDIT.md","CHANGED: 0"),("RELEASE119-AUDIT.md","UNCHANGED: 7"),
 ("RELEASE118-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE118-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE118-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE118-AUDIT.md","CHANGED: 0"),("RELEASE118-AUDIT.md","UNCHANGED: 7"),
 ("acpi/HANGSYNTH110-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH110-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("acpi/HANGSYNTH109-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH109-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH108-AUDIT.md","READINESS-CHAIN: PASS-L5"),
 ("PHOTOREC22-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC22-AUDIT.md","a978ebad7b1bcfffa6ca84c35cf84f5949951e99"),
 ("PHOTOREC21-AUDIT.md","PHOTO-CURRENT"),
 ("PITGATE21-AUDIT.md","Flash STOP unchanged:"),("PITGATE21-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE21-AUDIT.md","measured-dump-governs"),("PITGATE21-AUDIT.md","67108864"),("PITGATE21-AUDIT.md","size=389"),
 ("PITGATE20-AUDIT.md","Flash STOP unchanged:"),("PITGATE20-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE20-AUDIT.md","measured-dump-governs"),("PITGATE20-AUDIT.md","67108864"),
 ("DEVSESS23-AUDIT.md","SPEC-CURRENT"),("DEVSESS23-AUDIT.md","455ac0a32fe78e7f2d379f28f5c4575b286f9230"),
 ("STOCKREADY25-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY25-AUDIT.md","STALE: 0"),("STOCKREADY25-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKREADY24-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY24-AUDIT.md","STALE: 0"),("STOCKREADY24-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHOTOREC19-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC19-AUDIT.md","MemoryBaseAddress="),("PHOTOREC19-AUDIT.md","Exception at"),
 ("PHONEREADY24-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY24-AUDIT.md","STALE: 0"),
 ("PHONEREADY23-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY23-AUDIT.md","STALE: 0"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
 ("PUSH210-AUDIT.md","a978ebad7b1bcfffa6ca84c35cf84f5949951e99"),("PUSH210-AUDIT.md","253b0e49796818e2684e4449d04b18ab2a030281"),
 ("PUSH209-AUDIT.md","a978ebad7b1bcfffa6ca84c35cf84f5949951e99"),("PUSH209-AUDIT.md","fba9b95da71113e90fa38c6813ecdde2b51949cd"),
 ("PUSH208-AUDIT.md","fba9b95da71113e90fa38c6813ecdde2b51949cd"),("PUSH208-AUDIT.md","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510"),
]
AUDIT_TOKENS=[
 "9b829430","9b82943","9b82943028066302ccad63b343d586807c9932da","253b0e49","253b0e4","253b0e49796818e2684e4449d04b18ab2a030281","a978ebad","a978eba","a978ebad7b1bcfffa6ca84c35cf84f5949951e99","fba9b95d","fba9b95","fba9b95da71113e90fa38c6813ecdde2b51949cd","ee6509f2","ee6509f","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510","8418d2bc","8418d2b","8418d2bc6359b623c503d46559228c1565f6ea1f","455ac0a3","455ac0a","455ac0a32fe78e7f2d379f28f5c4575b286f9230","ae81de85","ae81de8","ae81de85c30e2a5265484745f43c100df4dfb82a",
 "work: push210 record, status117, release111, health137, assets124, tmpimage112","work: push209 record, status116, release110, health136, assets123, tmpimage111","work: push208 record, status115, release109, health135, assets122, tmpimage110","work: push207 record, status114, release108, health134, assets121, tmpimage109","work: push206 record, status113, release107, health133, assets120, tmpimage108","work: push205 record, status112, release106, health132, assets119, tmpimage107","work: push204 record, status111, release105, health131, assets118, tmpimage106","work: push203 record, status110, release104, health130, assets117, tmpimage105","12 files changed, 3086 insertions(+)","12 files changed, 2992 insertions(+)",
 "STATUS120-AUDIT.md` PRESENT settled","RELEASE121-AUDIT.md` PRESENT in-flight","HANGSYNTH110-AUDIT.md` PRESENT in-flight","STOCKREADY26-AUDIT.md` ABSENT at snapshot","PUSH211-AUDIT.md` ABSENT at snapshot","PHONEREADY24-AUDIT.md` PRESENT settled","RELEASE120-AUDIT.md` PRESENT settled","PUSH210-AUDIT.md` PRESENT landed","PHOTOREC22-AUDIT.md` PRESENT settled","RELEASE119-AUDIT.md` PRESENT settled","STOCKREADY25-AUDIT.md` PRESENT settled","PITGATE21-AUDIT.md` PRESENT settled","PHONEREADY23-AUDIT.md` PRESENT settled","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","measured-dump-governs","PHOTO-CURRENT","Flash STOP unchanged:",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = 9b82943028066302ccad63b343d586807c9932da","0 0",
 "7951450112","509530112","7951278080","509358080","-10608640","-10584064","-10780672","-10576096","-172032","7962058752","520138752","7962034176","520114176","-24576","7966957568","525037568","7966904320","524984320","-53248","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","13.68","15.18","13:40","15:10","49241","49255","54656","13.72","15.22","13:43","15:13","49388","49402","54803","13.74","13.75","15.25","13:44","15:14","49478","49492","54893",
 "2026-12-12T06:45:55.192645+02:00","2026-12-12T06:45:56.161430+02:00","2026-12-12T06:43:28.010887+02:00","2026-12-12T06:43:28.924130+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","97e32623652e8305d9e172ac9746c4f7ea77f63f",
 "scripts/test-status120.py","scripts/test-status121.py","tmp/phase-status121","tmp/phase-status120","scripts/test-release121.py","scripts/test-release120.py","scripts/test-release119.py","scripts/test-release118.py","scripts/test-hangsynth110.py","scripts/test-stockready26.py","scripts/test-push211.py","scripts/test-phoneready24.py","scripts/test-hangsynth109.py","scripts/test-photorec22.py","scripts/test-photorec21.py","scripts/test-pitgate21.py","scripts/test-push210.py","scripts/test-push209.py","scripts/test-push208.py","scripts/test-stockready25.py","scripts/test-stockready24.py","scripts/test-phoneready23.py","scripts/test-photorec19.py","scripts/test-pitgate19.py","scripts/test-stockready19.py",
 "tmp/phase-release121","tmp/phase-hangsynth110","tmp/phase-stockready26","tmp/phase-push211","tmp/phase-release120","tmp/phase-release119","tmp/phase-hangsynth109","tmp/phase-photorec22","tmp/phase-push210","tmp/phase-push209","tmp/phase-release118","tmp/phase-push208","tmp/phase-stockready25","tmp/phase-pitgate21","tmp/phase-phoneready24",
 "48714","17293","28703","15784","54322","10436","10929","28540","15663","10027","10848","4446","10638","4480","10670","12133","7033","27975","15558","53276","10166","9931","10655","11845","10146","8601","7574","11859","7025","26208","14940",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","brief-expected start token `253b0e49`",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS120-AUDIT.md","RELEASE121-AUDIT.md","acpi/HANGSYNTH110-AUDIT.md","STOCKREADY26-AUDIT.md","PUSH211-AUDIT.md","RELEASE120-AUDIT.md","PHONEREADY24-AUDIT.md","PUSH210-AUDIT.md"]}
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
