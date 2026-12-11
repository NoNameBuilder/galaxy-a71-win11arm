#!/usr/bin/env python3
import hashlib, os, sys
PROJ="/home/signalss/galaxy-a71-win11arm"
AUDIT=PROJ+"/GENFW2-AUDIT.md"
FEED="/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb"
BASE=FEED+"/BaseTools"
EXP="/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c"
INTREE="/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw"
fails=[]
def chk(cond,msg):
    print(("PASS " if cond else "FAIL ")+msg)
    if not cond: fails.append(msg)
def readsmall(p):
    if not os.path.isfile(p) or os.path.getsize(p)>512*1024: return ""
    with open(p,encoding="utf-8",errors="replace") as f: return f.read()
def verify(path,label):
    global fails; fails=[]
    print(f"== verify {label} {path} ==")
    a=readsmall(path) if path==AUDIT else open(path,encoding="utf-8",errors="replace").read()
    for tok in ["GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED",
                "Source/C/GenFw/GNUmakefile","Source/C/GenFw/Makefile",
                "2055ecdee465e3e4","VERDICT-A-IN-TREE-GENFDS",
                "UNRECORDED-IN-AUDITS",
                "*_*_*_GENFW_PATH                   = GenFw",
                "GenFw missing under $MU_EDK2_DIR (build BaseTools first)",
                "APPLICATION = $(MAKEROOT)/bin/$(APPNAME)",
                "Alternate GenFw binary — insufficient alone",
                "FfsInfStatement.py"]:
        chk(tok in a, f"audit token {tok!r}")
    # live feed state (names/existence only for dirs)
    chk(os.path.isdir(BASE+"/Source/C/bin"), "feed Source/C/bin PRESENT")
    chk(os.path.isfile(BASE+"/Source/C/bin/GenFw") and os.path.getsize(BASE+"/Source/C/bin/GenFw")==335784, "feed bin/GenFw PRESENT 335784B")
    chk(os.path.lexists(EXP) and os.path.exists(EXP), "expected 8f dir PRESENT")
    try:
        names=os.listdir(BASE+"/Source/C/GenFw")
    except Exception: names=[]
    for n in ["Makefile","GNUmakefile","GenFw.c"]:
        chk(n in names, f"GenFw dir name {n}")
    w=BASE+"/BinWrappers/PosixLike/GenFw"
    chk(os.path.isfile(w) and os.access(w,os.X_OK) and os.path.getsize(w)==43, "wrapper present exec 43B")
    td=readsmall(BASE+"/Conf/tools_def.template")
    chk("*_*_*_GENFW_PATH                   = GenFw" in td, "tools_def GENFW_PATH bare name")
    bp=readsmall(BASE+"/Source/Python/build/build.py")
    chk('LaunchCommand(["GenFw", "--rebase"' in bp, "build.py LaunchCommand GenFw")
    fd=readsmall(PROJ+"/scripts/fd-build-windows11.sh")
    chk('GenFw missing under $MU_EDK2_DIR (build BaseTools first)' in fd, "fd-build gate line135 token")
    chk('export PATH="$MU_EDK2_DIR/BaseTools/BinWrappers/PosixLike:$MU_EDK2_DIR/BaseTools/Source/C/bin:$PATH"' in fd, "fd-build PATH line300 token")
    ffs=readsmall(BASE+"/Source/Python/GenFds/FfsInfStatement.py")
    sec=readsmall(BASE+"/Source/Python/GenFds/Section.py")
    chk(os.path.getsize(BASE+"/Source/Python/GenFds/FfsInfStatement.py")==56034 if os.path.isfile(BASE+"/Source/Python/GenFds/FfsInfStatement.py") else False, "feed FfsInfStatement 56034B")
    chk("Packing binaries from inf file" in ffs and "Trying to apply common rule" in ffs, "feed FfsInfStatement tokens")
    chk("is not same with file type" in sec, "feed Section token")
    # in-tree sentinel (<=512KB read)
    ok=os.path.isfile(INTREE) and os.path.getsize(INTREE)==335744
    chk(ok, "in-tree GenFw 335744B")
    if ok:
        h=hashlib.sha256()
        with open(INTREE,"rb") as f: h.update(f.read())
        chk(h.hexdigest().startswith("2055ecdee465e3e4"), "in-tree GenFw sha prefix 2055ecdee465e3e4")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)}")
    return 1 if fails else 0
if __name__=="__main__":
    if "--seed" in sys.argv:
        scratch=PROJ+"/tmp/phase-genfw2"; os.makedirs(scratch,exist_ok=True)
        seed=scratch+"/seed-audit.md"
        orig=open(AUDIT,encoding="utf-8").read()
        sha_before=hashlib.sha256(orig.encode()).hexdigest()
        flipped=orig.replace("Source/C/GenFw/GNUmakefile","Source/C/GenFwX/GNUmakefile")
        assert flipped!=orig
        open(seed,"w",encoding="utf-8").write(flipped)
        rc=verify(seed,"seed")
        sha_after=hashlib.sha256(open(AUDIT,encoding="utf-8").read().encode()).hexdigest()
        os.remove(seed)
        print(f"seed production untouched sha_equal={sha_before==sha_after} seed_removed={not os.path.exists(seed)}")
        print(f"SEED_RESULT rc={rc} expected=1")
        sys.exit(rc if sha_before==sha_after else 1)
    sys.exit(verify(AUDIT,"prod"))
