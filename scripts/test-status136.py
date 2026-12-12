#!/usr/bin/env python3
"""STATUS136 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS136-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status136")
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
 ("STATUS135-AUDIT.md","7773982720"),("STATUS135-AUDIT.md","CLAIMS: 13"),("STATUS135-AUDIT.md","CHANGED: 2"),("STATUS135-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS135-AUDIT.md","74dc6b17baab25dfb168ef098eaaa00c2b8c5807"),("STATUS135-AUDIT.md","2026-12-12T07:23:59.451360+02:00"),("STATUS135-AUDIT.md","332062720"),
 ("RELEASE142-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE142-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE142-AUDIT.md","SPEC-CURRENT"),("RELEASE142-AUDIT.md","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8"),
 ("RELEASE141-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE141-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE141-AUDIT.md","SPEC-CURRENT"),
 ("acpi/HANGSYNTH123-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH123-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH123-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("acpi/HANGSYNTH123-AUDIT.md","Flash STOP unchanged:"),
 ("acpi/HANGSYNTH122-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH122-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH122-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("acpi/HANGSYNTH122-AUDIT.md","Flash STOP unchanged:"),
 ("DEVSESS28-AUDIT.md","SPEC-CURRENT"),
 ("STOCKSESS29-AUDIT.md","RUNBOOK-CURRENT"),("STOCKSESS29-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS29-AUDIT.md","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8"),("STOCKSESS29-AUDIT.md","ec580bf3"),
 ("PUSH225-AUDIT.md","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8"),("PUSH225-AUDIT.md","ec580bf3"),("PUSH225-AUDIT.md","74dc6b17baab25dfb168ef098eaaa00c2b8c5807"),
 ("PUSH224-AUDIT.md","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8"),("PUSH224-AUDIT.md","b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f"),
 ("PUSH223-AUDIT.md","b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f"),("PUSH223-AUDIT.md","48d610439d81755b8c3f5e5fc09e04e59b72aecb"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 "178e7745","178e774","178e77456dd6293acb52d7cb56d6aca2bd24464a","74dc6b17","74dc6b1","74dc6b17baab25dfb168ef098eaaa00c2b8c5807","ec580bf3","ec580bf","ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8","b0ba53a8","b0ba53a","b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f","48d61043","48d6104","48d610439d81755b8c3f5e5fc09e04e59b72aecb",
 "work: push225 record, status132, release126, health152, assets139, tmpimage127","work: push224 record, status131, release125, health151, assets138, tmpimage126","work: push223 record, status130, release124, health150, assets137, tmpimage125","work: push222 record, status129, release123, health149, assets136, tmpimage124","12 files changed, 2871 insertions(+)","12 files changed, 2828 insertions(+)","12 files changed, 2801 insertions(+)","12 files changed, 2881 insertions(+)",
 "STATUS135-AUDIT.md` PRESENT settled","RELEASE143-AUDIT.md` ABSENT at snapshot","HANGSYNTH124-AUDIT.md` ABSENT at snapshot","DEVSESS29-AUDIT.md` ABSENT at snapshot","PUSH226-AUDIT.md` ABSENT at snapshot","RELEASE142-AUDIT.md` PRESENT settled","HANGSYNTH123-AUDIT.md` PRESENT settled","STOCKSESS29-AUDIT.md` PRESENT settled","PUSH225-AUDIT.md` PRESENT settled","PUSH224-AUDIT.md` PRESENT settled","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","Flash STOP unchanged:",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = 178e77456dd6293acb52d7cb56d6aca2bd24464a","0 0",
 "7801589760","359669760","7801315328","359395328","+27607040","+27332608","-3993600","-4268032","-274432","7773982720","332062720","7805583360","363663360","+31600640","7822286848","380366848","-65536","7830462464","388542464","+61440","7846547456","404627456","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","13.02","13.03","14.53","13:01","14:31","46881","46895","52296","13.04","13.05","14.55","13:02","14:32","46957","46971","52372","13.10","13.11","14.61","13:06","14:36","47174","47188","52589","13.14","13.15","14.65","13:08","14:38","47320","47334","52735",
 "2026-12-12T07:25:14.474302+02:00","2026-12-12T07:25:15.290057+02:00","2026-12-12T07:23:59.451360+02:00","2026-12-12T07:24:00.217538+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","24bb7572a843c827306711dc87f5a9901e4c9cdd","3eef9b3fb224499ea6b60c43d9131e8ae1769c7d","1dbe6851acbb6e81c668874f48f97532598ae211",
 "scripts/test-status136.py","scripts/test-status135.py","tmp/phase-status136","tmp/phase-status135","scripts/test-release142.py","scripts/test-hangsynth123.py","scripts/test-devsess28.py","scripts/test-stocksess29.py","scripts/test-push225.py","scripts/test-push224.py","scripts/test-push223.py",
 "tmp/phase-release143","tmp/phase-hangsynth124","tmp/phase-devsess29","tmp/phase-push226","tmp/phase-release142","tmp/phase-hangsynth123","tmp/phase-stocksess29","tmp/phase-push225","tmp/phase-push224",
 "42122","15382","27078","14876","104981","18079","18853","6477","14054","10198","4322","10476","4574","10658","4713",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","brief-expected start token `74dc6b17`","token form as found `74dc6b17`","token form as found `178e7745`","token form as found `ec580bf3`",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS135-AUDIT.md","RELEASE143-AUDIT.md","RELEASE142-AUDIT.md","acpi/HANGSYNTH124-AUDIT.md","acpi/HANGSYNTH123-AUDIT.md","DEVSESS29-AUDIT.md","DEVSESS28-AUDIT.md","STOCKSESS29-AUDIT.md","PUSH226-AUDIT.md","PUSH225-AUDIT.md","PUSH224-AUDIT.md"]}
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
