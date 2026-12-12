#!/usr/bin/env python3
import os, sys, shutil, subprocess
P = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(P, "ASSETS158-AUDIT.md")
DF = 7847014400; DFE = 7847096320; GATE = 7441920000
HEAD = "e4a84422b318396791844ca5145c050a64f6d06d"
TOKENS = [
 f"DF_FREE {DF}", f"{DF}-{GATE}={DF-GATE}", f"{DFE}-{DF}={DFE-DF}", f"{DFE}-{GATE}={DFE-GATE}",
 f"{DF}-7859240960={DF-7859240960}", f"{DF}-7858065408={DF-7858065408}",
 f"{DF}-7852814336={DF-7852814336}", f"{DF}-7859314688={DF-7859314688}", f"{DF}-7859298304={DF-7859298304}",
 "356787644-356787644=0", "1564672", HEAD, "e4a84422", "e4a8442",
 "ef72667ca6c1926331402b69b3ece30be2c56a0f", "ef72667c", "ef72667",
 "PUSH221 may land", "5b82dc20", "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15",
 "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d",
 "IMG_COUNT 15", "FEEDS_COUNT 2", "mu_basecore-89034cbb", "mu_basecore-8f10084c",
 "readlink=mu_basecore-89034cbb", "1366644356", "STALE_CANDIDATE_COUNT 0",
 "single snapshots not growth evidence",
 "2026-12-12T20:26:37+02:00", "2026-12-12T21:56:52+02:00", "2026-12-12T20:26:51+02:00",
 "2026-12-12T07:12:55.600870+02:00", "2026-12-12T07:12:58.742236+02:00",
 "13.228", "14.732", "13.232", "13.227", "14.731", "13.231",
 "47621", "53036", "47635",
 "`TMPIMAGE164-AUDIT.md` PRESENT at start+end snapshots (23903 B)",
 "`STATUS131-AUDIT.md` PRESENT at start+end snapshots (48587 B)",
 "`ASSETS158-AUDIT.md` ABSENT at start+end snapshots",
 "`PUSH221-AUDIT.md` ABSENT at start+end snapshots",
 "`Mu-a71-boot-r09rev.img` PRESENT", "`Mu-a71-boot12.img` PRESENT", "`Mu-a71-boot12-fd12.img` PRESENT",
 "depth1_file_sum=16173", "depth1_file_sum=0",
 "`tmp/phase-fd10` PRESENT", "`tmp/phase-drivers2` PRESENT", "`tmp/phase-pack10` PRESENT",
 "7852814336", "7859314688", "7859298304", "405094400", "405176320", "81920",
 "DF_FREE_LIVE", "HEAD_SHORT_LIVE", "SCRATCH_ABSENT_OK",
]
TOKENS += [f"PUSH{n} may land" for n in range(233,184,-1)]
IMGS = ["Mu-a71-boot-bisect.img","Mu-a71-boot-memmaprev.img","Mu-a71-boot-pristine.img","Mu-a71-boot-r08rev.img","Mu-a71-boot-r09rev.img","Mu-a71-boot-r11rev.img","Mu-a71-boot-seclog.img","Mu-a71-boot.img","Mu-a71-boot10.img","Mu-a71-boot11.img","Mu-a71-boot12-fd12.img","Mu-a71-boot12.img","Mu-a71-boot9.img","a71-esp-rehearsal.img","a71-winpe.img"]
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
    for n in ["TMPIMAGE164-AUDIT.md","STATUS131-AUDIT.md"]:
        fp=os.path.join(P,n); print("SIBLING_LIVE", n, os.path.getsize(fp) if os.path.exists(fp) else "ABSENT")
    return fails

def main():
    if "--seed" in sys.argv:
        text = open(AUDIT).read()
        scratch = os.path.join(P,"tmp","phase-assets158"); os.makedirs(scratch, exist_ok=True)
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
