#!/usr/bin/env python3
"""STATUS95 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS95-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status95")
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
 ("STATUS94-AUDIT.md","8170479616"),("STATUS94-AUDIT.md","CHANGED: 3"),("STATUS94-AUDIT.md","SLOT-ORDER-PROVEN"),("STATUS94-AUDIT.md","6ba012e9a1378bd96f3a83325801fcd8ab7e1f35"),("STATUS94-AUDIT.md","CLAIMS: 13"),("STATUS94-AUDIT.md","CHAIN-L5=PASS-BUILD"),("STATUS94-AUDIT.md","8170401792"),("STATUS94-AUDIT.md","2026-12-12T05:35:52.982754+02:00"),("STATUS94-AUDIT.md","8174583808"),
 ("RELEASE91-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE91-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE91-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE91-AUDIT.md","CHANGED: 0"),("RELEASE91-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE91-AUDIT.md","G2-NOT-LANDED"),("RELEASE91-AUDIT.md","PIT-BOOT-OVERSIZE"),("RELEASE91-AUDIT.md","RUNBOOK-CURRENT"),("RELEASE91-AUDIT.md","SPEC-CURRENT"),
 ("RELEASE90-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE90-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE90-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE90-AUDIT.md","CHANGED: 0"),("RELEASE90-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE90-AUDIT.md","G2-NOT-LANDED"),("RELEASE90-AUDIT.md","PIT-BOOT-OVERSIZE"),
 ("RELEASE89-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE89-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE89-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE89-AUDIT.md","CHANGED: 0"),("RELEASE89-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE89-AUDIT.md","G2-NOT-LANDED"),("RELEASE89-AUDIT.md","PIT-BOOT-OVERSIZE"),
 ("RELEASE88-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE88-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE88-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE88-AUDIT.md","CHANGED: 0"),("RELEASE88-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("RELEASE88-AUDIT.md","G2-NOT-LANDED"),("RELEASE88-AUDIT.md","PIT-BOOT-OVERSIZE"),
 ("DEVSESS17-AUDIT.md","SPEC-CURRENT"),("DEVSESS17-AUDIT.md","fd10e1ea54a120cda0bdddc00d653707e3d911b4"),("DEVSESS17-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("DEVSESS17-AUDIT.md","size=389"),("DEVSESS17-AUDIT.md","mtime_ns=1797012606081462440"),("DEVSESS17-AUDIT.md","measured-dump-governs"),
 ("acpi/HANGSYNTH85-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH85-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH85-AUDIT.md","RUNBOOK-CURRENT"),("acpi/HANGSYNTH85-AUDIT.md","SPEC-CURRENT"),
 ("acpi/HANGSYNTH84-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH84-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH84-AUDIT.md","1366644356"),("acpi/HANGSYNTH84-AUDIT.md","2026-12-12T20:26:37+02:00"),("acpi/HANGSYNTH84-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH83-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH83-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH83-AUDIT.md","1366644356"),("acpi/HANGSYNTH83-AUDIT.md","2026-12-12T20:26:37+02:00"),("acpi/HANGSYNTH83-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("PHONEREADY17-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY17-AUDIT.md","6ba012e9a1378bd96f3a83325801fcd8ab7e1f35"),("PHONEREADY17-AUDIT.md","651c755c"),
 ("STOCKSESS16-AUDIT.md","SPEC-CURRENT"),("STOCKSESS16-AUDIT.md","STALE: 0"),("STOCKSESS16-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKSESS16-AUDIT.md","CP-PRESENT: NO"),("STOCKSESS16-AUDIT.md","f126b665e9719c4106ae0d35727b0cf772b92724"),("STOCKSESS16-AUDIT.md","SUPPLY-SOURCE-FOUND"),("STOCKSESS16-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("STOCKREADY16-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY16-AUDIT.md","STALE: 0"),("STOCKREADY16-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY16-AUDIT.md","CP-PRESENT: NO"),("STOCKREADY16-AUDIT.md","6ba012e9a1378bd96f3a83325801fcd8ab7e1f35"),("STOCKREADY16-AUDIT.md","SUPPLY-SOURCE-FOUND"),("STOCKREADY16-AUDIT.md","SPEC-CURRENT"),
 ("STOCKREADY15-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY15-AUDIT.md","STALE: 0"),("STOCKREADY15-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY15-AUDIT.md","CP-PRESENT: NO"),("STOCKREADY15-AUDIT.md","81a61ef697866bde912abf4cabe3df993bfe2d26"),
 ("PHOTOREC14-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC14-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC14-AUDIT.md","MemoryBaseAddress="),("PHOTOREC14-AUDIT.md","3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb"),("PHOTOREC14-AUDIT.md","67108864"),
 ("STOCKREADY14-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY14-AUDIT.md","SPEC-CURRENT"),("STOCKREADY14-AUDIT.md","SLOT-ORDER-PROVEN"),("STOCKREADY14-AUDIT.md","CP-PRESENT: NO"),
 ("PHOTOREC13-AUDIT.md","PHOTO-CURRENT"),("PHOTOREC13-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PHOTOREC13-AUDIT.md","MemoryBaseAddress="),
 ("PITGATE13-AUDIT.md","Flash STOP unchanged:"),("PITGATE13-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE13-AUDIT.md","size=389"),("PITGATE13-AUDIT.md","measured-dump-governs"),("PITGATE13-AUDIT.md","67108864"),
 ("STOCK-READY.md","SLOT-ORDER-PROVEN"),("STOCK-READY.md","SUPPLY-SOURCE-FOUND"),("STOCK-READY.md","CP-PRESENT: NO"),
 ("PHONE-READY.md","AP-PRESENT: YES"),("PHONE-READY.md","_meta_OS13"),
 ("BISECT-PROTOCOL.md","AP-PRESENT: YES"),("BISECT-PROTOCOL.md",AP_META),("BISECT-PROTOCOL.md",GATE_LINE),
 ("TEST-GUIDE.md","APPLICABLE-4096"),("TEST-GUIDE.md","BOOT_bytes=67108864"),
 ("FD12BUILD-AUDIT.md","BUILD PASS"),("FD12BUILD-AUDIT.md","853c87ce"),
 ("PIT-AUDIT.md","no usable PIT dump on host"),
 ("WEBSTOCK1-AUDIT.md","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN"),("WEBSTOCK2-AUDIT.md","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND"),
 ("STOCKZIP1-AUDIT.md","CP-PRESENT: NO"),("STOCKZIP1-AUDIT.md","DL_CP_CSC_DXB1_COUNT=0"),
 ("OUTCOME-AUDIT.md","PRESENT (landed, 48 lines)"),("OUTCOME-AUDIT.md","DECISION-ROWS: 27"),
 ("PUSH186-AUDIT.md","6ba012e9a1378bd96f3a83325801fcd8ab7e1f35"),("PUSH186-AUDIT.md","fd10e1ea54a120cda0bdddc00d653707e3d911b4"),
 ("PUSH185-AUDIT.md","fd10e1ea54a120cda0bdddc00d653707e3d911b4"),("PUSH185-AUDIT.md","f126b665e9719c4106ae0d35727b0cf772b92724"),
 ("PUSH184-AUDIT.md","f126b665e9719c4106ae0d35727b0cf772b92724"),("PUSH184-AUDIT.md","81a61ef697866bde912abf4cabe3df993bfe2d26"),
]
AUDIT_TOKENS=[
 "d89975f1","d89975f","d89975f1b3abdb7c7eabf63c33137f122be85991","6ba012e9","6ba012e","6ba012e9a1378bd96f3a83325801fcd8ab7e1f35","fd10e1ea","fd10e1e","fd10e1ea54a120cda0bdddc00d653707e3d911b4","f126b665","f126b66","f126b665e9719c4106ae0d35727b0cf772b92724","81a61ef6","81a61ef","81a61ef697866bde912abf4cabe3df993bfe2d26",
 "work: push186 record, status93, release87, health113, assets100, tmpimage88","work: push185 record, status92, release86, health112, assets99, tmpimage87","work: push184 record, status91, release85, health111, assets98, tmpimage86","work: push183 record, status90, release84, health110, assets97, tmpimage85","work: push182 record, status89, release83, health109, assets96, tmpimage84","12 files changed, 2692 insertions(+)","12 files changed, 2687 insertions(+)","12 files changed, 2657 insertions(+)","12 files changed, 2566 insertions(+)","12 files changed, 2535 insertions(+)","0 deletions(-)",
 "STATUS94-AUDIT.md` PRESENT settled","RELEASE91-AUDIT.md` PRESENT settled","HANGSYNTH86-AUDIT.md` ABSENT","HANGSYNTH85-AUDIT.md` PRESENT settled","STOCKREADY16-AUDIT.md` PRESENT settled","PUSH187-AUDIT.md` ABSENT","STATUS93-AUDIT.md` PRESENT settled","RELEASE90-AUDIT.md` PRESENT settled","DEVSESS17-AUDIT.md` PRESENT settled","STOCKSESS16-AUDIT.md` PRESENT settled","PHOTOREC14-AUDIT.md` PRESENT settled","OUTCOME@HEAD",
 "OUTCOME-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT","PASS-L5","DELTA-ROWS: 1","BLOCKER-REFINED: 0","PASS: 0 BLOCKED: 7","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","BOOT-SIZE-NOT-FOUND","measured-dump-governs","PHOTO-CURRENT","Flash STOP unchanged:","in-flight","STALE: 0",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","APPLICABLE-4096","BOOT_bytes=67108864","8388608",
 "e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent","https://github.com/NoNameBuilder/galaxy-a71-win11arm.git",
 "CLAIMS: 13","CHANGED: 3","UNCHANGED: 10","ls-remote origin HEAD = d89975f1b3abdb7c7eabf63c33137f122be85991","remote-equality-restored","0 0",
 "8127168512","685248512","-43311104","8158830592","716910592","31662080","-43233280","-11649024","-11571200","8170479616","728559616","-4104192","8170401792","728481792","-77824","-3928064","-4182016","-4005888","8174583808","732663808","-17510400","8174407680","732487680","-176128","-16998400","-17686528","-17174528","8192094208","750174208","-7909376","8191582208","749662208","-512000","8200003584","758083584","8199917568","757997568","7441920000","8111595520","8804466688","8331321344","889401344",
 "2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00","1366644356","14.81","16.31","14:48","16:18","53316","53330","58731","14.85","16.35","14:50","16:20","53444","53458","58859","14.88","16.38","14:52","16:22","53560","53574","58975","14.92","14.93","16.43","14:55","16:25","53720","53734","59135","14.96","14.97","16.47","14:57","14:58","16:28","53867","53881","59282",
 "2026-12-12T05:38:00.648734+02:00","2026-12-12T05:35:52.982754+02:00","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "CHAIN-L5=PASS-BUILD","CHAIN-L4=PRESENT-BUILD","CHAIN-L5-FD12=PRESENT-PASS","CP/CSC user-supply-needed","CP/CSC missing (source found)","no photo received/transcribed","size=389","mtime_ns=1797012606081462440","photo/PIT-device",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6","74611f380e021ed249bc37bda2df85a14659f77d","899912b9d6c5a41cc6cdab7d22704c263b09fc1b",
 "64fd04e2b4ddf20d72eb70f55484e10a443ea4a4","93e8bbc9a7f030341d4747cbe3b3f3b862b6236f","69ae8ac0b6736a6a7e1a239ea59a2337d81a06d2",
 "scripts/test-status94.py","scripts/test-status95.py","tmp/phase-status95","tmp/phase-status94",
 "43510","17853","27941","16141","75534","7538","8768","9051","46690","17946","27835","16016","16921","3894","13944","7417","10102",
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS94-AUDIT.md","RELEASE91-AUDIT.md","acpi/HANGSYNTH86-AUDIT.md","acpi/HANGSYNTH85-AUDIT.md","STOCKREADY16-AUDIT.md","PUSH187-AUDIT.md","STATUS93-AUDIT.md","RELEASE90-AUDIT.md","DEVSESS17-AUDIT.md","PHOTOREC14-AUDIT.md"]}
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
