#!/usr/bin/env python3
"""MEMMAPFD harness (stdlib only, host-only).

Live asserts on delivered out/Mu-a71-boot-memmaprev.img: pinned img/FD
sha+size, Android header v1, gzip kernel -> BootShim prefix byte-equal +
embedded FD sha-pinned, FD SEC descriptor parse (stride 0x48 from
"SEC DEBUG/LOG") == 82 with pristine DXE Heap 0x97700000+0x4500000,
raw tokens DXE Heap 2 / Upper 0 / WLAN 0 / PIL* 0, audit mapping tokens,
live original-tree sentinel shas (pristine pins, tree untouched).

Seed (--seed): embedded plain FD copied to tmp/phase-memmapfd/, descriptor
name byte flipped DXE Heap->DXE Heaq (@0xc658), seeded verify must FAIL
rc1; production img untouched, seed copy removed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-memmapfd"
IMG = ROOT / "out/Mu-a71-boot-memmaprev.img"
AUDIT = ROOT / "MEMMAPFD-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
IMG_SHA = "731d8033f04e418cb1a4f73328b027abd5a79d0d06ec2c8b8823d28077fe01d4"
IMG_SIZE = 1564672
FD_SHA = "266fd7480b6fa9230ed2dc47a2c5edb9e2ca768d11c7acf3cb6e5d32af9f3702"
FD_SIZE = 3145728
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
SENTINELS = {
    "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c":
        "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    "Platforms/Samsung/a71Pkg/a71.dsc":
        "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
    "Platforms/Samsung/a71Pkg/Include/DXE.inc":
        "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3",
}
fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def parse_descs(d):
    i = d.find(b"SEC DEBUG/LOG\x00")
    if i < 0:
        return [], -1
    out, off = [], i
    while off + 72 <= len(d):
        name = d[off:off + 32].split(b"\x00")[0].decode(errors="replace")
        addr, ln = struct.unpack_from("<QQ", d, off + 32)
        if not name or ln == 0:
            break
        out.append((name, addr, ln, off))
        off += 72
    return out, i


def verify_fd(tag, d):
    start = len(fails)
    check(f"{tag} FD size", len(d) == FD_SIZE, str(len(d)))
    check(f"{tag} FD sha256 pinned", hashlib.sha256(d).hexdigest() == FD_SHA,
          hashlib.sha256(d).hexdigest()[:12])
    check(f"{tag} raw DXE Heap=2", d.count(b"DXE Heap\x00") == 2,
          str(d.count(b"DXE Heap\x00")))
    check(f"{tag} raw Upper=0", d.count(b"DXE Heap Upper") == 0)
    check(f"{tag} raw WLAN MSA=0 (R08 omitted)", d.count(b"WLAN MSA") == 0)
    check(f"{tag} raw PIL tokens=0 (R09/R11 omitted)",
          d.count(b"PIL CDSP Heap Tail") == 0 and d.count(b"PIL ADSP") == 0
          and d.count(b"PIL IPA") == 0)
    descs, arr = parse_descs(d)
    check(f"{tag} descriptor count 82", len(descs) == 82, f"count={len(descs)} arr={arr:#x}")
    heap = [x for x in descs if x[0] == "DXE Heap"]
    check(f"{tag} parsed pristine DXE Heap 0x97700000+0x4500000",
          len(heap) == 1 and heap[0][1] == 0x97700000 and heap[0][2] == 0x4500000,
          str([(hex(a), hex(l)) for _, a, l, _ in heap]))
    return len(fails) > start


def embedded_fd(img):
    ksize = struct.unpack_from("<I", img, 8)[0]
    kern = img[2048:2048 + ksize]
    d = zlib.decompressobj(31)
    plain = d.decompress(kern)
    return plain, kern, d


def normal():
    if not IMG.exists():
        block("img", f"missing {IMG}")
        return
    img = IMG.read_bytes()
    check("img sha256 pinned", hashlib.sha256(img).hexdigest() == IMG_SHA,
          hashlib.sha256(img).hexdigest()[:12])
    check("img size pinned", len(img) == IMG_SIZE, str(len(img)))
    check("header magic/version", img[:8] == b"ANDROID!"
          and struct.unpack_from("<I", img, 40)[0] == 1)
    plain, kern, dec = embedded_fd(img)
    check("gzip EOF + mtime 0", dec.eof and kern[4:8] == b"\x00\x00\x00\x00")
    shim = (LIVE / "BootShim/BootShim.bin").read_bytes()
    check("BootShim sha pinned", hashlib.sha256(shim).hexdigest() == SHIM_SHA)
    check("plain = shim464 + FD", len(plain) == len(shim) + FD_SIZE
          and plain[:len(shim)] == shim, f"plain={len(plain)}")
    verify_fd("live", plain[len(shim):])
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        for tok in ("a71pkg-memmap-msa.patch", "a71pkg-memmap-fwregions.patch",
                    "a71pkg-memmap-reserved.patch", "memmap-heap-fix.patch",
                    FD_SHA, IMG_SHA, "FULLREV", "NOT a fix"):
            check(f"audit token {tok[:40]}", tok in t)
    else:
        block("audit", f"missing {AUDIT}")
    for rel, sha in SENTINELS.items():
        p = LIVE / rel
        if p.exists():
            check(f"sentinel untouched {rel.split('/')[-1]}",
                  hashlib.sha256(p.read_bytes()).hexdigest() == sha)
        else:
            block(f"sentinel {rel}", "missing")


def seed():
    if not IMG.exists():
        block("seed img", "missing")
        print("RESULT BLOCKED")
        return 2
    prod_sha = hashlib.sha256(IMG.read_bytes()).hexdigest()
    plain, _, _ = embedded_fd(IMG.read_bytes())
    shim_len = len((LIVE / "BootShim/BootShim.bin").read_bytes())
    fd = bytearray(plain[shim_len:])
    descs, _ = parse_descs(bytes(fd))
    heap_off = [x[3] for x in descs if x[0] == "DXE Heap"][0]
    assert fd[heap_off:heap_off + 7] == b"DXE Hea", fd[heap_off:heap_off + 8]
    fd[heap_off + 7] = ord("q")  # DXE Heap -> DXE Heaq
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-plain.fd"
    seed_path.write_bytes(bytes(fd))
    try:
        seeded_fails = verify_fd("seeded", seed_path.read_bytes())
    finally:
        seed_path.unlink(missing_ok=True)
    prod_ok = hashlib.sha256(IMG.read_bytes()).hexdigest() == prod_sha
    check("seed production img untouched", prod_ok)
    check("seed tmp copy removed", not seed_path.exists())
    try:
        SCRATCH.rmdir()
    except OSError:
        pass
    if seeded_fails and prod_ok and not blocked:
        print("seeded verify FAILed as required (rc1 by design)")
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="flip descriptor name byte in tmp plain-FD copy; seeded verify must FAIL")
    args = ap.parse_args()
    if args.seed:
        return seed()
    normal()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") + (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
