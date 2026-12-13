#!/usr/bin/env python3
"""UFS lane9 harness: stock boot.img v2 cmdline tokens (host only, stdlib+lz4).

Source ONLY: AP zip -> stream .tar.md5 -> boot.img.lz4 member only ->
scratch tmp/phase-ufs-bootcmd2/, lz4 -d streamed, first 64KB of
decompressed boot.img only (lz4 -dc | head -c 65536 equivalent).
Parse Android boot header v2 (packed, header_size=1660):
  magic@0, page_size@36, header_version@40, name@48..64,
  cmdline[512]@64..576, id[8]@576..608, extra_cmdline[1024]@608..1632,
  recovery_dtbo_size@1632, recovery_dtbo_offset@1636,
  header_size@1644, dtb_size@1648, dtb_addr@1652.
Assert exact cmdline tokens. --seed: mutate usbcontroller digit in
scratch copy -> FAIL rc1. No device/flash/build/QEMU.
"""
import pathlib, struct, subprocess, sys, tarfile, time, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-ufs-bootcmd2"
AP_ZIP = pathlib.Path("/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip")
HEAD_N = 65536
TOKENS = [
    "androidboot.hardware=qcom",
    "androidboot.usbcontroller=a600000.dwc3",
    "video=vfb:640x400,bpp=32,memsize=3072000",
    "swiotlb=1",
    "nokaslr",
]
fails = []

def chk(cond, label):
    print(("PASS " if cond else "FAIL ") + label, flush=True)
    if not cond:
        fails.append(label)

def ensure_head():
    head = SCRATCH / "boot-head64k.bin"
    if head.exists() and head.stat().st_size == HEAD_N:
        return head
    SCRATCH.mkdir(parents=True, exist_ok=True)
    lz4p = SCRATCH / "boot.img.lz4"
    if not lz4p.exists():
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
    # Stream decompress, keep only first 64KB (pipe closed at 64KB).
    p = subprocess.Popen(["lz4", "-d", "-c", str(lz4p)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    try:
        with open(head, "wb") as o:
            while o.tell() < HEAD_N:
                d = p.stdout.read(min(1 << 16, HEAD_N - o.tell()))
                if not d:
                    break
                o.write(d)
    finally:
        try:
            p.stdout.close()
        except Exception:
            pass
        try:
            p.terminate(); p.wait(timeout=2)
        except Exception:
            p.kill()
    lz4p.unlink(missing_ok=True)
    return head

def field_text(b, lo, hi, label):
    raw = b[lo:hi]
    nul = raw.find(b"\x00")
    chk(nul >= 0, f"{label} null-terminated @{lo}..{hi}")
    chk(all(c == 0 for c in raw[nul + 1:]), f"{label} zero-padded after NUL")
    try:
        text = raw[:nul].decode("ascii")
        chk(True, f"{label} ASCII")
    except UnicodeDecodeError:
        chk(False, f"{label} ASCII")
        text = ""
    return text

def validate(b, label):
    magic, = struct.unpack_from("<8s", b, 0)
    page, hver = struct.unpack_from("<II", b, 36)
    hsize, = struct.unpack_from("<I", b, 1644)
    print(f"{label} magic={magic!r} page_size={page} header_version={hver} header_size@1644={hsize}", flush=True)
    chk(magic == b"ANDROID!", f"{label} magic ANDROID!")
    chk(page == 4096 and hver == 2, f"{label} page4096/v2 got page={page} v={hver}")
    chk(hsize == 1660, f"{label} header_size=1660 got={hsize}")
    cmd = field_text(b, 64, 576, f"{label} cmdline[512]")
    extra = field_text(b, 608, 1632, f"{label} extra_cmdline[1024]")
    print(f"{label} cmdline={cmd!r}", flush=True)
    print(f"{label} extra_cmdline={extra!r}", flush=True)
    joined = (cmd + " " + extra).strip()
    toks = joined.split()
    for t in TOKENS:
        chk(t in toks, f"{label} token {t}")
    return toks

def main():
    t0 = time.time()
    head = ensure_head()
    b = head.read_bytes()
    chk(len(b) == HEAD_N, f"head64k len={len(b)} exp={HEAD_N}")
    if "--seed" in sys.argv:
        validate(b, "stock")
        mut = bytearray(b)
        needle = b"androidboot.usbcontroller=a600000.dwc3"
        i = mut.find(needle)
        chk(i >= 0, "seed needle found")
        # Mutate first digit of a600000 -> a700000
        j = i + len(b"androidboot.usbcontroller=a")
        print(f"seed mutate @{j} {chr(mut[j])}->7 needle={needle!r}", flush=True)
        mut[j] = ord("7")
        before = len(fails)
        validate(bytes(mut), "stock-mutated")
        seeded = len(fails) > before
        print("SEED FAIL" if seeded else "SEED UNEXPECTED PASS")
        print(f"elapsed={time.time()-t0:.3f}s")
        return 1 if seeded else 0
    validate(b, "stock")
    el = time.time() - t0
    print(f"elapsed={el:.3f}s")
    chk(el <= 2.0, f"baseline <=2s elapsed={el:.3f}s")
    print("RESULT " + ("PASS" if not fails else f"FAIL n={len(fails)}"))
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
