#!/usr/bin/env python3
import os,sys,pathlib,subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS256-AUDIT.md"
TOKENS=['7003463680-7441920000=-438456320','7003234304-7003463680=-229376','7003234304-7441920000=-438685696','7002853376-7441920000=-439066624','7002853376-7003463680=-610304','7002853376-7003234304=-380928','356787644-356787644=0','7447707648-7441920000=5787648','7003463680-7003463680=0','7003463680+1366644356=8370108036','8370108036-7441920000=928188036','7002853376+1366644356=8369497732','8369497732-7441920000=927577732','7003463680-7012818944=-9355264','7003463680-7015772160=-12308480','7003463680-7015763968=-12300288','7003463680-7023755264=-20291584','7003463680-7026933760=-23470080','7003463680-7044997120=-41533440','7003463680-6123814912=879648768','DF_FREE 7003463680','DF_FREE_END 7003234304','DF_FREE_ENDPROBE 7002853376','7003463680','7003234304','7002853376','-438456320','-438685696','-439066624','-229376','-610304','-380928','FAIL','CRITICAL','FLAG','7441920000','356787644','1564672','1366644356','5b82dc20','5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15','10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d','IMG_COUNT 15','OUT_COUNT 27','FEEDS_COUNT 2','mu_basecore-89034cbb','mu_basecore-8f10084c','readlink=mu_basecore-89034cbb','STALE_CANDIDATE_COUNT 0','HOLD','depth1_file_sum=16173','depth1_file_sum=0','tmp/phase-fd10','tmp/phase-drivers2','tmp/phase-pack10','single snapshots not growth evidence','DO NOT build/clone','2026-12-12T20:26:37+02:00','2026-12-12T21:56:52+02:00','2026-12-12T20:26:51+02:00','2026-12-12T10:56:54.324005+02:00','2026-12-12T10:56:57.470956+02:00','2026-12-12T10:56:59.739489+02:00','9.495/10.999/9.499','9.494/10.998/9.498','34182.676/39597.676/34196.676','34179.529/39594.529/34193.529','34177.261/39592.261/34191.261','9.559/11.063/9.563','9.558/11.062/9.562','34412.508/39827.508/34426.508','34408.738/39823.738/34422.738','34848.464/40263.464/34862.464','34565.945/39980.945/34579.945','9.530/11.034/9.534','34309.074/39724.074/34323.074','34306.545/39721.545/34320.545','7012818944','7015772160','7015763968','7023755264','7026933760','7044997120','6123814912','7447707648','5787648','928188036','927577732','8370108036','8369497732','-429101056','-426156032','-418164736','-9355264','-12308480','-12300288','-20291584','-23470080','-41533440','879648768','-444243968','Mu-a71-boot-bisect.img','Mu-a71-boot-memmaprev.img','Mu-a71-boot-pristine.img','Mu-a71-boot-r08rev.img','Mu-a71-boot-r09rev.img','Mu-a71-boot-r11rev.img','Mu-a71-boot-seclog.img','Mu-a71-boot.img','Mu-a71-boot10.img','Mu-a71-boot11.img','Mu-a71-boot12-fd12.img','Mu-a71-boot12.img','Mu-a71-boot9.img','a71-esp-rehearsal.img','a71-winpe.img','83b26d76eb5294a1666d985582b7bcd3c1f9f8b2','83b26d76','83b26d7','052739acc5e0033be362b0cd9f55ceedf240a307','052739ac','052739a','2651c077c5e64a976ab8f81b47167e13b2d0c94b','2651c077','2651c07','1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5','1e2bc1ae','1e2bc1a','c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c','c4c2eedf','c4c2eed','efb36023bb45727d245b83479d39736c3a5250cd','efb36023','efb3602','90108f5aabf8acbd276bb27956e3c9510a58f085','90108f5a','90108f5','PUSH294 may land','`TMPIMAGE268-AUDIT.md` PRESENT at start+end+endprobe snapshots (20352 B)','`TMPIMAGE267-AUDIT.md` PRESENT at start+end+endprobe snapshots (20631 B)','`TMPIMAGE266-AUDIT.md` PRESENT at start+end+endprobe snapshots (20887 B)','`TMPIMAGE265-AUDIT.md` PRESENT at start+end+endprobe snapshots (20860 B)','`TMPIMAGE264-AUDIT.md` PRESENT at start+end+endprobe snapshots (20600 B)','`TMPIMAGE263-AUDIT.md` PRESENT at start+end+endprobe snapshots (20115 B)','`TMPIMAGE262-AUDIT.md` PRESENT at start+end+endprobe snapshots (20143 B)','`STATUS197-AUDIT.md` ABSENT at start+end+endprobe snapshots','`STATUS196-AUDIT.md` PRESENT at start+end+endprobe snapshots (61286 B)','`STATUS195-AUDIT.md` PRESENT at start+end+endprobe snapshots (60133 B)','`STATUS194-AUDIT.md` PRESENT at start+end+endprobe snapshots (61502 B)','`STATUS193-AUDIT.md` PRESENT at start+end+endprobe snapshots (59005 B)','`STATUS192-AUDIT.md` PRESENT at start+end+endprobe snapshots (58058 B)','`ASSETS256-AUDIT.md` ABSENT at start+end+endprobe snapshots','`ASSETS255-AUDIT.md` PRESENT at start+end+endprobe snapshots (18712 B)','`ASSETS254-AUDIT.md` PRESENT at start+end+endprobe snapshots (18417 B)','`ASSETS253-AUDIT.md` PRESENT at start+end+endprobe snapshots (17979 B)','`ASSETS252-AUDIT.md` PRESENT at start+end+endprobe snapshots (17509 B)','`ASSETS251-AUDIT.md` PRESENT at start+end+endprobe snapshots (17092 B)','`ASSETS250-AUDIT.md` PRESENT at start+end+endprobe snapshots (16395 B)','`PUSH299-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH298-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH297-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH296-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH295-AUDIT.md` ABSENT at start+end+endprobe snapshots','`PUSH294-AUDIT.md` PRESENT at start+end+endprobe snapshots (4780 B)','`PUSH293-AUDIT.md` PRESENT at start+end+endprobe snapshots (4786 B)','`PUSH292-AUDIT.md` PRESENT at start+end+endprobe snapshots (4777 B)','`PUSH291-AUDIT.md` PRESENT at start+end+endprobe snapshots (4389 B)','`PUSH290-AUDIT.md` PRESENT at start+end+endprobe snapshots (4365 B)','`PUSH289-AUDIT.md` PRESENT at start+end+endprobe snapshots (4213 B)']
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
 for si in ['TMPIMAGE268-AUDIT.md','TMPIMAGE267-AUDIT.md','TMPIMAGE266-AUDIT.md','TMPIMAGE265-AUDIT.md','TMPIMAGE264-AUDIT.md','TMPIMAGE263-AUDIT.md','TMPIMAGE262-AUDIT.md','STATUS197-AUDIT.md','STATUS196-AUDIT.md','STATUS195-AUDIT.md','STATUS194-AUDIT.md','STATUS193-AUDIT.md','STATUS192-AUDIT.md','ASSETS256-AUDIT.md','ASSETS255-AUDIT.md','ASSETS254-AUDIT.md','ASSETS253-AUDIT.md','ASSETS252-AUDIT.md','ASSETS251-AUDIT.md','ASSETS250-AUDIT.md','PUSH299-AUDIT.md','PUSH298-AUDIT.md','PUSH297-AUDIT.md','PUSH296-AUDIT.md','PUSH295-AUDIT.md','PUSH294-AUDIT.md','PUSH293-AUDIT.md','PUSH292-AUDIT.md','PUSH291-AUDIT.md','PUSH290-AUDIT.md','PUSH289-AUDIT.md']:
  pp=ROOT/si; print(f"SIBLING_LIVE {si} present={pp.exists()} size={pp.stat().st_size if pp.exists() else None}")
 return ok
def main():
 seed="--seed" in sys.argv; scratch=ROOT/"tmp/phase-assets256"
 if seed:
  scratch.mkdir(parents=True,exist_ok=True); copy=scratch/"seed-audit.md"
  copy.write_text(AUDIT.read_text(errors="ignore").replace('7003463680','7003463681')); target=copy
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
