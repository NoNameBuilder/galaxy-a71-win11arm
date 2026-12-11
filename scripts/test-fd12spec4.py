#!/usr/bin/env python3
"""FD12SPEC4 harness (stdlib only, bounded reads only).

Asserts FD12SPEC4-AUDIT.md tokens (335784 token incl GENFW_SIZE=335784,
readlink target token mu_basecore-89034cbb, HEAD cfb93724..., STOP v2
S1/S2/S3, 17-row reconciliation, SR/R risks, B1-B8 steps, verify/pack
literals) and live symlink-feed checks (lexists/islink/readlink,
HEAD file, GenFw 335784 exec ELF via expected, GenFds strings, brotli,
disk). R09FD4 state printed only (snapshot-or-absent, no absent assert).
--seed: flip 335784 -> 335785 in tmp copy under tmp/phase-fd12spec4/;
must FAIL rc1, production untouched (sha before/after), seed+scratch removed.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import hashlib
import os
import shutil
import stat
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-fd12spec4"
AUDIT = ROOT / "FD12SPEC4-AUDIT.md"
EXP = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
TGT = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb")
HEAD_EXPECTED = "cfb93724a06ff86ff5ba971413368a7809ee42a5"
S1 = ("File Type 'PE32' of File ScmDxe.efi in "
      "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same "
      "with file type 'DXE_DEPEX' from Rule in FDF")
S2 = ("Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF "
      "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf")
S3 = ("Packing binaries from inf file : "
      "Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf")


def verify(text):
    fails = []

    def chk(cond, msg):
        print(("PASS " if cond else "FAIL ") + msg)
        if not cond:
            fails.append(msg)

    for tok in (
        "335784", "GENFW_SIZE=335784", "mu_basecore-89034cbb",
        "mu_basecore-8f10084c", HEAD_EXPECTED,
        S1, S2, S3,
        "STOP NEGATIVE", "VERDICT-A-IN-TREE-GENFDS", "Any-match",
        "FEED_GENFDS_FFS_OK", "FEED_GENFDS_SECTION_OK",
        "TOKENS-RECONCILED: 17", "YES-SYMLINK", "NAME-ONLY",
        "CONDITIONAL", "UNPROVEN", "UNAFFECTED",
        "SR1", "SR2", "SR3", "SR4", "SR5", "SR6",
        "R1 GenFds class-a unproven", "PcdDxe PDB GUID",
        "1057976", "record-and-pin",
        "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8",
        "MAKEFLAGS=-j2", "-n 2", "nice -n 10", "timeout 1500",
        "3145728", "**89**", "0x48", "0xc070",
        "DXE Heap 0x9A917000+0x012E9000",
        "out/Mu-a71-boot12-fd12.img", "pack-bootimg.py",
        "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5",
        "b4c49a7fbd6172980d61960cb5a8eea5832b1fae",
        "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82",
        "7441920000", "mixed FORBIDDEN",
        "R09FD4-AUDIT.md", "snapshot-or-absent",
        "CHAIN-L1-FEED-NAME=PRESENT-SYMLINK",
        "CHAIN-L2-GENFW-BINARY=PRESENT",
        "CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK",
        "READINESS-CHAIN: BLOCKED-L4",
        "embedded==FD",
    ):
        chk(tok in text, f"audit token {tok[:60]!r}")

    # live: symlink identity
    chk(os.path.lexists(EXP), "expected lexists")
    chk(EXP.is_symlink(), "expected islink")
    try:
        rl = os.readlink(EXP)
    except Exception:
        rl = "NOTLINK"
    chk(rl == "mu_basecore-89034cbb", f"readlink==mu_basecore-89034cbb got={rl!r}")
    chk(os.path.realpath(EXP) == str(TGT), f"realpath==target got={os.path.realpath(EXP)!r}")
    chk(EXP.is_dir(), "expected resolves isdir")

    # live: HEAD via .git/HEAD file read (no git command)
    headp = EXP / ".git" / "HEAD"
    chk(headp.is_file(), "HEAD file via expected exists")
    if headp.is_file():
        got = headp.read_text(errors="ignore").strip()
        chk(got == HEAD_EXPECTED, f"HEAD via expected == cfb93724 got={got!r}")

    # live: GenFw via expected path, size+exec+magic, NO execution
    genfw = EXP / "BaseTools/Source/C/bin/GenFw"
    chk(genfw.is_file(), "GenFw via expected exists")
    if genfw.is_file():
        st = genfw.stat()
        chk(st.st_size == 335784, f"GenFw size335784 got={st.st_size}")
        chk(bool(st.st_mode & stat.S_IXUSR), f"GenFw exec bit mode={oct(st.st_mode)}")
        magic = genfw.open("rb").read(4)
        chk(magic == b"\x7fELF", f"GenFw ELF magic got={magic.hex()!r}")

    # live: Gate 3A dirs via expected
    chk((EXP / "MdeModulePkg").is_dir(), "MdeModulePkg via expected")
    chk((EXP / "MdeModulePkg/Library/BrotliCustomDecompressLib/brotli/c/include").is_dir(),
        "brotli c/include via expected")

    # live: Gate 3A-GenFds presence + emitter strings (bounded text reads)
    ffs = EXP / "BaseTools/Source/Python/GenFds/FfsInfStatement.py"
    sec = EXP / "BaseTools/Source/Python/GenFds/Section.py"
    chk(ffs.is_file(), "feed FfsInfStatement.py present via expected")
    chk(sec.is_file(), "feed Section.py present via expected")
    if ffs.is_file():
        t = ffs.read_text(errors="ignore")
        chk("Trying to apply common rule" in t, "FfsInfStatement emitter rule string")
        chk("Packing binaries from inf file" in t, "FfsInfStatement emitter pack string")
    if sec.is_file():
        t = sec.read_text(errors="ignore")
        chk("is not same with file type" in t, "Section emitter string")

    # live: disk gate (volatile; asserted live per FD12SPEC2 B4)
    free = shutil.disk_usage(ROOT).free
    print(f"DF_FREE_LIVE={free}")
    chk(free >= 7441920000, f"df free >=7441920000 got={free}")

    # R09FD4 snapshot-or-absent: print only, never assert absent
    r9 = ROOT / "R09FD4-AUDIT.md"
    print(f"R09FD4_SNAPSHOT={'PRESENT' if r9.exists() else 'ABSENT'}")
    blog = ROOT / "logs" / "phase-r09fd4-build.log"
    if blog.exists():
        print(f"R09FD4_BUILD_LOG_SIZE={blog.stat().st_size}")
    return fails


def main():
    if not AUDIT.exists():
        print("RESULT BLOCKED (audit missing)")
        return 2
    text = AUDIT.read_text(errors="ignore")
    if "--seed" in sys.argv:
        before = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
        seed_text = text.replace("335784", "335785")
        flipped = ("335785" in seed_text and seed_text != text)
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "audit-seed.md"
        seed_path.write_text(seed_text)
        try:
            fails = verify(seed_text) if flipped else ["seed flip 335784->335785 did not apply"]
            after = hashlib.sha256(AUDIT.read_bytes()).hexdigest()
            if after != before:
                fails.append("production audit changed during seed")
            print(f"seed production untouched sha_equal={after == before}")
            if fails:
                print(f"SEED FAIL as required ({len(fails)} failures)")
                return 1
            print("SEED UNEXPECTEDLY PASSED")
            return 2
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                SCRATCH.rmdir()
            except OSError:
                pass
    fails = verify(text)
    print(f"RESULT {'PASS' if not fails else 'FAIL'} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
