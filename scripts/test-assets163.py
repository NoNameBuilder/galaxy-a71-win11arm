#!/usr/bin/env python3
import os, sys, shutil, subprocess
P = "/home/signalss/galaxy-a71-win11arm"
AUDIT = os.path.join(P, "ASSETS163-AUDIT.md")
DF = 7810478080; DFE = 7809806336; GATE = 7441920000
HEAD = "74dc6b17baab25dfb168ef098eaaa00c2b8c5807"
TOKENS = ['DF_FREE 7810478080', '7810478080-7441920000=368558080', '7809806336-7810478080=-671744', '7809806336-7441920000=367886336', '7810478080-7816433664=-5955584', '7810478080-7822098432=-11620352', '7810478080-7810498560=-20480', '7810478080-7817240576=-6762496', '7810478080-7822286848=-11808768', '7810478080-7822221312=-11743232', '7810478080-7827394560=-16916480', '7810478080-7827197952=-16719872', '7810478080-7826722816=-16244736', '7810478080-7830462464=-19984384', '7810478080-7830523904=-20045824', '7810478080-7830740992=-20262912', '7810478080-7830122496=-19644416', '7810478080-7827406848=-16928768', '7810478080-7837749248=-27271168', '7810478080-7840243712=-29765632', '7810478080-7839821824=-29343744', '7810478080-7846547456=-36069376', '7810478080-7846014976=-35536896', '7810478080-7847014400=-36536320', '7810478080-7847096320=-36618240', '7810478080-7859240960=-48762880', '7810478080-7858065408=-47587328', '7810478080-7859314688=-48836608', '7810478080-7859298304=-48820224', '7810478080-7862583296=-52105216', '7810478080-7862374400=-51896320', '356787644-356787644=0', '1564672', '74dc6b17baab25dfb168ef098eaaa00c2b8c5807', '74dc6b17', '74dc6b1', 'ec580bf3', 'ec580bf', 'ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8', 'b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f', 'b0ba53a8', 'b0ba53a', 'PUSH225 may land', '5b82dc20', '5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15', '10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d', 'IMG_COUNT 15', 'FEEDS_COUNT 2', 'mu_basecore-89034cbb', 'mu_basecore-8f10084c', 'readlink=mu_basecore-89034cbb', '1366644356', 'STALE_CANDIDATE_COUNT 0', 'single snapshots not growth evidence', '2026-12-12T20:26:37+02:00', '2026-12-12T21:56:52+02:00', '2026-12-12T20:26:51+02:00', '2026-12-12T07:22:47.368525+02:00', '2026-12-12T07:22:55.464170+02:00', '13.072', '14.576', '13.076', '13.094', '14.598', '13.098', '13.125', '14.629', '13.129', '13.128', '14.632', '13.132', '13.127', '14.631', '13.131', '13.093', '14.597', '13.097', '13.091', '14.595', '13.095', '13.153', '14.657', '13.157', '13.171', '14.675', '13.175', '13.170', '14.674', '13.174', '13.064', '14.568', '13.068', '13.062', '14.566', '13.065', '47029', '52444', '47043', '47021', '52436', '47035', '47260', '52675', '47274', '47257', '52672', '47271', '48d610439d81755b8c3f5e5fc09e04e59b72aecb', '48d61043', '48d6104', 'e4a84422b318396791844ca5145c050a64f6d06d', 'e4a84422', 'e4a8442', 'ef72667ca6c1926331402b69b3ece30be2c56a0f', 'ef72667c', 'ef72667', '2a64f82874cc876a5285328833c4f2f6d7e3f73a', '2a64f828', '2a64f82', 'debe2b90149ce9f3cb9ed2e55775b64c36700bc6', 'debe2b90', 'debe2b9', 'e276c21e949809d542cccb3b30e7c306f558fbc9', 'e276c21e', 'e276c21', '15978e1ad645d28ea456b66d77dfd1746214739e', '15978e1a', '15978e1', '21075aadaf61351bb5a35ae4a086986483411e1b', '21075aad', '21075aa', '9f1a63bbc616fb0cc4f5dc882052480826226c56', '9f1a63bb', '9f1a63b', '009c477a449a1fbaadc9e71482cc885f16ab98ff', '009c477a', '009c477', '437b933caa2ab39f2e68739c390f9240540a5a6b', '437b933c', '437b933', '9b82943028066302ccad63b343d586807c9932da', '9b829430', '9b82943', '253b0e49796818e2684e4449d04b18ab2a030281', '253b0e49', '253b0e4', 'a978ebad7b1bcfffa6ca84c35cf84f5949951e99', 'a978ebad', 'a978eba', 'fba9b95da71113e90fa38c6813ecdde2b51949cd', 'fba9b95d', 'fba9b95', 'ee6509f2b4ad563c4187b2c5ebf3a6d566f79510', 'ee6509f2', 'ee6509f', '8418d2bc6359b623c503d46559228c1565f6ea1f', '8418d2bc', '8418d2b', '455ac0a32fe78e7f2d379f28f5c4575b286f9230', '455ac0a3', '455ac0a', 'ae81de85c30e2a5265484745f43c100df4dfb82a', 'ae81de85', 'ae81de8', '4481fe66e71a1f7cd4d0548ef80120da930c76ce', '4481fe66', '4481fe6', '5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e', '5fa9171a', '5fa9171', '6231dd3d31c28a9bc84118d822d6ab51a1738b3c', '6231dd3d', '6231dd3', '7239865004e928306c729bdf495ce47e1eb37e12', '72398650', '7239865', '96d31c0a3fe152080698bc9cd83d2ee00f9a65d2', '96d31c0a', '96d31c0', '3a13fea440d8c50295ae8aafbf9112c0821d7a5f', '3a13fea4', '3a13fea', '24df06a69a2937cf9f18dbc8788b46e7671af0f1', '24df06a6', '24df06a', '329b31ec857478b29510eb0e336f76d547dc5f0b', '329b31ec', '329b31e', '2833b38d51106d1894d5cb548f5fa50b9e0f9c24', '2833b38d', '2833b38', '`TMPIMAGE170-AUDIT.md` PRESENT at start+end snapshots (20721 B)', '`TMPIMAGE169-AUDIT.md` PRESENT at start+end snapshots (21408 B)', '`TMPIMAGE168-AUDIT.md` PRESENT at start+end snapshots (21168 B)', '`STATUS134-AUDIT.md` PRESENT at start+end snapshots (47933 B)', '`STATUS135-AUDIT.md` ABSENT at start+end snapshots', '`STATUS133-AUDIT.md` PRESENT at start+end snapshots (45714 B)', '`ASSETS163-AUDIT.md` ABSENT at start+end snapshots', '`ASSETS162-AUDIT.md` PRESENT at start+end snapshots (44835 B)', '`ASSETS161-AUDIT.md` PRESENT at start+end snapshots (43624 B)', '`PUSH226-AUDIT.md` ABSENT at start+end snapshots', '`PUSH225-AUDIT.md` ABSENT at start+end snapshots', '`PUSH224-AUDIT.md` PRESENT at start+end snapshots (4574 B)', '`PUSH223-AUDIT.md` PRESENT at start+end snapshots (4713 B)', '`PUSH222-AUDIT.md` PRESENT at start+end snapshots (4669 B)', '`HEALTH162-AUDIT.md` PRESENT at start+end snapshots (21583 B)', '`HEALTH161-AUDIT.md` PRESENT at start+end snapshots (21778 B)', '`RELEASE142-AUDIT.md` PRESENT at start+end snapshots (27078 B)', '`RELEASE141-AUDIT.md` PRESENT at start+end snapshots (27254 B)', '`RELEASE140-AUDIT.md` PRESENT at start+end snapshots (27139 B)', '`Mu-a71-boot-r09rev.img` PRESENT', '`Mu-a71-boot12.img` PRESENT', '`Mu-a71-boot12-fd12.img` PRESENT', 'depth1_file_sum=16173', 'depth1_file_sum=0', '`tmp/phase-fd10` PRESENT', '`tmp/phase-drivers2` PRESENT', '`tmp/phase-pack10` PRESENT', '7810498560', '7817240576', '7822286848', '7822221312', '7816433664', '7822098432', '368558080', '367886336', '-671744', 'DF_FREE_LIVE', 'HEAD_SHORT_LIVE', 'SCRATCH_ABSENT_OK', 'Mu-a71-boot-bisect.img', 'Mu-a71-boot-memmaprev.img', 'Mu-a71-boot-pristine.img', 'Mu-a71-boot-r08rev.img', 'Mu-a71-boot-r09rev.img', 'Mu-a71-boot-r11rev.img', 'Mu-a71-boot-seclog.img', 'Mu-a71-boot.img', 'Mu-a71-boot10.img', 'Mu-a71-boot11.img', 'Mu-a71-boot12-fd12.img', 'Mu-a71-boot12.img', 'Mu-a71-boot9.img', 'a71-esp-rehearsal.img', 'a71-winpe.img']
TOKENS += [f"PUSH{n} may land" for n in range(226,184,-1)]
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
    for n in ["TMPIMAGE170-AUDIT.md","STATUS134-AUDIT.md"]:
        fp=os.path.join(P,n); print("SIBLING_LIVE", n, os.path.getsize(fp) if os.path.exists(fp) else "ABSENT")
    return fails

def main():
    if "--seed" in sys.argv:
        text = open(AUDIT).read()
        scratch = os.path.join(P,"tmp","phase-assets163"); os.makedirs(scratch, exist_ok=True)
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
