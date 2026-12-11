#!/usr/bin/env python3
"""SECLOGFD harness (stdlib only, host-only).

Mode SUCCESS-EMBEDDED (this lane built + packed OK, img present):
  parse-verify out/Mu-a71-boot-seclog.img (header v1, BOOT12 pack method):
  img sha/size pins, gzip->BootShim+FD, embedded FD sha pin and (while the
  standalone scratch FD exists) byte-equal to it, DTB/ramdisk live-equal,
  heap raw 2/0 in embedded FD. SecLog effect asserts live on the
  decompressed inner FV: FrameBuffer glyph seq 0/0, inner
  'Display_Reserved' 0, inner 'Display Reserved' 2 (canon FD11: 1/43,
  43, 87). Literal 'SecLogSerialPortLib'/'FrameBufferSerialPortLib'
  path strings are 0 raw + 0 inner in BOTH seclog and canon FDs
  (recorded honestly, asserted as recorded counts); the operative
  SecLog token assert is on the kept build log: 'PATCH seclog-restore
  applied', SecLogSerialPortLib.inf built, FrameBufferSerialPortLib
  absent, '- Done -'. Also: seclog patch added-token + live a71.dsc
  pristine sha (sentinel unchanged).

Mode FAILURE-AUDIT (fallback if img absent): audit-token asserts on
SECLOGFD-AUDIT.md (NEGATIVE verdict + seclog-restore/build rc tokens).

Seed (--seed): SUCCESS mode flips one byte at offset 7048 in a tmp copy
of the img (gzip/embedded-FD region) -> embedded/gzip asserts must FAIL;
also flips SecLogSerialPortLib->SecLogSerialPortLiX in a tmp build-log
string -> token assert must FAIL. FAILURE mode flips NEGATIVE in a tmp
audit string -> audit-token assert must FAIL. Production img/audit/log
untouched; seed copy self-cleans (tmp/phase-seclogfd/seed removed).

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing input).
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
IMG = ROOT / "out/Mu-a71-boot-seclog.img"
AUDIT = ROOT / "SECLOGFD-AUDIT.md"
BUILDLOG = ROOT / "logs/phase-seclogfd-build.log"
SCRATCH_FD = ROOT / "tmp/phase-seclogfd/SILICIUM_UEFI-seclog.fd"
MU = Path("/home/signalss/a71/uefi")
HDR = struct.Struct("<8sIIIIIIIIII16s512s32s1024sIQI")  # v1, 1648 B
IMG_SHA = "75bfa64ccfa38ca780d7d000f40a3a114162e1b4cef5cac44bc36ddb5dd979e3"
IMG_SIZE = 1542144
FD_SHA = "79db00735d6b34d4ea35e752cf710f84db3410450dafec3e0a48c00d495818ed"
FD_LEN = 3145728
BOOTSHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
BOOTSHIM_LEN = 464
GZIP_EXPECTED = 1149472
DTB_EXPECTED = 388050
SEED_OFF = 2048 + 5000
LIVE_DSC_SHA = "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"
TOKEN = "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf"
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792").bytes_le
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF").bytes_le
GLYPH_SEQ = struct.pack("<Q", 0x0842108000020084) + struct.pack("<Q", 0x0005294000000000)
FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha_b(b):
    return hashlib.sha256(b).hexdigest()


def sha_f(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def read_or_none(p):
    return p.read_bytes() if p and p.is_file() else None


def inner_blob(fd):
    i = fd.find(FV_IMAGE_GUID)
    if i < 0:
        raise ValueError("FV_IMAGE GUID not found")
    j = fd.find(LZMA_GUID, i)
    if j < 0:
        raise ValueError("LZMA GUID not found")
    sec = j - 4
    ssize = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, j + 16)
    return lzma.decompress(fd[sec + doff:sec + ssize], format=lzma.FORMAT_ALONE)


def buildlog_token_ok(text):
    return ("PATCH seclog-restore applied" in text
            and "SecLogSerialPortLib.inf" in text
            and "FrameBufferSerialPortLib" not in text
            and "- Done -" in text)


def audit_ok(text):
    return "NEGATIVE" in text and "seclog-restore" in text


def verify_success(img_path):
    print(f"MODE=SUCCESS-EMBEDDED img={img_path}")
    data = img_path.read_bytes()
    print(f"img size={len(data)} sha256={sha_b(data)}")
    check("img sha256 == expected", sha_b(data) == IMG_SHA, sha_b(data))
    check("img size == expected", len(data) == IMG_SIZE, str(len(data)))
    shim_live = read_or_none(MU / "BootShim/BootShim.bin")
    dtb_live = read_or_none(MU / "Resources/DTBs/a71.dtb")
    ram_live = read_or_none(MU / "Resources/ramdisk")
    if len(data) < HDR.size:
        check("header fits", False, str(len(data)))
        return
    (magic, ksize, kaddr, rsize, raddr, ssize, saddr, tags, pagesize,
     hver, osver, _name, _cmd, _id, _extra, dtbo_size, dtbo_off, hsize) = HDR.unpack_from(data)
    check("magic == ANDROID!", magic == b"ANDROID!", repr(magic))
    check("header_version == 1", hver == 1, str(hver))
    check("header_size == 1648", hsize == 1648, str(hsize))
    check("page_size == 2048", pagesize == 2048, str(pagesize))
    check("kernel_addr == 0x10008000", kaddr == 0x10008000, hex(kaddr))
    check("ramdisk_addr == 0x11000000", raddr == 0x11000000, hex(raddr))
    check("tags_addr == 0x10000100", tags == 0x10000100, hex(tags))
    check("second/dtbo/osver == 0", ssize == 0 and saddr == 0 and dtbo_size == 0 and dtbo_off == 0 and osver == 0)
    check("name/cmdline/extra_cmdline all zero",
          _name == b"\x00" * 16 and _cmd == b"\x00" * 512 and _extra == b"\x00" * 1024)
    check("ramdisk_size == 5", rsize == 5, str(rsize))
    if not pagesize or pagesize > (1 << 20):
        check("page_size sane", False, str(pagesize))
        return

    def pages(n):
        return (n + pagesize - 1) // pagesize if n else 0
    koff = pagesize
    roff = koff + pages(ksize) * pagesize
    check("file size == padded header+kernel+ramdisk", len(data) == roff + pages(rsize) * pagesize,
          f"{len(data)} vs {roff + pages(rsize) * pagesize}")
    kernel = data[koff:koff + ksize]
    ram = data[roff:roff + rsize]
    if ram_live is not None:
        check("ramdisk == live source", ram == ram_live)
    else:
        check("ramdisk == b'dummy' (no live source)", ram == b"dummy", repr(ram))
    check("kernel gzip magic", kernel[:2] == b"\x1f\x8b", kernel[:4].hex())
    check("gzip mtime == 0", kernel[4:8] == b"\x00\x00\x00\x00", kernel[4:8].hex())
    d = zlib.decompressobj(31)
    try:
        plain = d.decompress(kernel) + d.flush()
        gz_consumed = len(kernel) - len(d.unused_data)
        gz_ok = d.eof
    except zlib.error as e:
        plain, gz_consumed, gz_ok = b"", 0, False
        check("gzip decompresses to EOF", False, str(e))
    else:
        check("gzip decompresses to EOF", gz_ok)
    trailing = kernel[gz_consumed:]
    print(f"gzip consumed={gz_consumed} plain={len(plain)} trailing={len(trailing)}")
    check("gzip consumed == expected", gz_consumed == GZIP_EXPECTED, str(gz_consumed))
    check("DTB magic after gzip", trailing[:4] == bytes.fromhex("d00dfeed"), trailing[:4].hex())
    check("DTB size == 388050", len(trailing) == DTB_EXPECTED, str(len(trailing)))
    check("kernel_size == gzip+DTB", ksize == GZIP_EXPECTED + DTB_EXPECTED, str(ksize))
    if dtb_live is not None:
        check("trailing == live a71.dtb", trailing == dtb_live)
    check("plain == BootShim+FD size", len(plain) == BOOTSHIM_LEN + FD_LEN, str(len(plain)))
    shim_prefix = plain[:BOOTSHIM_LEN]
    check("BootShim prefix sha == expected", sha_b(shim_prefix) == BOOTSHIM_SHA, sha_b(shim_prefix))
    if shim_live is not None:
        check("BootShim prefix == live BootShim.bin", shim_prefix == shim_live)
    fd_in = plain[BOOTSHIM_LEN:]
    print(f"embedded FD size={len(fd_in)} sha256={sha_b(fd_in)}")
    check("embedded FD sha == expected", sha_b(fd_in) == FD_SHA, sha_b(fd_in))
    check("embedded FD size == 3145728", len(fd_in) == FD_LEN, str(len(fd_in)))
    if SCRATCH_FD.is_file():
        check("embedded FD byte-equal standalone scratch FD", fd_in == SCRATCH_FD.read_bytes())
    else:
        print("note: standalone scratch FD absent (post-cleanup by design); embedded-sha assert above stays live")
    # Heap (raw embedded FD)
    check("raw DXE Heap\\0 count == 2", fd_in.count(b"DXE Heap\x00") == 2,
          str(fd_in.count(b"DXE Heap\x00")))
    check("raw DXE Heap Upper count == 0", fd_in.count(b"DXE Heap Upper") == 0,
          str(fd_in.count(b"DXE Heap Upper")))
    # SecLog effect: literal path strings recorded honestly (0/0 both FDs),
    # FrameBuffer machinery absent in inner FV.
    check("SecLogSerialPortLib literal raw==0 (recorded)", fd_in.count(b"SecLogSerialPortLib") == 0,
          str(fd_in.count(b"SecLogSerialPortLib")))
    check("FrameBufferSerialPortLib literal raw==0 (recorded)", fd_in.count(b"FrameBufferSerialPortLib") == 0,
          str(fd_in.count(b"FrameBufferSerialPortLib")))
    try:
        blob = inner_blob(fd_in)
    except Exception as e:  # noqa: BLE001
        check("inner FV decompresses", False, str(e))
        blob = b""
    if blob:
        print(f"inner size={len(blob)}")
        check("inner SecLogSerialPortLib literal == 0 (recorded)", blob.count(b"SecLogSerialPortLib") == 0,
              str(blob.count(b"SecLogSerialPortLib")))
        check("inner FrameBufferSerialPortLib literal == 0 (recorded)", blob.count(b"FrameBufferSerialPortLib") == 0,
              str(blob.count(b"FrameBufferSerialPortLib")))
        check("inner FrameBuffer glyph seq == 0", blob.count(GLYPH_SEQ) == 0, str(blob.count(GLYPH_SEQ)))
        check("raw FrameBuffer glyph seq == 0", fd_in.count(GLYPH_SEQ) == 0, str(fd_in.count(GLYPH_SEQ)))
        check("inner Display_Reserved == 0", blob.count(b"Display_Reserved") == 0,
              str(blob.count(b"Display_Reserved")))
        check("inner Display Reserved == 2", blob.count(b"Display Reserved") == 2,
              str(blob.count(b"Display Reserved")))
        check("inner LOGM == 0 (recorded; magic is immediate, split encoding)",
              blob.count(b"LOGM") == 0, str(blob.count(b"LOGM")))
    # Build-log SecLog token (operative linkage evidence)
    if BUILDLOG.is_file():
        text = BUILDLOG.read_text(errors="ignore")
        check("buildlog seclog token ok (restore applied, SecLog built, FB absent, Done)",
              buildlog_token_ok(text))
        print(f"buildlog SecLogSerialPortLib occurrences={text.count('SecLogSerialPortLib')} "
              f"FrameBufferSerialPortLib occurrences={text.count('FrameBufferSerialPortLib')}")
    else:
        check("buildlog present", False, str(BUILDLOG))
    # Patch + live sentinel tokens
    patch = ROOT / "patches/a71pkg-seclog-restore.patch"
    check("seclog patch present + added token",
          patch.is_file() and ("+  " + TOKEN) in patch.read_text(errors="ignore"))
    live_dsc = MU / "Platforms/Samsung/a71Pkg/a71.dsc"
    if live_dsc.is_file():
        check("live a71.dsc pristine sha unchanged (sentinel)", sha_f(live_dsc) == LIVE_DSC_SHA, sha_f(live_dsc))
    else:
        print("note: live a71.dsc absent; sentinel check skipped")


def verify_failure():
    print("MODE=FAILURE-AUDIT (img absent)")
    check("img absent in failure mode", not IMG.is_file(), str(IMG))
    if AUDIT.is_file():
        check("audit tokens NEGATIVE + seclog-restore", audit_ok(AUDIT.read_text(errors="ignore")))
    else:
        check("audit present", False, str(AUDIT))


def cleanup_seed(seed_dir):
    try:
        for p in seed_dir.glob("*"):
            if p.is_file():
                p.unlink()
        seed_dir.rmdir()
        (ROOT / "tmp/phase-seclogfd").rmdir()  # only if empty (post-cleanup seed)
    except OSError:
        pass


def seed():
    seed_dir = ROOT / "tmp/phase-seclogfd/seed"
    if IMG.is_file():
        print("MODE=SUCCESS-EMBEDDED seed")
        prod_before = (IMG.stat().st_size, sha_f(IMG))
        seed_dir.mkdir(parents=True, exist_ok=True)
        seed_img = seed_dir / "Mu-a71-boot-seclog-seed.img"
        blob = bytearray(IMG.read_bytes())
        blob[SEED_OFF] ^= 0xFF
        seed_img.write_bytes(bytes(blob))
        print(f"seed: flipped byte @{SEED_OFF} in tmp img copy -> {seed_img}")
        verify_success(seed_img)
        img_fails = list(FAILS)
        # Token-flip discrimination: mutated build-log string must fail token assert.
        if BUILDLOG.is_file():
            mutated = BUILDLOG.read_text(errors="ignore").replace(
                "SecLogSerialPortLib", "SecLogSerialPortLiX")
            tok_discrim = not buildlog_token_ok(mutated)
            print(f"seed token flip: buildlog_token_ok(mutated)={buildlog_token_ok(mutated)} "
                  f"(must be False) discrimination={tok_discrim}")
        else:
            tok_discrim = False
        prod_ok = (IMG.stat().st_size, sha_f(IMG)) == prod_before
        cleanup_seed(seed_dir)
        detected = bool(img_fails) and tok_discrim and prod_ok
        print(f"RESULT FAIL (seed, expected): img_fails={img_fails} token_discrim={tok_discrim} prod_untouched={prod_ok}")
        return 1 if detected else 2
    if AUDIT.is_file():
        print("MODE=FAILURE-AUDIT seed")
        text = AUDIT.read_text(errors="ignore").replace("NEGATIVE", "POSITIVE")
        discrim = not audit_ok(text)
        print(f"seed audit token flip: audit_ok(mutated)={audit_ok(text)} discrimination={discrim}")
        return 1 if discrim else 2
    print("BLOCKED: neither img nor audit present", file=sys.stderr)
    return 2


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seed", action="store_true",
                    help="flip assert token/byte in tmp copy; seeded verify must FAIL (exit 1)")
    args = ap.parse_args()
    if args.seed:
        return seed()
    if IMG.is_file():
        verify_success(IMG)
    elif AUDIT.is_file():
        verify_failure()
    else:
        print(f"MISSING: {IMG} and {AUDIT}", file=sys.stderr)
        return 2
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
