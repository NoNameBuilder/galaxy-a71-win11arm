#!/usr/bin/env python3
import os, sys, pathlib, subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS192-AUDIT.md"
TOKENS=[
"DF_FREE 7637557248","7637557248-7441920000=195637248","7441920000","195637248","PASS",
"7637458944","7637458944-7637557248=-98304","7637458944-7441920000=195538944","195538944","-98304",
"7643791360","7646154752","7644524544","7644131328","7655202816","7654846464","7663484928","7662034944","7667908608","7671705600","7644282880","7643394048","7659597824","7655653376","7645155328","7645011968",
"7637557248-7643791360=-6234112","7637557248-7646154752=-8597504","7637557248-7644524544=-6967296","7637557248-7644131328=-6574080","7637557248-7655202816=-17645568","7637557248-7654846464=-17289216","7637557248-7663484928=-25927680","7637557248-7662034944=-24477696","7637557248-7667908608=-30351360","7637557248-7671705600=-34148352","7637557248-7644282880=-6725632","7637557248-7643394048=-5836800","7637557248-7659597824=-22040576","7637557248-7655653376=-18096128","7637557248-7645155328=-7598080","7637557248-7645011968=-7454720",
"-6234112","-8597504","-6967296","-6574080","-17645568","-17289216","213282816","212926464","221564928","220114944","225988608","229785600","217677824","213733376","202362880","201474048","203235328","203091968",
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
"12.166/13.670/12.170","43799/49214/43813","12.165/13.670/12.169","43796/49211/43810","12.19/13.694/12.193","43882/49297/43896","12.188/13.692/12.192","43877/49292/43891","12.183/13.688/12.187",
"STALE_CANDIDATE_COUNT 0","HOLD","depth1_file_sum=16173","depth1_file_sum=0",
"tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10",
"TMPIMAGE198-AUDIT.md` PRESENT at start+end snapshots (22487 B)","TMPIMAGE197-AUDIT.md` PRESENT at start+end snapshots (22126 B)","TMPIMAGE196-AUDIT.md` PRESENT at start+end snapshots (22150 B)","TMPIMAGE195-AUDIT.md` PRESENT at start+end snapshots (21608 B)","TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)","STATUS154-AUDIT.md` ABSENT at start+end snapshots","STATUS153-AUDIT.md` PRESENT at start+end snapshots (51324 B)","STATUS152-AUDIT.md` PRESENT at start+end snapshots (55664 B)","STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B)","STATUS150-AUDIT.md` PRESENT at start+end snapshots (53495 B)","ASSETS191-AUDIT.md` PRESENT at start+end snapshots (20374 B)","ASSETS190-AUDIT.md` PRESENT at start+end snapshots (19786 B)","ASSETS189-AUDIT.md` PRESENT at start+end snapshots (19433 B)","ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B)","PUSH247-AUDIT.md` ABSENT at start+end snapshots","PUSH246-AUDIT.md` PRESENT at start+end snapshots (4323 B)","PUSH245-AUDIT.md` PRESENT at start+end snapshots (4506 B)","PUSH244-AUDIT.md` PRESENT at start+end snapshots (4336 B)","PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)","ASSETS192-AUDIT.md` ABSENT at start+end snapshots",
"single snapshots not growth evidence","margin ~195MB declining series — watch gate","margin ~204MB declining series — watch gate",
"2026-12-12T08:16:38.419284+02:00","2026-12-12T08:16:41.319067+02:00",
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
    for s in ["TMPIMAGE198-AUDIT.md","TMPIMAGE197-AUDIT.md","TMPIMAGE196-AUDIT.md","TMPIMAGE195-AUDIT.md","STATUS154-AUDIT.md","STATUS153-AUDIT.md","STATUS152-AUDIT.md","STATUS151-AUDIT.md","ASSETS191-AUDIT.md","ASSETS190-AUDIT.md","PUSH247-AUDIT.md","PUSH246-AUDIT.md","PUSH245-AUDIT.md","PUSH244-AUDIT.md","PUSH243-AUDIT.md"]:
        print(f"SIBLING_LIVE {s} present={(ROOT/s).exists()} size={(ROOT/s).stat().st_size if (ROOT/s).exists() else None}")
    return ok
def main():
    seed="--seed" in sys.argv
    target=AUDIT
    scratch=ROOT/"tmp/phase-assets192"
    if seed:
        scratch.mkdir(parents=True,exist_ok=True)
        copy=scratch/"seed-audit.md"
        txt=AUDIT.read_text(errors="ignore").replace("7637557248","7637557249")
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
