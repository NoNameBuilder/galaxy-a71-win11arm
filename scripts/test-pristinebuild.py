#!/usr/bin/env python3
"""Parse-verify Mu-a71-boot-pristine.img (Android header v1) packed from pristine hakios FD.

Stdlib only. Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing input).
Success mode (this lane): embedded-FD asserts live. Kernel = gzip(BootShim 464 +
pristine FD 3145728) + a71.dtb 388050. Embedded FD verified by sha256 constant
(post-cleanup, standalone FD deleted) and, when the standalone FD file exists
at --fd, byte-equal to it. Pristine heap tokens: b"DXE Heap\\0" x2, no
b"DXE Heap Upper", base 0x97700000 LE adjacent to a heap name string.

--seed: copies the boot image to tmp/phase-pristinebuild/seed/, flips one
byte in the gzip kernel payload (embedded-FD region), verifies the copy.
Embedded-FD byte-equal/sha asserts must FAIL -> overall FAIL exit 1
(expected). Production image sha-checked before/after, untouched.
Seed copy self-cleans.
"""
import argparse
import hashlib
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HDR = struct.Struct("<8sIIIIIIIIII16s512s32s1024sIQI")  # v1, 1648 B
IMG_SHA = "d6fb941a83ac7f2c514bee1e0ecab78f6ae880239723d9f3ad11494720923be7"
FD_SHA = "ad1800f0a052f72f994a5410308a1f13b42e3b608007ad4b4750f5b367ad8b5e"
BOOTSHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
BOOTSHIM_LEN = 464
GZIP_EXPECTED = 1095108
DTB_EXPECTED = 388050
FD_LEN = 3145728
HEAP_BASE_LE = struct.pack("<I", 0x97700000)
HEAP_SIZE_LE = struct.pack("<I", 0x04500000)
SEED_FD_OFF = 2048 + 5000  # byte inside gzip kernel payload (embedded FD region)
FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p: Path):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def read_or_none(p):
    return p.read_bytes() if p and p.is_file() else None


def verify(bootimg: Path, fd_bytes, shim_live, dtb_live, ram_live):
    data = bootimg.read_bytes()
    print(f"bootimg: {bootimg} size={len(data)} sha256={sha256_bytes(data)}")
    if fd_bytes is None:
        print("standalone FD absent (post-cleanup mode); embedded-sha asserts only")
    else:
        print(f"standalone FD: size={len(fd_bytes)} sha256={sha256_bytes(fd_bytes)}")
    if shim_live is None:
        print(f"BootShim live file missing; fallback embedded sha256={BOOTSHIM_SHA}")
    check("pristine image sha256 == expected", sha256_bytes(data) == IMG_SHA,
          sha256_bytes(data))
    if fd_bytes is not None:
        check("standalone FD sha256 == pristine FD expected", sha256_bytes(fd_bytes) == FD_SHA,
              sha256_bytes(fd_bytes))
    if shim_live is not None:
        check("live BootShim sha256 == embedded expected", sha256_bytes(shim_live) == BOOTSHIM_SHA,
              sha256_bytes(shim_live))

    if len(data) < HDR.size:
        check("header fits in file", False, f"size={len(data)}")
        return
    (magic, ksize, kaddr, rsize, raddr, ssize, saddr, tags, pagesize,
     hver, osver, _name, _cmd, _id, _extra, dtbo_size, dtbo_off, hsize) = HDR.unpack_from(data)

    print("header dump (v1):")
    for k, v in [("magic", magic), ("kernel_size", ksize), ("kernel_addr", hex(kaddr)),
                 ("ramdisk_size", rsize), ("ramdisk_addr", hex(raddr)),
                 ("second_size", ssize), ("second_addr", hex(saddr)),
                 ("tags_addr", hex(tags)), ("page_size", pagesize),
                 ("header_version", hver), ("os_version_field", osver),
                 ("recovery_dtbo_size", dtbo_size), ("recovery_dtbo_offset", dtbo_off),
                 ("header_size", hsize)]:
        print(f"  {k} = {v}")

    check("magic == ANDROID!", magic == b"ANDROID!", repr(magic))
    check("page_size == 2048", pagesize == 2048, str(pagesize))
    check("kernel_addr == 0x10008000", kaddr == 0x10008000, hex(kaddr))
    check("ramdisk_addr == 0x11000000", raddr == 0x11000000, hex(raddr))
    check("tags_addr == 0x10000100", tags == 0x10000100, hex(tags))
    check("header_version == 1", hver == 1, str(hver))
    check("os_version field == 0", osver == 0, str(osver))
    check("header_size == 1648", hsize == 1648, str(hsize))
    check("second_size/second_addr == 0", ssize == 0 and saddr == 0, f"{ssize}/{saddr:#x}")
    check("recovery_dtbo size/offset == 0", dtbo_size == 0 and dtbo_off == 0,
          f"{dtbo_size}/{dtbo_off}")
    check("ramdisk_size == 5 (dummy ramdisk)", rsize == 5, str(rsize))
    check("name/cmdline/extra_cmdline all zero (sister defaults)",
          _name == b"\x00" * 16 and _cmd == b"\x00" * 512 and _extra == b"\x00" * 1024)
    if pagesize == 0 or pagesize > (1 << 20):
        check("page_size sane for layout math", False, str(pagesize))
        return

    def pages(n):
        return (n + pagesize - 1) // pagesize if n else 0

    koff = pagesize
    roff = koff + pages(ksize) * pagesize
    expected_total = roff + pages(rsize) * pagesize
    check("file size == header+kernel+ramdisk padded pages", len(data) == expected_total,
          f"{len(data)} vs {expected_total}")
    kernel = data[koff:koff + ksize]
    ram = data[roff:roff + rsize]
    check("kernel_size fits before ramdisk", koff + ksize <= roff)
    if ram_live is not None:
        check("ramdisk bytes == source ramdisk", ram == ram_live,
              f"sha {sha256_bytes(ram)} vs {sha256_bytes(ram_live)}")
    else:
        check("ramdisk bytes == b'dummy' (fallback, no live ramdisk)", ram == b"dummy", repr(ram))

    check("kernel payload starts with gzip magic 1f8b", kernel[:2] == b"\x1f\x8b", kernel[:4].hex())
    check("gzip mtime field == 0 (packer reproducibility)", kernel[4:8] == b"\x00\x00\x00\x00",
          kernel[4:8].hex())
    d = zlib.decompressobj(31)
    try:
        plain = d.decompress(kernel) + d.flush()
        gz_consumed = len(kernel) - len(d.unused_data)
        gz_ok = d.eof
    except zlib.error as e:
        plain, gz_consumed, gz_ok = b"", 0, False
        check("gzip stream decompresses to EOF", False, str(e))
    else:
        check("gzip stream decompresses to EOF", gz_ok)
    trailing = kernel[gz_consumed:]
    print(f"gzip: consumed={gz_consumed} decompressed={len(plain)} "
          f"trailing={len(trailing)} dtb_magic_at={gz_consumed if trailing[:4] == bytes.fromhex('d00dfeed') else -1}")
    check("gzip consumed == 1095108 (pack size)", gz_consumed == GZIP_EXPECTED,
          str(gz_consumed))
    check("DTB magic FDT 0xd00dfeed at offset after gzip stream",
          trailing[:4] == bytes.fromhex("d00dfeed"), trailing[:4].hex())
    check("trailing (DTB) size == 388050", len(trailing) == DTB_EXPECTED, str(len(trailing)))
    check("kernel_size == gzip 1095108 + DTB 388050", ksize == GZIP_EXPECTED + DTB_EXPECTED,
          str(ksize))
    if dtb_live is not None:
        check("trailing bytes == source a71.dtb exactly", trailing == dtb_live,
              f"trailing_size={len(trailing)} dtb_size={len(dtb_live)}")

    check("decompressed size == BootShim+FD size (464+3145728)",
          len(plain) == BOOTSHIM_LEN + FD_LEN,
          f"{len(plain)} vs {BOOTSHIM_LEN + FD_LEN}")
    shim_prefix = plain[:BOOTSHIM_LEN]
    check("BootShim prefix sha256 == embedded expected",
          sha256_bytes(shim_prefix) == BOOTSHIM_SHA, sha256_bytes(shim_prefix))
    if shim_live is not None:
        check("BootShim prefix bytes == live BootShim.bin", shim_prefix == shim_live)
    fd_in_payload = plain[BOOTSHIM_LEN:]
    payload_sha = sha256_bytes(fd_in_payload)
    print(f"embedded FD sha256={payload_sha}")
    if fd_bytes is not None:
        check("embedded FD bytes == standalone pristine FD (byte-equal)",
              fd_in_payload == fd_bytes,
              f"embedded_sha={payload_sha} standalone_sha={sha256_bytes(fd_bytes)}")
    check("embedded FD sha256 == pristine FD expected", payload_sha == FD_SHA, payload_sha)
    check("DXE Heap\\0 count in embedded FD == 2", fd_in_payload.count(b"DXE Heap\x00") == 2,
          str(fd_in_payload.count(b"DXE Heap\x00")))
    check("DXE Heap Upper count in embedded FD == 0", fd_in_payload.count(b"DXE Heap Upper") == 0,
          str(fd_in_payload.count(b"DXE Heap Upper")))
    check("heap base 0x97700000 LE present in embedded FD", HEAP_BASE_LE in fd_in_payload)
    adjacent = any(HEAP_BASE_LE in fd_in_payload[m.start():m.start() + 96]
                   for m in __import__("re").finditer(b"DXE Heap\x00", fd_in_payload))
    check("0x97700000 LE adjacent (<=96B) after a DXE Heap\\0 string", adjacent)
    check("heap size 0x04500000 LE present in embedded FD", HEAP_SIZE_LE in fd_in_payload)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bootimg", type=Path, default=ROOT / "out" / "Mu-a71-boot-pristine.img")
    ap.add_argument("--fd", type=Path,
                    default=ROOT / "tmp" / "phase-pristinebuild" / "SILICIUM_UEFI-pristine.fd")
    ap.add_argument("--mu-src", type=Path, default=Path("/home/signalss/a71/uefi"))
    ap.add_argument("--seed", action="store_true",
                    help="flip one FD-region byte in a tmp copy; embedded-FD asserts must FAIL (exit 1)")
    args = ap.parse_args()

    shim_live = read_or_none(args.mu_src / "BootShim" / "BootShim.bin")
    dtb_live = read_or_none(args.mu_src / "Resources" / "DTBs" / "a71.dtb")
    ram_live = read_or_none(args.mu_src / "Resources" / "ramdisk")
    fd_bytes = read_or_none(args.fd)
    prod = ROOT / "out" / "Mu-a71-boot-pristine.img"
    prod_before = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None

    seed_bootimg = None
    seed_dir = None
    if args.seed:
        scratch = (ROOT / "tmp" / "phase-pristinebuild").resolve()
        if ROOT.resolve() not in scratch.parents:
            print(f"BLOCKED: seed dir escapes project: {scratch}", file=sys.stderr)
            return 2
        seed_dir = scratch / "seed"
        seed_bootimg = seed_dir / "Mu-a71-boot-pristine-seed.img"
        if not prod.is_file():
            print(f"MISSING: {prod}", file=sys.stderr)
            return 2
        seed_dir.mkdir(parents=True, exist_ok=True)
        blob = bytearray(prod.read_bytes())
        blob[SEED_FD_OFF] ^= 0xFF
        seed_bootimg.write_bytes(bytes(blob))
        print(f"seed: flipped FD-region byte at offset {SEED_FD_OFF} (gzip kernel payload) "
              f"in tmp copy -> {seed_bootimg}")
        print(f"seed copy sha256={sha256_file(seed_bootimg)} (production {prod_before[1] if prod_before else None})")

    bootimg = seed_bootimg if args.seed else args.bootimg
    if not bootimg.is_file():
        print(f"MISSING: {bootimg}", file=sys.stderr)
        return 2

    verify(bootimg, fd_bytes, shim_live, dtb_live, ram_live)

    if args.seed:
        prod_after = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None
        prod_ok = prod_after == prod_before
        check("production artifact untouched by seed", prod_ok,
              f"before={prod_before} after={prod_after}")
        detected = (
            "embedded FD bytes == standalone pristine FD (byte-equal)" in FAILS
            or "embedded FD sha256 == pristine FD expected" in FAILS
            or "pristine image sha256 == expected" in FAILS
            or "gzip stream decompresses to EOF" in FAILS
        )
        if detected and prod_ok:
            print(f"RESULT FAIL (seed, expected): FD-region byte flip detected "
                  f"(embedded-FD/sha assert); production artifact untouched={prod_ok}")
        elif not detected:
            print("RESULT FAIL (seed): FD-region byte flip was NOT detected")
        else:
            print("RESULT FAIL (seed): production artifact changed")
        try:
            if seed_bootimg is not None and seed_bootimg.is_file():
                seed_bootimg.unlink()
            if seed_dir is not None and seed_dir.is_dir():
                try:
                    seed_dir.rmdir()
                except OSError:
                    pass
        except OSError:
            pass
        return 1

    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
