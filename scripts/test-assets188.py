#!/usr/bin/env python3
import os, sys, pathlib, subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS188-AUDIT.md"
TOKENS=[
"DF_FREE 7663484928","7663484928-7441920000=221564928","7441920000","221564928","PASS",
"7662034944","7662034944-7663484928=-1449984","7662034944-7441920000=220114944","220114944","-1449984",
"7686791168","7683870720","7687168000","7685918720","7696945152","7696883712","7700709376","7702908928","7678676992","7659601920","7668420608","7696777216","7688757248","7702106112","7712190464","7667908608","7671705600","7663484928-7667908608=-4423680","7663484928-7671705600=-8220672","7663484928-7679201280=-15716352","7663484928-7678386176=-14901248","7663484928-7686791168=-23306240","7663484928-7683870720=-20385792","7663484928-7687168000=-23683072","7663484928-7685918720=-22433792","7663484928-7696945152=-33460224","7663484928-7696883712=-33398784","7663484928-7700709376=-37224448","7663484928-7702908928=-39424000","7663484928-7678676992=-15192064","7663484928-7659601920=3883008","7663484928-7668420608=-4935680","7663484928-7696777216=-33292288","7663484928-7688757248=-25272320","7663484928-7702106112=-38621184","7663484928-7712190464=-48705536","7688757248-7441920000=246837248","7696777216-7441920000=254857216","7678676992-7441920000=236756992","-4423680","-8220672","3883008","225988608","229785600","237281280","236466176","244871168","241950720","217681920","246837248","254857216","236756992","226500608",
"356787644-356787644=0","356787644","1564672",
"d7cae828732e1e0595b637fa171eeadd80a7375a","d7cae828","d7cae82",
"1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1","1697f04e","1697f04",
"d9d4d043dd335c2238209c6cd0811a5a7e02c3ca","d9d4d043","d9d4d04",
"922e45fc4ac9995de5bff6fe60388457b6404590","922e45fc","922e45f",
"7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f","7d53cd4c","7d53cd4",
"a3078cf82f89862211c657b8a780f5773d711774","a3078cf8","a3078cf",
"9f6aa7f446d6d734eb48143b6feb99d0d99c5a52","9f6aa7f4","9f6aa7f",
"106f87e2628c54c5cf884cc8444c5c431adb8d8d","106f87e2","106f87e",
"2e7d736edfa59509ec5025d7c664f8d6a2c4f77f","2e7d736e","2e7d736",
"a2aa749d164da4df6faaab91f65fe6ef3becaf55","a2aa749d","a2aa749",
"abaa5edc9a314386a75e4422dfe3fca5ed8b737c","abaa5edc","abaa5ed",
"0c07af97866a1133a8acaa23a5c8ae37c56579ac","0c07af97","0c07af9",
"fb043f043a1b461c2142c02deaaffe4ab57be320","fb043f04","fb043f0",
"40d57714f1b59f7132a9eba0db8d054095780421","40d57714","40d5771",
"67187280a58b5349dda8b4e67b6e7c73b024ab10","67187280","6718728",
"9a483dfe","9a483df","178e77456dd6293acb52d7cb56d6aca2bd24464a","178e7745","178e774","74dc6b17","74dc6b1",
"ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8","ec580bf3","ec580bf","b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f","b0ba53a8","b0ba53a","48d610439d81755b8c3f5e5fc09e04e59b72aecb","48d61043","48d6104","e4a84422b318396791844ca5145c050a64f6d06d","e4a84422","e4a8442",
"PUSH243 may land","PUSH242 may land","PUSH241 may land","PUSH240 may land","PUSH239 may land","PUSH238 may land","5b82dc20","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
"10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
"IMG_COUNT 15","FEEDS_COUNT 2","mu_basecore-89034cbb","mu_basecore-8f10084c","readlink=mu_basecore-89034cbb",
"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img",
"1366644356","2026-12-12T20:26:37+02:00","2026-12-12T21:56:52+02:00","2026-12-12T20:26:51+02:00",
"12.296/13.800/12.300","44266/49681/44280","44258/49673/44272","12.294/13.798/12.298","12.342/13.847/12.346","44432/49847/44446","44428/49843/44442","12.341/13.846/12.345","12.323/13.827/12.327","12.377/13.881/12.381","12.375/13.879/12.379",
"STALE_CANDIDATE_COUNT 0","HOLD","depth1_file_sum=16173","depth1_file_sum=0",
"tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10",
"TMPIMAGE194-AUDIT.md` PRESENT at start+end snapshots (21541 B)","TMPIMAGE193-AUDIT.md` PRESENT at start+end snapshots (21579 B)","TMPIMAGE192-AUDIT.md` PRESENT at start+end snapshots (21565 B)","STATUS150-AUDIT.md` PRESENT at start+end snapshots (53413 B start, 53495 B end)","TMPIMAGE191-AUDIT.md` PRESENT at start+end snapshots (21409 B)","STATUS149-AUDIT.md` PRESENT at start+end snapshots (54419 B)","STATUS148-AUDIT.md` PRESENT at start+end snapshots (53665 B)","TMPIMAGE190-AUDIT.md` PRESENT at start+end snapshots (20964 B)","STATUS147-AUDIT.md` PRESENT at start+end snapshots (56031 B)","TMPIMAGE189-AUDIT.md` PRESENT at start+end snapshots (20744 B)","STATUS146-AUDIT.md` PRESENT at start+end snapshots (56077 B)","TMPIMAGE188-AUDIT.md` PRESENT at start+end snapshots (20430 B)","STATUS145-AUDIT.md` PRESENT at start+end snapshots (54337 B)","ASSETS187-AUDIT.md` PRESENT at start+end snapshots (24829 B)","ASSETS186-AUDIT.md` PRESENT at start+end snapshots (24125 B)","ASSETS185-AUDIT.md` PRESENT at start+end snapshots (23099 B)","ASSETS184-AUDIT.md` PRESENT at start+end snapshots (22174 B)","ASSETS183-AUDIT.md` PRESENT at start+end snapshots (22253 B)","ASSETS182-AUDIT.md` PRESENT at start+end snapshots (20987 B)","ASSETS181-AUDIT.md` PRESENT at start+end snapshots (19737 B)","ASSETS180-AUDIT.md` PRESENT at start+end snapshots (19325 B)","PUSH243-AUDIT.md` ABSENT at start+end snapshots","PUSH242-AUDIT.md` PRESENT at start+end snapshots (4395 B)","PUSH241-AUDIT.md` PRESENT at start+end snapshots (4493 B)","PUSH240-AUDIT.md` PRESENT at start+end snapshots (4216 B)","PUSH239-AUDIT.md` PRESENT at start+end snapshots (4140 B)","PUSH238-AUDIT.md` PRESENT at start+end snapshots (4345 B)","PUSH237-AUDIT.md` PRESENT at start+end snapshots (4273 B)","PUSH236-AUDIT.md` PRESENT at start+end snapshots (4372 B)","ASSETS188-AUDIT.md` ABSENT at start+end snapshots",
"single snapshots not growth evidence","margin ~222MB declining series — watch gate","margin ~226MB declining series — watch gate","margin ~229MB declining series — watch gate","margin ~237MB declining series — watch gate","margin ~236MB declining series — watch gate","margin ~244MB declining series — watch gate",
"2026-12-12T08:08:50.819888+02:00","2026-12-12T08:08:58.642167+02:00",
]
EXPECTED_IMGS={"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img"}
def check(text):
    return [t for t in TOKENS if t not in text]
def live():
    ok=True
    try:
        v=os.statvfs(ROOT); print(f"DF_FREE_LIVE {v.f_bavail*v.f_bsize}")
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
    for s in ["TMPIMAGE194-AUDIT.md","TMPIMAGE193-AUDIT.md","TMPIMAGE192-AUDIT.md","STATUS150-AUDIT.md","STATUS149-AUDIT.md","ASSETS187-AUDIT.md","PUSH243-AUDIT.md","PUSH242-AUDIT.md","PUSH241-AUDIT.md","PUSH240-AUDIT.md","PUSH239-AUDIT.md","PUSH238-AUDIT.md","PUSH237-AUDIT.md"]:
        print(f"SIBLING_LIVE {s} present={(ROOT/s).exists()} size={(ROOT/s).stat().st_size if (ROOT/s).exists() else None}")
    return ok
def main():
    seed="--seed" in sys.argv
    target=AUDIT
    scratch=ROOT/"tmp/phase-assets188"
    if seed:
        scratch.mkdir(parents=True,exist_ok=True)
        copy=scratch/"seed-audit.md"
        txt=AUDIT.read_text(errors="ignore").replace("7663484928","7663484929")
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
