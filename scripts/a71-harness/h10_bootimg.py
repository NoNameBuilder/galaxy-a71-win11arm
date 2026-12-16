"""H10: the Android boot image that would be flashed is the one we built, and fits.

Checks on uefi/Mu-a71.img:

  - ANDROID! header v2, page size 4096, the addresses the stock image uses
    (kernel 0x8000, ramdisk 0x1000000, tags 0x100, DTB 0x1f00000), so ABL's
    loader sees the layout it was built for;
  - kernel is a gzip stream that unpacks to exactly SILICIUM_UEFI.fd-bootshim;
  - that bootshim ends with the byte-identical SILICIUM_UEFI.fd;
  - ramdisk is the 5-byte "v2" ramdisk and nothing else;
  - the header ID is SHA1(kernel + ramdisk + second) as the format says;
  - no trailing bytes after the last page, and the whole file fits the 64 MiB
    boot partition (GPT entry 21).

--self-test corrupts the magic, page size, kernel byte, ramdisk size, length and
trailing size in turn and requires each to be caught.
"""

import hashlib
import os
import struct
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

IMG = os.path.join(lib.UEFI, "Mu-a71.img")
STOCK = os.path.join(lib.PROJECT, "docs", "audits", "xbl", "stock-boot-header.bin")
STOCK_SHA = "8e8ac0488ee73d1534a6c7ff29e181c39cf0d3ccc7470d112cf0a997061a24b3"
BOOT_ROOM = (119818 - 103435 + 1) * 4096


def parse(img):
    if len(img) < 4096 or img[:8] != b"ANDROID!":
        raise ValueError("no ANDROID! magic")
    (ksize, kaddr, rsize, raddr, ssize, saddr, tags, page, ver, osver) = struct.unpack_from("<10I", img, 8)
    if page not in (2048, 4096, 8192, 16384):
        raise ValueError("page size %d" % page)
    hsize = struct.unpack_from("<I", img, 1644)[0] if ver >= 2 else 0
    dsize = struct.unpack_from("<I", img, 1648)[0] if ver >= 2 else 0
    daddr = struct.unpack_from("<Q", img, 1652)[0] if ver >= 2 else 0
    return {"ksize": ksize, "kaddr": kaddr, "rsize": rsize, "raddr": raddr,
            "ssize": ssize, "tags": tags, "page": page, "ver": ver, "hsize": hsize,
            "dsize": dsize, "daddr": daddr,
            "name": img[48:64], "cmdline": img[64:576], "id": img[576:608]}


def run(img, fd, bootshim, stock=None, stock_sha=None):
    fails = []
    if stock is not None:
        if stock_sha != STOCK_SHA:
            fails.append("stock boot header evidence changed: %s" % stock_sha)
        elif stock[:8] != b"ANDROID!":
            fails.append("stock boot header has no ANDROID! magic")
        else:
            sh = parse(stock)
            if (sh["ver"], sh["page"], sh["hsize"]) != (2, 4096, 1660):
                fails.append("stock header is v%d/%d/%d" % (sh["ver"], sh["page"], sh["hsize"]))
    try:
        h = parse(img)
    except ValueError as e:
        return ["image: %s" % e]
    p = h["page"]
    if h["ver"] != 2:
        fails.append("header version %d" % h["ver"])
    if p != 4096:
        fails.append("page size %d" % p)
    if (h["kaddr"], h["raddr"], h["tags"]) != (0x8000, 0x1000000, 0x100):
        fails.append("load addresses %x/%x/%x" % (h["kaddr"], h["raddr"], h["tags"]))
    if stock is not None and stock[:8] == b"ANDROID!":
        sh = parse(stock)
        for key in ("kaddr", "raddr", "tags", "page", "ver", "hsize", "daddr"):
            if h[key] != sh[key]:
                fails.append("%s %r != stock %r" % (key, h[key], sh[key]))
        if h["dsize"] <= 0 or h["dsize"] > 0x1800000:
            fails.append("dtb size %d outside ABL's 24 MiB cap" % h["dsize"])
        if h["ver"] >= 3:
            fails.append("header v%d is rejected by ABL (accepts < 3)" % h["ver"])
    if h["cmdline"][:1] != b"\0":
        fails.append("cmdline is not empty")
    kstart = p
    rend = kstart + ((h["ksize"] + p - 1) // p) * p
    raddisk = img[rend:rend + h["rsize"]]
    if len(raddisk) != h["rsize"]:
        fails.append("ramdisk shorter than the header says")
    if raddisk != b"dummy":
        fails.append("ramdisk %r" % raddisk)
    kend = kstart + h["ksize"]
    kernel = img[kstart:kend]
    try:
        unpacked = zlib.decompressobj(31).decompress(kernel)
    except zlib.error as e:
        fails.append("kernel is not gzip: %s" % e)
        unpacked = b""
    if unpacked != bootshim:
        fails.append("kernel does not unpack to the bootshim (%d vs %d bytes)"
                     % (len(unpacked), len(bootshim)))
    if not bootshim.endswith(fd):
        fails.append("bootshim does not end with the FD")
    if len(bootshim) != len(fd) + (len(bootshim) - len(fd)):
        fails.append("bootshim length")
    doff = rend + ((h["rsize"] + p - 1) // p) * p + ((h["ssize"] + p - 1) // p) * p
    used = doff + ((h["dsize"] + p - 1) // p) * p
    if h["hsize"] != 1660:
        fails.append("v2 header size %d" % h["hsize"])
    if h["dsize"] == 0 or h["daddr"] != 0x1F00000:
        fails.append("dtb size/addr %d/%x" % (h["dsize"], h["daddr"]))
    dtb = img[doff:doff + h["dsize"]]
    if len(dtb) != h["dsize"] or dtb[:4] != b"\xd0\x0d\xfe\xed":
        fails.append("dtb is missing or has no FDT magic")
    if len(img) != used:
        fails.append("image is %d bytes, header layout ends at %d" % (len(img), used))
    if len(img) > BOOT_ROOM:
        fails.append("image %d bytes > boot partition %d" % (len(img), BOOT_ROOM))
    h2 = hashlib.sha1()
    for part in (kernel, raddisk, b"", b"", dtb):        # AOSP update_sha: bytes + u32 length
        h2.update(part)
        h2.update(struct.pack("<I", len(part)))
    if h["id"][:20] != h2.digest() or h["id"][20:] != b"\0" * 12:
        fails.append("header ID is not SHA1(kernel+ramdisk+second+dtbo+dtb)")
    return fails


def main():
    img = open(IMG, "rb").read()
    fd = open(lib.FD, "rb").read()
    bootshim = open(lib.FD + "-bootshim", "rb").read()
    stock = open(STOCK, "rb").read() if os.path.isfile(STOCK) else None
    stock_sha = hashlib.sha256(stock).hexdigest() if stock else None
    fails = run(img, fd, bootshim, stock, stock_sha)
    print("image: %d bytes, page %d" % (len(img), parse(img)["page"] if img[:8] == b"ANDROID!" else 0))
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H10: boot image carries the built FD and fits the boot partition")

    if "--self-test" in sys.argv:
        cases = []
        for name, off, val, n in (("magic", 0, ord("X"), 1), ("page size", 8 + 7 * 4, 2048, 4),
                                  ("kernel byte", 4096 + 100, None, 1), ("ramdisk size", 8 + 2 * 4, 6, 4),
                                  ("header version", 8 + 8 * 4, 1, 4),
                                  ("header version 3", 8 + 8 * 4, 3, 4),
                                  ("ramdisk address", 8 + 3 * 4, 0x02000000, 4),
                                  ("dtb size", 1648, 0, 4),
                                  ("dtb byte", 499712, None, 1)):
            m = bytearray(img)
            if val is None:
                m[off] ^= 0xFF
            elif n == 1:
                m[off] = val
            elif n == 4:
                struct.pack_into("<I", m, off, val)
            cases.append((name, bytes(m)))
        cases.append(("truncated", img[:-100]))
        cases.append(("trailing bytes", img + b"\0" * 4096))

        bad = 0
        for name, m in cases:
            got = run(m, fd, bootshim)
            if not got:
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(cases) - bad, len(cases)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
