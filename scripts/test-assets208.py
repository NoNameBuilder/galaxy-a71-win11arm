#!/usr/bin/env python3
import os, sys, pathlib, subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS208-AUDIT.md"
TOKENS=[
"DF_FREE 7513206784","7513206784-7441920000=71286784","7441920000","71286784","PASS",
"7501500416","7501500416-7513206784=-11706368","7501500416-7441920000=59580416","59580416","-11706368","7537393664","7540867072","7541657600","7541489664","7556501504","7555481600","7557619712","7556059136","7566012416","7568306176","7554625536","7535403008","7535390720","7540871168","7540785152","7554179072","7554048000","7552606208","7552602112","7573229568","7580602368","-24186880","-27660288","-28450816","-28282880","-43294720","-42274816","-44412928","-42852352","-52805632","-55099392","-41418752","-22196224","-22183936","-27664384","-27578368","-40972288","-40841216","-39399424","-39395328","-60022784","-67395584","95473664","98947072","99737600","99569664","98951168","98865152","93483008","93470720","112259072","112128000","110686208","110682112",
"7513206784-7537393664=-24186880","7513206784-7540867072=-27660288","7513206784-7541657600=-28450816","7513206784-7541489664=-28282880","7513206784-7556501504=-43294720","7513206784-7555481600=-42274816","7513206784-7557619712=-44412928","7513206784-7556059136=-42852352","7513206784-7566012416=-52805632","7513206784-7568306176=-55099392","7513206784-7554625536=-41418752","7513206784-7535403008=-22196224","7513206784-7535390720=-22183936","7513206784-7540871168=-27664384","7513206784-7540785152=-27578368","7513206784-7554179072=-40972288","7513206784-7554048000=-40841216","7513206784-7552606208=-39399424","7513206784-7552602112=-39395328","7513206784-7573229568=-60022784","7513206784-7580602368=-67395584","-54259712",
"124092416","126386176","112705536","115699712","114139136","125546496","131309568","138682368","191188992","195637248","195538944","186892288","185118720","190083072","190697472","114581504","113561600",
"356787644-356787644=0","356787644","1564672",
"45cb09838371c3630578f654411dc52fe5c5a62e","45cb0983","45cb098","15b63f7062dd51c688103bc94a31935d64574298","15b63f70","15b63f7","284f6d29fdc953532a21600ef5806147f109bac4","284f6d29","284f6d2","602e99cc7348bc19f929ecffda51e51e50c3ee0b","602e99cc","602e99c","627871049c702d252f444767e810e6df7c1eb1ca","62787104","6278710","f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2","f5e76ef2","f5e76ef","8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4","8c4651fc","8c4651f","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","8cedc7c2","8cedc7c",
"21bbaf8a2caf9f324c745787262741a194301691","21bbaf8a","21bbaf8",
"9e44f179874847c369589714d11e4745a37d5726","9e44f179","9e44f17",
"159c2d4fe1cc7454448015c3d9ad5a972ec7b77b","159c2d4f","159c2d4",
"36925baae5644921d928475fb7de253ab37776fd","36925baa","36925ba",
"eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef","eb4e9d3e","eb4e9d3",
"80fde4b4462bc844b062c417a60634980ff70c55","80fde4b4","80fde4b",
"ceb62d36a35f3e13f57d17ab534cae2bcde97ac4","ceb62d36","ceb62d3",
"49b2ba07352a89f295970abaac9808fe93c69c1d","49b2ba07","49b2ba0","922e45fc",
"PUSH259 may land","PUSH258 may land","PUSH257 may land","PUSH256 may land","PUSH255 may land","PUSH254 may land","PUSH253 may land","PUSH252 may land","PUSH251 may land","PUSH250 may land","PUSH249 may land","PUSH248 may land","PUSH247 may land","PUSH246 may land","PUSH245 may land","PUSH244 may land","PUSH243 may land","5b82dc20","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
"10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
"IMG_COUNT 15","FEEDS_COUNT 2","mu_basecore-89034cbb","mu_basecore-8f10084c","readlink=mu_basecore-89034cbb",
"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img",
"1366644356","2026-12-12T20:26:37+02:00","2026-12-12T21:56:52+02:00","2026-12-12T20:26:51+02:00",
"11.660/13.164/11.664","41975.961/47390.961/41989.961","11.658/13.162/11.662","41969.015/47384.015/41983.015","11.624/13.128/11.628","41845.404/47260.404/41859.404","11.615/13.119/11.618","41812.363/47227.363/41826.363",
"STALE_CANDIDATE_COUNT 0","HOLD","depth1_file_sum=16173","depth1_file_sum=0",
"tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10",
"TMPIMAGE216-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (21024 B)","TMPIMAGE215-AUDIT.md` PRESENT at start+end snapshots (20660 B)","TMPIMAGE214-AUDIT.md` PRESENT at start+end snapshots (20577 B)","TMPIMAGE213-AUDIT.md` PRESENT at start+end snapshots (20777 B)","TMPIMAGE212-AUDIT.md` PRESENT at start+end snapshots (20753 B)","TMPIMAGE211-AUDIT.md` PRESENT at start+end snapshots (20310 B)","TMPIMAGE210-AUDIT.md` PRESENT at start+end snapshots (20199 B)","TMPIMAGE209-AUDIT.md` PRESENT at start+end snapshots (20719 B)","TMPIMAGE208-AUDIT.md` PRESENT at start+end snapshots (20858 B)","TMPIMAGE207-AUDIT.md` PRESENT at start+end snapshots (20724 B)","TMPIMAGE206-AUDIT.md` PRESENT at start+end snapshots (22931 B)","TMPIMAGE205-AUDIT.md` PRESENT at start+end snapshots (23130 B)","TMPIMAGE204-AUDIT.md` PRESENT at start+end snapshots (24207 B)","TMPIMAGE203-AUDIT.md` PRESENT at start+end snapshots (22789 B)","TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (23147 B)","TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)","TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)","TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)","TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)","STATUS166-AUDIT.md` PRESENT at start+end snapshots (43548 B)","STATUS165-AUDIT.md` PRESENT at start+end snapshots (42070 B)","STATUS164-AUDIT.md` PRESENT at start+end snapshots (43410 B)","STATUS163-AUDIT.md` PRESENT at start+end snapshots (43721 B)","STATUS162-AUDIT.md` PRESENT at start+end snapshots (42825 B)","STATUS161-AUDIT.md` PRESENT at start+end snapshots (47375 B)","STATUS160-AUDIT.md` PRESENT at start+end snapshots (51728 B)","STATUS159-AUDIT.md` PRESENT at start+end snapshots (51102 B)","STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B)","STATUS157-AUDIT.md` PRESENT at start+end snapshots (50966 B)","STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)","STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)","STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)","STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)","ASSETS207-AUDIT.md` PRESENT at start+end snapshots (30336 B)","ASSETS206-AUDIT.md` PRESENT at start+end snapshots (28861 B)","ASSETS205-AUDIT.md` PRESENT at start+end snapshots (27893 B)","ASSETS204-AUDIT.md` PRESENT at start+end snapshots (26848 B)","ASSETS203-AUDIT.md` PRESENT at start+end snapshots (27669 B)","ASSETS202-AUDIT.md` PRESENT at start+end snapshots (26807 B)","ASSETS201-AUDIT.md` PRESENT at start+end snapshots (26163 B)","ASSETS200-AUDIT.md` PRESENT at start+end snapshots (25161 B)","ASSETS199-AUDIT.md` PRESENT at start+end snapshots (23508 B)","ASSETS198-AUDIT.md` PRESENT at start+end snapshots (24161 B)","ASSETS197-AUDIT.md` PRESENT at start+end snapshots (23143 B)","ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B)","ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)","ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)","ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)","ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)","ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)","PUSH259-AUDIT.md` ABSENT at start+end snapshots","PUSH258-AUDIT.md` PRESENT at start+end snapshots (4169 B)","PUSH257-AUDIT.md` PRESENT at start+end snapshots (3848 B)","PUSH256-AUDIT.md` PRESENT at start+end snapshots (4043 B)","PUSH255-AUDIT.md` PRESENT at start+end snapshots (4037 B)","PUSH254-AUDIT.md` PRESENT at start+end snapshots (3678 B)","PUSH253-AUDIT.md` PRESENT at start+end snapshots (3822 B)","PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B)","PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B)","PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B)","PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B)","PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)","PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)","PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)","PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)","PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)","PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)","ASSETS208-AUDIT.md` ABSENT at start+end snapshots",
"single snapshots not growth evidence","margin ~71MB declining series — watch gate","margin ~59MB declining series — watch gate","margin ~95MB declining series — watch gate","margin ~98MB declining series — watch gate","margin ~99MB declining series — watch gate","margin ~93MB declining series — watch gate","margin ~114MB declining series — watch gate","margin ~116MB declining series — watch gate","margin ~119MB declining series — watch gate","margin ~126MB declining series — watch gate","margin ~124MB declining series — watch gate","margin ~130MB declining series — watch gate","margin ~131MB declining series — watch gate","margin ~138MB declining series — watch gate","margin ~129MB declining series — watch gate","margin ~191MB declining series — watch gate",
"2026-12-12T08:49:11.596140+02:00","2026-12-12T08:49:44.636858+02:00",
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
    for s in ["TMPIMAGE216-AUDIT.md","TMPIMAGE215-AUDIT.md","TMPIMAGE214-AUDIT.md","STATUS166-AUDIT.md","STATUS165-AUDIT.md","ASSETS207-AUDIT.md","ASSETS206-AUDIT.md","PUSH259-AUDIT.md","PUSH258-AUDIT.md","PUSH257-AUDIT.md","PUSH256-AUDIT.md","PUSH255-AUDIT.md"]:
        print(f"SIBLING_LIVE {s} present={(ROOT/s).exists()} size={(ROOT/s).stat().st_size if (ROOT/s).exists() else None}")
    return ok
def main():
    seed="--seed" in sys.argv
    target=AUDIT
    scratch=ROOT/"tmp/phase-assets208"
    if seed:
        scratch.mkdir(parents=True,exist_ok=True)
        copy=scratch/"seed-audit.md"
        txt=AUDIT.read_text(errors="ignore").replace("7513206784","7513206785")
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
