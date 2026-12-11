#!/usr/bin/env python3
"""Parse-verify Mu-a71-boot-bisect.img (FD2, pre-memmap) integrity.

Stdlib only. Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing bootimg).
Normal mode verifies out/Mu-a71-boot-bisect.img:
  whole-file sha/size, Android header v1 page2048, gzip->EOF,
  BootShim prefix sha, FD2 inside byte-compare vs live
  out/SILICIUM_UEFI-windows2.fd when present (embedded-sha
  fallback when absent), DXE Heap\0 / DXE Heap Upper counts,
  DTB magic after gzip, ramdisk, DSDT extraction (FD2 merged
  11250 B) from FV_IMAGE LZMA -> AcpiTables RAW sections.

--seed: copies bootimg to tmp/phase-bisectready/seed/, flips
header_version byte (offset 40), verifies copy -> FAIL rc1
expected. Production sha-checked before/after, must be untouched.
"""
import argparse
import hashlib
import lzma
import struct
import sys
import uuid
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HDR = struct.Struct("<8sIIIIIIIIII16s512s32s1024sIQI")  # v1, 1648 B
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
BISECT_SIZE = 1517568
FD2_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
FD2_LEN = 3145728
BOOTSHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
BOOTSHIM_LEN = 464
GZIP_EXPECTED = 1125037
KERNEL_EXPECTED = 1513087  # gzip + DTB
DTB_EXPECTED = 388050
DTB_SHA = "451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14"
RAMDISK_SHA = "b5a2c96250612366ea272ffac6d9744aaf4b45aacd96aa7cfcb931ee3b558259"
DSDT_SHA = "10b8f8f5c6ffa6466dcc3da9c814fb17e7796a54969b201006d3bdd87b49648b"
DSDT_LEN = 11250
HEADER_VERSION_OFF = 40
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


def guid_bytes(s):
    return uuid.UUID(s).bytes_le


def find_dsdt(fd: bytes):
    """FV_IMAGE FFS -> GUIDED LZMA -> AcpiTables RAW sections.

    Returns dict sig->(size,sha) for RAW payloads, or {} on failure.
    Record-only helper: DSDT present/absent is asserted by caller
    via this extraction; parse failures are reported, not hidden.
    """
    fv = guid_bytes("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
    lzma_g = guid_bytes("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
    acpi_g = guid_bytes("7E374E25-8E01-4FEE-87F2-390C23C606CD")
    idx = fd.find(fv)
    if idx < 0 or fd[idx + 18] != 0x0B:  # FFS type FV_IMAGE
        return {}, "FV_IMAGE FFS not found"
    ffs_size = int.from_bytes(fd[idx + 20:idx + 23], "little")
    sec = idx + 24
    if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != lzma_g:
        return {}, "GUIDED LZMA section mismatch"
    dataoff = struct.unpack_from("<H", fd, sec + 20)[0]
    try:
        plain = lzma.decompress(fd[sec + dataoff:idx + ffs_size],
                                  format=lzma.FORMAT_ALONE)
    except Exception as e:  # noqa: BLE001
        return {}, f"LZMA decompress failed: {e}"
    # AcpiTables FFS candidates: type 0x02, plausible size, state 0xF8
    pos = 0
    while True:
        aidx = plain.find(acpi_g, pos)
        if aidx < 0:
            return {}, "AcpiTables FFS not found"
        pos = aidx + 1
        asz = int.from_bytes(plain[aidx + 20:aidx + 23], "little")
        if plain[aidx + 18] == 0 and asz == 0:
            continue
        tables = {}
        off, end = aidx + 24, aidx + asz
        ok = True
        while off + 4 <= end:
            ss = int.from_bytes(plain[off:off + 3], "little")
            st = plain[off + 3]
            if ss < 4 or off + ss > end + 8:
                ok = False
                break
            if st == 0x19:  # RAW
                payload = plain[off + 4:off + ss]
                if len(payload) >= 4:
                    tables[payload[:4]] = (len(payload), sha256_bytes(payload))
            off += (ss + 3) // 4 * 4
        if ok and b"DSDT" in tables:
            return tables, f"AcpiTables FFS at {aidx} size={asz}"


def verify(bootimg: Path, fd_live, shim_live, dtb_live, ram_live):
    data = bootimg.read_bytes()
    print(f"bootimg: {bootimg} size={len(data)} sha256={sha256_bytes(data)}")
    if fd_live is None:
        print("windows2.fd live file ABSENT; embedded FD2 sha fallback")
    else:
        print(f"expected FD2 windows2.fd (live): size={len(fd_live)} "
              f"sha256={sha256_bytes(fd_live)}")
    if shim_live is None:
        print(f"BootShim live file missing; fallback embedded sha256={BOOTSHIM_SHA}")
    check("bisect image sha256 == expected c4ff708b...", sha256_bytes(data) == BISECT_SHA,
          sha256_bytes(data))
    check("bisect image size == 1517568", len(data) == BISECT_SIZE, str(len(data)))
    if fd_live is not None:
        check("live windows2.fd sha256 == FD2 expected", sha256_bytes(fd_live) == FD2_SHA,
              sha256_bytes(fd_live))
        check("live windows2.fd size == 3145728", len(fd_live) == FD2_LEN, str(len(fd_live)))
    if shim_live is not None:
        check("live BootShim sha256 == embedded expected", sha256_bytes(shim_live) == BOOTSHIM_SHA,
              sha256_bytes(shim_live))

    if len(data) < HDR.size:
        check("header fits in file", False, f"size={len(data)}")
        return
    (magic, ksize, kaddr, rsize, raddr, ssize, saddr, tags, pagesize,
     hver, osver, _n, _c, _i, _e, dtbo_size, dtbo_off, hsize) = HDR.unpack_from(data)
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
    check("kernel_size == 1513087 (gzip 1125037 + DTB 388050)", ksize == KERNEL_EXPECTED,
          str(ksize))
    check("ramdisk_size == 5 (dummy)", rsize == 5, str(rsize))
    if pagesize == 0 or pagesize > (1 << 20):
        check("page_size sane for layout math", False, str(pagesize))
        return

    def pages(n):
        return (n + pagesize - 1) // pagesize if n else 0

    koff = pagesize
    roff = koff + pages(ksize) * pagesize
    check("file size == header+kernel+ramdisk padded pages", len(data) == roff + pages(rsize) * pagesize,
          f"{len(data)} vs {roff + pages(rsize) * pagesize}")
    kernel = data[koff:koff + ksize]
    ram = data[roff:roff + rsize]
    check("kernel_size fits before ramdisk", koff + ksize <= roff)
    check("ramdisk sha256 == embedded expected", sha256_bytes(ram) == RAMDISK_SHA,
          sha256_bytes(ram))
    if ram_live is not None:
        check("ramdisk bytes == source ramdisk", ram == ram_live)

    check("kernel payload starts with gzip magic 1f8b", kernel[:2] == b"\x1f\x8b", kernel[:4].hex())
    check("gzip mtime field == 0", kernel[4:8] == b"\x00\x00\x00\x00", kernel[4:8].hex())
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
    print(f"gzip: consumed={gz_consumed} decompressed={len(plain)} trailing={len(trailing)} "
          f"dtb_magic_at={gz_consumed if trailing[:4] == bytes.fromhex('d00dfeed') else -1}")
    check("gzip consumed == 1125037 (pack size)", gz_consumed == GZIP_EXPECTED, str(gz_consumed))
    check("DTB magic FDT 0xd00dfeed after gzip stream",
          trailing[:4] == bytes.fromhex("d00dfeed"), trailing[:4].hex())
    check("trailing (DTB) size == 388050", len(trailing) == DTB_EXPECTED, str(len(trailing)))
    check("trailing DTB sha256 == embedded expected", sha256_bytes(trailing) == DTB_SHA,
          sha256_bytes(trailing))
    if dtb_live is not None:
        check("trailing bytes == source a71.dtb exactly", trailing == dtb_live)

    check("decompressed size == BootShim+FD2 (464+3145728)",
          len(plain) == BOOTSHIM_LEN + FD2_LEN, f"{len(plain)} vs {BOOTSHIM_LEN + FD2_LEN}")
    shim_prefix = plain[:BOOTSHIM_LEN]
    check("BootShim prefix sha256 == embedded expected", sha256_bytes(shim_prefix) == BOOTSHIM_SHA,
          sha256_bytes(shim_prefix))
    if shim_live is not None:
        check("BootShim prefix bytes == live BootShim.bin", shim_prefix == shim_live)
    fd_in = plain[BOOTSHIM_LEN:]
    payload_sha = sha256_bytes(fd_in)
    print(f"payload FD sha256={payload_sha} size={len(fd_in)}")
    check("payload FD sha256 == FD2 expected (embedded)", payload_sha == FD2_SHA, payload_sha)
    if fd_live is not None:
        check("FD inside byte-equal to live windows2.fd", fd_in == fd_live,
              f"payload_fd_sha={payload_sha} live_fd_sha={sha256_bytes(fd_live)}")
    heap0 = fd_in.count(b"DXE Heap\x00")
    upper = fd_in.count(b"DXE Heap Upper")
    heapall = fd_in.count(b"DXE Heap")
    print(f"heap strings in FD inside: DXE Heap\\0={heap0} DXE Heap Upper={upper} "
          f"DXE Heap(all)={heapall}")
    check("DXE Heap\\0 count in FD2 inside == 2 (pre-fix naming)", heap0 == 2, str(heap0))
    check("DXE Heap Upper count in FD2 inside == 0 (pre-fwregions-rename)", upper == 0, str(upper))

    tables, how = find_dsdt(fd_in)
    print(f"DSDT extraction: {how}")
    for sig in sorted(tables):
        sz, sh = tables[sig]
        print(f"  ACPI {sig.decode(errors='replace')} size={sz} sha256={sh}")
    check("DSDT present in FD2 AcpiTables", b"DSDT" in tables, how)
    if b"DSDT" in tables:
        dsz, dsh = tables[b"DSDT"]
        check("DSDT size == 11250 (FD2 merged)", dsz == DSDT_LEN, str(dsz))
        check("DSDT sha256 == FD2 merged expected", dsh == DSDT_SHA, dsh)
    check("CSRT absent in FD2 (moorea-fixed)", b"CSRT" not in tables)
    check("MCFG absent in FD2 (moorea-fixed)", b"MCFG" not in tables)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bootimg", type=Path, default=ROOT / "out" / "Mu-a71-boot-bisect.img")
    ap.add_argument("--fd", type=Path, default=ROOT / "out" / "SILICIUM_UEFI-windows2.fd")
    ap.add_argument("--mu-src", type=Path, default=Path("/home/signalss/a71/uefi"))
    ap.add_argument("--seed", action="store_true",
                    help="flip header_version byte in tmp/phase-bisectready/ copy; must FAIL rc1")
    args = ap.parse_args()
    shim_live = read_or_none(args.mu_src / "BootShim" / "BootShim.bin")
    dtb_live = read_or_none(args.mu_src / "Resources" / "DTBs" / "a71.dtb")
    ram_live = read_or_none(args.mu_src / "Resources" / "ramdisk")
    fd_live = read_or_none(args.fd)
    prod = ROOT / "out" / "Mu-a71-boot-bisect.img"
    prod_before = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None

    seed_bootimg = None
    if args.seed:
        scratch = (ROOT / "tmp" / "phase-bisectready").resolve()
        if ROOT.resolve() not in scratch.parents:
            print(f"BLOCKED: seed dir escapes project: {scratch}", file=sys.stderr)
            return 2
        seed_dir = scratch / "seed"
        seed_bootimg = seed_dir / "Mu-a71-boot-bisect-seed.img"
        if not prod.is_file():
            print(f"MISSING: {prod}", file=sys.stderr)
            return 2
        seed_dir.mkdir(parents=True, exist_ok=True)
        blob = bytearray(prod.read_bytes())
        blob[HEADER_VERSION_OFF] ^= 0xFF
        seed_bootimg.write_bytes(bytes(blob))
        print(f"seed: flipped header byte at offset {HEADER_VERSION_OFF} (header_version LSB) "
              f"in tmp copy -> {seed_bootimg}")
        print(f"seed copy sha256={sha256_file(seed_bootimg)} (production {prod_before[1]})")

    bootimg = seed_bootimg if args.seed else args.bootimg
    if not bootimg.is_file():
        print(f"MISSING: {bootimg}", file=sys.stderr)
        return 2
    verify(bootimg, fd_live, shim_live, dtb_live, ram_live)

    if args.seed:
        prod_after = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None
        prod_ok = prod_after == prod_before
        check("production artifact untouched by seed", prod_ok, f"before={prod_before} after={prod_after}")
        detected = "header_version == 1" in FAILS
        print(f"RESULT FAIL (seed, expected): header flip detected={detected}; "
              f"production untouched={prod_ok}; failures={FAILS}")
        return 1
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
