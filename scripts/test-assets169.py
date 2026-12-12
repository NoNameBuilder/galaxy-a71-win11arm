#!/usr/bin/env python3
import os, sys, shutil, subprocess
P = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(P, "ASSETS169-AUDIT.md")
DF = 7774556160; DFE = 7778258944; GATE = 7441920000
TOKENS = ['DF_FREE 7774556160', '7774556160-7441920000=332636160', '7778258944-7774556160=3702784', '7778258944-7441920000=336338944', '7774556160-7778562048=-4005888', '7774556160-7778308096=-3751936', '7774556160-7784042496=-9486336', '7774556160-7783985152=-9428992', '7774556160-7790510080=-15953920', '7774556160-7790473216=-15917056', '7774556160-7800680448=-26124288', '7774556160-7799042048=-24485888', '7774556160-7801466880=-26910720', '7774556160-7804329984=-29773824', '7774556160-7810478080=-35921920', '7774556160-7809806336=-35250176', '7774556160-7805325312=-30769152', '7774556160-7800160256=-25604096', '7774556160-7801589760=-27033600', '7774556160-7801315328=-26759168', '7774556160-7773982720=573440', '7774556160-7805583360=-31027200', '356787644-356787644=0', '1564672', '67187280a58b5349dda8b4e67b6e7c73b024ab10', '67187280', '6718728', '9a483dfe1cec786fc26dc355e25907ff7e03d99b', '9a483dfe', '9a483df', '178e77456dd6293acb52d7cb56d6aca2bd24464a', '178e7745', '178e774', '74dc6b17baab25dfb168ef098eaaa00c2b8c5807', '74dc6b17', '74dc6b1', 'ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8', 'ec580bf3', 'ec580bf', 'b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', 'PUSH229 may land', 'PUSH228 may land', 'PUSH227 may land', '5b82dc20', '5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15', '10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d', 'IMG_COUNT 15', 'FEEDS_COUNT 2', 'mu_basecore-89034cbb', 'mu_basecore-8f10084c', 'readlink=mu_basecore-89034cbb', '1366644356', 'STALE_CANDIDATE_COUNT 0', 'single snapshots not growth evidence', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T07:32:05.036335+02:00', '2026-12-12T07:32:07.316546+02:00', '12.926', '14.430', '12.930', '46534', '51949', '46548', '12.925', '14.429', '12.929', '46531', '51946', '46545', '12.909', '14.413', '12.912', '46471', '51886', '46485', '12.908', '14.412', '46469', '51884', '46483', '12.948', '14.452', '12.952', '46612', '52027', '46626', '12.947', '14.451', '12.951', '46608', '52023', '46622', '12.981', '14.485', '12.985', '46732', '52147', '46746', '12.984', '46730', '52145', '46744', '13.008', '14.512', '13.012', '13.007', '14.511', '13.011', '46829', '52244', '46843', '13.028', '14.532', '13.031', '13.025', '14.529', '13.029', '46899', '52314', '46913', '13.042', '14.546', '13.046', '`TMPIMAGE176-AUDIT.md` ABSENT at start+end snapshots', '`STATUS138-AUDIT.md` ABSENT at start+end snapshots', '`ASSETS168-AUDIT.md` PRESENT at start+end snapshots (20983 B)', '`TMPIMAGE175-AUDIT.md` PRESENT at start+end snapshots (21650 B)', '`PUSH229-AUDIT.md` ABSENT at start+end snapshots', '`PUSH228-AUDIT.md` PRESENT at start+end snapshots (4451 B)', '`TMPIMAGE174-AUDIT.md` PRESENT at start+end snapshots (21589 B)', '`STATUS137-AUDIT.md` PRESENT at start+end snapshots (49684 B)', '`PUSH227-AUDIT.md` PRESENT at start+end snapshots (4487 B)', '`PUSH226-AUDIT.md` PRESENT at start+end snapshots (4420 B)', '`TMPIMAGE173-AUDIT.md` PRESENT at start+end snapshots (21467 B)', '`STATUS136-AUDIT.md` PRESENT at start+end snapshots (48360 B)', '`TMPIMAGE172-AUDIT.md` PRESENT at start+end snapshots (21644 B)', '`STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B)', '`PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B)', '`HEALTH163-AUDIT.md` PRESENT at start+end snapshots (21359 B)', '`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)', '`RELEASE143-AUDIT.md` PRESENT at start+end snapshots (27063 B)', '`ASSETS169-AUDIT.md` ABSENT at start+end snapshots', '`Mu-a71-boot-r09rev.img` PRESENT', '`Mu-a71-boot12.img` PRESENT', '`Mu-a71-boot12-fd12.img` PRESENT', 'depth1_file_sum=16173', 'depth1_file_sum=0', '`tmp/phase-fd10` PRESENT', '`tmp/phase-drivers2` PRESENT', '`tmp/phase-pack10` PRESENT', 'DF_FREE_LIVE', 'HEAD_SHORT_LIVE', 'SCRATCH_ABSENT_OK', '7784042496', '7783985152', '7790510080', '7790473216', '7800680448', '7799042048', '7801466880', '7804329984', '7810478080', '7809806336', '7805325312', '7800160256', '7801589760', '7801315328', '7773982720', '7805583360', '336642048', '336388096', '332636160', '336338944', '3702784', '7778562048', '7778308096', 'Mu-a71-boot-bisect.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot.img', 'Mu-a71-boot10.img', 'Mu-a71-boot11.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot12.img', 'Mu-a71-boot9.img', 'a71-esp-rehearsal.img', 'a71-winpe.img']
IMGS = ['Mu-a71-boot-bisect.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot.img', 'Mu-a71-boot10.img', 'Mu-a71-boot11.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot12.img', 'Mu-a71-boot9.img', 'a71-esp-rehearsal.img', 'a71-winpe.img']
TOKENS = list(dict.fromkeys(TOKENS))
def check(text): return [t for t in TOKENS if t not in text]
def live():
    fails = []
    out = os.path.join(P, "out")
    imgs = sorted(n for n in os.listdir(out) if n.endswith(".img"))
    print("IMG_COUNT_LIVE", len(imgs))
    if imgs != sorted(IMGS): fails.append(f"img set {imgs}")
    for n in ["Mu-a71-boot-r09rev.img","Mu-a71-boot12.img","Mu-a71-boot12-fd12.img"]:
        sz = os.stat(os.path.join(out, n)).st_size; print("STAT", n, sz)
        if sz != 1564672: fails.append(f"size {n} {sz}")
    feeds = "/home/signalss/a71/UniXNU/out/feeds"; print("FEEDS_LIVE", sorted(os.listdir(feeds)))
    mu = os.path.join(feeds, "mu_basecore-89034cbb"); ln = os.path.join(feeds, "mu_basecore-8f10084c")
    if os.path.islink(mu) or not os.path.isdir(mu): fails.append("mu not real dir")
    if not os.path.islink(ln) or os.readlink(ln) != "mu_basecore-89034cbb": fails.append("symlink")
    for d in ["phase-fd10","phase-drivers2","phase-pack10"]:
        if not os.path.isdir(os.path.join(P,"tmp",d)): fails.append(f"reclaim {d}")
    st = os.statvfs(P); print("DF_FREE_LIVE", st.f_bavail*st.f_frsize)
    h = subprocess.run(["git","-C",P,"rev-parse","--short","HEAD"],capture_output=True,text=True).stdout.strip(); print("HEAD_SHORT_LIVE", h)
    for n in ["TMPIMAGE176-AUDIT.md","STATUS138-AUDIT.md"]:
        fp=os.path.join(P,n); print("SIBLING_LIVE", n, os.path.getsize(fp) if os.path.exists(fp) else "ABSENT")
    return fails
def main():
    if "--seed" in sys.argv:
        text = open(AUDIT).read(); scratch = os.path.join(P,"tmp","phase-assets169"); os.makedirs(scratch, exist_ok=True)
        seed = os.path.join(scratch,"seed-audit.md"); open(seed,"w").write(text.replace(f"DF_FREE {DF}", f"DF_FREE {DF+1}"))
        fails = check(open(seed).read()); shutil.rmtree(scratch, ignore_errors=True)
        print("SEED_FAILS", fails[:5]); print("SCRATCH_ABSENT_OK", not os.path.exists(scratch)); print("RESULT FAIL" if fails else "RESULT PASS")
        return 1 if fails else 0
    text = open(AUDIT).read(); fails = check(text) + live(); print("TOKEN_FAILS", fails); print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1
if __name__ == "__main__": sys.exit(main())
