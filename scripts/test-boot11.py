#!/usr/bin/env python3
"""Parse-verify Mu-a71-boot11.img (Android header v1) packed from FD11 (windows11, DWC3-in-FV, merged8 DSDT).

Stdlib only. Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing input).
Normal mode verifies out/Mu-a71-boot11.img against its historical embedded
FD11 SHA (FD11_SHA below), not the live out/SILICIUM_UEFI-windows11.fd:
that file was overwritten by the FD11BUILD2 rebuild (b6444567..., now
embedded in boot12), while boot11 still embeds the prior FD11 (5989059b...).
--fd is accepted for compatibility/info only; byte-equality against it is
asserted only when the caller supplies a file whose sha256 == FD11_SHA.

Kernel blob layout (derived, not assumed): gzip stream decompresses to
EOF; bytes after the gzip stream are the DTB (magic d00dfeed).
Expected pack sizes: gzip 1171173 B + DTB 388050 B = kernel_size; plain =
BootShim 464 B + FD11 3145728 B = 3146192 B.

--seed: copies the boot image to tmp/phase-boot11/, flips one header
byte (page_size LSB), verifies the copy. Header asserts must FAIL ->
overall FAIL exit 1 (expected). Production image sha-checked
before/after and must be untouched.
"""
import argparse
import hashlib
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HDR = struct.Struct("<8sIIIIIIIIII16s512s32s1024sIQI")  # v1, 1648 B
BOOT11_SHA = "592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17"
# Historical boot11-embedded FD (FD11IASL); live windows11.fd is now the
# FD11BUILD2 rebuild b6444567... (embedded in boot12), see BOOT12PACK-AUDIT.md.
FD11_SHA = "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1"
BOOTSHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
BOOTSHIM_LEN = 464
GZIP_EXPECTED = 1171173
DTB_EXPECTED = 388050
FD11_LEN = 3145728
PAGE_SIZE_OFF = 36  # offset of page_size field in v1 header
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


def verify(bootimg: Path, fd_bytes: bytes, shim_live, dtb_live, ram_live):
    data = bootimg.read_bytes()
    print(f"bootimg: {bootimg} size={len(data)} sha256={sha256_bytes(data)}")
    print(f"expected FD11 (boot11-embedded, historical): size={FD11_LEN} sha256={FD11_SHA}")
    print(f"--fd/live file (info only unless sha==FD11_SHA): size={len(fd_bytes)} sha256={sha256_bytes(fd_bytes)}")
    if shim_live is None:
        print(f"BootShim live file missing; fallback embedded sha256={BOOTSHIM_SHA}")
    else:
        print(f"expected BootShim (live): size={len(shim_live)} sha256={sha256_bytes(shim_live)}")
    check("boot11 image sha256 == expected", sha256_bytes(data) == BOOT11_SHA,
          sha256_bytes(data))
    if sha256_bytes(fd_bytes) != FD11_SHA:
        print(f"note: live/--fd sha256={sha256_bytes(fd_bytes)} != boot11 embedded FD11_SHA={FD11_SHA} "
              "(FD11BUILD2 rebuild overwrote live windows11.fd; boot11 is historical) -- "
              "verifying embedded payload sha only, not live equality")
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
    check("kernel_addr == 0x10008000 (base 0x10000000 + kernel_offset 0x8000)",
          kaddr == 0x10008000, hex(kaddr))
    check("ramdisk_addr == 0x11000000 (base + ramdisk_offset 0x01000000)",
          raddr == 0x11000000, hex(raddr))
    check("tags_addr == 0x10000100 (base + tags_offset 0x100)", tags == 0x10000100, hex(tags))
    check("header_version == 1", hver == 1, str(hver))
    check("os_version field == 0 (os_version/patch defaults)", osver == 0, str(osver))
    check("header_size == 1648", hsize == 1648, str(hsize))
    check("second_size/second_addr == 0", ssize == 0 and saddr == 0, f"{ssize}/{saddr:#x}")
    check("recovery_dtbo size/offset == 0", dtbo_size == 0 and dtbo_off == 0,
          f"{dtbo_size}/{dtbo_off}")
    check("ramdisk_size == 5 (dummy ramdisk)", rsize == 5, str(rsize))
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
    check("gzip consumed == 1171173 (pack size)", gz_consumed == GZIP_EXPECTED,
          str(gz_consumed))
    check("DTB magic FDT 0xd00dfeed at offset after gzip stream",
          trailing[:4] == bytes.fromhex("d00dfeed"), trailing[:4].hex())
    check("trailing (DTB) size == 388050", len(trailing) == DTB_EXPECTED, str(len(trailing)))
    check("kernel_size == gzip 1171173 + DTB 388050", ksize == GZIP_EXPECTED + DTB_EXPECTED,
          str(ksize))
    if dtb_live is not None:
        check("trailing bytes == source a71.dtb exactly", trailing == dtb_live,
              f"trailing_size={len(trailing)} dtb_size={len(dtb_live)}")

    check("decompressed size == BootShim+FD11 size (464+3145728)",
          len(plain) == BOOTSHIM_LEN + FD11_LEN,
          f"{len(plain)} vs {BOOTSHIM_LEN + FD11_LEN}")
    shim_prefix = plain[:BOOTSHIM_LEN]
    check("BootShim prefix sha256 == embedded expected (fallback when live file absent)",
          sha256_bytes(shim_prefix) == BOOTSHIM_SHA, sha256_bytes(shim_prefix))
    if shim_live is not None:
        check("BootShim prefix bytes == live BootShim.bin", shim_prefix == shim_live)
    fd_in_payload = plain[BOOTSHIM_LEN:]
    payload_sha = sha256_bytes(fd_in_payload)
    print(f"payload FD sha256={payload_sha}")
    # Artifact truth (SHAFIX1): boot11 embedded == its historical embedded sha.
    check("payload FD sha256 == boot11 embedded FD11 expected (historical)",
          payload_sha == FD11_SHA,
          f"payload_fd_sha={payload_sha} expected_fd_sha={FD11_SHA}")
    if sha256_bytes(fd_bytes) == FD11_SHA:
        check("FD bytes after BootShim prefix == chosen FD (windows11.fd)",
              fd_in_payload == fd_bytes,
              f"payload_fd_sha={payload_sha} expected_fd_sha={sha256_bytes(fd_bytes)}")
    check("DXE Heap\\0 count in FD inside == 2", fd_in_payload.count(b"DXE Heap\x00") == 2,
          str(fd_in_payload.count(b"DXE Heap\x00")))
    check("DXE Heap Upper count in FD inside == 0", fd_in_payload.count(b"DXE Heap Upper") == 0,
          str(fd_in_payload.count(b"DXE Heap Upper")))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bootimg", type=Path, default=ROOT / "out" / "Mu-a71-boot11.img")
    ap.add_argument("--fd", type=Path, default=ROOT / "out" / "SILICIUM_UEFI-windows11.fd")
    ap.add_argument("--mu-src", type=Path, default=Path("/home/signalss/a71/uefi"))
    ap.add_argument("--seed", action="store_true",
                    help="flip one header byte in a tmp copy; header asserts must FAIL (exit 1)")
    args = ap.parse_args()

    shim_live_path = args.mu_src / "BootShim" / "BootShim.bin"
    dtb_live = read_or_none(args.mu_src / "Resources" / "DTBs" / "a71.dtb")
    ram_live = read_or_none(args.mu_src / "Resources" / "ramdisk")
    shim_live = read_or_none(shim_live_path)
    fd_path = args.fd
    prod = ROOT / "out" / "Mu-a71-boot11.img"
    prod_before = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None

    seed_bootimg = None
    if args.seed:
        scratch = (ROOT / "tmp" / "phase-boot11").resolve()
        if ROOT.resolve() not in scratch.parents:
            print(f"BLOCKED: seed dir escapes project: {scratch}", file=sys.stderr)
            return 2
        seed_dir = scratch / "seed"
        seed_bootimg = seed_dir / "Mu-a71-boot11-seed.img"
        if not prod.is_file():
            print(f"MISSING: {prod}", file=sys.stderr)
            return 2
        seed_dir.mkdir(parents=True, exist_ok=True)
        blob = bytearray(prod.read_bytes())
        blob[PAGE_SIZE_OFF] ^= 0xFF
        seed_bootimg.write_bytes(bytes(blob))
        print(f"seed: flipped header byte at offset {PAGE_SIZE_OFF} (page_size LSB) "
              f"in tmp copy -> {seed_bootimg}")
        print(f"seed copy sha256={sha256_file(seed_bootimg)} (production {prod_before[1] if prod_before else None})")

    bootimg = seed_bootimg if args.seed else args.bootimg
    missing = [p for p in (bootimg, fd_path) if not p.is_file()]
    if missing:
        for p in missing:
            print(f"MISSING: {p}", file=sys.stderr)
        return 2

    verify(bootimg, fd_path.read_bytes(), shim_live, dtb_live, ram_live)

    if args.seed:
        prod_after = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None
        prod_ok = prod_after == prod_before
        check("production artifact untouched by seed", prod_ok,
              f"before={prod_before} after={prod_after}")
        detected = "page_size == 2048" in FAILS
        if detected and prod_ok:
            print(f"RESULT FAIL (seed, expected): header byte flip detected "
                  f"(page_size assert); production artifact untouched={prod_ok}")
        elif not detected:
            print("RESULT FAIL (seed): header byte flip was NOT detected")
        else:
            print("RESULT FAIL (seed): production artifact changed")
        return 1

    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
