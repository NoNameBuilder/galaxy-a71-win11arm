#!/usr/bin/env python3
import os, sys, pathlib, subprocess, shutil
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS174-AUDIT.md"
TOKENS=[
"DF_FREE 7741054976","7741054976-7441920000=299134976","7441920000","299134976","PASS",
"7739985920","7739985920-7741054976=-1069056","7739985920-7441920000=298065920","298065920","-1069056",
"7741054976-7755022336=-13967360","7741054976-7755120640=-14065664","7741054976-7763058688=-22003712","7741054976-7760683008=-19628032","7741054976-7757783040=-16728064","7741054976-7763193856=-22138880",
"356787644-356787644=0","356787644","1564672",
"a2aa749d164da4df6faaab91f65fe6ef3becaf55","a2aa749d","a2aa749",
"abaa5edc9a314386a75e4422dfe3fca5ed8b737c","abaa5edc","abaa5ed",
"0c07af97866a1133a8acaa23a5c8ae37c56579ac","0c07af97","0c07af9",
"fb043f043a1b461c2142c02deaaffe4ab57be320","fb043f04","fb043f0",
"40d57714f1b59f7132a9eba0db8d054095780421","40d57714","40d5771",
"67187280a58b5349dda8b4e67b6e7c73b024ab10","67187280","6718728",
"9a483dfe","9a483df","178e77456dd6293acb52d7cb56d6aca2bd24464a","178e7745","178e774","74dc6b17","74dc6b1",
"ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8","ec580bf3","ec580bf",
"PUSH233 may land","PUSH234 may land","PUSH232 may land","5b82dc20","5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
"10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
"IMG_COUNT 15","FEEDS_COUNT 2","mu_basecore-89034cbb","mu_basecore-8f10084c","readlink=mu_basecore-89034cbb",
"Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img",
"1366644356","2026-12-12T20:26:37+02:00","2026-12-12T21:56:52+02:00","2026-12-12T20:26:51+02:00",
"12.739/14.243/12.743","12.729/14.233/12.733","45860/51275/45874","45824/51239/45838",
"STALE_CANDIDATE_COUNT 0","HOLD","depth1_file_sum=16173","depth1_file_sum=0",
"tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10",
"TMPIMAGE181-AUDIT.md` PRESENT at start+end snapshots (20932 B)","STATUS141-AUDIT.md` PRESENT at start+end snapshots (51039 B start / 51140 B end)","ASSETS173-AUDIT.md` PRESENT at start+end snapshots (19334 B)","PUSH233-AUDIT.md` PRESENT at start+end snapshots (4386 B)","PUSH234-AUDIT.md` ABSENT at start+end snapshots","PUSH232-AUDIT.md` PRESENT at start+end snapshots (4274 B)","ASSETS174-AUDIT.md` ABSENT at start+end snapshots",
"single snapshots not growth evidence","margin ~299MB declining series — watch gate","~313MB declining series — watch gate",
"2026-12-12T07:42:16.562677+02:00","2026-12-12T07:42:52.699679+02:00",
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
    for s in ["TMPIMAGE181-AUDIT.md","STATUS141-AUDIT.md","ASSETS173-AUDIT.md","PUSH233-AUDIT.md","PUSH234-AUDIT.md"]:
        print(f"SIBLING_LIVE {s} present={(ROOT/s).exists()} size={(ROOT/s).stat().st_size if (ROOT/s).exists() else None}")
    return ok
def main():
    seed="--seed" in sys.argv
    target=AUDIT
    scratch=ROOT/"tmp/phase-assets174"
    if seed:
        scratch.mkdir(parents=True,exist_ok=True)
        copy=scratch/"seed-audit.md"
        txt=AUDIT.read_text(errors="ignore").replace("7741054976","7741054975")
        copy.write_text(txt); target=copy
        missing=check(target.read_text(errors="ignore"))
        try: copy.unlink()
        except: pass
        # only rmdir if empty (snapshot.py may remain pre-cleanup)
        try: scratch.rmdir()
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
