#!/usr/bin/env python3
"""STATUS59 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS59-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status59")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
DOWNLOADS="/home/signalss/Downloads"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
SOURCES=[
 ("STATUS58-AUDIT.md","8502562816"),("STATUS58-AUDIT.md","CHANGED: 2"),("STATUS58-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS58-AUDIT.md","1012d9218b5cd65384d8b5bf00e735eff4133cba"),("STATUS58-AUDIT.md","CLAIMS: 13"),
 ("RELEASE49-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE49-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE49-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE49-AUDIT.md","1012d9218b5cd65384d8b5bf00e735eff4133cba"),
 ("RELEASE48-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE48-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE48-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE47-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE47-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE47-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE46-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE46-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE46-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE45-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE45-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE45-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE44-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE44-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE44-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE43-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE43-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE43-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE42-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE42-AUDIT.md","BLOCKER-REFINED: 0"),
 ("acpi/HANGSYNTH50-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH50-AUDIT.md","DELTA-ROWS: 1"),
 ("STOCKREADY6-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY6-AUDIT.md","STALE: 0"),("STOCKREADY6-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY6-AUDIT.md","1012d92"),
 ("STOCKREADY5-AUDIT.md","RUNBOOK-CURRENT"),
 ("OUTCOMERC2-AUDIT.md","OUTCOME-CURRENT"),("OUTCOMERC1-AUDIT.md","OUTCOME-CURRENT"),("PHONEREADY7-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY7-AUDIT.md","1012d9218b5cd65384d8b5bf00e735eff4133cba"),("PHONEREADY6-AUDIT.md","RUNBOOK-CURRENT"),("PHOTOREC4-AUDIT.md","PHOTO-CURRENT"),
 ("PUSH146-AUDIT.md","8ae011a4b8514125334b00d241b5fa0be702be27"),("PUSH146-AUDIT.md","1012d9218b5cd65384d8b5bf00e735eff4133cba"),("PUSH146-AUDIT.md","work: push145 record, status56, release47, assets58/59, tmpimage47"),
 ("PUSH145-AUDIT.md","1012d9218b5cd65384d8b5bf00e735eff4133cba"),("PUSH145-AUDIT.md","7d50c6777875c35514fdb660418dac860ac672c1"),("PUSH145-AUDIT.md","work: push144 record, status55, release46, health76 clean, assets56/57"),
 ("PUSH144-AUDIT.md","7d50c6777875c35514fdb660418dac860ac672c1"),("PUSH144-AUDIT.md","4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26"),
 ("PUSH143-AUDIT.md","4b9aa4e6"),("PUSH142-AUDIT.md","a1ac6c99b64872cabd0f8de4dc9bfa31a1553161"),("PUSH142-AUDIT.md","8544b4bd45734b124bad122a0ddce7279c72b3f9"),
 ("PUSH141-AUDIT.md","8544b4bd45734b124bad122a0ddce7279c72b3f9"),("PUSH140-AUDIT.md","e3180cbcbdeb660c7423fb1886c77937876f5751"),
 ("acpi/HANGSYNTH49-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH49-AUDIT.md","DELTA-ROWS: 2"),
 ("acpi/HANGSYNTH48-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH48-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH47-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH47-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH47-AUDIT.md","# HANGSYNTH47-AUDIT"),
 ("acpi/HANGSYNTH46-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH46-AUDIT.md","DELTA-ROWS: 1"),
 ("STOCKSESS6-AUDIT.md","SPEC-CURRENT"),("STOCKSESS6-AUDIT.md","a1ac6c9"),("STOCKSESS6-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKSESS5-AUDIT.md","SPEC-CURRENT"),
 ("DEVSESS6-AUDIT.md","SPEC-CURRENT"),
 ("PHONEREADY5-AUDIT.md","RUNBOOK-CURRENT"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","SUPPLY-SOURCE-FOUND"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("PHONE-READY.md","_meta_OS13"),
 ("BISECT-PROTOCOL.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md",AP_META),("BISECT-PROTOCOL.md",GATE_LINE),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("FD12BUILD-AUDIT.md","853c87ce"),
 ("PIT-AUDIT.md","no usable PIT dump on host"),("PITGATE3-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE3-AUDIT.md","measured-dump-governs"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","PRESENT (landed, 48 lines)"),("OUTCOME-AUDIT.md","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"),
]
AUDIT_TOKENS=[
 "8ae011a4","8ae011a","8ae011a4b8514125334b00d241b5fa0be702be27","1012d921","1012d92","1012d9218b5cd65384d8b5bf00e735eff4133cba","7d50c677","7d50c67","7d50c6777875c35514fdb660418dac860ac672c1","4b9aa4e6","4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26",
 "work: push145 record, status56, release47, assets58/59, tmpimage47","work: push144 record, status55, release46, health76 clean, assets56/57","12 files changed, 3063 insertions(+)","12 files changed, 2923 insertions(+)",
 "RELEASE50-AUDIT.md` ABSENT","PUSH147-AUDIT.md` ABSENT","acpi/HANGSYNTH50-AUDIT.md` PRESENT","STOCKREADY6-AUDIT.md` PRESENT","PUSH146-AUDIT.md` PRESENT","RELEASE49-AUDIT.md` PRESENT","PHONEREADY7-AUDIT.md` PRESENT","RELEASE48-AUDIT.md` PRESENT","HANGSYNTH49","STOCKSESS6","PASS-L5","DELTA-ROWS: 1","DELTA-ROWS: 2","SPEC-CURRENT","RUNBOOK-CURRENT","STALE: 0","OUTCOME-CURRENT","BOOT-SIZE-NOT-FOUND","BLOCKER-REFINED: 0",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11","ls-remote origin HEAD = 8ae011a4b8514125334b00d241b5fa0be702be27",
 "8496590848","1054670848","-5971968","8496586752","1054666752","-4096","-5976064","2568192","-9453568","-9433088","-17006592","-17014784","-26669056","-36556800",
 "8502562816","1060642816","8494018560","1052098560","8506040320","1064120320","8506019840","1064099840","8513593344","1071673344","8513601536","1071681536","8523255808","1081335808","8533143552","1091223552","8542076928","1100156928","8547127296","1105207296","8959873024","1517953024","8964255744","1522335744","7441920000","8111595520","8804466688",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","16.40","17.90","16:23","16:24","17:54","59038","59052","64453",
 "2026-12-12T04:02:38+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CP/CSC user-supply-needed","size-GO ≠ flash GO","no photo received/transcribed","size=389",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d",
 "36ca95c6c50a190435204c08cf6cb302ad818e02","d6ea5bcef488813688c100cdf84822ec59ea43c1","235021c17cfa37b64bdb1750ea7a57e712ddca3a","7239b42c859e6f308b82a37080dfb2cafad7a908","dbb87e88e2507a02914d007eb0b3af173b3a1e71","84bae4d80a477ac62c2a0470cd5a3400eff0bfb3",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS58-AUDIT.md","RELEASE50-AUDIT.md","RELEASE49-AUDIT.md","acpi/HANGSYNTH50-AUDIT.md","STOCKREADY6-AUDIT.md","PUSH146-AUDIT.md","PUSH147-AUDIT.md","PHONEREADY7-AUDIT.md","RELEASE48-AUDIT.md","OUTCOMERC2-AUDIT.md"]}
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
