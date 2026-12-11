#!/usr/bin/env python3
"""Parse-verify Mu-a71-boot9.img (Android header v1) packed from FD9.

Stdlib only. Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing input).
Normal mode verifies out/Mu-a71-boot9.img against
out/SILICIUM_UEFI-windows9.fd, Mu BootShim.bin, a71.dtb, ramdisk.
Discrimination: payload FD sha256 must equal FD9 and must differ from FD8.

--seed: byte-flips a tmp copy of FD9, repacks to tmp via pack-bootimg.py,
then verifies against the original FD9. FD-identity asserts must FAIL
-> overall FAIL exit 1 (expected). out/Mu-a71-boot9.img sha-checked
before/after and must be untouched.
"""
import argparse
import hashlib
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HDR = struct.Struct("<8sIIIIIIIIII16s512s32s1024sIQI")  # v1, 1648 B
FD9_SHA = "4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc"
FD8_SHA = "eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4"
FAILS = []


def check(name, ok, detail=""):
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


def verify(bootimg: Path, fd: Path, bootshim: Path, dtb: Path, ramdisk: Path):
    data = bootimg.read_bytes()
    fd_bytes = fd.read_bytes()
    shim_bytes = bootshim.read_bytes()
    dtb_bytes = dtb.read_bytes()
    ramdisk_bytes = ramdisk.read_bytes()
    print(f"bootimg: {bootimg} size={len(data)} sha256={sha256_bytes(data)}")
    print(f"expected FD: {fd} size={len(fd_bytes)} sha256={sha256_bytes(fd_bytes)}")
    print(f"expected BootShim: {bootshim} size={len(shim_bytes)} sha256={sha256_bytes(shim_bytes)}")
    print(f"expected DTB: {dtb} size={len(dtb_bytes)} sha256={sha256_bytes(dtb_bytes)}")
    print(f"expected ramdisk: {ramdisk} size={len(ramdisk_bytes)} sha256={sha256_bytes(ramdisk_bytes)}")
    check("chosen FD file sha256 == FD9 expected", sha256_bytes(fd_bytes) == FD9_SHA,
          sha256_bytes(fd_bytes))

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
    check("ramdisk_size == source ramdisk size", rsize == len(ramdisk_bytes),
          f"{rsize} vs {len(ramdisk_bytes)}")

    if pagesize == 0:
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
    check("ramdisk bytes == source ramdisk", ram == ramdisk_bytes,
          f"sha {sha256_bytes(ram)} vs {sha256_bytes(ramdisk_bytes)}")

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
    check("DTB magic FDT 0xd00dfeed at offset after gzip stream",
          trailing[:4] == bytes.fromhex("d00dfeed"), trailing[:4].hex())
    check("trailing bytes == source a71.dtb exactly", trailing == dtb_bytes,
          f"trailing_size={len(trailing)} dtb_size={len(dtb_bytes)}")

    check("decompressed size == BootShim+FD size",
          len(plain) == len(shim_bytes) + len(fd_bytes),
          f"{len(plain)} vs {len(shim_bytes) + len(fd_bytes)}")
    check("BootShim prefix bytes == source BootShim.bin", plain[:len(shim_bytes)] == shim_bytes)
    fd_in_payload = plain[len(shim_bytes):]
    payload_sha = sha256_bytes(fd_in_payload)
    print(f"payload FD sha256={payload_sha}")
    check("FD bytes after BootShim prefix == chosen FD", fd_in_payload == fd_bytes,
          f"payload_fd_sha={payload_sha} expected_fd_sha={sha256_bytes(fd_bytes)}")
    check("payload FD sha256 == FD9 expected", payload_sha == FD9_SHA, payload_sha)
    check("payload FD sha256 != FD8 sha (discrimination vs v8 img)", payload_sha != FD8_SHA,
          payload_sha)
    check("decompressed sha256 == sha256(BootShim.bin + FD)",
          sha256_bytes(plain) == sha256_bytes(shim_bytes + fd_bytes))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bootimg", type=Path, default=ROOT / "out" / "Mu-a71-boot9.img")
    ap.add_argument("--fd", type=Path, default=ROOT / "out" / "SILICIUM_UEFI-windows9.fd")
    ap.add_argument("--mu-src", type=Path, default=Path("/home/signalss/a71/uefi"))
    ap.add_argument("--bootshim-bin", type=Path, default=None)
    ap.add_argument("--dtb", type=Path, default=None)
    ap.add_argument("--ramdisk", type=Path, default=None)
    ap.add_argument("--seed", action="store_true",
                    help="pack byte-flipped FD9 copy to tmp; FD asserts must FAIL (exit 1)")
    args = ap.parse_args()

    bootshim = args.bootshim_bin or (args.mu_src / "BootShim" / "BootShim.bin")
    dtb = args.dtb or (args.mu_src / "Resources" / "DTBs" / "a71.dtb")
    ramdisk = args.ramdisk or (args.mu_src / "Resources" / "ramdisk")
    fd = args.fd
    prod = ROOT / "out" / "Mu-a71-boot9.img"
    prod_before = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None

    seed_bootimg = None
    if args.seed:
        seed_dir = (ROOT / "tmp" / "phase-pack9" / "seed").resolve()
        if ROOT.resolve() not in seed_dir.parents and seed_dir != ROOT.resolve():
            print(f"BLOCKED: seed dir escapes project: {seed_dir}", file=sys.stderr)
            return 2
        seed_bootimg = seed_dir / "Mu-a71-boot9-seed.img"
        if not fd.is_file():
            print(f"MISSING: {fd}", file=sys.stderr)
            return 2
        seed_dir.mkdir(parents=True, exist_ok=True)
        corrupt = seed_dir / "SILICIUM_UEFI-windows9-corrupt.fd"
        blob = bytearray(fd.read_bytes())
        flip_at = len(blob) // 2
        blob[flip_at] ^= 0xFF
        corrupt.write_bytes(bytes(blob))
        print(f"seed: flipped byte at offset {flip_at} in copy of {fd}")
        print(f"seed FD corrupt sha256={sha256_file(corrupt)} (original {sha256_file(fd)})")
        cmd = [sys.executable, str(ROOT / "scripts" / "pack-bootimg.py"),
               "--fd", str(corrupt), "--out", str(seed_bootimg),
               "--work-dir", str(seed_dir / "work")]
        print("+ " + " ".join(cmd))
        r = subprocess.run(cmd)
        if r.returncode != 0:
            print(f"BLOCKED: seed pack-bootimg rc={r.returncode}", file=sys.stderr)
            return 2

    bootimg = seed_bootimg if args.seed else args.bootimg
    missing = [p for p in (bootimg, fd, bootshim, dtb, ramdisk) if not p.is_file()]
    if missing:
        for p in missing:
            print(f"MISSING: {p}", file=sys.stderr)
        return 2

    verify(bootimg, fd, bootshim, dtb, ramdisk)

    if args.seed:
        prod_after = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None
        prod_ok = prod_after == prod_before
        check("production artifact untouched by seed", prod_ok,
              f"before={prod_before} after={prod_after}")
        fd_related = {"FD bytes after BootShim prefix == chosen FD",
                      "payload FD sha256 == FD9 expected",
                      "decompressed sha256 == sha256(BootShim.bin + FD)"}
        detected = fd_related & set(FAILS)
        other = [f for f in FAILS if f not in fd_related and "production artifact" not in f]
        if detected and not other:
            print(f"RESULT FAIL (seed, expected): FD mismatch detected {sorted(detected)}; "
                  f"production artifact untouched={prod_ok}")
        elif not detected:
            print("RESULT FAIL (seed): corrupted FD was NOT detected")
        else:
            print(f"RESULT FAIL (seed): unexpected non-FD failures {other}")
        return 1

    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s)")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
