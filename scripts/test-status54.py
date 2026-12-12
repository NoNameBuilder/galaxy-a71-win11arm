#!/usr/bin/env python3
"""STATUS54 harness: stdlib only, named audits only, <=200KB each."""
import os, shutil, sys
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUDIT=os.path.join(ROOT,"STATUS54-AUDIT.md")
SCRATCH=os.path.join(ROOT,"tmp","phase-status54")
MAX=200*1024
FEEDS="/home/signalss/a71/UniXNU/out/feeds"
OUT=os.path.join(ROOT,"out"); PIT=os.path.join(ROOT,"tmp","phase-flash-pit.txt")
GUIDE=os.path.join(ROOT,"TEST-GUIDE.md"); PHONE=os.path.join(ROOT,"PHONE-READY.md")
BISECT=os.path.join(ROOT,"BISECT-PROTOCOL.md"); OUTCOME=os.path.join(ROOT,"OUTCOME-AUDIT.md")
DOWNLOADS="/home/signalss/Downloads"
AP_META="AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip"
GATE_LINE="Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash."
SOURCES=[
 ("STATUS53-AUDIT.md","8542076928"),("STATUS53-AUDIT.md","CHANGED: 1"),("STATUS53-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STATUS53-AUDIT.md","e3180cbcbdeb660c7423fb1886c77937876f5751"),("STATUS53-AUDIT.md","2026-12-12T03:47:56+02:00"),
 ("STATUS53-AUDIT.md","CLAIMS: 13"),("STATUS53-AUDIT.md","8542060544"),
 ("RELEASE44-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE44-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE44-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE44-AUDIT.md","SPEC-CURRENT"),("RELEASE44-AUDIT.md","CHANGED: 0"),
 ("RELEASE43-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE43-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE43-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),
 ("RELEASE42-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE42-AUDIT.md","BLOCKER-REFINED: 0"),("RELEASE42-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE41-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE41-AUDIT.md","BLOCKER-REFINED: 0"),
 ("RELEASE41-AUDIT.md","READINESS-CHAIN: PRESENT-L1-L5"),("RELEASE41-AUDIT.md","SPEC-CURRENT"),
 ("RELEASE40-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE40-AUDIT.md","BLOCKER-REFINED: 0"),
 ("RELEASE39-AUDIT.md","PASS: 0 BLOCKED: 7"),("RELEASE39-AUDIT.md","BLOCKER-REFINED: 0"),
 ("OUTCOMERC1-AUDIT.md","OUTCOME-CURRENT"),
 ("PHONEREADY6-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY6-AUDIT.md","8544b4bd45734b124bad122a0ddce7279c72b3f9"),("PHONEREADY6-AUDIT.md","e3180cbcbdeb660c7423fb1886c77937876f5751"),("PHONEREADY6-AUDIT.md","651c755c"),
 ("PHONEREADY5-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY5-AUDIT.md","651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe"),
 ("PHOTOREC4-AUDIT.md","PHOTO-CURRENT"),
 ("PUSH141-AUDIT.md","8544b4bd45734b124bad122a0ddce7279c72b3f9"),("PUSH141-AUDIT.md","e3180cbcbdeb660c7423fb1886c77937876f5751"),("scripts/test-push141.py","8544b4bd45734b124bad122a0ddce7279c72b3f9"),
 ("PUSH140-AUDIT.md","e3180cbcbdeb660c7423fb1886c77937876f5751"),("scripts/test-push140.py","e3180cbcbdeb660c7423fb1886c77937876f5751"),("PUSH139-AUDIT.md","81c8971ca81dbc9c36ba66bb6abccfe7f995abc1"),("PUSH138-AUDIT.md","64d04a4d8df5554e151c28472936edb837608dfd"),
 ("PUSH137-AUDIT.md","d49afff77607e5071d812178de04157ae1e52f20"),
 ("acpi/HANGSYNTH46-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH46-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH46-AUDIT.md","# HANGSYNTH46-AUDIT"),("acpi/HANGSYNTH46-AUDIT.md","DISK-RECLAIM-TOKEN"),
 ("acpi/HANGSYNTH45-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH45-AUDIT.md","DELTA-ROWS: 2"),("acpi/HANGSYNTH45-AUDIT.md","# HANGSYNTH45-AUDIT"),
 ("acpi/HANGSYNTH44-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH44-AUDIT.md","# HANGSYNTH44-AUDIT"),("acpi/HANGSYNTH43-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH43-AUDIT.md","# HANGSYNTH43-AUDIT"),
 ("acpi/HANGSYNTH43-AUDIT.md","DELTA-ROWS: 1"),("acpi/HANGSYNTH43-AUDIT.md","BOOT-SIZE-NOT-FOUND"),
 ("acpi/HANGSYNTH42-AUDIT.md","READINESS-CHAIN: PASS-L5"),("acpi/HANGSYNTH42-AUDIT.md","DELTA-ROWS: 1"),
 ("acpi/HANGSYNTH41-AUDIT.md","READINESS-CHAIN: PASS-L5"),
 ("DEVSESS6-AUDIT.md","SPEC-CURRENT"),("DEVSESS6-AUDIT.md","e3180cbcbdeb660c7423fb1886c77937876f5751"),("DEVSESS5-AUDIT.md","SPEC-CURRENT"),
 ("STOCKSESS5-AUDIT.md","SPEC-CURRENT"),("STOCKSESS5-AUDIT.md","STALE: 0"),("STOCKSESS5-AUDIT.md","81c8971"),("STOCKREADY4-AUDIT.md","RUNBOOK-CURRENT"),("PHONEREADY4-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY3-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY3-AUDIT.md","STALE: 0"),("STOCKREADY3-AUDIT.md","SLOT-ORDER-PROVEN"),
 ("STOCKREADY2-AUDIT.md","RUNBOOK-CURRENT"),("STOCKREADY2-AUDIT.md","STALE: 0"),
 ("PITGATE3-AUDIT.md","BOOT-SIZE-NOT-FOUND"),("PITGATE3-AUDIT.md","measured-dump-governs"),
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
 "8544b4bd","8544b4b","8544b4bd45734b124bad122a0ddce7279c72b3f9","e3180cbc","e3180cb","e3180cbcbdeb660c7423fb1886c77937876f5751","81c8971c","81c8971","81c8971ca81dbc9c36ba66bb6abccfe7f995abc1","64d04a4d","64d04a4d8df5554e151c28472936edb837608dfd","64d04a4",
 "d49afff7","d49afff77607e5071d812178de04157ae1e52f20",
 "work: push140 record, status51, release42, health71, assets53, tmpimage44","work: push139 record, status50, release41, assets51/52, tmpimage43",
 "work: push138 record, status49, release40, health69/70, phoneready5 current",
 "work: push137 record, status48, health67 clean, assets48/49, tmpimage38",
 "12 files changed, 2887 insertions(+)","12 files changed, 3083 insertions(+)","12 files changed, 2805 insertions(+)","12 files changed, 3054 insertions(+)",
 "v0.1.0-alpha","e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb","v0.2.0-alpha-absent",
 "https://github.com/NoNameBuilder/galaxy-a71-win11arm.git","ls-remote origin HEAD = 8544b4bd45734b124bad122a0ddce7279c72b3f9","0 0",
 "CLAIMS: 13","CHANGED: 2","UNCHANGED: 11",
 "8533143552","1091223552","-8933376","8533098496","1091178496","-45056","-8978432","-8962048","-13983744","-426729472","8542076928","1100156928","8542060544","1100140544","8547127296","1105207296","8546234368","1104314368","8959873024","1517953024","8964255744","1522335744","8980123648","1538203648","8990281728","1548361728","8989274112","1547354112","9000046592","1558126592","9012002816","1570082816","9022808064","1580888064","9029619712","1587699712","9041825792","1599905792","9059377152","1617457152","7441920000","8111595520","8804466688",
 "2026-12-12T03:50:18+02:00","2026-12-12T20:26:37+02:00","2026-12-12T20:26:51+02:00","2026-12-12T21:56:52+02:00",
 "16.61","18.11","16:36","18:06","59778","59792","65193","1366644356",
 "BOOT_bytes=67108864","mu_basecore-8f10084c","mu_basecore-89034cbb","readlink=mu_basecore-89034cbb","lexists=True",
 "CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS","FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE","SYMLINK_CREATED=1","FETCH_ATTEMPT=0",
 "e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191","GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0","GENFW_SIZE=335784","335784",
 "CHAIN-L2-GENFW-BINARY=PRESENT","CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT","GENFDS-IN-FOUND=PRESENT","56034","6664",
 "CHAIN-L4=PRESENT-BUILD","CHAIN-L5=PASS-BUILD","READINESS-CHAIN: PASS-L5","READINESS-CHAIN: PRESENT-L1-L5","CHAIN-STATE-CHANGED: 0","READINESS-CHAIN: BLOCKED-L5",
 "BUILD PASS","VERIFY_PASS=True","853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7",
 "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15","descriptor count 89",
 "36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa","3145728","descriptor count 87",
 "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d","1564672","1533952","+30720",
 "Mu-a71-boot-r09rev.img","Mu-a71-boot12-fd12.img","byte_equal_to_built=True",
 "FD12BUILD-AUDIT.md` PRESENT","RELEASE40-AUDIT.md` PRESENT","RELEASE41-AUDIT.md` PRESENT","RELEASE42-AUDIT.md` PRESENT","RELEASE43-AUDIT.md` PRESENT","RELEASE44-AUDIT.md` PRESENT","RELEASE45-AUDIT.md` PRESENT-in-flight",
 "DEVSESS5-AUDIT.md` PRESENT","DEVSESS6-AUDIT.md` PRESENT","STATUS51-AUDIT.md` PRESENT","STATUS52-AUDIT.md` PRESENT","STATUS53-AUDIT.md` PRESENT",
 "PUSH138-AUDIT.md` PRESENT","PUSH139-AUDIT.md` PRESENT","PUSH140-AUDIT.md` PRESENT","PUSH141-AUDIT.md` PRESENT",
 "PITGATE3-AUDIT.md` PRESENT","OUTCOMERC1-AUDIT.md` PRESENT","PHONEREADY4-AUDIT.md` PRESENT","PHONEREADY5-AUDIT.md` PRESENT","PHONEREADY6-AUDIT.md` PRESENT",
 "STOCKREADY4-AUDIT.md` PRESENT","acpi/HANGSYNTH41-AUDIT.md` PRESENT","acpi/HANGSYNTH43-AUDIT.md` PRESENT","acpi/HANGSYNTH44-AUDIT.md` PRESENT","acpi/HANGSYNTH45-AUDIT.md` PRESENT","acpi/HANGSYNTH46-AUDIT.md` PRESENT",
 "# HANGSYNTH46-AUDIT","OUTCOME@HEAD","74611f380e021ed249bc37bda2df85a14659f77d","f9e78f9e04ac27f4f1d592606aa62495ba83be24","64f677bc9bd8fb84c5b1baca45f3c0f3166c7837","393f65a8",
 "PRESENT (landed, 48 lines)","DECISION-ROWS: 27","OUTCOME-CURRENT","RUNBOOK-CURRENT","SPEC-CURRENT","PHOTO-CURRENT","DELTA-ROWS: 1","DELTA-ROWS: 2",
 "1953befa2a331ecf11a21f11f513eff956205fe3","0c4f678d3deea7d79aa92280b68e416903f8e75c","a53d838467c59777db39af1beebf2a6fb5510557","bdc8512f8e3482f7e1c735caa514d038946376c6",
 "TEST-GUIDE@HEAD","STOCK-READY@HEAD","PHONE-READY@HEAD","BISECT@HEAD",
 "SLOT-ORDER-PROVEN","WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN","WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND","SUPPLY-SOURCE-FOUND","WEBSTOCK2",
 "CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5",
 "user download same-package needed","BL-PRESENT: YES","AP-PRESENT: YES","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO",
 "DL_CP_CSC_DXB1_COUNT=0","slot readiness 2/4","A715FXXSBDXB1","CP/CSC user-supply-needed",
 "It is not present locally yet","stock AP is absent","stock AP present",AP_META,"5853721210","FACTOR-CONFLICT",
 "APPLICABLE-4096","16384","8388608","67108864","SM-A715F","MemoryBaseAddress=",
 "BLOCKER-REFINED: 0","CHANGED: 0","UNCHANGED: 7","tmp/phase-flash-pit.txt","size=389","0 `Entry #` blocks",
 "BOOT-SIZE-NOT-FOUND","measured-dump-governs","no usable PIT dump on host","Protocol initialisation failed",
 "no photo received/transcribed","PASS: 0 BLOCKED: 7","size-GO ≠ flash GO","user/device-gated","user-supply gated","source found",
 "## Delta table","## Device-gate","## Build-chain","## Git / tags","## Disk","## Release gates","## Harness / seed / cleanup",
]
def check(path):
    try: text=open(path,encoding="utf-8",errors="replace").read()
    except OSError as e: return [f"cannot read {path}: {e}"]
    return [f"missing audit token: {t!r}" for t in AUDIT_TOKENS if t not in text]
def source_checks():
    fails=[]; seen={}
    for rel,tok in SOURCES:
        p=os.path.join(ROOT,rel)
        if rel not in seen:
            try: seen[rel]=os.path.getsize(p)
            except OSError as e: fails.append(f"cannot stat {rel}: {e}"); seen[rel]=None; continue
            print(f"SIZE {rel} {seen[rel]}")
            if seen[rel]>MAX: print(f"SKIP-WITH-TOKEN {rel} size={seen[rel]} >200KB")
        if seen[rel] is None or seen[rel]>MAX: continue
        if tok not in open(p,encoding="utf-8",errors="replace").read(): fails.append(f"missing source token {tok!r} in {rel}")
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
        sibs={n:os.path.lexists(os.path.join(ROOT,n)) for n in ["STATUS53-AUDIT.md","RELEASE44-AUDIT.md","RELEASE45-AUDIT.md","acpi/HANGSYNTH46-AUDIT.md","PHONEREADY6-AUDIT.md","PUSH141-AUDIT.md","PUSH140-AUDIT.md","DEVSESS6-AUDIT.md","RELEASE42-AUDIT.md","acpi/HANGSYNTH45-AUDIT.md"]}
        pit_size=os.path.getsize(PIT) if os.path.lexists(PIT) else "-"; pit_entries="-"
        if os.path.lexists(PIT) and os.path.getsize(PIT)<=4096:
            pit_entries=open(PIT,encoding="utf-8",errors="replace").read(4096).count("Entry #")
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
        for tok in ("BOOT_bytes = parsed_int × F","67108864","APPLICABLE-4096","BOOT_bytes=67108864"):
            if tok not in tg: fails.append(f"live TEST-GUIDE gate token missing: {tok!r}")
        sr=open(os.path.join(ROOT,"STOCK-READY.md"),encoding="utf-8",errors="replace").read() if os.path.lexists(os.path.join(ROOT,"STOCK-READY.md")) else ""
        for tok in ("SLOT-ORDER-PROVEN","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4","SUPPLY-SOURCE-FOUND","WEBSTOCK2"):
            if tok not in sr: fails.append(f"live STOCK-READY CP/CSC token missing: {tok!r}")
        ph=open(PHONE,encoding="utf-8",errors="replace").read() if os.path.lexists(PHONE) else ""
        print(f"PHONE_LIVE lines={len(ph.splitlines())} AP_YES={ph.count('AP-PRESENT: YES')} STALE={ph.count('It is not present locally yet')}")
        if len(ph.splitlines())!=52: fails.append(f"live PHONE-READY expected 52 got {len(ph.splitlines())}")
        for tok in ("SUPPLY-SOURCE-FOUND","WEBSTOCK2","AP-PRESENT: YES","_meta_OS13","5853721210","CP-PRESENT: NO","CSC-PRESENT: NO","HOME_CSC-PRESENT: NO","slot readiness 2/4"):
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
        if "PRESENT (landed, 37 lines)" in oc: fails.append("live OUTCOME stale token present")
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
