#!/usr/bin/env python3
"""STATUS129 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS129-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status129")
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
 ("STATUS128-AUDIT.md","7881793536"),("STATUS128-AUDIT.md","CLAIMS: 13"),("STATUS128-AUDIT.md","CHANGED: 2"),("STATUS128-AUDIT.md","UNCHANGED: 11"),("STATUS128-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS128-AUDIT.md","e276c21e949809d542cccb3b30e7c306f558fbc9"),("STATUS128-AUDIT.md","2026-12-12T07:03:46.382250+02:00"),("STATUS128-AUDIT.md","439873536"),
 ("RELEASE133-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE133-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE133-AUDIT.md","SPEC-CURRENT"),
 ("RELEASE132-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE132-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("acpi/HANGSYNTH117-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH117-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH117-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("acpi/HANGSYNTH117-AUDIT.md","SPEC-CURRENT"),
 ("PUSH218-AUDIT.md","debe2b90149ce9f3cb9ed2e55775b64c36700bc6"),("PUSH218-AUDIT.md","e276c21e949809d542cccb3b30e7c306f558fbc9"),("PUSH218-AUDIT.md","work: push217 record"),
 ("RELEASE131-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE131-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE131-AUDIT.md","SPEC-CURRENT"),
 ("RELEASE130-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE130-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE130-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE130-AUDIT.md","CHANGED: 0"),("RELEASE130-AUDIT.md","UNCHANGED: 7"),
 ("acpi/HANGSYNTH116-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH116-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH116-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("acpi/HANGSYNTH116-AUDIT.md","SPEC-CURRENT"),
 ("acpi/HANGSYNTH115-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH115-AUDIT.md","PASS: 0 BLOCKED: 7"),
 ("STOCKSESS27-AUDIT.md","SPEC-CURRENT"),("STOCKSESS27-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS27-AUDIT.md","e276c21e949809d542cccb3b30e7c306f558fbc9"),
 ("PHONEREADY26-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY26-AUDIT.md","SPEC-CURRENT"),("PHONEREADY26-AUDIT.md","15978e1ad645d28ea456b66d77dfd1746214739e"),
 ("DEVSESS26-AUDIT.md","SPEC-CURRENT"),("DEVSESS26-AUDIT.md","21075aadaf61351bb5a35ae4a086986483411e1b"),
 ("DEVSESS25-AUDIT.md","SPEC-CURRENT"),
 ("PUSH217-AUDIT.md","15978e1ad645d28ea456b66d77dfd1746214739e"),("PUSH217-AUDIT.md","e276c21e949809d542cccb3b30e7c306f558fbc9"),("PUSH217-AUDIT.md","15978e1a"),
 ("PUSH216-AUDIT.md","15978e1ad645d28ea456b66d77dfd1746214739e"),("PUSH216-AUDIT.md","21075aadaf61351bb5a35ae4a086986483411e1b"),
 ("PUSH215-AUDIT.md","21075aadaf61351bb5a35ae4a086986483411e1b"),("PUSH215-AUDIT.md","9f1a63bbc616fb0cc4f5dc882052480826226c56"),
 ("PUSH214-AUDIT.md","9f1a63bbc616fb0cc4f5dc882052480826226c56"),("PUSH214-AUDIT.md","009c477a449a1fbaadc9e71482cc885f16ab98ff"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 "debe2b90","debe2b9","debe2b90149ce9f3cb9ed2e55775b64c36700bc6","e276c21e","e276c21","e276c21e949809d542cccb3b30e7c306f558fbc9","15978e1a","15978e1","15978e1ad645d28ea456b66d77dfd1746214739e","21075aad","21075aa","21075aadaf61351bb5a35ae4a086986483411e1b","9f1a63bb","9f1a63b","9f1a63bbc616fb0cc4f5dc882052480826226c56","009c477a","009c477","009c477a449a1fbaadc9e71482cc885f16ab98ff","437b933c","437b933","437b933caa2ab39f2e68739c390f9240540a5a6b","9b829430","9b82943","9b82943028066302ccad63b343d586807c9932da","253b0e49","253b0e4","253b0e49796818e2684e4449d04b18ab2a030281","a978ebad","a978eba","a978ebad7b1bcfffa6ca84c35cf84f5949951e99","fba9b95d","fba9b95","fba9b95da71113e90fa38c6813ecdde2b51949cd","ee6509f2","ee6509f","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510","8418d2bc","8418d2b","8418d2bc6359b623c503d46559228c1565f6ea1f","455ac0a3","455ac0a","455ac0a32fe78e7f2d379f28f5c4575b286f9230","ae81de85","ae81de8","ae81de85c30e2a5265484745f43c100df4dfb82a","4481fe66","4481fe6","4481fe66e71a1f7cd4d0548ef80120da930c76ce","5fa9171a","5fa9171","5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e",
 "work: push217 record, status124, release118, health144, assets131, tmpimage119","work: push216 record, status123, release117, health143, assets130, tmpimage118","work: push215 record, status122, release116, health142, assets129, tmpimage117","12 files changed, 2733 insertions(+)","12 files changed, 2836 insertions(+)",
 "STATUS128-AUDIT.md` PRESENT settled","RELEASE133-AUDIT.md` PRESENT in-flight at snapshot","RELEASE132-AUDIT.md` PRESENT settled","HANGSYNTH117-AUDIT.md` PRESENT settled","DEVSESS27-AUDIT.md` ABSENT at snapshot","PUSH218-AUDIT.md` PRESENT settled","RELEASE131-AUDIT.md` PRESENT settled","HANGSYNTH116-AUDIT.md` PRESENT settled","STOCKSESS27-AUDIT.md` PRESENT settled","PUSH217-AUDIT.md` PRESENT settled","PUSH216-AUDIT.md` PRESENT settled","RELEASE130-AUDIT.md` PRESENT settled","HANGSYNTH115-AUDIT.md` PRESENT settled","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","PHOTO-CURRENT","Flash STOP unchanged:",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = debe2b90149ce9f3cb9ed2e55775b64c36700bc6","0 0",
 "7874326528","432406528","7874228224","432308224","-7467008","-7565312","-7254016","-7352320","-98304","7881793536","439873536","7881580544","439660544","-212992","7890370560","448450560","7890354176","448434176","-16384","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","13.35","14.85","13:20","13:21","14:51","48048","48062","53463","13.38","14.88","13:22","13:23","14:53","48169","48183","53584","13.43","14.93","13:25","14:55","48331","48345","53746",
 "2026-12-12T07:05:48.308067+02:00","2026-12-12T07:05:49.284565+02:00","2026-12-12T07:03:46.382250+02:00","2026-12-12T07:03:47.066335+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","ef21358a3c69f7d883cccc623c1265a41437753e","177c29616a178727da33a15658939dc9608bb96a","d60894809bc1ee851d1192ff4852a9d9af41cb6b",
 "scripts/test-status128.py","scripts/test-status129.py","tmp/phase-status129","tmp/phase-status128","scripts/test-release133.py","scripts/test-release132.py","scripts/test-release131.py","scripts/test-release130.py","scripts/test-hangsynth117.py","scripts/test-hangsynth116.py","scripts/test-hangsynth115.py","scripts/test-stocksess27.py","scripts/test-phoneready26.py","scripts/test-devsess26.py","scripts/test-push218.py","scripts/test-push217.py","scripts/test-push216.py","scripts/test-push215.py",
 "tmp/phase-release133","tmp/phase-release132","tmp/phase-release131","tmp/phase-hangsynth117","tmp/phase-hangsynth116","tmp/phase-stocksess27","tmp/phase-phoneready26","tmp/phase-devsess26","tmp/phase-push218","tmp/phase-push217","tmp/phase-devsess27","tmp/phase-push216","tmp/phase-release130","tmp/phase-hangsynth115","tmp/phase-push215",
 "48774","16649","27890","56608","12496","4395","10721","29451","15889","30343","15919","52697","11203","12591","9729","4593","10914","4977","11194","30623","18583","67930","12040","4768","10939",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","brief-expected start token `e276c21e`",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS128-AUDIT.md","RELEASE133-AUDIT.md","acpi/HANGSYNTH117-AUDIT.md","DEVSESS27-AUDIT.md","PUSH218-AUDIT.md"]}
        pit_size=os.path.getsize(PIT) if os.path.lexists(PIT) else "-"; pit_entries="-"
        if os.path.lexists(PIT) and os.path.getsize(PIT)<=4096: pit_entries=open(PIT,encoding="utf-8",errors="replace").read(4096).count("Entry #")
        print(f"LIVE DF_FREE {free} (snapshot-only, not asserted) FEEDS_COUNT {len(names)} FEEDS {names} 8f_islink={os.path.islink(p8)} readlink={target} "
              f"GenFw_size={os.path.getsize(gf) if os.path.lexists(gf) else '-'} Ffs={os.path.getsize(gfs) if os.path.lexists(gfs) else '-'} Sec={os.path.getsize(sec) if os.path.lexists(sec) else '-'} "
              f"r09rev_size={os.path.getsize(r09) if os.path.lexists(r09) else '-'} boot12fd12_size={os.path.getsize(fd12) if os.path.lexists(fd12) else '-'} "
              f"PIT_GATE lexists={os.path.lexists(PIT)} size={pit_size} entry_count={pit_entries} SIBS_AT_SNAPSHOT_NOW {sibs} (snapshot-only, not asserted; RELEASE133 in-flight at snapshot)")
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
