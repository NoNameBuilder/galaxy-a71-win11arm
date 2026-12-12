#!/usr/bin/env python3
import os,sys,pathlib,subprocess
ROOT=pathlib.Path("/home/signalss/galaxy-a71-win11arm")
AUDIT=ROOT/"ASSETS258-AUDIT.md"
TOKENS=['6991777792-7441920000=-450142208', '6991728640-6991777792=-49152', '6991728640-7441920000=-450191360', '6991482880-7441920000=-450437120', '6991482880-6991777792=-294912', '6991482880-6991728640=-245760', '356787644-356787644=0', '7447707648-7441920000=5787648', '6991777792-6991777792=0', '6991777792+1366644356=8358422148', '8358422148-7441920000=916502148', '6991482880+1366644356=8358127236', '8358127236-7441920000=916207236', '6991777792-6994927616=-3149824', '6991777792-6994702336=-2924544', '6991777792-6994530304=-2752512', '6991777792-7003463680=-11685888', '6991777792-7003234304=-11456512', '6991777792-7002853376=-11075584', '6991777792-7012818944=-21041152', '6991777792-7023755264=-31977472', '6991777792-7026933760=-35155968', '6991777792-7044997120=-53219328', '6991777792-6123814912=867962880', 'DF_FREE 6991777792', 'DF_FREE_END 6991728640', 'DF_FREE_ENDPROBE 6991482880', '6991777792', '6991728640', '6991482880', '-450142208', '-450191360', '-450437120', '-49152', '-294912', '-245760', 'FAIL', 'CRITICAL', 'FLAG', '7441920000', '356787644', '1564672', '1366644356', '5b82dc20', '5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15', '10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d', 'IMG_COUNT 15', 'OUT_COUNT 27', 'FEEDS_COUNT 2', 'mu_basecore-89034cbb', 'mu_basecore-8f10084c', 'readlink=mu_basecore-89034cbb', 'STALE_CANDIDATE_COUNT 0', 'HOLD', 'depth1_file_sum=16173', 'depth1_file_sum=0', 'tmp/phase-fd10', 'tmp/phase-drivers2', 'tmp/phase-pack10', 'single snapshots not growth evidence', 'DO NOT build/clone', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T11:00:43.689576+02:00', '2026-12-12T11:00:45.983431+02:00', '2026-12-12T11:00:48.416414+02:00', '9.431/10.936/9.435', '9.431/10.935/9.435', '9.430/10.934/9.434', '33953.310/39368.310/33967.310', '33951.017/39366.017/33965.017', '33948.584/39363.584/33962.584', '9.461/10.965/9.465', '9.460/10.964/9.464', '34058.924/39473.924/34072.924', '34057.185/39472.185/34071.185', '6994927616', '6994702336', '6994530304', '7003463680', '7003234304', '7002853376', '7012818944', '7023755264', '7026933760', '7044997120', '6123814912', '7447707648', '5787648', '916502148', '916207236', '8358422148', '8358127236', '-446992384', '-447389696', '-439066624', '-429101056', '-3149824', '-2924544', '-2752512', '-455929856', '867962880', 'Mu-a71-boot-bisect.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot.img', 'Mu-a71-boot10.img', 'Mu-a71-boot11.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot12.img', 'Mu-a71-boot9.img', 'a71-esp-rehearsal.img', 'a71-winpe.img', '1c025a60d27608f4427fccb4072dd4f9fe483401', '1c025a60', '1c025a6', '83b26d76eb5294a1666d985582b7bcd3c1f9f8b2', '83b26d76', '83b26d7', '052739acc5e0033be362b0cd9f55ceedf240a307', '052739ac', '052739a', '2651c077c5e64a976ab8f81b47167e13b2d0c94b', '2651c077', '2651c07', '1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5', '1e2bc1ae', '1e2bc1a', 'c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c', 'c4c2eedf', 'c4c2eed', 'efb36023bb45727d245b83479d39736c3a5250cd', 'efb36023', 'efb3602', '90108f5aabf8acbd276bb27956e3c9510a58f085', '90108f5a', '90108f5', 'PUSH295 may land', '`TMPIMAGE270-AUDIT.md` PRESENT at start+end+endprobe snapshots (20663 B)', '`TMPIMAGE269-AUDIT.md` PRESENT at start+end+endprobe snapshots (20488 B)', '`TMPIMAGE268-AUDIT.md` PRESENT at start+end+endprobe snapshots (20352 B)', '`TMPIMAGE267-AUDIT.md` PRESENT at start+end+endprobe snapshots (20631 B)', '`TMPIMAGE266-AUDIT.md` PRESENT at start+end+endprobe snapshots (20887 B)', '`TMPIMAGE265-AUDIT.md` PRESENT at start+end+endprobe snapshots (20860 B)', '`TMPIMAGE264-AUDIT.md` PRESENT at start+end+endprobe snapshots (20600 B)', '`STATUS198-AUDIT.md` PRESENT at start+end+endprobe snapshots (64074 B)', '`STATUS197-AUDIT.md` PRESENT at start+end+endprobe snapshots (60298 B)', '`STATUS196-AUDIT.md` PRESENT at start+end+endprobe snapshots (61286 B)', '`STATUS195-AUDIT.md` PRESENT at start+end+endprobe snapshots (60133 B)', '`STATUS194-AUDIT.md` PRESENT at start+end+endprobe snapshots (61502 B)', '`STATUS193-AUDIT.md` PRESENT at start+end+endprobe snapshots (59005 B)', '`ASSETS258-AUDIT.md` ABSENT at start+end+endprobe snapshots', '`ASSETS257-AUDIT.md` PRESENT at start+end+endprobe snapshots (20112 B)', '`ASSETS256-AUDIT.md` PRESENT at start+end+endprobe snapshots (19660 B)', '`ASSETS255-AUDIT.md` PRESENT at start+end+endprobe snapshots (18712 B)', '`ASSETS254-AUDIT.md` PRESENT at start+end+endprobe snapshots (18417 B)', '`ASSETS253-AUDIT.md` PRESENT at start+end+endprobe snapshots (17979 B)', '`ASSETS252-AUDIT.md` PRESENT at start+end+endprobe snapshots (17509 B)', '`ASSETS251-AUDIT.md` PRESENT at start+end+endprobe snapshots (17092 B)', '`PUSH301-AUDIT.md` ABSENT at start+end+endprobe snapshots', '`PUSH300-AUDIT.md` ABSENT at start+end+endprobe snapshots', '`PUSH299-AUDIT.md` ABSENT at start+end+endprobe snapshots', '`PUSH298-AUDIT.md` ABSENT at start+end+endprobe snapshots', '`PUSH297-AUDIT.md` ABSENT at start+end+endprobe snapshots', '`PUSH296-AUDIT.md` ABSENT at start+end+endprobe snapshots', '`PUSH295-AUDIT.md` PRESENT at start+end+endprobe snapshots (4506 B)', '`PUSH294-AUDIT.md` PRESENT at start+end+endprobe snapshots (4780 B)', '`PUSH293-AUDIT.md` PRESENT at start+end+endprobe snapshots (4786 B)', '`PUSH292-AUDIT.md` PRESENT at start+end+endprobe snapshots (4777 B)', '`PUSH291-AUDIT.md` PRESENT at start+end+endprobe snapshots (4389 B)', '`PUSH290-AUDIT.md` PRESENT at start+end+endprobe snapshots (4365 B)']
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
 for si in ['TMPIMAGE270-AUDIT.md','TMPIMAGE269-AUDIT.md','TMPIMAGE268-AUDIT.md','TMPIMAGE267-AUDIT.md','TMPIMAGE266-AUDIT.md','TMPIMAGE265-AUDIT.md','TMPIMAGE264-AUDIT.md','STATUS198-AUDIT.md','STATUS197-AUDIT.md','STATUS196-AUDIT.md','STATUS195-AUDIT.md','STATUS194-AUDIT.md','STATUS193-AUDIT.md','ASSETS258-AUDIT.md','ASSETS257-AUDIT.md','ASSETS256-AUDIT.md','ASSETS255-AUDIT.md','ASSETS254-AUDIT.md','ASSETS253-AUDIT.md','ASSETS252-AUDIT.md','ASSETS251-AUDIT.md','PUSH301-AUDIT.md','PUSH300-AUDIT.md','PUSH299-AUDIT.md','PUSH298-AUDIT.md','PUSH297-AUDIT.md','PUSH296-AUDIT.md','PUSH295-AUDIT.md','PUSH294-AUDIT.md','PUSH293-AUDIT.md','PUSH292-AUDIT.md','PUSH291-AUDIT.md','PUSH290-AUDIT.md']:
  pp=ROOT/si; print(f"SIBLING_LIVE {si} present={pp.exists()} size={pp.stat().st_size if pp.exists() else None}")
 return ok
def main():
 seed="--seed" in sys.argv; scratch=ROOT/"tmp/phase-assets258"
 if seed:
  scratch.mkdir(parents=True,exist_ok=True); copy=scratch/"seed-audit.md"
  copy.write_text(AUDIT.read_text(errors="ignore").replace('6991777792','6991777793')); target=copy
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
