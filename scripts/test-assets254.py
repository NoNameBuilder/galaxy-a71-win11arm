#!/usr/bin/env python3
import os,sys,pathlib,subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS254-AUDIT.md"
TOKENS=['7023755264-7441920000=-418164736','7027208192-7023755264=3452928','7027208192-7441920000=-414711808','7027146752-7441920000=-414773248','7027146752-7023755264=3391488','7027146752-7027208192=-61440','356787644-356787644=0','7447707648-7441920000=5787648','7023755264-7023755264=0','7023755264+1366644356=8390399620','8390399620-7441920000=948479620','7027146752+1366644356=8393791108','8393791108-7441920000=951871108','7023755264-7026933760=-3178496','7023755264-7026905088=-3149824','7023755264-7026892800=-3137536','7023755264-7044997120=-21241856','7023755264-6123814912=899940352','DF_FREE 7023755264','DF_FREE_END 7027208192','DF_FREE_ENDPROBE 7027146752','7023755264','7027208192','7027146752','-418164736','-414711808','-414773248','3452928','3391488','-61440','FAIL','CRITICAL','FLAG','7441920000','356787644','1564672','1366644356','5b82dc20','5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15','10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d','IMG_COUNT 15','OUT_COUNT 27','FEEDS_COUNT 2','mu_basecore-89034cbb','mu_basecore-8f10084c','readlink=mu_basecore-89034cbb','STALE_CANDIDATE_COUNT 0','HOLD','depth1_file_sum=16173','depth1_file_sum=0','tmp/phase-fd10','tmp/phase-drivers2','tmp/phase-pack10','single snapshots not growth evidence','DO NOT build/clone','2026-12-12T20:26:37+02:00','2026-12-12T21:56:52+02:00','2026-12-12T20:26:51+02:00','2026-12-12T10:53:04.491856+02:00','2026-12-12T10:53:08.262039+02:00','2026-12-12T10:53:08.339725+02:00','9.559/11.063/9.563','9.558/11.062/9.562','34412.508/39827.508/34426.508','34408.738/39823.738/34422.738','34408.660/39823.660/34422.660','9.680/11.184/9.684','9.679/11.183/9.683','34848.464/40263.464/34862.464','34565.945/39980.945/34579.945','7044997120','7026933760','7026905088','7026892800','-414986240','-415027200','-3178496','-3149824','-3137536','6123814912','7447707648','5787648','948479620','951871108','8390399620','8393791108','Mu-a71-boot-bisect.img','Mu-a71-boot-memmaprev.img','Mu-a71-boot-pristine.img','Mu-a71-boot-r08rev.img','Mu-a71-boot-r09rev.img','Mu-a71-boot-r11rev.img','Mu-a71-boot-seclog.img','Mu-a71-boot.img','Mu-a71-boot10.img','Mu-a71-boot11.img','Mu-a71-boot12-fd12.img','Mu-a71-boot12.img','Mu-a71-boot9.img','a71-esp-rehearsal.img','a71-winpe.img','052739acc5e0033be362b0cd9f55ceedf240a307','052739ac','052739a','2651c077c5e64a976ab8f81b47167e13b2d0c94b','2651c077','2651c07','1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5','1e2bc1ae','1e2bc1a','c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c','c4c2eedf','c4c2eed','efb36023bb45727d245b83479d39736c3a5250cd','efb36023','efb3602','90108f5aabf8acbd276bb27956e3c9510a58f085','90108f5a','90108f5','PUSH293 may land','`TMPIMAGE265-AUDIT.md` PRESENT at start+end+endprobe snapshots (20860 B)','`TMPIMAGE264-AUDIT.md` PRESENT at start+end+endprobe snapshots (20600 B)','`TMPIMAGE263-AUDIT.md` PRESENT at start+end+endprobe snapshots (20115 B)','`TMPIMAGE262-AUDIT.md` PRESENT at start+end+endprobe snapshots (20143 B)','`TMPIMAGE261-AUDIT.md` PRESENT at start+end+endprobe snapshots (20072 B)','`STATUS195-AUDIT.md` PRESENT at start+end+endprobe snapshots (60133 B)','`STATUS194-AUDIT.md` PRESENT at start+end+endprobe snapshots (61502 B)','`STATUS193-AUDIT.md` PRESENT at start+end+endprobe snapshots (59005 B)','`STATUS192-AUDIT.md` PRESENT at start+end+endprobe snapshots (58058 B)','`STATUS191-AUDIT.md` PRESENT at start+end+endprobe snapshots (56268 B)','`ASSETS254-AUDIT.md` ABSENT at start+end+endprobe snapshots','`ASSETS253-AUDIT.md` PRESENT at start+end+endprobe snapshots (17979 B)','`ASSETS252-AUDIT.md` PRESENT at start+end+endprobe snapshots (17509 B)','`ASSETS251-AUDIT.md` PRESENT at start+end+endprobe snapshots (17092 B)','`ASSETS250-AUDIT.md` PRESENT at start+end+endprobe snapshots (16395 B)','`ASSETS249-AUDIT.md` PRESENT at start+end+endprobe snapshots (46357 B)','`PUSH296-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH295-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH294-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH293-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH292-AUDIT.md` PRESENT at start+end+endprobe snapshots (4777 B)','`PUSH291-AUDIT.md` PRESENT at start+end+endprobe snapshots (4389 B)','`PUSH290-AUDIT.md` PRESENT at start+end+endprobe snapshots (4365 B)','`PUSH289-AUDIT.md` PRESENT at start+end+endprobe snapshots (4213 B)']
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
 for si in ['TMPIMAGE265-AUDIT.md','TMPIMAGE264-AUDIT.md','TMPIMAGE263-AUDIT.md','TMPIMAGE262-AUDIT.md','TMPIMAGE261-AUDIT.md','STATUS195-AUDIT.md','STATUS194-AUDIT.md','STATUS193-AUDIT.md','STATUS192-AUDIT.md','STATUS191-AUDIT.md','ASSETS254-AUDIT.md','ASSETS253-AUDIT.md','ASSETS252-AUDIT.md','ASSETS251-AUDIT.md','ASSETS250-AUDIT.md','ASSETS249-AUDIT.md','PUSH296-AUDIT.md','PUSH295-AUDIT.md','PUSH294-AUDIT.md','PUSH293-AUDIT.md','PUSH292-AUDIT.md','PUSH291-AUDIT.md','PUSH290-AUDIT.md','PUSH289-AUDIT.md']:
  pp=ROOT/si; print(f"SIBLING_LIVE {si} present={pp.exists()} size={pp.stat().st_size if pp.exists() else None}")
 return ok
def main():
 seed="--seed" in sys.argv; scratch=ROOT/"tmp/phase-assets254"
 if seed:
  scratch.mkdir(parents=True,exist_ok=True); copy=scratch/"seed-audit.md"
  copy.write_text(AUDIT.read_text(errors="ignore").replace('7023755264','7023755265')); target=copy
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
