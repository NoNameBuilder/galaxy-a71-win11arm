#!/usr/bin/env python3
import hashlib, os, subprocess, sys, shutil, stat
PROJ = "/home/signalss/galaxy-a71-win11arm"
AUDIT = PROJ + "/GENFW3-AUDIT.md"
FEEDS = "/home/signalss/a71/UniXNU/out/feeds"
EXP = FEEDS + "/mu_basecore-8f10084c"
TGT = FEEDS + "/mu_basecore-89034cbb"
GENFW_TGT = TGT + "/BaseTools/Source/C/bin/GenFw"
GENFW_EXP = EXP + "/BaseTools/Source/C/bin/GenFw"
INTREE = "/home/signalss/a71/uefi/Mu_Basecore/BaseTools/Source/C/bin/GenFw"
BOARD = "/home/signalss/a71/UniXNU-sweet/board.toml"
HEAD_EXPECTED = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
SIZE_EXPECTED = 335784
fails = []
def chk(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
def verify(path, label):
    global fails; fails = []
    print(f"== verify {label} {path} ==")
    a = open(path, encoding="utf-8", errors="replace").read()
    for tok in ["GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0", "MAKE_RC=0",
                "GENFW_SIZE=335784", "335784",
                HEAD_EXPECTED, "cfb93724a06ff86ff5ba971413368a7809ee42a5",
                "2055ecdee465e3e4", "7f454c46",
                "Finished building BaseTools C Tools with HOST_ARCH=X64",
                "mu_basecore-89034cbb", "exec=True",
                "GenFw ready \u2260 build approved"]:
        chk(tok in a, f"audit token {tok!r}")
    # live: symlink
    chk(os.path.lexists(EXP), "expected lexists")
    try: rl = os.readlink(EXP)
    except Exception: rl = "NOTLINK"
    chk(rl == "mu_basecore-89034cbb", f"readlink==mu_basecore-89034cbb got={rl!r}")
    chk(os.path.realpath(EXP) == TGT, "realpath==target")
    # live: HEAD via expected path (read-only)
    try:
        r = subprocess.run(["git", "-C", EXP, "rev-parse", "HEAD"], capture_output=True, text=True, timeout=30)
        chk(r.returncode == 0 and r.stdout.strip() == HEAD_EXPECTED, f"HEAD via expected == cfb93724 rc={r.returncode} out={r.stdout.strip()!r}")
    except Exception as e:
        chk(False, f"HEAD err {e}")
    # live: GenFw via target and expected, size + exec bit, magic <=4KB, NO execution
    for label2, p in [("target", GENFW_TGT), ("expected", GENFW_EXP)]:
        ok = os.path.isfile(p)
        chk(ok, f"{label2} GenFw exists {p}")
        if ok:
            st = os.stat(p)
            chk(st.st_size == SIZE_EXPECTED, f"{label2} GenFw size == {SIZE_EXPECTED} got={st.st_size}")
            chk(bool(st.st_mode & stat.S_IXUSR), f"{label2} GenFw exec bit set mode={oct(st.st_mode)}")
            with open(p, "rb") as f: magic = f.read(4096)[:4]
            chk(magic == b"\x7fELF", f"{label2} GenFw magic ELF got={magic!r} hex={magic.hex()}")
    # live: sentinel unchanged
    ok = os.path.isfile(INTREE) and os.path.getsize(INTREE) == 335744
    chk(ok, "sentinel in-tree GenFw 335744B")
    if ok:
        h = hashlib.sha256(open(INTREE, "rb").read()).hexdigest()
        chk(h.startswith("2055ecdee465e3e4"), f"sentinel sha prefix 2055ecdee465e3e4 got={h[:16]}")
    # live: board prefix
    try:
        bh = hashlib.sha256(open(BOARD, "rb").read()).hexdigest()
        chk(bh.startswith("e2485a67"), f"board sha prefix e2485a67 got={bh[:8]}")
    except Exception as e:
        chk(False, f"board err {e}")
    # live: disk
    try:
        free = shutil.disk_usage("/home/signalss/a71").free
        print(f"DF_FREE_LIVE={free}")
        chk(free >= 1500000000, f"df free >=1500000000 got={free}")
    except Exception as e:
        chk(False, f"df err {e}")
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)}")
    return 1 if fails else 0
if __name__ == "__main__":
    if "--seed" in sys.argv:
        scratch = PROJ + "/tmp/phase-genfw3"; os.makedirs(scratch, exist_ok=True)
        seed = scratch + "/seed-audit.md"
        orig = open(AUDIT, encoding="utf-8").read()
        sha_before = hashlib.sha256(orig.encode()).hexdigest()
        flipped = orig.replace("335784", "335785")
        assert flipped != orig
        open(seed, "w", encoding="utf-8").write(flipped)
        rc = verify(seed, "seed")
        sha_after = hashlib.sha256(open(AUDIT, encoding="utf-8").read().encode()).hexdigest()
        os.remove(seed)
        print(f"seed production untouched sha_equal={sha_before==sha_after} seed_removed={not os.path.exists(seed)}")
        print(f"SEED_RESULT rc={rc} expected=1")
        sys.exit(rc if sha_before == sha_after else 1)
    sys.exit(verify(AUDIT, "prod"))
