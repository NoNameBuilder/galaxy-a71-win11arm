#!/usr/bin/env python3
import os, sys, pathlib, subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS189-AUDIT.md"
TOKENS=[
"DF_FREE 7655202816","7655202816-7441920000=213282816","7441920000","213282816","PASS",
"7654846464","7654846464-7655202816=-356352","7654846464-7441920000=212926464","212926464","-356352",
"7663484928","7662034944","7667908608","7671705600","7659597824","7668420608","7678676992","7659601920",
"7655202816-7663484928=-8282112","7655202816-7662034944=-6832128","7655202816-7667908608=-12705792","7655202816-7671705600=-16502784","7655202816-7659597824=-4395008","7655202816-7668420608=-13217792","7655202816-7678676992=-23474176","7655202816-7659601920=-4399104",
"-8282112","-6832128","-12705792","-16502784","-4395008","-13217792","221564928","220114944","225988608","229785600","217677824","226500608","236756992","217681920",
"356787644-356787644=0","356787644","1564672",
"43511cb63f493157bea60e95539d6c957073e8ad","43511cb6","43511cb",
"49b2ba07352a89f295970abaac9808fe93c69c1d","49b2ba07","49b2ba0",
"d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae828","d7cae82",
"1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","1697f04e","1697f04",
"d9d4d043dd335c2238209c6cd0811a5a7e02c3ca","d9d4d043","d9d4d04",
"922e45fc4ac9995de5bff6fe60388457b6404590","922e45fc","922e45f",
"PUSH244 may land","PUSH243 may land","PUSH242 may land","PUSH241 may land","5b82dc20","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
"10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
"IMG_COUNT 15","FEEDS_COUNT 2","mu_basecore-89034cbb","mu_basecore-8f10084c","readlink=mu_basecore-89034cbb",
"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img",
"1366644356","2026-12-12T20:26:37+02:00","2026-12-12T21:56:52+02:00","2026-12-12T20:26:51+02:00",
"12.243/13.748/12.247","44077/49492/44091","44072/49487/44086","12.242/13.746/12.246","12.296/13.800/12.300","44266/49681/44280","44258/49673/44272","12.294/13.798/12.298",
"STALE_CANDIDATE_COUNT 0","HOLD","depth1_file_sum=16173","depth1_file_sum=0",
"tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10",
"TMPIMAGE196-AUDIT.md` ABSENT at start+end snapshots","TMPIMAGE195-AUDIT.md` PRESENT at start+end snapshots (21608 B)","TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)","TMPIMAGE193-AUDIT.md` PRESENT at start+end snapshots (21579 B)","TMPIMAGE192-AUDIT.md` PRESENT at start+end snapshots (21565 B)","STATUS151-AUDIT.md` PRESENT at start+end snapshots (56646 B)","STATUS150-AUDIT.md` PRESENT at start+end snapshots (53495 B)","STATUS149-AUDIT.md` PRESENT at start+end snapshots (54419 B)","ASSETS188-AUDIT.md` PRESENT at start+end snapshots (26088 B)","ASSETS187-AUDIT.md` PRESENT at start+end snapshots (24829 B)","PUSH244-AUDIT.md` ABSENT at start+end snapshots","PUSH243-AUDIT.md` PRESENT at start+end snapshots (4428 B)","PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B)","PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B)","ASSETS189-AUDIT.md` ABSENT at start+end snapshots",
"single snapshots not growth evidence","margin ~220MB declining series — watch gate","margin ~213MB declining series — watch gate","margin ~222MB declining series — watch gate",
"2026-12-12T08:12:00.493671+02:00","2026-12-12T08:12:04.747028+02:00",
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
    for s in ["TMPIMAGE196-AUDIT.md","TMPIMAGE195-AUDIT.md","TMPIMAGE194-AUDIT.md","STATUS151-AUDIT.md","STATUS150-AUDIT.md","ASSETS188-AUDIT.md","PUSH244-AUDIT.md","PUSH243-AUDIT.md","PUSH242-AUDIT.md","PUSH241-AUDIT.md"]:
        print(f"SIBLING_LIVE {s} present={(ROOT/s).exists()} size={(ROOT/s).stat().st_size if (ROOT/s).exists() else None}")
    return ok
def main():
    seed="--seed" in sys.argv
    target=AUDIT
    scratch=ROOT/"tmp/phase-assets189"
    if seed:
        scratch.mkdir(parents=True,exist_ok=True)
        copy=scratch/"seed-audit.md"
        txt=AUDIT.read_text(errors="ignore").replace("7655202816","7655202817")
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
