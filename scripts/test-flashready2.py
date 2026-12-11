#!/usr/bin/env python3
"""Host-only FLASHREADY2 harness: re-verify FD2 bisect img integrity.

Stdlib only. NO heimdall detect/flash, no device ops.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing binary/img).

Normal: heimdall version rc0 (path+output), img sha256/size ==
FLASHREADY-AUDIT.md, embedded FD (gzip plain[464:], BOOT12PACK
method) sha == recorded windows2.fd sha, byte-equal to live
out/SILICIUM_UEFI-windows2.fd when present (fallback: recorded sha),
FD size 3145728, DXE Heap\\0 count==2, DXE Heap Upper count==0.
--seed: flip header_version byte (offset 40) in tmp/phase-flashready2/
copy -> sha mismatch FAIL rc1 expected; production untouched.
"""
import argparse
import hashlib
import shutil
import struct
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out" / "Mu-a71-boot-bisect.img"
FD_LIVE = ROOT / "out" / "SILICIUM_UEFI-windows2.fd"
EXPECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
EXPECT_SIZE = 1517568
FD_RECORDED_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
FD_SIZE = 3145728
BOOTSHIM_LEN = 464
HEIMDALL_PATH = "/usr/bin/heimdall"
HEIMDALL_VER = "v2.2.2"
HDR = struct.Struct("<8sIIIIIIIIII16s512s32s1024sIQI")
KERNEL_EXPECTED = 1513087
GZIP_EXPECTED = 1125037
DTB_EXPECTED = 388050
OFFSET_FLIP = 40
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


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def verify_img(path: Path) -> None:
    data = path.read_bytes()
    sha = sha256_bytes(data)
    print(f"img: {path} size={len(data)} sha256={sha}")
    print(f"expected sha prefix={EXPECT_SHA[:12]} live sha prefix={sha[:12]}")
    check("img sha256 == FLASHREADY c4ff708b...c5c82 (full)", sha == EXPECT_SHA, sha)
    check("img size == 1517568", len(data) == EXPECT_SIZE, str(len(data)))
    if len(data) < HDR.size:
        check("header fits in file", False, f"size={len(data)}")
        return
    (magic, ksize, kaddr, rsize, raddr, ssize, saddr, tags, pagesize,
     hver, osver, _n, _c, _i, _e, dtbo_size, dtbo_off, hsize) = HDR.unpack_from(data)
    print(f"header: magic={magic!r} kernel_size={ksize} kernel_addr={kaddr:#x} "
          f"ramdisk_size={rsize} ramdisk_addr={raddr:#x} second={ssize}/{saddr:#x} "
          f"tags={tags:#x} page_size={pagesize} header_version={hver} "
          f"os_version={osver} dtbo={dtbo_size}/{dtbo_off} header_size={hsize}")
    check("magic == ANDROID!", magic == b"ANDROID!", repr(magic))
    check("page_size == 2048", pagesize == 2048, str(pagesize))
    check("header_version == 1", hver == 1, str(hver))
    check("header_size == 1648", hsize == 1648, str(hsize))
    check("kernel_addr == 0x10008000", kaddr == 0x10008000, hex(kaddr))
    check("ramdisk_addr == 0x11000000", raddr == 0x11000000, hex(raddr))
    check("tags_addr == 0x10000100", tags == 0x10000100, hex(tags))
    check("second/recovery_dtbo/os_version == 0",
          ssize == 0 and saddr == 0 and dtbo_size == 0 and dtbo_off == 0 and osver == 0,
          f"{ssize}/{saddr:#x} {dtbo_size}/{dtbo_off} {osver}")
    check("kernel_size == 1513087 (gzip 1125037 + DTB 388050)", ksize == KERNEL_EXPECTED, str(ksize))
    check("ramdisk_size == 5", rsize == 5, str(rsize))
    if pagesize == 0 or pagesize > (1 << 20):
        check("page_size sane for layout math", False, str(pagesize))
        return

    def pages(n):
        return (n + pagesize - 1) // pagesize if n else 0

    koff, roff = pagesize, pagesize + pages(ksize) * pagesize
    check("file size == header+kernel+ramdisk padded pages",
          len(data) == roff + pages(rsize) * pagesize,
          f"{len(data)} vs {roff + pages(rsize) * pagesize}")
    kernel = data[koff:koff + ksize]
    check("kernel payload starts gzip 1f8b, mtime 0",
          kernel[:2] == b"\x1f\x8b" and kernel[4:8] == b"\x00\x00\x00\x00", kernel[:8].hex())
    d = zlib.decompressobj(31)
    try:
        plain = d.decompress(kernel) + d.flush()
        consumed = len(kernel) - len(d.unused_data)
        ok = d.eof
    except zlib.error as e:
        plain, consumed, ok = b"", 0, False
        check("gzip decompresses to EOF", False, str(e))
    else:
        check("gzip decompresses to EOF", ok)
    trailing = kernel[consumed:]
    print(f"gzip consumed={consumed} decompressed={len(plain)} trailing={len(trailing)}")
    check("gzip consumed == 1125037", consumed == GZIP_EXPECTED, str(consumed))
    check("DTB magic d00dfeed after gzip, trailing == 388050",
          trailing[:4] == bytes.fromhex("d00dfeed") and len(trailing) == DTB_EXPECTED,
          f"{trailing[:4].hex()}/{len(trailing)}")
    check("decompressed == BootShim+FD (464+3145728)",
          len(plain) == BOOTSHIM_LEN + FD_SIZE, f"{len(plain)} vs {BOOTSHIM_LEN + FD_SIZE}")
    fd_in = plain[BOOTSHIM_LEN:]
    fd_sha = sha256_bytes(fd_in)
    print(f"embedded FD: size={len(fd_in)} sha256={fd_sha}")
    print(f"recorded FD sha256={FD_RECORDED_SHA}")
    check("embedded FD size == 3145728", len(fd_in) == FD_SIZE, str(len(fd_in)))
    check("embedded FD sha256 == recorded windows2.fd sha", fd_sha == FD_RECORDED_SHA, fd_sha)
    if FD_LIVE.is_file():
        fd_live = FD_LIVE.read_bytes()
        print(f"live windows2.fd: size={len(fd_live)} sha256={sha256_bytes(fd_live)}")
        check("live windows2.fd sha256 == recorded", sha256_bytes(fd_live) == FD_RECORDED_SHA,
              sha256_bytes(fd_live))
        check("live windows2.fd size == 3145728", len(fd_live) == FD_SIZE, str(len(fd_live)))
        check("embedded FD byte-equal to live windows2.fd", fd_in == fd_live,
              f"embedded={fd_sha} live={sha256_bytes(fd_live)}")
    else:
        print("windows2.fd live file ABSENT; embedded-sha vs recorded fallback")
    heap_tok = fd_in.count(b"DXE Heap\x00")
    heap_upper = fd_in.count(b"DXE Heap Upper")
    heap_plain = fd_in.count(b"DXE Heap")
    print(f"heap counts: DXE Heap\\0={heap_tok} DXE Heap Upper={heap_upper} plain DXE Heap={heap_plain}")
    check("DXE Heap\\0 count in embedded FD == 2", heap_tok == 2, str(heap_tok))
    check("DXE Heap Upper count in embedded FD == 0", heap_upper == 0, str(heap_upper))
    check("plain DXE Heap substring == 3 (2 tokens + quoted Failed string)",
          heap_plain == 3, str(heap_plain))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip header byte in tmp/phase-flashready2/ copy; must FAIL rc1")
    args = ap.parse_args()

    which = shutil.which("heimdall")
    print(f"heimdall path (which)={which!r} recorded={HEIMDALL_PATH!r}")
    check("heimdall binary path == recorded /usr/bin/heimdall", which == HEIMDALL_PATH, repr(which))
    try:
        r = subprocess.run(["heimdall", "version"], capture_output=True, text=True, timeout=30)
    except FileNotFoundError:
        print("FAIL heimdall version :: binary missing (FileNotFoundError: heimdall)")
        print(f"RESULT FAIL: {CHECKS + 1} checks, heimdall binary missing")
        return 2
    except subprocess.TimeoutExpired as e:
        print(f"FAIL heimdall version :: timeout {e}")
        return 1
    out = (r.stdout or "") + (r.stderr or "")
    print(f"heimdall version rc={r.returncode} output={out.strip()!r}")
    check("heimdall version rc == 0", r.returncode == 0, f"rc={r.returncode} out={out.strip()!r}")
    check("heimdall version output == v2.2.2", out.strip() == HEIMDALL_VER, repr(out.strip()))

    if not IMG.is_file():
        print(f"MISSING: {IMG}", file=sys.stderr)
        return 2
    prod_before = (IMG.stat().st_size, sha256_file(IMG))

    target = IMG
    if args.seed:
        scratch = (ROOT / "tmp" / "phase-flashready2").resolve()
        if ROOT.resolve() not in scratch.parents:
            print(f"BLOCKED: seed dir escapes project: {scratch}", file=sys.stderr)
            return 2
        seed_dir = scratch / "seed"
        seed_dir.mkdir(parents=True, exist_ok=True)
        blob = bytearray(IMG.read_bytes())
        blob[OFFSET_FLIP] ^= 0xFF
        target = seed_dir / "Mu-a71-boot-bisect-seed.img"
        target.write_bytes(bytes(blob))
        print(f"seed: flipped byte at offset {OFFSET_FLIP} in tmp copy -> {target} "
              f"sha256={sha256_file(target)} prefix={sha256_file(target)[:12]} "
              f"(expected prefix={EXPECT_SHA[:12]} production={prod_before[1]})")

    verify_img(target)

    if args.seed:
        prod_after = (IMG.stat().st_size, sha256_file(IMG))
        check("production artifact untouched by seed", prod_after == prod_before,
              f"before={prod_before} after={prod_after}")
        detected = any(FAILS)
        print(f"RESULT FAIL (seed, expected): detected={detected} failures={FAILS}")
        return 1
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
