#!/usr/bin/env python3
"""STATUS156 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS156-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status156")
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
 ("STATUS155-AUDIT.md","7627038720"),("STATUS155-AUDIT.md","CLAIMS: 13"),("STATUS155-AUDIT.md","CHANGED: 2"),("STATUS155-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS155-AUDIT.md","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef"),("STATUS155-AUDIT.md","2026-12-12T08:18:49.091463+02:00"),
 ("RELEASE171-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE171-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE171-AUDIT.md","CHANGED: 0"),("RELEASE171-AUDIT.md","CHAIN-L5-FD12=PRESENT-PASS"),
 ("RELEASE170-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE170-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE169-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE169-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("acpi/HANGSYNTH142-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH142-AUDIT.md","Flash STOP unchanged:"),
 ("acpi/HANGSYNTH141-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH141-AUDIT.md","Flash STOP unchanged:"),
 ("STOCKREADY37-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY37-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY37-AUDIT.md","STALE: 0"),
 ("STOCKREADY36-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY36-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHONEREADY34-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY34-AUDIT.md","PHOTO-CURRENT"),
 ("PHONEREADY33-AUDIT.md","RUNBOOK-CURRENT"),
 ("DEVSESS34-AUDIT.md","SPEC-CURRENT"),
 ("STOCKSESS34-AUDIT.md","SPEC-CURRENT"),("STOCKSESS34-AUDIT.md","STALE: 0"),("STOCKSESS34-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("PHOTOREC31-AUDIT.md","PHOTO-CURRENT"),
 ("PITGATE31-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE31-AUDIT.md","Flash STOP unchanged:"),("PITGATE31-AUDIT.md","size=389"),
 ("PITGATE30-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE30-AUDIT.md","Flash STOP unchanged:"),("PITGATE30-AUDIT.md","size=389"),
 ("PUSH247-AUDIT.md","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef"),("PUSH247-AUDIT.md","80fde4b4462bc844b062c417a60634980ff70c55"),
 ("PUSH246-AUDIT.md","80fde4b4462bc844b062c417a60634980ff70c55"),("PUSH246-AUDIT.md","ceb62d3"),
 ("PUSH245-AUDIT.md","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4"),("PUSH245-AUDIT.md","49b2ba07352a89f295970abaac9808fe93c69c1d"),
 ("PUSH244-AUDIT.md","49b2ba07352a89f295970abaac9808fe93c69c1d"),("PUSH244-AUDIT.md","43511cb63f493157bea60e95539d6c957073e8ad"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
]
AUDIT_TOKENS=[
 "eb4e9d3e","eb4e9d3","eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","80fde4b4","80fde4b","80fde4b4462bc844b062c417a60634980ff70c55","ceb62d36","ceb62d3","ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","49b2ba07","49b2ba0","49b2ba07352a89f295970abaac9808fe93c69c1d","43511cb6","43511cb","43511cb63f493157bea60e95539d6c957073e8ad","d7cae828","d7cae82","d7cae828732e1e0595b637fa171eeadd80a7375a","1697f04e","1697f04","1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1",
 "work: push246 record, status153, release147, health173, assets160, tmpimage148","work: push245 record, status152, release146, health172, assets159, tmpimage147","work: push244 record, status151, release145, health171, assets158, tmpimage146","12 files changed, 2746 insertions(+)","12 files changed, 2761 insertions(+)","12 files changed, 2917 insertions(+)",
 "STATUS155-AUDIT.md` PRESENT settled","RELEASE171-AUDIT.md` PRESENT at snapshot","RELEASE170-AUDIT.md` PRESENT settled","RELEASE169-AUDIT.md` PRESENT settled","HANGSYNTH142-AUDIT.md` PRESENT settled","HANGSYNTH141-AUDIT.md` PRESENT settled","STOCKREADY37-AUDIT.md` PRESENT at snapshot","STOCKREADY36-AUDIT.md` PRESENT settled","PHONEREADY34-AUDIT.md` PRESENT settled","PHONEREADY33-AUDIT.md` PRESENT settled","PUSH248-AUDIT.md` ABSENT at snapshot","PUSH247-AUDIT.md` PRESENT settled","PUSH246-AUDIT.md` PRESENT settled","PUSH245-AUDIT.md` PRESENT settled","OUTCOME@HEAD","STOCKREADY36-AUDIT.md` PRESENT settled at snapshot (11127 B, 153 lines","PITGATE31-AUDIT.md` PRESENT settled","PITGATE30-AUDIT.md` PRESENT settled","DEVSESS34-AUDIT.md` PRESENT at snapshot","STOCKSESS34-AUDIT.md` PRESENT at snapshot",
 "OUTCOME-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","RUNBOOK-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","Flash STOP unchanged:","STALE: 0",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 1","UNCHANGED: 12","CHANGED: 0","CHANGED: 2","ls-remote origin HEAD = eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","0 0",
 "7624822784","182902784","7624347648","182427648","-2215936","-7180288","-2691072","-7655424","-475136","+4964352","-380928","-143360","-57344","+8192","7627038720","185118720","7632003072","190083072","7643705344","201785344","7643324416","201404416","7645155328","203235328","7645011968","203091968","7655522304","213602304","7655530496","213610496","7661469696","219549696","7661412352","219492352","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","12.10","13.60","12:06","13:36","43560","43574","48975","12.13","13.63","12:07","12:08","13:38","43666","43680","49081","12.17","12.18","13.68","12:10","13:40","43824","43838","49239","12.21","13.71","12:12","13:42","43944","43958","49359","12.24","12.25","13.75","12:14","13:44","44080","44094","49495",
 "2026-12-12T08:20:34.686295+02:00","2026-12-12T08:20:36.336039+02:00","2026-12-12T08:18:49.091463+02:00","2026-12-12T08:18:50.060096+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","de03ba1819fd2dca065176a4c6698a19414e70df","7e80d0a50d4d81fd7b10b1c984cd8d60b9785e36",
 "scripts/test-status156.py","scripts/test-status155.py","tmp/phase-status156","tmp/phase-status155","scripts/test-release171.py","scripts/test-release170.py","scripts/test-release169.py","scripts/test-hangsynth142.py","scripts/test-hangsynth141.py","scripts/test-stockready37.py","scripts/test-stockready36.py","scripts/test-phoneready34.py","scripts/test-phoneready33.py","scripts/test-push248.py","scripts/test-push247.py","scripts/test-push246.py","scripts/test-push245.py","scripts/test-pitgate31.py","scripts/test-pitgate30.py",
 "53863","16232","30682","30328","15912","29989","15834","50647","12555","54444","13192","11402","9759","11127","9582","10640","9586","10698","9536","6969","6959","4495","10563","4323","10557","4506","10628","8761","7735","8782","7672","14860","12171","19588",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","brief-expected HEAD token `eb4e9d3e`","token form as found `80fde4b4`","token form as found `eb4e9d3e`","token form as found `ceb62d36`",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS155-AUDIT.md","RELEASE171-AUDIT.md","RELEASE170-AUDIT.md","acpi/HANGSYNTH142-AUDIT.md","acpi/HANGSYNTH141-AUDIT.md","STOCKREADY37-AUDIT.md","STOCKREADY36-AUDIT.md","PHONEREADY34-AUDIT.md","PHONEREADY33-AUDIT.md","PUSH248-AUDIT.md","PUSH247-AUDIT.md","PUSH246-AUDIT.md","PUSH245-AUDIT.md"]}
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
def in_tok(text,tok): return tok in text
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
