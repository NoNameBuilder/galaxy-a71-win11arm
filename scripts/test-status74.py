#!/usr/bin/env python3
"""STATUS74 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS74-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status74")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
DOWNLOADS="/home/signalss/Downloads"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
SOURCES=[
 ("STATUS73-AUDIT.md","8369938432"),("STATUS73-AUDIT.md","CHANGED: 2"),("STATUS73-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS73-AUDIT.md","091054c9523f6d7ae5a0162f50cc8c838f351d98"),("STATUS73-AUDIT.md","CLAIMS: 13"),
 ("RELEASE64-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE64-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE64-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE64-AUDIT.md","CHANGED: 0"),
 ("RELEASE63-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE63-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE63-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE63-AUDIT.md","CHANGED: 0"),
 ("RELEASE62-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE62-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE62-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE62-AUDIT.md","cc38b5bb577b829aeac3ee33512d49beff0aa393"),
 ("RELEASE61-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE61-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE61-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE60-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE60-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE60-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("acpi/HANGSYNTH64-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH64-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH64-AUDIT.md","1366644356"),
 ("acpi/HANGSYNTH63-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH63-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH63-AUDIT.md","1366644356"),
 ("acpi/HANGSYNTH62-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH62-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH61-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH61-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH60-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH60-AUDIT.md","DELTA-ROWS: 1"),
 ("PITGATE9-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE9-AUDIT.md","size=389"),("PITGATE9-AUDIT.md","measured-dump-governs"),
 ("PITGATE8-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE8-AUDIT.md","size=389"),
 ("PUSH166-AUDIT.md","091054c9523f6d7ae5a0162f50cc8c838f351d98"),("PUSH166-AUDIT.md","e2f0f378e48cb02227fdeff5a667e41b9a825358"),("PUSH166-AUDIT.md","work: push165 record, status72, release64, health91, assets79, tmpimage67"),
 ("PUSH165-AUDIT.md","36cbb9636f2256aaafe85f37249f2a323549e95e"),("PUSH165-AUDIT.md","091054c9523f6d7ae5a0162f50cc8c838f351d98"),
 ("PUSH164-AUDIT.md","9c3d5ffa410b84f2a90885fe2502bff4c666758b"),("PUSH164-AUDIT.md","36cbb9636f2256aaafe85f37249f2a323549e95e"),
 ("HEALTH91-AUDIT.md","FAIL-STATE: 2"),("HEALTH91-AUDIT.md","PASS: 8"),("HEALTH91-AUDIT.md","scripts/test-release63.py"),
 ("ASSETS79-AUDIT.md","8385081344"),("ASSETS79-AUDIT.md","1366644356"),
 ("STOCKREADY10-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY10-AUDIT.md","STALE: 0"),("STOCKREADY10-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY10-AUDIT.md","SUPPLY-SOURCE-FOUND"),("STOCKREADY10-AUDIT.md","e2f0f378e48cb02227fdeff5a667e41b9a825358"),
 ("PHONEREADY10-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY10-AUDIT.md","SUPPLY-SOURCE-FOUND"),
 ("OUTCOMERC6-AUDIT.md","OUTCOME-CURRENT"),("OUTCOMERC6-AUDIT.md","DECISION-ROWS: 27"),("OUTCOMERC6-AUDIT.md","36cbb9636f2256aaafe85f37249f2a323549e95e"),
 ("OUTCOMERC5-AUDIT.md","OUTCOME-CURRENT"),("OUTCOMERC5-AUDIT.md","DECISION-ROWS: 27"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","SUPPLY-SOURCE-FOUND"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("PHONE-READY.md","_meta_OS13"),
 ("BISECT-PROTOCOL.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md",AP_META),("BISECT-PROTOCOL.md",GATE_LINE),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("FD12BUILD-AUDIT.md","853c87ce"),
 ("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","PRESENT (landed, 48 lines)"),("OUTCOME-AUDIT.md","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"),
]
AUDIT_TOKENS=[
 "e2f0f378","e2f0f37","e2f0f378e48cb02227fdeff5a667e41b9a825358","091054c9","091054c","091054c9523f6d7ae5a0162f50cc8c838f351d98","36cbb963","36cbb96","36cbb9636f2256aaafe85f37249f2a323549e95e","9c3d5ffa","9c3d5ff","9c3d5ffa410b84f2a90885fe2502bff4c666758b","cc38b5bb","cc38b5b","cc38b5bb577b829aeac3ee33512d49beff0aa393","d8f87e52","d8f87e5","d8f87e528cec20dd158bd5cbac672e2c0bd57567",
 "work: push165 record, status72, release64, health91, assets79, tmpimage67","work: push164 record, status71, release63, health90, assets78, tmpimage66","work: push163 record, status71, release63, health90, assets77, tmpimage65","work: push162 record, status70, release62, assets76, tmpimage64","work: push161 record, status69, release61, health89, assets75, tmpimage63","work: push160 record, status68, release60, health88, assets74, tmpimage62","12 files changed, 2557 insertions(+), 0 deletions(-)","12 files changed, 2366 insertions(+), 22 deletions(-)","8 files changed, 1728 insertions(+)","13 files changed, 3243 insertions(+)","12 files changed, 2872 insertions(+)","12 files changed, 2770 insertions(+)",
 "RELEASE64-AUDIT.md` PRESENT","acpi/HANGSYNTH65-AUDIT.md` ABSENT","STOCKREADY10-AUDIT.md` PRESENT","PUSH167-AUDIT.md` ABSENT","PUSH166-AUDIT.md` PRESENT","RELEASE63-AUDIT.md` PRESENT committed","STATUS73-AUDIT.md` PRESENT","HEALTH91-AUDIT.md` PRESENT","acpi/HANGSYNTH64-AUDIT.md` PRESENT","PUSH165-AUDIT.md` PRESENT committed","PUSH163-AUDIT.md` PRESENT","PITGATE9-AUDIT.md` PRESENT","PHONEREADY10-AUDIT.md` PRESENT","OUTCOMERC5-AUDIT.md` PRESENT","STATUS71-AUDIT.md` PRESENT committed",
 "OUTCOME-CURRENT","RUNBOOK-CURRENT","PASS-L5","DELTA-ROWS: 1","BLOCKER-REFINED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","BOOT-SIZE-NOT-FOUND","measured-dump-governs","FAIL-STATE: 2","PASS: 8",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = e2f0f378e48cb02227fdeff5a667e41b9a825358",
 "8364343296","922423296","-5595136","8364285952","922365952","-5652480","-5648384","-57344","8369938432","928018432","-5656576","8369934336","928014336","-5660672","-4096","8375595008","933675008","-12607488","8375529472","933607472","-12673024","-12513280","-65536","8388202496","946282496","8396296192","954376192","8403820544","961900544","8410886144","968966144",
 "7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","15.71","17.21","15:42","17:12","56548","56562","61963","15.75","17.25","15:44","15:45","17:15","56690","56704","62105",
 "2026-12-12T04:44:08.079815+02:00","2026-12-12T04:44:08.937669+02:00","2026-12-12T04:44:08.937483+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CP/CSC user-supply-needed","no photo received/transcribed","size=389","mtime_ns=1797012606081462440",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d",
 "9d65a0c3dd14ab49f7d93df4e35098de3e698441","ee4aaf2492368c2ceefdcb69145061a0ce01eeb4","c8d133e5cfdc8cd01947e0451568d22b0552b53d","fe2bea3534bb210202a0293e345df70e95c5f019","a250c166bb751ad49a54639428454558cb5bf865","a7ae4c59e1255727ecb65831da9b3e92c9c782a7",
 "0878120d2af71c83bdfa6dabbb5280356a99d0a2","fec17cf92a4b5f727d6dbe435fb058551b84c24a","452c63b728fd6a7460cf88b8913c89b69aab7b45","bec6ded97b4057f33a643077b711282fe1acfc92","2694981f9e02963d15e329c861dd70ee0d6f68ed","3b51f1b030524b435d4cff3b373b7a183c384021",
 "scripts/test-status73.py","scripts/test-status74.py",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS73-AUDIT.md","RELEASE64-AUDIT.md","acpi/HANGSYNTH65-AUDIT.md","PUSH167-AUDIT.md","RELEASE63-AUDIT.md","HEALTH91-AUDIT.md","STOCKREADY10-AUDIT.md"]}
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
