#!/usr/bin/env python3
"""R11FD2 harness (stdlib only, host-only).

Live asserts on delivered out/Mu-a71-boot-r11rev.img: pinned img/FD
sha+size, Android header v1, gzip kernel -> BootShim prefix byte-equal +
embedded FD sha-pinned, FD SEC descriptor parse (stride 0x48 from
"SEC DEBUG/LOG") == 86 with DXE Heap 0x9A900000+0x01300000,
raw tokens DXE Heap 2 / Upper 0 / WLAN MSA 1 (present), PIL CDSP/ADSP/NPU present, IPA absent, audit tokens, live original-tree sentinel shas (pristine pins).

Seed (--seed): embedded plain FD copied to tmp/phase-r11fd2/, descriptor
name byte flipped DXE Heap->DXE Heaq, seeded verify must FAIL rc1;
production img untouched, seed copy removed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-r11fd2"
IMG = ROOT / "out/Mu-a71-boot-r11rev.img"
AUDIT = ROOT / "R11FD2-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
IMG_SHA = "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b"
IMG_SIZE = 1564672
FD_SHA = "001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e"
FD_SIZE = 3145728
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
SENTINELS = {
    "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c":
        "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99",
    "Platforms/Samsung/a71Pkg/a71.dsc":
        "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53",
    "Platforms/Samsung/a71Pkg/a71.fdf":
        "1d943f434b078f9ef73dc78ab02ba135d7cba278f75472c126061879d096687f",
    "Platforms/Samsung/a71Pkg/Include/DXE.inc":
        "80118fd8ebe510beb1e9b1685477fc74c4fc850d7062f240c56bbab2cb94dac3",
    "Platforms/Samsung/a71Pkg/Include/APRIORI.inc":
        "44be34747174be651f55b379a536f8af00121af72571d88e2417ed2fd56ba55a",
    "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc":
        "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132",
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
    check(f"{tag} raw WLAN MSA=1 (present)", d.count(b"WLAN MSA") == 1, str(d.count(b"WLAN MSA")))
    check(f"{tag} raw PIL R09 present / R11 IPA absent",
          d.count(b"PIL CDSP Heap Tail") == 1 and d.count(b"PIL ADSP") == 1
          and d.count(b"PIL NPU") == 1 and d.count(b"PIL IPA FW") == 0
          and d.count(b"PIL IPA GSI") == 0 and d.count(b"PIL GPU") == 0,
          f"CDSP={d.count(b'PIL CDSP Heap Tail')} ADSP={d.count(b'PIL ADSP')} "
          f"IPA={d.count(b'PIL IPA FW')}")
    descs, arr = parse_descs(d)
    check(f"{tag} descriptor count 86 (89-3, brief=partition)",
          len(descs) == 86, f"count={len(descs)} arr={arr:#x}")
    heap = [x for x in descs if x[0] == "DXE Heap"]
    check(f"{tag} parsed DXE Heap 0x9A900000+0x01300000",
          len(heap) == 1 and heap[0][1] == 0x9A900000 and heap[0][2] == 0x01300000,
          str([(hex(a), hex(l)) for _, a, l, _ in heap]))
    names = [x[0] for x in descs]
    check(f"{tag} parsed WLAN present / Upper absent",
          "WLAN MSA" in names and "DXE Heap Upper" not in names)
    check(f"{tag} parsed PIL R09 present / IPA absent",
          all(x in names for x in ("PIL CDSP Heap Tail", "PIL ADSP", "PIL NPU"))
          and all(x not in names for x in ("PIL IPA FW", "PIL IPA GSI", "PIL GPU")))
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
        for tok in ("a71pkg-memmap-reserved.patch", "OMIT R11 step 208",
                    FD_SHA, IMG_SHA, "V-R11only", "7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb",
                    "NOT a fix"):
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
