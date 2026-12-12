#!/usr/bin/env python3
import os, sys, shutil, subprocess
P = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(P, "ASSETS162-AUDIT.md")
DF = 7816433664; DFE = 7822098432; GATE = 7441920000
HEAD = "ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8"
TOKENS = [
  f"DF_FREE {DF}", f"{DF}-{GATE}={DF-GATE}", f"{DFE}-{DF}={DFE-DF}", f"{DFE}-{GATE}={DFE-GATE}",
  f"{DF}-7827394560={DF-7827394560}",
  f"{DF}-7827197952={DF-7827197952}",
  f"{DF}-7826722816={DF-7826722816}",
  f"{DF}-7830462464={DF-7830462464}",
  f"{DF}-7830523904={DF-7830523904}",
  f"{DF}-7830740992={DF-7830740992}",
  f"{DF}-7830122496={DF-7830122496}",
  f"{DF}-7827406848={DF-7827406848}",
  f"{DF}-7837749248={DF-7837749248}",
  f"{DF}-7840243712={DF-7840243712}",
  f"{DF}-7839821824={DF-7839821824}",
  f"{DF}-7846547456={DF-7846547456}",
  f"{DF}-7846014976={DF-7846014976}",
  f"{DF}-7847014400={DF-7847014400}",
  f"{DF}-7847096320={DF-7847096320}",
  f"{DF}-7859240960={DF-7859240960}",
  f"{DF}-7858065408={DF-7858065408}",
  f"{DF}-7859314688={DF-7859314688}",
  f"{DF}-7859298304={DF-7859298304}",
  f"{DF}-7862583296={DF-7862583296}",
  f"{DF}-7862374400={DF-7862374400}",
  "356787644-356787644=0", "1564672", HEAD, "ec580bf3", "ec580bf", "b0ba53a8", "b0ba53a", "b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f",
  "b0ba53a8",
  "48d610439d81755b8c3f5e5fc09e04e59b72aecb", "48d61043", "48d6104",
  "e4a84422b318396791844ca5145c050a64f6d06d", "e4a84422", "e4a8442",
  "PUSH224 may land", "5b82dc20", "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
  "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
  "IMG_COUNT 15", "FEEDS_COUNT 2", "mu_basecore-89034cbb", "mu_basecore-8f10084c",
  "readlink=mu_basecore-89034cbb", "1366644356", "STALE_CANDIDATE_COUNT 0",
  "single snapshots not growth evidence",
  "2026-12-12T20:26:37+02:00", "2026-12-12T21:56:52+02:00", "2026-12-12T20:26:51+02:00",
  "2026-12-12T07:21:01.626759+02:00", "2026-12-12T07:21:09.594147+02:00",
  "13.093", "14.597", "13.097", "13.091", "14.595", "13.095",
  "47135", "52550", "47149", "47127", "52542", "47141",
  "13.125", "14.629", "13.129",
  "13.153", "14.657", "13.157",
  "13.128", "14.632", "13.132", "13.127", "14.631", "13.131",
  "13.171", "14.675", "13.175", "13.170", "14.674", "13.174",
  "47260", "52675", "47274", "47257", "52672", "47271",
  "`TMPIMAGE168-AUDIT.md` PRESENT at start+end snapshots (21168 B)",
  "`STATUS134-AUDIT.md` ABSENT at start+end snapshots",
  "`STATUS133-AUDIT.md` PRESENT at start+end snapshots (45714 B)",
  "`ASSETS162-AUDIT.md` ABSENT at start+end snapshots",
  "`ASSETS161-AUDIT.md` PRESENT at start+end snapshots (43624 B)",
  "`PUSH225-AUDIT.md` ABSENT at start+end snapshots",
  "`PUSH224-AUDIT.md` ABSENT at start+end snapshots",
  "`PUSH223-AUDIT.md` PRESENT at start+end snapshots (4713 B)",
  "`PUSH222-AUDIT.md` PRESENT at start+end snapshots (4669 B)",
  "`HEALTH161-AUDIT.md` PRESENT at start+end snapshots (21778 B)",
  "`RELEASE140-AUDIT.md` PRESENT at start+end snapshots (27139 B)",
  "`Mu-a71-boot-r09rev.img` PRESENT", "`Mu-a71-boot12.img` PRESENT", "`Mu-a71-boot12-fd12.img` PRESENT",
  "depth1_file_sum=16173", "depth1_file_sum=0",
  "`tmp/phase-fd10` PRESENT", "`tmp/phase-drivers2` PRESENT", "`tmp/phase-pack10` PRESENT",
  "7826722816", "7827394560", "7827197952", "374513664", "380178432", "5664768",
  "DF_FREE_LIVE", "HEAD_SHORT_LIVE", "SCRATCH_ABSENT_OK",
]
TOKENS += [f"PUSH{n} may land" for n in range(225,184,-1)]
IMGS = ['Mu-a71-boot-bisect.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot.img', 'Mu-a71-boot10.img', 'Mu-a71-boot11.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot12.img', 'Mu-a71-boot9.img', 'a71-esp-rehearsal.img', 'a71-winpe.img']
TOKENS += IMGS

def check(text):
    return [t for t in TOKENS if t not in text]

def live():
    fails = []
    out = os.path.join(P, "out")
    imgs = sorted(n for n in os.listdir(out) if n.endswith(".img"))
    print("IMG_COUNT_LIVE", len(imgs))
    if imgs != sorted(IMGS): fails.append(f"img set {imgs}")
    for n in ["Mu-a71-boot-r09rev.img","Mu-a71-boot12.img","Mu-a71-boot12-fd12.img"]:
        sz = os.stat(os.path.join(out, n)).st_size
        print("STAT", n, sz)
        if sz != 1564672: fails.append(f"size {n} {sz}")
    feeds = "/home/signalss/a71/UniXNU/out/feeds"
    print("FEEDS_LIVE", sorted(os.listdir(feeds)))
    mu = os.path.join(feeds, "mu_basecore-89034cbb"); ln = os.path.join(feeds, "mu_basecore-8f10084c")
    if os.path.islink(mu) or not os.path.isdir(mu): fails.append("mu not real dir")
    if not os.path.islink(ln) or os.readlink(ln) != "mu_basecore-89034cbb": fails.append("symlink")
    for d in ["phase-fd10","phase-drivers2","phase-pack10"]:
        if not os.path.isdir(os.path.join(P,"tmp",d)): fails.append(f"reclaim {d}")
    st = os.statvfs(P); print("DF_FREE_LIVE", st.f_bavail*st.f_frsize)
    h = subprocess.run(["git","-C",P,"rev-parse","--short","HEAD"],capture_output=True,text=True).stdout.strip()
    print("HEAD_SHORT_LIVE", h)
    for n in ["TMPIMAGE168-AUDIT.md","STATUS134-AUDIT.md"]:
        fp=os.path.join(P,n); print("SIBLING_LIVE", n, os.path.getsize(fp) if os.path.exists(fp) else "ABSENT")
    return fails

def main():
    if "--seed" in sys.argv:
        text = open(AUDIT).read()
        scratch = os.path.join(P,"tmp","phase-assets162"); os.makedirs(scratch, exist_ok=True)
        seed = os.path.join(scratch,"seed-audit.md")
        open(seed,"w").write(text.replace(f"DF_FREE {DF}", f"DF_FREE {DF+1}"))
        fails = check(open(seed).read())
        shutil.rmtree(scratch, ignore_errors=True)
        print("SEED_FAILS", fails[:5]); print("SCRATCH_ABSENT_OK", not os.path.exists(scratch))
        print("RESULT FAIL" if fails else "RESULT PASS")
        return 1 if fails else 0
    text = open(AUDIT).read()
    fails = check(text) + live()
    print("TOKEN_FAILS", fails)
    print("RESULT PASS" if not fails else "RESULT FAIL")
    return 0 if not fails else 1

if __name__ == "__main__":
    sys.exit(main())
