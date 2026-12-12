#!/usr/bin/env python3
import os,sys,pathlib,subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS250-AUDIT.md"
TOKENS=['6159220736-7441920000=-1282699264','6160908288-6159220736=1687552','6160908288-7441920000=-1281011712','6159757312-7441920000=-1282162688','6159757312-6159220736=536576','6159757312-6160908288=-1150976','356787644-356787644=0','7447707648-7441920000=5787648','6159220736-6159220736=0','6159220736+1366644356=7525865092','7525865092-7441920000=83945092','6159220736-6536937472=-377716736','6159220736-6483742720=-324521984','6159220736-6479499264=-320278528','DF_FREE 6159220736','DF_FREE_END 6160908288','DF_FREE_ENDPROBE 6159757312','6159220736','6160908288','6159757312','-1282699264','-1281011712','-1282162688','1687552','536576','-1150976','FAIL','CRITICAL','FLAG','7441920000','356787644','1564672','1366644356','5b82dc20','5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15','10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d','IMG_COUNT 15','OUT_COUNT 27','FEEDS_COUNT 2','mu_basecore-89034cbb','mu_basecore-8f10084c','readlink=mu_basecore-89034cbb','STALE_CANDIDATE_COUNT 0','HOLD','depth1_file_sum=16173','depth1_file_sum=0','tmp/phase-fd10','tmp/phase-drivers2','tmp/phase-pack10','single snapshots not growth evidence','DO NOT build/clone','2026-12-12T20:26:37+02:00','2026-12-12T21:56:52+02:00','2026-12-12T20:26:51+02:00','2026-12-12T10:41:03.565906+02:00','2026-12-12T10:41:12.159120+02:00','2026-12-12T10:41:45.845751+02:00','9.759/11.263/9.763','9.757/11.261/9.761','9.748/11.252/9.751','35133.434/40548.434/35147.434','35124.841/40539.841/35138.841','35091.154/40506.154/35105.154','9.786/11.290/9.789','35227.817/40642.817/35241.817','6536937472','6483742720','6479499264','-904982528','-962420736','7240744960','-703807488','7447707648','5787648','Mu-a71-boot-bisect.img','Mu-a71-boot-memmaprev.img','Mu-a71-boot-pristine.img','Mu-a71-boot-r08rev.img','Mu-a71-boot-r09rev.img','Mu-a71-boot-r11rev.img','Mu-a71-boot-seclog.img','Mu-a71-boot.img','Mu-a71-boot10.img','Mu-a71-boot11.img','Mu-a71-boot12-fd12.img','Mu-a71-boot12.img','Mu-a71-boot9.img','a71-esp-rehearsal.img','a71-winpe.img','c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c','c4c2eedf','c4c2eed','efb36023bb45727d245b83479d39736c3a5250cd','efb36023','efb3602','90108f5aabf8acbd276bb27956e3c9510a58f085','90108f5a','90108f5','02b8b911b30f575552769d24127ce2cc0b00c618','02b8b911','02b8b91','PUSH291 may land','PUSH290 may land','`TMPIMAGE260-AUDIT.md` PRESENT at start+end+endprobe snapshots (20342 B)','`TMPIMAGE259-AUDIT.md` PRESENT at start+end+endprobe snapshots (20037 B)','`STATUS193-AUDIT.md` ABSENT at start+end+endprobe snapshots','`STATUS192-AUDIT.md` PRESENT at start+end+endprobe snapshots (58058 B)','`STATUS191-AUDIT.md` PRESENT at start+end+endprobe snapshots (56268 B)','`ASSETS250-AUDIT.md` ABSENT at start+end+endprobe snapshots','`ASSETS249-AUDIT.md` PRESENT at start+end+endprobe snapshots (46357 B)','`ASSETS248-AUDIT.md` PRESENT at start+end+endprobe snapshots (43371 B)','`PUSH292-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH291-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH290-AUDIT.md` PRESENT at start+end+endprobe snapshots (4365 B)','`PUSH289-AUDIT.md` PRESENT at start+end+endprobe snapshots (4213 B)']
EXPECTED_IMGS={'a71-esp-rehearsal.img','Mu-a71-boot11.img','Mu-a71-boot-pristine.img','Mu-a71-boot9.img','Mu-a71-boot-r11rev.img','Mu-a71-boot-memmaprev.img','Mu-a71-boot-seclog.img','Mu-a71-boot-r08rev.img','Mu-a71-boot.img','Mu-a71-boot12.img','Mu-a71-boot-bisect.img','a71-winpe.img','Mu-a71-boot10.img','Mu-a71-boot-r09rev.img','Mu-a71-boot12-fd12.img'}
def check(text): return [t for t in TOKENS if t not in text]
def live():
 ok=True
 try:
  v=os.statvfs(ROOT); free=v.f_bavail*v.f_frsize; print(f"DF_FREE_LIVE {free}"); print(f"DF_GATE_LIVE_MARGIN {free-7441920000}")
 except Exception as ex: print(f"DF_FREE_LIVE_ERROR {ex!r}"); ok=False
 try:
  r=subprocess.run(["git","-C",str(ROOT),"rev-parse","--short","HEAD"],capture_output=True,text=True,timeout=10); print(f"HEAD_SHORT_LIVE {r.stdout.strip()}")
 except Exception as ex: print(f"HEAD_SHORT_LIVE_ERROR {ex!r}")
 out=ROOT/"out"; imgs={n for n in os.listdir(out) if n.endswith(".img")}; print(f"IMG_COUNT_LIVE {len(imgs)}")
 if imgs!=EXPECTED_IMGS: ok=False; print(f"IMG_SET_MISMATCH {sorted(imgs)}")
 for n in ["Mu-a71-boot-r09rev.img","Mu-a71-boot12.img","Mu-a71-boot12-fd12.img"]:
  sz=(out/n).stat().st_size; print(f"{n} LIVE_SIZE {sz}")
  if sz!=1564672: ok=False
 feeds=pathlib.Path("/home/signalss/a71/UniXNU/out/feeds"); fn=sorted(os.listdir(feeds)); print(f"FEEDS_LIVE {fn}")
 if len(fn)!=2: ok=False
 mu=feeds/"mu_basecore-89034cbb"; link=feeds/"mu_basecore-8f10084c"
 if mu.is_symlink() or not mu.is_dir(): ok=False; print("MU_NOT_DIR")
 if not link.is_symlink() or os.readlink(link)!="mu_basecore-89034cbb": ok=False; print("LINK_BAD")
 for dd in ["tmp/phase-fd10","tmp/phase-drivers2","tmp/phase-pack10"]:
  p=ROOT/dd; print(f"{dd} LIVE isdir={p.is_dir()}")
  if not p.is_dir(): ok=False
 for si in ['TMPIMAGE260-AUDIT.md','TMPIMAGE259-AUDIT.md','STATUS193-AUDIT.md','STATUS192-AUDIT.md','STATUS191-AUDIT.md','ASSETS250-AUDIT.md','ASSETS249-AUDIT.md','ASSETS248-AUDIT.md','PUSH292-AUDIT.md','PUSH291-AUDIT.md','PUSH290-AUDIT.md','PUSH289-AUDIT.md']:
  pp=ROOT/si; print(f"SIBLING_LIVE {si} present={pp.exists()} size={pp.stat().st_size if pp.exists() else None}")
 return ok
def main():
 seed="--seed" in sys.argv; scratch=ROOT/"tmp/phase-assets250"
 if seed:
  scratch.mkdir(parents=True,exist_ok=True); copy=scratch/"seed-audit.md"
  copy.write_text(AUDIT.read_text(errors="ignore").replace('6159220736','6159220737')); target=copy
  missing=check(target.read_text(errors="ignore"))
  try: copy.unlink()
  except: pass
  if missing: print(f"RESULT FAIL seed missing={missing[:5]}"); return 1
  print("RESULT FAIL seed unexpected pass"); return 1
 text=AUDIT.read_text(errors="ignore") if AUDIT.exists() else ""; missing=check(text)
 if missing: print(f"RESULT FAIL missing={missing}"); return 1
 if not live(): print("RESULT FAIL live"); return 1
 print("RESULT PASS"); return 0
if __name__=="__main__": sys.exit(main())
