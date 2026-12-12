#!/usr/bin/env python3
"""STATUS174 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS174-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status174")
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
 ("STATUS173-AUDIT.md","7476113408"),("STATUS173-AUDIT.md","CLAIMS: 13"),("STATUS173-AUDIT.md","CHANGED: 2"),("STATUS173-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS173-AUDIT.md","feb60d108e2e7c20cf703b6fd4b6ed97dd92158b"),("STATUS173-AUDIT.md","2026-12-12T09:05:41.622533+02:00"),
 ("RELEASE194-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE194-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE194-AUDIT.md","CHANGED: 0"),("RELEASE194-AUDIT.md","SPEC-CURRENT"),("RELEASE194-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE194-AUDIT.md","Flash STOP unchanged"),
 ("RELEASE191-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE191-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE191-AUDIT.md","CHANGED: 0"),("RELEASE191-AUDIT.md","SPEC-CURRENT"),("RELEASE191-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE191-AUDIT.md","Flash STOP unchanged"),
 ("RELEASE190-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE190-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE190-AUDIT.md","CHANGED: 0"),("RELEASE190-AUDIT.md","RUNBOOK-CURRENT"),("RELEASE190-AUDIT.md","SPEC-CURRENT"),("RELEASE190-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE190-AUDIT.md","Flash STOP unchanged"),
 ("RELEASE189-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE189-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE189-AUDIT.md","CHANGED: 0"),
 ("acpi/HANGSYNTH157-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH157-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH157-AUDIT.md","PHOTO-CURRENT"),("acpi/HANGSYNTH157-AUDIT.md","RUNBOOK-CURRENT"),("acpi/HANGSYNTH157-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH157-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH155-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH155-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH155-AUDIT.md","PHOTO-CURRENT"),("acpi/HANGSYNTH155-AUDIT.md","RUNBOOK-CURRENT"),
 ("acpi/HANGSYNTH154-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH154-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH154-AUDIT.md","PHOTO-CURRENT"),("acpi/HANGSYNTH154-AUDIT.md","RUNBOOK-CURRENT"),
 ("acpi/HANGSYNTH151-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH151-AUDIT.md","Flash STOP unchanged"),("acpi/HANGSYNTH151-AUDIT.md","PHOTO-CURRENT"),("acpi/HANGSYNTH151-AUDIT.md","RUNBOOK-CURRENT"),
 ("PITGATE35-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE35-AUDIT.md","Flash STOP unchanged:"),("PITGATE35-AUDIT.md","SPEC-CURRENT"),
 ("PUSH267-AUDIT.md","8aa079a3f3e44afeeba4351f2322b1c39e68e6ea"),("PUSH267-AUDIT.md","PUSH266-AUDIT.md"),
 ("PUSH268-AUDIT.md","5f90a4accbfacb0f80ce26c36d89a0763f912228"),("PUSH268-AUDIT.md","PUSH267-AUDIT.md"),
 ("PUSH264-AUDIT.md","9e99e450a89a692f4df4c74cdd0f9071b978b7bf"),("PUSH264-AUDIT.md","PUSH263-AUDIT.md"),
 ("PHOTOREC36-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC36-AUDIT.md","SPEC-CURRENT"),("PHOTOREC36-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHOTOREC35-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC35-AUDIT.md","OUTCOME-CURRENT"),
 ("PHONEREADY37-AUDIT.md","PHOTO-CURRENT"),("PHONEREADY37-AUDIT.md","SPEC-CURRENT"),("PHONEREADY37-AUDIT.md","RUNBOOK-CURRENT"),
 ("STOCKREADY41-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY41-AUDIT.md","SUPPLY-SOURCE-FOUND"),("STOCKREADY41-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY41-AUDIT.md","SPEC-CURRENT"),("STOCKREADY41-AUDIT.md","CP-PRESENT: NO"),
 ("STOCKREADY40-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY40-AUDIT.md","STALE: 0"),("STOCKREADY40-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY40-AUDIT.md","SUPPLY-SOURCE-FOUND"),
 ("STOCKSESS39-AUDIT.md","SPEC-CURRENT"),("STOCKSESS39-AUDIT.md","RUNBOOK-CURRENT"),("STOCKSESS39-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS39-AUDIT.md","SUPPLY-SOURCE-FOUND"),("STOCKSESS39-AUDIT.md","STALE: 0"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 "264f7b62","264f7b6","264f7b626ea32d810e3d61b95503499060a5b7e9","5f90a4ac","5f90a4a","5f90a4accbfacb0f80ce26c36d89a0763f912228","8aa079a3","8aa079a","8aa079a3f3e44afeeba4351f2322b1c39e68e6ea","feb60d10","feb60d1","feb60d108e2e7c20cf703b6fd4b6ed97dd92158b","f84f38cf","f84f38c","f84f38cf356fcb10d8dc0ec121b129b1e02f12b5","9e99e450","9e99e45","9e99e450a89a692f4df4c74cdd0f9071b978b7bf","c2f0b33f","c2f0b33","c2f0b33ff3276807a9fe69e0d1c612009b6a37a1","0a1a50d0","0a1a50d","0a1a50d0490fe816f3232a587f84af70e4927d56","fc7953ca","fc7953c","fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466","45cb0983","45cb098","45cb09838371c3630578f654411dc52fe5c5a62e","15b63f70","15b63f7","15b63f7062dd51c688103bc94a31935d64574298","284f6d29","284f6d2","284f6d29fdc953532a21600ef5806147f109bac4",
 "work: push267 record, status173, release168, health194, assets181, tmpimage169","work: push266 record, status173, release167, health193, assets180, tmpimage168","work: push265 record, status172, release166, health192, assets179, tmpimage167","12 files changed, 2403 insertions(+)","10 files changed, 1822 insertions(+)","12 files changed, 2401 insertions(+)",
 "STATUS173-AUDIT.md` PRESENT settled","RELEASE195-AUDIT.md` ABSENT at snapshot","RELEASE194-AUDIT.md` PRESENT settled","HANGSYNTH158-AUDIT.md` PRESENT at snapshot","STOCKSESS40-AUDIT.md` ABSENT at snapshot","PUSH269-AUDIT.md` ABSENT at snapshot","PUSH267-AUDIT.md` PRESENT in HEAD tree","PUSH268-AUDIT.md` PRESENT settled","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","Flash STOP unchanged:","Flash STOP unchanged","STALE: 0",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","CHANGED: 0","ls-remote origin HEAD = 264f7b626ea32d810e3d61b95503499060a5b7e9","0 0",
 "7436283904","-5636096","7435612160","-6307840","-39829504","-39735296","-55697408","-671744","-94208","+4096","-540672","-266240","-630784","7476113408","34193408","7476019200","34099200","7491981312","50061312","7493537792","51617792","7493541888","51621888","7511392256","69472256","7510851584","68931584","7514079232","72159232","7527329792","85409792","7529488384","87568384","7535403008","93483008","7441920000","7439142912","-2777088","DISK-GATE FAIL","8111595520","8804466688","DF_FREE 7436283904",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","10.94","12.44","10:56","12:26","39381","39395","44796","11.35","12.85","11:20","11:21","12:51","40854","40868","46269","11.38","11.39","12.89","11:22","11:23","12:53","40977","40991","46392","11.44","11.45","12.95","11:26","12:56","41191","41205","46606",
 "2026-12-12T09:30:15.856260+02:00","2026-12-12T09:30:17.316112+02:00","2026-12-12T09:05:41.622533+02:00","2026-12-12T09:05:42.547506+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","13aeb042a64339f27abf0fa887126d6c3539b33d","d43e008b586abcf58671b01a938c322fb686f4b8",
 "scripts/test-status174.py","scripts/test-status173.py","tmp/phase-status174","tmp/phase-status173","scripts/test-release195.py","scripts/test-release194.py","scripts/test-release191.py","scripts/test-release190.py","scripts/test-hangsynth158.py","scripts/test-hangsynth157.py","scripts/test-hangsynth155.py","scripts/test-hangsynth154.py","scripts/test-hangsynth151.py","scripts/test-stockready41.py","scripts/test-stockready40.py","scripts/test-stocksess40.py","scripts/test-stocksess39.py","scripts/test-phoneready37.py","scripts/test-push269.py","scripts/test-push268.py","scripts/test-push267.py","scripts/test-push264.py","scripts/test-pitgate35.py","scripts/test-photorec36.py","scripts/test-photorec35.py",
 "51137","17697","471","30265","15843","163","16620","75997","262","69055","13845","241","13232","10401","164","4223","10506","30079","15818","162","9111","7798","10772","10181","530","12692","7600","12411","7446","12446","11133","144",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","token form as found `264f7b62`","token form as found `5f90a4ac`","token form as found `8aa079a3`","token form as found `feb60d10`","token form as found `f84f38cf`",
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
        gate_verdict="PASS" if free>=GATE else "FAIL"
        print(f"DISK_GATE_LIVE free={free} gate={GATE} margin={free-GATE} verdict={gate_verdict} (snapshot-only, not asserted; gate watch)")
        names=sorted(os.listdir(FEEDS)) if os.path.isdir(FEEDS) else []
        p8=os.path.join(FEEDS,"mu_basecore-8f10084c"); target=os.readlink(p8) if os.path.islink(p8) else "-"
        gf=os.path.join(p8,"BaseTools/Source/C/bin/GenFw")
        gfs=os.path.join(p8,"BaseTools/Source/Python/GenFds/FfsInfStatement.py"); sec=os.path.join(p8,"BaseTools/Source/Python/GenFds/Section.py")
        r09=os.path.join(OUT,"Mu-a71-boot-r09rev.img"); fd12=os.path.join(OUT,"Mu-a71-boot12-fd12.img")
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS173-AUDIT.md","RELEASE195-AUDIT.md","RELEASE194-AUDIT.md","acpi/HANGSYNTH158-AUDIT.md","STOCKSESS40-AUDIT.md","PUSH269-AUDIT.md","PUSH267-AUDIT.md"]}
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
