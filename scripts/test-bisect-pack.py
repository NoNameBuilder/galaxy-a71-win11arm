#!/usr/bin/env python3
"""Parse-verify bisect bootimg (Android header v1) packed from FD2.

Stdlib only. Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing input).
Default: verify out/Mu-a71-boot-bisect.img against
out/SILICIUM_UEFI-windows2.fd (FD2 = windows-acpi + moorea-fixed only,
pre-memmap; FD2-REPORT.md sha below). Payload FD sha must equal FD2 and
differ from FD9 (memmap stack) and FD3 (memmap-msa/fwregions entered).

Descriptor stage proof: parse pristine hakios MemoryMapLib.c
(gMemoryDescriptor[]) from --mu-src (or --memmap-c): count == 71
(FD3-REPORT: FD2->FD3 71->75), single Conv DXE Heap descriptor at
0x97700000+0x4500000, no WLAN MSA descriptor. This proves the *source*
stage the FD2 stack builds from; the FD identity itself is tied by
sha256 == FD2-REPORT artifact sha (FD bytes are not descriptor-parsed).

--expect-fd-sha256 SHA: verify a different FD stage (e.g. stage-0
pristine hakios0) against its recomputed sha instead of FD2.
--seed-head: copy bootimg to tmp/phase-bisect/seed/, flip header_version
byte (offset 40), verify copy: header assert must FAIL, exit 1 expected.
Production artifact sha-checked before/after, must be untouched.
"""
import argparse
import hashlib
import re
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HDR = struct.Struct("<8sIIIIIIIIII16s512s32s1024sIQI")  # v1, 1648 B
FD2_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
FD3_SHA = "e5c80aaf7186bd29440e7d79c229379ac14f3d14445070db3cac721475f9542b"
FD9_SHA = "4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc"
EXPECT_DESCRIPTORS = 71  # pristine / FD2 pre-memmap (FD3-REPORT 71->75)
DESC_RE = re.compile(
    r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
    r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')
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


def verify_descriptors(memmap_c: Path):
    text = memmap_c.read_text(errors="ignore")
    descs = []
    for line in text.splitlines():
        m = DESC_RE.search(line)
        if m:
            name, addr, size, hob, rtype, rattr, mtype, arm = m.groups()
            descs.append((name, int(addr, 16), int(size, 16), hob, rtype, mtype))
    print(f"memmap source: {memmap_c} descriptors={len(descs)}")
    check("descriptor count == 71 (pre-memmap / FD2 stage)", len(descs) == EXPECT_DESCRIPTORS,
          str(len(descs)))
    heap = [d for d in descs if d[0] == "DXE Heap"]
    check("single DXE Heap Conv descriptor 0x97700000+0x4500000 (heap unsplit, pre-memmap)",
          len(heap) == 1 and heap[0][1] == 0x97700000 and heap[0][2] == 0x4500000
          and heap[0][3] == "AddMem" and heap[0][4] == "SYS_MEM" and heap[0][5] == "Conv",
          repr(heap))
    check("no WLAN MSA descriptor (memmap-msa absent)", not any(d[0] == "WLAN MSA" for d in descs))
    check("no DXE Heap Upper descriptor (memmap stack absent)",
          not any(d[0] == "DXE Heap Upper" for d in descs))


def verify(bootimg: Path, fd: Path, bootshim: Path, dtb: Path, ramdisk: Path, expect_sha: str):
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
    check("chosen FD file sha256 == expected stage sha (recomputed)",
          sha256_bytes(fd_bytes) == expect_sha, sha256_bytes(fd_bytes))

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
    check("payload FD sha256 == expected stage sha", payload_sha == expect_sha, payload_sha)
    check("payload FD sha256 != FD9 sha (4a52da9a…, memmap stack)", payload_sha != FD9_SHA,
          payload_sha)
    check("payload FD sha256 != FD3 sha (e5c80aaf…, memmap-msa entered)", payload_sha != FD3_SHA,
          payload_sha)
    check("decompressed sha256 == sha256(BootShim.bin + FD)",
          sha256_bytes(plain) == sha256_bytes(shim_bytes + fd_bytes))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--bootimg", type=Path, default=ROOT / "out" / "Mu-a71-boot-bisect.img")
    ap.add_argument("--fd", type=Path, default=ROOT / "out" / "SILICIUM_UEFI-windows2.fd")
    ap.add_argument("--expect-fd-sha256", default=FD2_SHA,
                    help="expected stage FD sha256 (default FD2)")
    ap.add_argument("--mu-src", type=Path, default=Path("/home/signalss/a71/uefi"))
    ap.add_argument("--memmap-c", type=Path, default=None,
                    help="MemoryMapLib.c to parse for descriptor stage (default: <mu-src> pristine)")
    ap.add_argument("--bootshim-bin", type=Path, default=None)
    ap.add_argument("--dtb", type=Path, default=None)
    ap.add_argument("--ramdisk", type=Path, default=None)
    ap.add_argument("--skip-descriptors", action="store_true")
    ap.add_argument("--seed-head", action="store_true",
                    help="flip header_version byte in tmp copy; header assert must FAIL (exit 1)")
    args = ap.parse_args()

    bootshim = args.bootshim_bin or (args.mu_src / "BootShim" / "BootShim.bin")
    dtb = args.dtb or (args.mu_src / "Resources" / "DTBs" / "a71.dtb")
    ramdisk = args.ramdisk or (args.mu_src / "Resources" / "ramdisk")
    memmap_c = args.memmap_c or (args.mu_src / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
    fd = args.fd
    prod = args.bootimg
    prod_before = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None

    seed_bootimg = None
    if args.seed_head:
        seed_dir = (ROOT / "tmp" / "phase-bisect" / "seed").resolve()
        if ROOT.resolve() not in seed_dir.parents:
            print(f"BLOCKED: seed dir escapes project: {seed_dir}", file=sys.stderr)
            return 2
        seed_bootimg = seed_dir / "Mu-a71-boot-bisect-seed.img"
        if not prod.is_file():
            print(f"MISSING: {prod}", file=sys.stderr)
            return 2
        seed_dir.mkdir(parents=True, exist_ok=True)
        blob = bytearray(prod.read_bytes())
        flip_at = 40  # header_version LSB in v1 header (8s + 8*I before it)
        blob[flip_at] ^= 0xFF
        seed_bootimg.write_bytes(bytes(blob))
        print(f"seed-head: flipped header byte at offset {flip_at} (header_version) "
              f"in tmp copy of {prod}")
        print(f"seed bootimg sha256={sha256_file(seed_bootimg)} (original {prod_before[1] if prod_before else '?'})")

    bootimg = seed_bootimg if args.seed_head else args.bootimg
    missing = [p for p in (bootimg, fd, bootshim, dtb, ramdisk, memmap_c) if not p.is_file()]
    if missing:
        for p in missing:
            print(f"MISSING: {p}", file=sys.stderr)
        return 2

    verify(bootimg, fd, bootshim, dtb, ramdisk, args.expect_fd_sha256)
    if not args.skip_descriptors:
        verify_descriptors(memmap_c)

    if args.seed_head:
        prod_after = (prod.stat().st_size, sha256_file(prod)) if prod.is_file() else None
        prod_ok = prod_after == prod_before
        check("production artifact untouched by seed", prod_ok,
              f"before={prod_before} after={prod_after}")
        hdr_fail = "header_version == 1" in FAILS
        other = [f for f in FAILS if f != "header_version == 1" and "production artifact" not in f]
        if hdr_fail and not other:
            print(f"RESULT FAIL (seed-head, expected): header_version assert FAILED; "
                  f"all other asserts PASS; production untouched={prod_ok}")
        elif not hdr_fail:
            print("RESULT FAIL (seed-head): header flip was NOT detected")
        else:
            print(f"RESULT FAIL (seed-head): unexpected non-header failures {other}")
        return 1

    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s)")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
