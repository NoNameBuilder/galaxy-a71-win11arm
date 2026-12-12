#!/usr/bin/env python3
import os, sys, pathlib, subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS201-AUDIT.md"
TOKENS=[
"DF_FREE 7580602368","7580602368-7441920000=138682368","7441920000","138682368","PASS",
"7548588032","7548588032-7580602368=-32014336","7548588032-7441920000=106668032","106668032","-32014336","7585021952","7584968704",
"7594323968","7593709568","7601848320","7595782144","7605080064","7604723712","7612538880","7621242880","7625621504","7624822784","7602270208","7602012160","7585021952","7584968704",
"7580602368-7585021952=-4419584","7580602368-7584968704=-4366336","7580602368-7594323968=-13721600","7580602368-7593709568=-13107200","7580602368-7601848320=-21245952","7580602368-7595782144=-15179776","7580602368-7605080064=-24477696","7580602368-7604723712=-24121344","7580602368-7612538880=-31936512","7580602368-7621242880=-40640512","7580602368-7602270208=-21667840","7580602368-7602012160=-21409792","7580602368-7625621504=-45019136","7580602368-7624822784=-44220416",
"159928320","153862144","163160064","162803712","170618880","179322880","183701504","182902784","160350208","160092160","191188992","195637248","195538944","186892288","185118720","190083072","190697472",
"356787644-356787644=0","356787644","1564672",
"7585021952","7584968704","143101952","143048704","152403968","151789568","138682368","106668032","8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e","8cedc7c2","8cedc7c",
"21bbaf8a2caf9f324c745787262741a194301691","21bbaf8a","21bbaf8",
"9e44f179874847c369589714d11e4745a37d5726","9e44f179","9e44f17",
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
"PUSH253 may land","PUSH252 may land","PUSH251 may land","PUSH250 may land","PUSH249 may land","PUSH248 may land","PUSH247 may land","PUSH246 may land","PUSH245 may land","PUSH244 may land","PUSH243 may land","5b82dc20","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
"10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
"IMG_COUNT 15","FEEDS_COUNT 2","mu_basecore-89034cbb","mu_basecore-8f10084c","readlink=mu_basecore-89034cbb",
"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img",
"1366644356","2026-12-12T20:26:37+02:00","2026-12-12T21:56:52+02:00","2026-12-12T20:26:51+02:00",
"11.932/13.436/11.936","42954.915/48369.915/42968.915","11.931/13.435/11.935","42952.798/48367.798/42966.798","11.961/13.465/11.965","43059.812/48474.812/43073.812","11.961/13.465/11.964","43057.904/48472.904/43071.904",
"STALE_CANDIDATE_COUNT 0","HOLD","depth1_file_sum=16173","depth1_file_sum=0",
"tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10",
"TMPIMAGE207-AUDIT.md` ABSENT at start+end snapshots","TMPIMAGE206-AUDIT.md` PRESENT at start+end snapshots (22931 B)","TMPIMAGE205-AUDIT.md` PRESENT at start+end snapshots (23130 B)","TMPIMAGE204-AUDIT.md` PRESENT at start+end snapshots (24207 B)","TMPIMAGE203-AUDIT.md` PRESENT at start+end snapshots (22789 B)","TMPIMAGE202-AUDIT.md` PRESENT at start+end snapshots (23147 B)","TMPIMAGE201-AUDIT.md` PRESENT at start+end snapshots (23100 B)","TMPIMAGE200-AUDIT.md` PRESENT at start+end snapshots (23003 B)","TMPIMAGE199-AUDIT.md` PRESENT at start+end snapshots (22768 B)","TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)","STATUS160-AUDIT.md` ABSENT at start+end snapshots","STATUS159-AUDIT.md` PRESENT at start+end snapshots (51102 B)","STATUS158-AUDIT.md` PRESENT at start+end snapshots (48872 B)","STATUS157-AUDIT.md` PRESENT at start+end snapshots (50966 B)","STATUS156-AUDIT.md` PRESENT at start+end snapshots (60234 B)","STATUS155-AUDIT.md` PRESENT at start+end snapshots (53863 B)","STATUS154-AUDIT.md` PRESENT at start+end snapshots (54695 B)","STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)","ASSETS200-AUDIT.md` PRESENT at start+end snapshots (25161 B)","ASSETS199-AUDIT.md` PRESENT at start+end snapshots (23508 B)","ASSETS198-AUDIT.md` PRESENT at start+end snapshots (24161 B)","ASSETS197-AUDIT.md` PRESENT at start+end snapshots (23143 B)","ASSETS196-AUDIT.md` PRESENT at start+end snapshots (21916 B)","ASSETS195-AUDIT.md` PRESENT at start+end snapshots (22370 B)","ASSETS194-AUDIT.md` PRESENT at start+end snapshots (21055 B)","ASSETS193-AUDIT.md` PRESENT at start+end snapshots (23221 B)","ASSETS192-AUDIT.md` PRESENT at start+end snapshots (21850 B)","ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)","PUSH253-AUDIT.md` ABSENT at start+end snapshots","PUSH252-AUDIT.md` PRESENT at start+end snapshots (4170 B)","PUSH251-AUDIT.md` PRESENT at start+end snapshots (4714 B)","PUSH250-AUDIT.md` PRESENT at start+end snapshots (4415 B)","PUSH249-AUDIT.md` PRESENT at start+end snapshots (4426 B)","PUSH248-AUDIT.md` PRESENT at start+end snapshots (4507 B)","PUSH247-AUDIT.md` PRESENT at start+end snapshots (4495 B)","PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)","PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)","PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)","PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)","ASSETS201-AUDIT.md` ABSENT at start+end snapshots",
"single snapshots not growth evidence","margin ~139MB declining series — watch gate","margin ~107MB declining series — watch gate","margin ~143MB declining series — watch gate","margin ~152MB declining series — watch gate","margin ~154MB declining series — watch gate","margin ~160MB declining series — watch gate","margin ~163MB declining series — watch gate","margin ~170MB declining series — watch gate","margin ~179MB declining series — watch gate","margin ~186MB declining series — watch gate","margin ~191MB declining series — watch gate",
"2026-12-12T08:30:42.084842+02:00","2026-12-12T08:30:44.202134+02:00",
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
    for s in ["TMPIMAGE207-AUDIT.md","TMPIMAGE206-AUDIT.md","TMPIMAGE205-AUDIT.md","TMPIMAGE204-AUDIT.md","TMPIMAGE203-AUDIT.md","TMPIMAGE202-AUDIT.md","TMPIMAGE201-AUDIT.md","TMPIMAGE200-AUDIT.md","STATUS160-AUDIT.md","STATUS159-AUDIT.md","STATUS158-AUDIT.md","STATUS157-AUDIT.md","STATUS156-AUDIT.md","STATUS155-AUDIT.md","ASSETS200-AUDIT.md","ASSETS199-AUDIT.md","ASSETS198-AUDIT.md","ASSETS197-AUDIT.md","ASSETS196-AUDIT.md","ASSETS195-AUDIT.md","ASSETS194-AUDIT.md","PUSH253-AUDIT.md","PUSH252-AUDIT.md","PUSH251-AUDIT.md","PUSH250-AUDIT.md","PUSH249-AUDIT.md","PUSH248-AUDIT.md","PUSH247-AUDIT.md"]:
        print(f"SIBLING_LIVE {s} present={(ROOT/s).exists()} size={(ROOT/s).stat().st_size if (ROOT/s).exists() else None}")
    return ok
def main():
    seed="--seed" in sys.argv
    target=AUDIT
    scratch=ROOT/"tmp/phase-assets201"
    if seed:
        scratch.mkdir(parents=True,exist_ok=True)
        copy=scratch/"seed-audit.md"
        txt=AUDIT.read_text(errors="ignore").replace("7580602368","7580602369")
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
