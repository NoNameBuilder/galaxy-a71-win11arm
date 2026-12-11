#!/usr/bin/env python3
"""FD12BUILD harness (stdlib only, host-only) — PASS mode.

Live asserts on delivered out/Mu-a71-boot12-fd12.img: pinned img/FD
sha+size, Android header v1, gzip kernel -> BootShim prefix byte-equal +
embedded FD byte-equal to pinned FD sha, FD SEC descriptor parse
(stride 0x48=72B from "SEC DEBUG/LOG") == 89 with DXE Heap
0x9A917000+0x012E9000 exact-name count 1, raw Heap0 2 / Upper 0,
WLAN MSA 1, MODE-A feed header token in build log, STOP-v2 S1/S2/S3
absent, audit tokens, live original-tree sentinel shas == pristine
pins, canonical script/FD untouched.

Seed (--seed): embedded plain FD copied to tmp/phase-fd12build/,
descriptor name byte flipped DXE Heap->DXE Heaq, seeded verify must
FAIL rc1; production img untouched, seed copy removed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-fd12build"
IMG = ROOT / "out/Mu-a71-boot12-fd12.img"
AUDIT = ROOT / "FD12BUILD-AUDIT.md"
LIVE = Path("/home/signalss/a71/uefi")
IMG_SHA = "5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15"
IMG_SIZE = 1564672
FD_SHA = "853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7"
FD_SIZE = 3145728
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
CANON_FD_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
SCRIPT_SHA = "f047066be7d8113c25c04798a2629fb6702e2bdf7ddd30a460d81b17cbc5695e"
DESC_COUNT = 89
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
STOP_TOKENS = (
    "File Type 'PE32' of File ScmDxe.efi in Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf is not same with file type 'DXE_DEPEX' from Rule in FDF",
    "Trying to apply common rule RULE.COMMON.DXE_DRIVER.BINARY for INF Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf",
    "Packing binaries from inf file : Binaries/a71/QcomPkg/Drivers/TzDxe/ScmDxeLA.inf",
)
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
    check(f"{tag} FD size 3145728", len(d) == FD_SIZE, str(len(d)))
    check(f"{tag} FD sha256 pinned", hashlib.sha256(d).hexdigest() == FD_SHA,
          hashlib.sha256(d).hexdigest()[:12])
    check(f"{tag} raw DXE Heap0=2", d.count(b"DXE Heap\x00") == 2,
          str(d.count(b"DXE Heap\x00")))
    check(f"{tag} raw Upper=0", d.count(b"DXE Heap Upper") == 0,
          str(d.count(b"DXE Heap Upper")))
    check(f"{tag} raw WLAN MSA=1", d.count(b"WLAN MSA") == 1,
          str(d.count(b"WLAN MSA")))
    descs, arr = parse_descs(d)
    check(f"{tag} descriptor count 89", len(descs) == DESC_COUNT,
          f"count={len(descs)} arr={arr:#x}")
    heap = [x for x in descs if x[0] == "DXE Heap"]
    check(f"{tag} parsed DXE Heap exact-name count==1 0x9A917000+0x012E9000",
          len(heap) == 1 and heap[0][1] == 0x9A917000 and heap[0][2] == 0x012E9000,
          str([(hex(a), hex(l)) for _, a, l, _ in heap]))
    upper = [x for x in descs if x[0] == "DXE Heap Upper"]
    check(f"{tag} parsed Upper absent (canonical fwregions form)", len(upper) == 0,
          str(len(upper)))
    names = [x[0] for x in descs]
    check(f"{tag} parsed WLAN/CDSP/ADSP/NPU present (canonical)",
          all(x in names for x in ("WLAN MSA", "PIL CDSP Heap Tail", "PIL ADSP", "PIL NPU")))
    check(f"{tag} parsed IPA present",
          all(x in names for x in ("PIL IPA FW", "PIL IPA GSI", "PIL GPU")))
    return len(fails) > start


def embedded_fd(img):
    ksize = struct.unpack_from("<I", img, 8)[0]
    kern = img[2048:2048 + ksize]
    d = zlib.decompressobj(31)
    plain = d.decompress(kern)
    return plain, kern, d


def logtext(name):
    p = ROOT / "logs" / name
    if p.exists():
        return p.read_text(errors="ignore")
    block(f"log {name}", "missing")
    return ""


def normal():
    if not IMG.exists():
        block("img", f"missing {IMG}")
        return
    img = IMG.read_bytes()
    check("img sha256 pinned", hashlib.sha256(img).hexdigest() == IMG_SHA,
          hashlib.sha256(img).hexdigest()[:12])
    check("img size pinned", len(img) == IMG_SIZE, str(len(img)))
    check("img oversize flag vs boot10 token 1533952", len(img) > 1533952,
          f"{len(img)}>1533952 OVERSIZE")
    check("header magic/version", img[:8] == b"ANDROID!"
          and struct.unpack_from("<I", img, 40)[0] == 1)
    plain, kern, dec = embedded_fd(img)
    check("gzip EOF + mtime 0", dec.eof and kern[4:8] == b"\x00\x00\x00\x00")
    shim = (LIVE / "BootShim/BootShim.bin").read_bytes()
    check("BootShim sha pinned", hashlib.sha256(shim).hexdigest() == SHIM_SHA)
    check("plain = shim464 + FD", len(plain) == len(shim) + FD_SIZE
          and plain[:len(shim)] == shim, f"plain={len(plain)}")
    emb = plain[len(shim):]
    check("embedded FD byte-equal pinned sha", hashlib.sha256(emb).hexdigest() == FD_SHA)
    verify_fd("live", emb)
    gate = logtext("phase-fd12build-gate.log")
    check("gate B1/B2/B3/B4/B5 tokens",
          "7441920000" in gate and "cfb93724a06ff86ff5ba971413368a7809ee42a5" in gate
          and "2055ecdee465e3e4" in gate and SCRIPT_SHA in gate
          and "10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d" in gate
          and "size335784=True" in gate)
    check("gate GenFds tokens",
          "Trying to apply common rule" in gate and "is not same with file type" in gate)
    bld = logtext("phase-fd12build-build.log")
    check("build rc0 + Done", "BUILD_RC=0" in bld and "- Done -" in bld)
    check("build MODE-A EDK_TOOLS_PATH config feed",
          "EDK_TOOLS_PATH   = /home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/BaseTools" in bld)
    check("build full stack applied incl 207/heap-fix/heap2",
          all(x in bld for x in (
              "PATCH memmap-msa applied", "PATCH memmap-fwregions applied",
              "PATCH memmap-reserved applied", "PATCH memmap-reserved2 applied",
              "PATCH memmap-heap-fix applied", "PATCH memmap-heap2-fix applied",
              "PATCH xhci-input applied", "PATCH dwc3-host applied")))
    for i, tok in enumerate(STOP_TOKENS, 1):
        check(f"STOP-v2 S{i} absent in build log", tok not in bld)
    sd = logtext("phase-fd12build-scriptdiff.log")
    check("scriptdiff no omission + cap + bash_n",
          "bash_n PASS" in sd and "FD12BUILD cap" in sd
          and "apply_patch memmap-fwregions" not in sd.split("+++")[0]
          and "SILICIUM_UEFI-fd12.fd" in sd)
    ver = logtext("phase-fd12build-verify.log")
    check("verify log count89 + VERIFY_PASS + fwregions form",
          "descriptor_count=89" in ver and "source_count=89" in ver
          and "VERIFY_PASS=True" in ver and "Upper_present=False" in ver)
    pk = logtext("phase-fd12build-pack.log")
    check("pack log embedded byte-equal", "byte_equal_to_built=True" in pk
          and "oversize_flag=True" in pk and "PACK_RC=0" in pk)
    sa = logtext("phase-fd12build-sentinel-after.log")
    check("sentinel-after pins + canonical untouched",
          "3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99" in sa
          and CANON_FD_SHA in sa and SCRIPT_SHA in sa
          and "source_count=89" in sa)
    if AUDIT.exists():
        t = AUDIT.read_text(errors="ignore")
        for tok in (FD_SHA, IMG_SHA, "MODE-A", "descriptor count 89",
                    "0x9A917000", "0x012E9000", "1533952",
                    "cfb93724a06ff86ff5ba971413368a7809ee42a5",
                    "SR1", "SR6", "STOP-v2"):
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
    cfd = ROOT / "out/SILICIUM_UEFI-windows11.fd"
    if cfd.exists():
        check("canonical FD sha pinned", hashlib.sha256(cfd.read_bytes()).hexdigest() == CANON_FD_SHA)
    else:
        block("canonical FD", "missing")
    check("canonical script sha pinned",
          hashlib.sha256((ROOT / "scripts/fd-build-windows11.sh").read_bytes()).hexdigest() == SCRIPT_SHA)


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
    fd[heap_off + 6] = ord("q")  # DXE Heap -> DXE Heaq (name byte flip)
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
