#!/usr/bin/env python3
"""STATUS117 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS117-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status117")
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
 ("STATUS116-AUDIT.md","7989301248"),("STATUS116-AUDIT.md","CLAIMS: 13"),("STATUS116-AUDIT.md","CHANGED: 1"),("STATUS116-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS116-AUDIT.md","8418d2bc6359b623c503d46559228c1565f6ea1f"),("STATUS116-AUDIT.md","2026-12-12T06:34:52.485510+02:00"),("STATUS116-AUDIT.md","7989161984"),
 ("RELEASE118-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE118-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE118-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE118-AUDIT.md","CHANGED: 0"),("RELEASE118-AUDIT.md","455ac0a32fe78e7f2d379f28f5c4575b286f9230"),("RELEASE118-AUDIT.md","UNCHANGED: 7"),
 ("RELEASE117-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE117-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE117-AUDIT.md","CHAIN-STATE-CHANGED: 0"),("RELEASE117-AUDIT.md","CHANGED: 0"),("RELEASE117-AUDIT.md","UNCHANGED: 7"),
 ("acpi/HANGSYNTH107-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH107-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH107-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH106-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH106-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH106-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH105-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH105-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH105-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH104-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH104-AUDIT.md","PASS: 0 BLOCKED: 7"),("acpi/HANGSYNTH104-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("DEVSESS23-AUDIT.md","SPEC-CURRENT"),("DEVSESS23-AUDIT.md","455ac0a32fe78e7f2d379f28f5c4575b286f9230"),("DEVSESS23-AUDIT.md","size=389"),("DEVSESS23-AUDIT.md","Stale count: 0"),
 ("STOCKREADY24-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY24-AUDIT.md","STALE: 0"),("STOCKREADY24-AUDIT.md","8418d2bc6359b623c503d46559228c1565f6ea1f"),("STOCKREADY24-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKREADY23-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY23-AUDIT.md","STALE: 0"),("STOCKREADY23-AUDIT.md","ae81de85c30e2a5265484745f43c100df4dfb82a"),("STOCKREADY23-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKSESS23-AUDIT.md","SPEC-CURRENT"),("STOCKSESS23-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS23-AUDIT.md","ae81de85c30e2a5265484745f43c100df4dfb82a"),
 ("PITGATE20-AUDIT.md","Flash STOP unchanged:"),("PITGATE20-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE20-AUDIT.md","measured-dump-governs"),("PITGATE20-AUDIT.md","67108864"),
 ("PITGATE19-AUDIT.md","Flash STOP unchanged:"),("PITGATE19-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE19-AUDIT.md","measured-dump-governs"),("PITGATE19-AUDIT.md","67108864"),
 ("PHOTOREC21-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC21-AUDIT.md","MemoryBaseAddress="),("PHOTOREC21-AUDIT.md","Exception at"),
 ("PHOTOREC19-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC19-AUDIT.md","MemoryBaseAddress="),("PHOTOREC19-AUDIT.md","Exception at"),
 ("PHONEREADY23-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY23-AUDIT.md","8418d2bc6359b623c503d46559228c1565f6ea1f"),("PHONEREADY23-AUDIT.md","STALE: 0"),
 ("STOCKSESS20-AUDIT.md","SPEC-CURRENT"),("STOCKSESS20-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS20-AUDIT.md","329b31ec857478b29510eb0e336f76d547dc5f0b"),("STOCKSESS20-AUDIT.md","STALE: 0"),
 ("STOCKREADY19-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY19-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md","AP-PRESENT: YES"),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),("OUTCOME-AUDIT.md","PRESENT (landed, 48 lines)"),
 ("PUSH207-AUDIT.md","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510"),("PUSH207-AUDIT.md","8418d2bc6359b623c503d46559228c1565f6ea1f"),
 ("PUSH206-AUDIT.md","8418d2bc6359b623c503d46559228c1565f6ea1f"),("PUSH206-AUDIT.md","455ac0a32fe78e7f2d379f28f5c4575b286f9230"),
 ("PUSH205-AUDIT.md","455ac0a32fe78e7f2d379f28f5c4575b286f9230"),("PUSH205-AUDIT.md","ae81de85c30e2a5265484745f43c100df4dfb82a"),
 ("PUSH204-AUDIT.md","ae81de85c30e2a5265484745f43c100df4dfb82a"),("PUSH204-AUDIT.md","4481fe66e71a1f7cd4d0548ef80120da930c76ce"),
]
AUDIT_TOKENS=[
 "ee6509f2","ee6509f","ee6509f2b4ad563c4187b2c5ebf3a6d566f79510","8418d2bc","8418d2b","8418d2bc6359b623c503d46559228c1565f6ea1f","455ac0a3","455ac0a","455ac0a32fe78e7f2d379f28f5c4575b286f9230","ae81de85","ae81de8","ae81de85c30e2a5265484745f43c100df4dfb82a","4481fe66","4481fe6","4481fe66e71a1f7cd4d0548ef80120da930c76ce","5fa9171a","5fa9171","5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e","6231dd3d","6231dd3","6231dd3d31c28a9bc84118d822d6ab51a1738b3c","72398650","7239865","7239865004e928306c729bdf495ce47e1eb37e12","96d31c0a","96d31c0","96d31c0a3fe152080698bc9cd83d2ee00f9a65d2","3a13fea4","3a13fea","3a13fea440d8c50295ae8aafbf9112c0821d7a5f",
 "work: push206 record, status113, release107, health133, assets120, tmpimage108","work: push205 record, status112, release106, health132, assets119, tmpimage107","work: push204 record, status111, release105, health131, assets118, tmpimage106","work: push203 record, status110, release104, health130, assets117, tmpimage105","work: push202 record, status109, release103, health129, assets116, tmpimage104","work: push201 record, status108, release102, health128, assets115, tmpimage103","work: push200 record, status107, release101, health127, assets114, tmpimage102","work: push199 record, status106, release100, health126, assets113, tmpimage101","work: push198 record, status105, release99, health125, assets112, tmpimage100","work: push197 record, status104, release98, health124, assets111, tmpimage99","12 files changed, 3030 insertions(+)","12 files changed, 3067 insertions(+)","12 files changed, 3081 insertions(+)","12 files changed, 2975 insertions(+)","12 files changed, 2929 insertions(+)","12 files changed, 2848 insertions(+)","12 files changed, 2817 insertions(+)","12 files changed, 2847 insertions(+)","12 files changed, 2843 insertions(+)","12 files changed, 2830 insertions(+)",
 "STATUS116-AUDIT.md` PRESENT settled","RELEASE118-AUDIT.md` PRESENT in-flight","HANGSYNTH107-AUDIT.md` PRESENT settled","STOCKREADY25-AUDIT.md` ABSENT at snapshot","PUSH208-AUDIT.md` ABSENT at snapshot","PUSH207-AUDIT.md` PRESENT settled","RELEASE117-AUDIT.md` PRESENT settled","HANGSYNTH106-AUDIT.md` PRESENT settled","STOCKREADY24-AUDIT.md` PRESENT settled","PHONEREADY23-AUDIT.md` PRESENT settled","PUSH206-AUDIT.md` PRESENT landed","PUSH205-AUDIT.md` PRESENT landed","OUTCOME@HEAD",
 "OUTCOME-CURRENT","SPEC-CURRENT","PASS-L5","CHAIN-STATE-CHANGED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","measured-dump-governs","PHOTO-CURRENT","Flash STOP unchanged:",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = ee6509f2b4ad563c4187b2c5ebf3a6d566f79510","0 0",
 "7981473792","539553792","7981416448","539496448","-7827456","-7688192","-7884800","-7745536","-57344","7989301248","547381248","7989161984","547241984","-139264","8003624960","561704960","8003571712","561651712","8006180864","564260864","8021532672","579612672","7991820288","549900288","8036061184","594141184","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","13.83","15.33","13:49","15:19","49776","49790","55191","13.86","13.87","15.37","13:51","15:21","49903","49917","55318",
 "2026-12-12T06:36:59.261019+02:00","2026-12-12T06:37:00.347299+02:00","2026-12-12T06:37:00.347134+02:00","2026-12-12T06:34:52.485510+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device","size-GO ≠ flash GO",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","59982189c8ae09cb76bd57e205d542e5823fe5cd","b858309615a2a484bfc5234d261a9c032d3688e8",
 "scripts/test-status116.py","scripts/test-status117.py","tmp/phase-status117","tmp/phase-status116","scripts/test-release118.py","scripts/test-release117.py","scripts/test-hangsynth107.py","scripts/test-hangsynth106.py","scripts/test-hangsynth105.py","scripts/test-phoneready23.py","scripts/test-push208.py","scripts/test-push207.py","scripts/test-push206.py","scripts/test-photorec19.py","scripts/test-pitgate19.py","scripts/test-stockready19.py","scripts/test-stockready24.py","scripts/test-stockready25.py","tmp/phase-release118","tmp/phase-push208","tmp/phase-push207","tmp/phase-push206","tmp/phase-hangsynth107","tmp/phase-hangsynth106","tmp/phase-release117","tmp/phase-stockready24","tmp/phase-stockready25","logs/phase-phoneready23-live.log",
 "47664","18556","26105","15050","68840","11159","4392","10593","27918","15066","60592","10669","11562","10065","9931","10655","4281","4112","10547","10489","11859","7025","8670","7511",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5","slot readiness 2/4","DL_CP_CSC_DXB1_COUNT=0","335784","56034","6664","1564672","1533952","brief-expected start token `ee6509f2`","probe.py","poll.log",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS116-AUDIT.md","RELEASE118-AUDIT.md","acpi/HANGSYNTH107-AUDIT.md","STOCKREADY25-AUDIT.md","PUSH208-AUDIT.md","PUSH207-AUDIT.md","RELEASE117-AUDIT.md","acpi/HANGSYNTH106-AUDIT.md","STOCKREADY24-AUDIT.md","PHONEREADY23-AUDIT.md","PUSH206-AUDIT.md","PUSH205-AUDIT.md"]}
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
        photo=open(PHOTO,encoding="utf-8",errors="replace").read() if os.path.lexists(PHOTO) else ""
        print(f"PHOTO_LIVE lines={len(photo.splitlines())} N67108864={photo.count('67108864')} Nfd12={photo.count('fd12')}")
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
