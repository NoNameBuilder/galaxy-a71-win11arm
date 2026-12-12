#!/usr/bin/env python3
import os, sys, pathlib, subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS193-AUDIT.md"
TOKENS=[
"DF_FREE 7627198464","7627198464-7441920000=185278464","7441920000","185278464","PASS",
"7633108992","7633108992-7627198464=5910528","7633108992-7441920000=191188992","191188992","5910528",
"7637557248","7637458944","7643791360","7646154752","7644524544","7644131328","7655202816","7654846464","7663484928","7662034944","7667908608","7671705600","7632617472","7644282880","7643394048","7643705344","7643324416","7645155328","7645011968",
"7627198464-7637557248=-10358784","7627198464-7637458944=-10260480","7627198464-7643791360=-16592896","7627198464-7646154752=-18956288","7627198464-7644524544=-17326080","7627198464-7644131328=-16932864","7627198464-7655202816=-28004352","7627198464-7654846464=-27648000","7627198464-7663484928=-36286464","7627198464-7662034944=-34836480","7627198464-7667908608=-40710144","7627198464-7671705600=-44507136","7627198464-7632617472=-5419008","7627198464-7644282880=-17084416","7627198464-7643394048=-16195584","7627198464-7643705344=-16506880","7627198464-7643324416=-16125952","7627198464-7645155328=-17956864","7627198464-7645011968=-17813504",
"-10358784","-10260480","-16592896","-18956288","213282816","212926464","221564928","220114944","225988608","229785600","190697472","202362880","201474048","201785344","201404416","203235328","203091968","195637248","195538944",
"356787644-356787644=0","356787644","1564672",
"80fde4b4462bc844b062c417a60634980ff70c55","80fde4b4","80fde4b",
"ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d36","ceb62d3",
"49b2ba07352a89f295970abaac9808fe93c69c1d","49b2ba07","49b2ba0",
"43511cb63f493157bea60e95539d6c957073e8ad","43511cb6","43511cb",
"d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae828","d7cae82",
"1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","1697f04e","1697f04",
"d9d4d043dd335c2238209c6cd0811a5a7e02c3ca","d9d4d043","d9d4d04",
"922e45fc4ac9995de5bff6fe60388457b6404590","922e45fc","922e45f",
"PUSH247 may land","PUSH246 may land","PUSH245 may land","PUSH244 may land","PUSH243 may land","5b82dc20","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
"10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
"IMG_COUNT 15","FEEDS_COUNT 2","mu_basecore-89034cbb","mu_basecore-8f10084c","readlink=mu_basecore-89034cbb",
"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img",
"1366644356","2026-12-12T20:26:37+02:00","2026-12-12T21:56:52+02:00","2026-12-12T20:26:51+02:00",
"12.144/13.648/12.148","43718.681/49133.681/43732.681","12.141/13.646/12.145","43709.225/49124.225/43723.225","12.166/13.670/12.170","43799/49214/43813","12.165/13.670/12.169","43796/49211/43810","12.159/13.663/12.163",
"STALE_CANDIDATE_COUNT 0","HOLD","depth1_file_sum=16173","depth1_file_sum=0",
"tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10",
"TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)","TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)","TMPIMAGE197-AUDIT.md` PRESENT at start+end snapshots (22126 B)","TMPIMAGE196-AUDIT.md` PRESENT at start+end snapshots (22150 B)","TMPIMAGE195-AUDIT.md` PRESENT at start+end snapshots (21608 B)","TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)","STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)","STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)","STATUS152-AUDIT.md` PRESENT at start+end snapshots (55664 B)","STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B)","STATUS150-AUDIT.md` PRESENT at start+end snapshots (53495 B)","ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)","ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)","ASSETS190-AUDIT.md` PRESENT at start+end snapshots (19786 B)","ASSETS189-AUDIT.md` PRESENT at start+end snapshots (19433 B)","ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B)","PUSH248-AUDIT.md` ABSENT at start+end snapshots","PUSH247-AUDIT.md` ABSENT at start+end snapshots","PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)","PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)","PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)","PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)","ASSETS193-AUDIT.md` ABSENT at start+end snapshots",
"single snapshots not growth evidence","margin ~195MB declining series — watch gate","margin ~185MB declining series — watch gate",
"2026-12-12T08:17:58.319146+02:00","2026-12-12T08:18:07.775227+02:00","7626158080",
]
EXPECTED_IMGS={"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img"}
def check(text):
    return [t for t in TOKENS if t not in text]
def live():
    ok=True
    try:
        v=os.statvfs(ROOT); print(f"DF_FREE_LIVE {v.f_bavail*v.f_bsize}"); print(f"DF_GATE_LIVE_MARGIN {v.f_bavail*v.f_bsize-7441920000}")
    except Exception as e: print(f"DF_FREE_LIVE_ERROR {e!r}"); ok=False
    try:
        r=subprocess.run(["git","-C",str(ROOT),"rev-parse","--short","HEAD"],capture_output=True,text=True,timeout=10)
        print(f"HEAD_SHORT_LIVE {r.stdout.strip()}")
    except Exception as e: print(f"HEAD_SHORT_LIVE_ERROR {e!r}")
    out=ROOT/"out"; imgs={n for n in os.listdir(out) if n.endswith(".img")}
    print(f"IMG_COUNT_LIVE {len(imgs)}")
    if imgs!=EXPECTED_IMGS: ok=False; print(f"IMG_SET_MISMATCH {sorted(imgs)}")
    for n in ["Mu-a71-boot-r09rev.img","Mu-a71-boot12.img","Mu-a71-boot12-fd12.img"]:
        sz=(out/n).stat().st_size; print(f"{n} LIVE_SIZE {sz}")
        if sz!=1564672: ok=False
    feeds=pathlib.Path("/home/signalss/a71/UniXNU/out/feeds")
    fn=sorted(os.listdir(feeds)); print(f"FEEDS_LIVE {fn}")
    if len(fn)!=2: ok=False
    mu=feeds/"mu_basecore-89034cbb"; link=feeds/"mu_basecore-8f10084c"
    if mu.is_symlink() or not mu.is_dir(): ok=False; print("MU_NOT_DIR")
    if not link.is_symlink() or os.readlink(link)!="mu_basecore-89034cbb": ok=False; print("LINK_BAD")
    for d in ["tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10"]:
        p=ROOT/d; print(f"{d} LIVE isdir={p.is_dir()}")
        if not p.is_dir(): ok=False
    for s in ["TMPIMAGE199-AUDIT.md","TMPIMAGE198-AUDIT.md","TMPIMAGE197-AUDIT.md","TMPIMAGE196-AUDIT.md","TMPIMAGE195-AUDIT.md","STATUS154-AUDIT.md","STATUS153-AUDIT.md","STATUS152-AUDIT.md","STATUS151-AUDIT.md","ASSETS192-AUDIT.md","ASSETS191-AUDIT.md","ASSETS190-AUDIT.md","PUSH248-AUDIT.md","PUSH247-AUDIT.md","PUSH246-AUDIT.md","PUSH245-AUDIT.md","PUSH244-AUDIT.md","PUSH243-AUDIT.md"]:
        print(f"SIBLING_LIVE {s} present={(ROOT/s).exists()} size={(ROOT/s).stat().st_size if (ROOT/s).exists() else None}")
    return ok
def main():
    seed="--seed" in sys.argv
    target=AUDIT
    scratch=ROOT/"tmp/phase-assets193"
    if seed:
        scratch.mkdir(parents=True,exist_ok=True)
        copy=scratch/"seed-audit.md"
        txt=AUDIT.read_text(errors="ignore").replace("7627198464","7627198465")
        copy.write_text(txt); target=copy
        missing=check(target.read_text(errors="ignore"))
        try: copy.unlink()
        except: pass
        if missing:
            print(f"RESULT FAIL seed missing={missing[:5]}"); return 1
        print("RESULT FAIL seed unexpected pass"); return 1
    text=AUDIT.read_text(errors="ignore") if AUDIT.exists() else ""
    missing=check(text)
    if missing:
        print(f"RESULT FAIL missing={missing}"); return 1
    if not live():
        print("RESULT FAIL live"); return 1
    print("RESULT PASS"); return 0
if __name__=="__main__": sys.exit(main())
