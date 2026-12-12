#!/usr/bin/env python3
import os, sys, pathlib, subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS197-AUDIT.md"
TOKENS=[
"DF_FREE 7605080064","7605080064-7441920000=163160064","7441920000","163160064","PASS",
"7604723712","7604723712-7605080064=-356352","7604723712-7441920000=162803712","162803712","-356352",
"7612538880","7611260928","7621242880","7624347648","7628603392","7628087296","7625621504","7627198464","7633108992","7637557248","7637458944","7628812288","7627038720","7632003072","7632617472","7643705344","7624822784",
"7605080064-7612538880=-7458816","7605080064-7611260928=-6180864","7605080064-7621242880=-16162816","7605080064-7624347648=-19267584","7605080064-7628603392=-23523328","7605080064-7628087296=-23007232","7605080064-7625621504=-20541440","7605080064-7627198464=-22118400","7605080064-7633108992=-28028928","7605080064-7637557248=-32477184","7605080064-7637458944=-32378880","7605080064-7628812288=-23732224","7605080064-7627038720=-21958656","7605080064-7632003072=-26923008","7605080064-7632617472=-27537408","7605080064-7643705344=-38625280","7605080064-7624822784=-19742720",
"170618880","169340928","179322880","182427648","186683392","186167296","183701504","185278464","182902784","201785344",
"356787644-356787644=0","356787644","1564672",
"159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4f","159c2d4",
"36925baae5644921d928475fb7de253ab37776fd","36925baa","36925ba",
"eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3e","eb4e9d3",
"80fde4b4462bc844b062c417a60634980ff70c55","80fde4b4","80fde4b",
"ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d36","ceb62d3",
"49b2ba07352a89f295970abaac9808fe93c69c1d","49b2ba07","49b2ba0",
"43511cb63f493157bea60e95539d6c957073e8ad","43511cb6","43511cb",
"d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae828","d7cae82",
"1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","1697f04e","1697f04",
"d9d4d043dd335c2238209c6cd0811a5a7e02c3ca","d9d4d043","d9d4d04",
"922e45fc",
"PUSH250 may land","PUSH249 may land","PUSH248 may land","PUSH247 may land","PUSH246 may land","PUSH245 may land","PUSH244 may land","PUSH243 may land","5b82dc20","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
"10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
"IMG_COUNT 15","FEEDS_COUNT 2","mu_basecore-89034cbb","mu_basecore-8f10084c","readlink=mu_basecore-89034cbb",
"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img",
"1366644356","2026-12-12T20:26:37+02:00","2026-12-12T21:56:52+02:00","2026-12-12T20:26:51+02:00",
"12.047/13.552/12.051","43370.675/48785.675/43384.675","12.046/13.550/12.050","43364.958/48779.958/43378.958","12.077/13.581/12.081","43477.996/48892.996/43491.996","12.076/13.580/12.080","43472.286/48887.286/43486.286",
"STALE_CANDIDATE_COUNT 0","HOLD","depth1_file_sum=16173","depth1_file_sum=0",
"tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10",
"TMPIMAGE203-AUDIT.md` ABSENT at start+end snapshots","TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (23147 B)","TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)","TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)","TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)","TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)","STATUS157-AUDIT.md` ABSENT at start+end snapshots","STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)","STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)","STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)","STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)","ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B)","ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)","ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)","ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)","ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)","ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)","PUSH250-AUDIT.md` ABSENT at start+end snapshots","PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B)","PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)","PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)","PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)","PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)","PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)","PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)","ASSETS197-AUDIT.md` ABSENT at start+end snapshots",
"single snapshots not growth evidence","margin ~163MB declining series — watch gate","margin ~170MB declining series — watch gate","margin ~169MB declining series — watch gate","margin ~179MB declining series — watch gate","margin ~186MB declining series — watch gate","margin ~191MB declining series — watch gate",
"2026-12-12T08:23:46.324660+02:00","2026-12-12T08:23:52.041694+02:00",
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
    for s in ["TMPIMAGE203-AUDIT.md","TMPIMAGE202-AUDIT.md","TMPIMAGE201-AUDIT.md","TMPIMAGE200-AUDIT.md","STATUS157-AUDIT.md","STATUS156-AUDIT.md","STATUS155-AUDIT.md","ASSETS196-AUDIT.md","ASSETS195-AUDIT.md","ASSETS194-AUDIT.md","PUSH250-AUDIT.md","PUSH249-AUDIT.md","PUSH248-AUDIT.md","PUSH247-AUDIT.md"]:
        print(f"SIBLING_LIVE {s} present={(ROOT/s).exists()} size={(ROOT/s).stat().st_size if (ROOT/s).exists() else None}")
    return ok
def main():
    seed="--seed" in sys.argv
    target=AUDIT
    scratch=ROOT/"tmp/phase-assets197"
    if seed:
        scratch.mkdir(parents=True,exist_ok=True)
        copy=scratch/"seed-audit.md"
        txt=AUDIT.read_text(errors="ignore").replace("7605080064","7605080065")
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
