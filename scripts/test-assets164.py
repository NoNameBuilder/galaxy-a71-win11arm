#!/usr/bin/env python3
import os, sys, shutil, subprocess
P = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(P, "ASSETS164-AUDIT.md")
DF = 7801466880; DFE = 7804329984; GATE = 7441920000
TOKENS = ['DF_FREE 7801466880', '7801466880-7441920000=359546880', '7804329984-7801466880=2863104', '7804329984-7441920000=362409984', '7801466880-7810478080=-9011200', '7801466880-7809806336=-8339456', '7801466880-7805325312=-3858432', '7801466880-7773982720=27484160', '7801466880-7805583360=-4116480', '7801466880-7810498560=-9031680', '7801466880-7816433664=-14966784', '7801466880-7822098432=-20631552', '356787644-356787644=0', '1564672', '74dc6b17baab25dfb168ef098eaaa00c2b8c5807', '178e77456dd6293acb52d7cb56d6aca2bd24464a', '74dc6b17', '74dc6b1', '178e7745', '178e774', 'ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8', 'ec580bf3', 'ec580bf', 'b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', 'PUSH226 may land', 'PUSH225 may land', '5b82dc20', '5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15', '10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d', 'IMG_COUNT 15', 'FEEDS_COUNT 2', 'mu_basecore-89034cbb', 'mu_basecore-8f10084c', 'readlink=mu_basecore-89034cbb', '1366644356', 'STALE_CANDIDATE_COUNT 0', 'single snapshots not growth evidence', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T07:24:57.638178+02:00', '2026-12-12T07:25:07.711479+02:00', '13.028', '14.532', '13.031', '46899', '52314', '46913', '13.025', '14.529', '13.029', '46889', '52304', '46903', '13.042', '14.546', '13.046', '13.064', '14.568', '13.068', '13.062', '14.566', '13.065', '47260', '52675', '47274', '`TMPIMAGE171-AUDIT.md` PRESENT at start+end snapshots (20731 B)', '`STATUS135-AUDIT.md` PRESENT at start+end snapshots (42122 B)', '`ASSETS163-AUDIT.md` PRESENT at start+end snapshots (47104 B)', '`PUSH225-AUDIT.md` PRESENT at start+end snapshots (4322 B)', '`PUSH226-AUDIT.md` ABSENT at start+end snapshots', '`TMPIMAGE170-AUDIT.md` PRESENT at start+end snapshots (20721 B)', '`STATUS134-AUDIT.md` PRESENT at start+end snapshots (47933 B)', '`HEALTH163-AUDIT.md` PRESENT at start+end snapshots (21359 B)', '`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)', '`ASSETS164-AUDIT.md` ABSENT at start+end snapshots', '`Mu-a71-boot-r09rev.img` PRESENT', '`Mu-a71-boot12.img` PRESENT', '`Mu-a71-boot12-fd12.img` PRESENT', 'depth1_file_sum=16173', 'depth1_file_sum=0', '`tmp/phase-fd10` PRESENT', '`tmp/phase-drivers2` PRESENT', '`tmp/phase-pack10` PRESENT', 'DF_FREE_LIVE', 'HEAD_SHORT_LIVE', 'SCRATCH_ABSENT_OK', '7810478080', '7809806336', '7805325312', '7773982720', '7805583360', '7810498560', '7816433664', '7822098432', '359546880', '362409984', '2863104', 'Mu-a71-boot-bisect.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot.img', 'Mu-a71-boot10.img', 'Mu-a71-boot11.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot12.img', 'Mu-a71-boot9.img', 'a71-esp-rehearsal.img', 'a71-winpe.img']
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
    for n in ["TMPIMAGE171-AUDIT.md","STATUS135-AUDIT.md"]:
        fp=os.path.join(P,n); print("SIBLING_LIVE", n, os.path.getsize(fp) if os.path.exists(fp) else "ABSENT")
    return fails
def main():
    if "--seed" in sys.argv:
        text = open(AUDIT).read(); scratch = os.path.join(P,"tmp","phase-assets164"); os.makedirs(scratch, exist_ok=True)
        seed = os.path.join(scratch,"seed-audit.md"); open(seed,"w").write(text.replace(f"DF_FREE {DF}", f"DF_FREE {DF+1}"))
        fails = check(open(seed).read()); shutil.rmtree(scratch, ignore_errors=True)
        print("SEED_FAILS", fails[:5]); print("SCRATCH_ABSENT_OK", not os.path.exists(scratch)); print("RESULT FAIL" if fails else "RESULT PASS")
        return 1 if fails else 0
    text = open(AUDIT).read(); fails = check(text) + live(); print("TOKEN_FAILS", fails); print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1
if __name__ == "__main__": sys.exit(main())
