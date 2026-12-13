#!/usr/bin/env python3
"""BOOT lane2 harness: stock ARM64 kernel image header (host only, stdlib+lz4).

AP zip -> stream .tar.md5 -> boot.img.lz4 member only -> scratch, lz4 -d.
Parse Android boot header v2 (page 4096, kernel @4096, kernel_size pinned),
gzip-stream only first 64B of kernel, parse ARM64 header. Compare same
fields in Mu BootShim.bin first 64B, assert exact u64s for both.
--seed: flip text_offset byte +8 in scratch copy -> FAIL rc1.
No device/flash/build/QEMU. Magic actual is 'ARMd' 0x644d5241 (not MZ/0x...5a41).
"""
import gzip, io, os, pathlib, struct, subprocess, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-boot-kernelhdr"
AP_ZIP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
SHIM = pathlib.Path("/home/signalss/a71/uefi/BootShim/BootShim.bin")
KERNEL_SIZE = 16868040
PAGE = 4096

# exact expected: (text_offset, image_size, flags, reserved0, reserved1, reserved2)
STOCK = (0x00080000, 0x0384E000, 0x000000000000000A, 0, 0x00000000030013E0, 0)
SHIM_EXP = (0x9FC00000, 0x00300000, 0, 0, 0, 0)
MAGIC = 0x644D5241  # 'ARMd' LE u32 @+56
fails = []

def chk(cond, label):
    print(("PASS " if cond else "FAIL ") + label, flush=True)
    if not cond:
        fails.append(label)

def ensure_boot_img():
    boot = SCRATCH / "boot.img"
    if boot.exists():
        return boot
    SCRATCH.mkdir(parents=True, exist_ok=True)
    lz4p = SCRATCH / "boot.img.lz4"
    with zipfile.ZipFile(AP_ZIP) as zf:
        info = [i for i in zf.infolist() if i.filename.endswith(".tar.md5")][0]
        with zf.open(info) as f:
            tf = tarfile.open(fileobj=f, mode="r|")
            for m in tf:
                if m.name != "boot.img.lz4":
                    raise SystemExit(f"FAIL first tar member != boot.img.lz4: {m.name}")
                src = tf.extractfile(m)
                with open(lz4p, "wb") as o:
                    while d := src.read(1 << 20):
                        o.write(d)
                break
    subprocess.run(["lz4", "-d", "-f", str(lz4p), str(boot)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return boot

class Limited:
    """Fileobj over boot.img kernel region; gzip reader pulls first block only."""
    def __init__(self, raw, limit):
        self.raw, self.left = raw, limit
    def read(self, n=-1):
        if self.left <= 0:
            return b""
        if n < 0 or n > self.left:
            n = self.left
        d = self.raw.read(n)
        self.left -= len(d)
        return d
    def readable(self):
        return True

def parse64(b, label):
    chk(len(b) == 64, f"{label} len64={len(b)}")
    code0, code1 = struct.unpack_from("<II", b, 0)
    to, isz, fl, r0, r1, r2 = struct.unpack_from("<6Q", b, 8)
    magic = struct.unpack_from("<I", b, 56)[0]
    print(f"{label} code0=0x{code0:08x} code1=0x{code1:08x} "
          f"text_offset@8=0x{to:016x} image_size@16=0x{isz:016x} flags@24=0x{fl:016x} "
          f"reserved@32=0x{r0:016x} reserved@40=0x{r1:016x} reserved@48=0x{r2:016x} "
          f"magic@56=0x{magic:08x}({b[56:60]!r}) hex64={b.hex()}", flush=True)
    return (to, isz, fl, r0, r1, r2), magic

def validate(b, label, exp):
    got, magic = parse64(b, label)
    chk(got == exp, f"{label} exact u64s got={[hex(x) for x in got]} exp={[hex(x) for x in exp]}")
    chk(magic == MAGIC, f"{label} magic@56=0x{magic:08x} exp=0x{MAGIC:08x}")
    return got

def main():
    t0 = time.time()
    boot = ensure_boot_img()
    with open(boot, "rb") as f:
        ah = f.read(PAGE)
        magic, ksize, kaddr, rsize, raddr, ssize, saddr, tags, page, hver = \
            struct.unpack_from("<8sIIIIIIIII", ah, 0)
        print(f"android magic={magic!r} kernel_size={ksize} kernel_addr=0x{kaddr:x} "
              f"page_size={page} header_version={hver}", flush=True)
        chk(magic == b"ANDROID!", "android magic ANDROID!")
        chk(ksize == KERNEL_SIZE, f"kernel_size={ksize} exp={KERNEL_SIZE}")
        chk(page == PAGE and hver == 2, f"page4096/v2 got page={page} v={hver}")
        f.seek(PAGE)
        stock64 = gzip.GzipFile(fileobj=Limited(f, ksize)).read(64)
    shim64 = SHIM.read_bytes()[:64]
    if "--seed" in sys.argv:
        validate(stock64, "stock", STOCK)
        validate(shim64, "BootShim", SHIM_EXP)
        mut = bytearray(stock64); mut[8] ^= 0xFF  # text_offset LSB byte
        mp = SCRATCH / "mutated-text_offset.bin"
        SCRATCH.mkdir(parents=True, exist_ok=True); mp.write_bytes(mut)
        print(f"seed mutated scratch copy {mp} byte@8 {stock64[8]:#04x}->{mut[8]:#04x}", flush=True)
        before = len(fails)
        validate(bytes(mut), "stock-mutated", STOCK)
        mp.unlink(missing_ok=True)
        print(f"seed scratch copy removed: {not mp.exists()}")
        seeded = len(fails) > before
        print("SEED FAIL" if seeded else "SEED UNEXPECTED PASS")
        print(f"elapsed={time.time()-t0:.3f}s")
        return 1 if seeded else 0
    validate(stock64, "stock", STOCK)
    validate(shim64, "BootShim", SHIM_EXP)
    el = time.time() - t0
    print(f"elapsed={el:.3f}s")
    chk(el <= 2.0, f"baseline <=2s elapsed={el:.3f}s")
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
