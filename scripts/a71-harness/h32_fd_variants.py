"""H32: the two shipped firmware variants differ only where they must.

The build now produces two FDs from one description (scripts/build-a71-fd.py):

    out/SILICIUM_UEFI-read.fd   no A71_UFS_WRITE_PATH: LUN 0 is published
                                READ-ONLY and every write entry point refuses.
    out/SILICIUM_UEFI-write.fd  A71_UFS_WRITE_PATH: LUN 0 is published
                                WRITE-ENABLED and the WRITE(10) path exists.

This harness reads both images as bytes and checks:

  - both are 3 MiB, parse as one inner FV, and carry the same 48 FFS files in
    the same GUID order (so the write switch does not add or drop a driver);
  - the read image carries the READ-ONLY publish line and the refusal texts,
    and does not carry the write-progress line;
  - the write image carries the WRITE-ENABLED publish line and the write
    progress/refusal texts, and does not carry the READ-ONLY publish line;
  - only the write image embeds the testsigning-patched ESP BCD and the code
    that rewrites the old ESP BCD before bootmgfw runs, including its refusal
    strings when the BCD cannot be opened, written or verified;
  - neither image names LUN 1..3 as writable;
  - the write FV is larger than the read FV (UfsWrite.c is linked in) but the
    whole thing still fits the 3 MiB FD.

--self-test swaps the two parsed images, deletes a publish line, reorders the
file list and truncates a raw image, and requires each change to be caught.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

READ = os.path.join(lib.PROJECT, "out", "SILICIUM_UEFI-read.fd")
WRITE = os.path.join(lib.PROJECT, "out", "SILICIUM_UEFI-write.fd")
FD_SIZE = 0x300000
FILES = 48

READ_ONLY_PUB = b"A71: LUN 0 published READ-ONLY"
WRITE_PUB = b"A71: LUN 0 published WRITE-ENABLED"
WRITE_PROGRESS = b"A71: write %d blocks at %d refused"
READ_REFUSAL = b"A71: %a refused a write of 0x%08x to 0x%08x"
NO_LUN123 = b"no LUN 1-3"
BCD_PATCH = os.path.join(lib.PROJECT, "firmware", "BCD-winpe-test.bin")
BCD_MARK = b"A71: BCD: testsigning enabled in the ESP WinPE hive"
BCD_FAIL_MARK = b"A71: the WinPE BCD could not be made test-signing: Windows is NOT started"
BCD_STRINGS = (
    b"A71: BCD: cannot open ESP BCD for write",
    b"A71: BCD: unexpected size %lu, refusing to patch",
    b"A71: BCD: write verification failed",
)


def parse(fd):
    if len(fd) != FD_SIZE:
        raise ValueError("image %d bytes, not %d" % (len(fd), FD_SIZE))
    fv, files = lib.load_image(fd)
    return fv, files


def check(rfiles, rtext, wfiles, wtext, rfv, wfv):
    fails = []
    if len(rfiles) != FILES:
        fails.append("read image has %d FFS files, expected %d" % (len(rfiles), FILES))
    if len(wfiles) != FILES:
        fails.append("write image has %d FFS files, expected %d" % (len(wfiles), FILES))

    rorder = [(f.name, f.guid.hex()) for f in rfiles]
    worder = [(f.name, f.guid.hex()) for f in wfiles]
    if rorder != worder:
        for i, (a, b) in enumerate(zip(rorder, worder)):
            if a != b:
                fails.append("file %d differs: read %r write %r" % (i, a, b))
                break
        else:
            fails.append("file lists differ in length")

    if READ_ONLY_PUB not in rtext:
        fails.append("read image has no READ-ONLY publish line")
    if WRITE_PUB in rtext:
        fails.append("read image publishes WRITE-ENABLED")
    if WRITE_PROGRESS in rtext:
        fails.append("read image carries the write progress line")
    if READ_REFUSAL not in rtext:
        fails.append("read image has no write-refusal text")

    if WRITE_PUB not in wtext:
        fails.append("write image has no WRITE-ENABLED publish line")
    if READ_ONLY_PUB in wtext:
        fails.append("write image still publishes READ-ONLY")
    if WRITE_PROGRESS not in wtext:
        fails.append("write image has no write progress line")
    if READ_REFUSAL not in wtext:
        fails.append("write image has no write-refusal text")

    for tag, text in (("read", rtext), ("write", wtext)):
        if NO_LUN123 not in text:
            fails.append("%s image does not state that LUN 1-3 stay untouched" % tag)

    if len(wfv) <= len(rfv):
        fails.append("write FV %d is not larger than read FV %d" % (len(wfv), len(rfv)))

    try:
        bcd = open(BCD_PATCH, "rb").read()
    except OSError as e:
        fails.append("cannot read patched BCD fixture: %s" % e)
    else:
        if bcd not in wfv:
            fails.append("write FV does not embed the patched ESP BCD fixture")
        if bcd in rfv:
            fails.append("read FV embeds the patched ESP BCD fixture")
    if BCD_MARK not in wtext:
        fails.append("write image has no BCD-patch success line")
    if BCD_MARK in rtext:
        fails.append("read image carries the BCD-patch success line")
    if BCD_FAIL_MARK not in wtext:
        fails.append("write image has no refusal text when the BCD patch fails")
    if BCD_FAIL_MARK in rtext:
        fails.append("read image carries the BCD-patch refusal text")
    for marker in BCD_STRINGS:
        if marker not in wtext:
            fails.append("write image lacks BCD patch string %r" % marker)
        if marker in rtext:
            fails.append("read image carries BCD patch string %r" % marker)
    return fails


def run(read_fd, write_fd):
    try:
        rfv, rfiles = parse(read_fd)
    except ValueError as e:
        return ["read image: %s" % e]
    try:
        wfv, wfiles = parse(write_fd)
    except ValueError as e:
        return ["write image: %s" % e]
    rtext = b"".join(f.body for f in rfiles)
    wtext = b"".join(f.body for f in wfiles)
    return check(rfiles, rtext, wfiles, wtext, rfv, wfv)


def main():
    try:
        r = open(READ, "rb").read()
        w = open(WRITE, "rb").read()
    except OSError as e:
        print("FAIL missing variant image: %s" % e)
        return 1
    fails = run(r, w)
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H32: read and write firmware variants differ only in the UFS write path")

    if "--self-test" in sys.argv:
        bad = 0
        rfv, rfiles = parse(r)
        wfv, wfiles = parse(w)
        rtext = b"".join(f.body for f in rfiles)
        wtext = b"".join(f.body for f in wfiles)

        if not check(wfiles, wtext, rfiles, rtext, wfv, rfv):
            print("SELF-TEST FAIL: swapped variants passed")
            bad += 1
        if not check(rfiles, rtext.replace(READ_ONLY_PUB, b""), wfiles, wtext, rfv, wfv):
            print("SELF-TEST FAIL: deleted publish line passed")
            bad += 1
        swapped = rfiles[:]
        swapped[3], swapped[4] = swapped[4], swapped[3]
        if not check(swapped, rtext, wfiles, wtext, rfv, wfv):
            print("SELF-TEST FAIL: reordered file list passed")
            bad += 1
        if not run(r[:-4096], w):
            print("SELF-TEST FAIL: truncated image passed")
            bad += 1
        bcd = open(BCD_PATCH, "rb").read()
        nobcd = wfv.replace(bcd, b"\0" * len(bcd))
        if not check(wfiles, wtext, wfiles, wtext, rfv, nobcd):
            print("SELF-TEST FAIL: write image without patched BCD passed")
            bad += 1
        if not check(rfiles, rtext, rfiles, rtext, rfv, wfv):
            print("SELF-TEST FAIL: read image accepted as write failed to fail")
            bad += 1
        nowrite = check(wfiles, wtext.replace(BCD_FAIL_MARK, b""), wfiles, wtext, rfv, wfv)
        if not nowrite:
            print("SELF-TEST FAIL: write image without BCD refusal string passed")
            bad += 1
        bad_refusal = wfv.replace(BCD_STRINGS[0], b"\0" * len(BCD_STRINGS[0]))
        if not check(wfiles, wtext, wfiles, wtext, rfv, bad_refusal):
            print("SELF-TEST FAIL: write image without BCD write-failure path passed")
            bad += 1

        print("self-test: %d/8 mutants rejected" % (8 - bad))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
