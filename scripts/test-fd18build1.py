#!/usr/bin/env python3
"""FD18BUILD1 harness (stdlib only) — FD17 fresh stack + D1-D5 after memmap-reserved2 + gpu-v2 DSDT.

Live: pinned img/FD sha+size, header v1, embedded FD byte-equal (pinned sha,
works post-cleanup), descriptor 89 + D3-unique names + parsed DXE Heap x1,
QTIMER len 0x100000, T01-T07 ABSENT raw+inner, audit/log tokens, patch pins.
Seed (--seed): FD-sha flipped audit copy in scratch must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, shutil, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "out/Mu-hakios-fd18.img"
AUDIT = ROOT / "FD18BUILD1-AUDIT.md"
IMG_SHA = "981321046441cc57396c9d7c8743e624c9aba139efef1b8a871b74a6b46e4a41"
IMG_SIZE = 1564672
FD_SHA = "e272a56637199fcdaab01320cd7f1da1f3d298661721479dcbcf9b95d83f97d4"
FD_SIZE = 3145728
KERNEL_SIZE = 1559353
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
HAKIOS_COMMIT = "85f10e23b8185adf854df78f63a721a0012b6240"
DSDT_SHA = "b1ba38cf1b79e382d66f05332980021aacc940928a0a8deda329f93cc82e19b7"
OLD_DSDT_SHA = "801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc"
DTB_SHA = "451e5946f841fab9ad8b65b16e328e03560c64001c4d5600bcac3d016a023c14"
DESC_COUNT = 89
TRACE = [b"T01 SEC heap-found", b"T02 SEC DxeCore-load start",
         b"T03 SEC DxeCore-load end", b"T04 DxeCore entry",
         b"T05 GCD init start", b"T06 GCD add-loop end",
         b"T07 pre-MemoryBaseAddress"]
PATCH6 = {
    "sec-heap-lookup-fix.patch": "daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df",
    "silicbug1-d2-framebuffer-zero.patch": "bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792",
    "silicbug1-d3-dram-unique.patch": "8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f",
    "silicbug1-d4-qtimer-skipdebug.patch": "1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828",
    "silicbug1-d5-sec-deadloop.patch": "dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055",
    "merged10-gpu0-crs-v2.patch": "44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc",
}
fails = []
blocked = False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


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


def inner_of(d):
    for i in range(len(d) - 13):
        if d[i] != 0x5D:
            continue
        usize = struct.unpack_from("<Q", d, i + 5)[0]
        if not (9000000 < usize < 9500000):
            continue
        try:
            dec = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE)
            out = dec.decompress(d[i:])
        except Exception:
            continue
        if dec.eof and len(out) == usize:
            return out, i
    return None, -1


def logtext(name):
    p = ROOT / "logs" / name
    if p.exists():
        return p.read_text(errors="ignore")
    block(f"log {name}", "missing")
    return ""


def audit_ok(text):
    toks = (FD_SHA, IMG_SHA, HAKIOS_COMMIT, "FD18-BUILT", "3145728", "1564672",
            "1559353", "0x9A917000", "0x012E9000", SHIM_SHA, DTB_SHA,
            DSDT_SHA, OLD_DSDT_SHA,
            "46e733132a52b16fb92f12802cfbe244814e6f2b",
            "0ae47b9ee63aacc8bca7122e3572eecc284e92d6",
            "84da366b2d797b4605c19d61ebd469309c0dec89",
            "7441920000", "extracted 42 drivers",
            "embedded_byte_equal_fd= True", "STOP_SCAN_CLEAN= True",
            "VERIFY18_PASS= True", "T01-T07 ALL ABSENT", "count 89",
            "fd17-board-acpi-packages.patch", "BUILD_RC=0", "WALL_S=42.5",
            "MAKEFLAGS=-j2 nice -n 10 ./unixnu build -j2 firmware",
            "SUMMARY pass=16 fail=0 warn=255", "SUMMARY pass=16 fail=0 warn=247",
            "!EFI_ERROR (Status)", "fallback1", "entries_after=18",
            "DRAM Above Kernel 2", "DRAM Above Payload 2", "0x00100000",
            "CpuDeadLoop ();", OLD_DSDT_SHA)
    return all(t in text for t in toks)


def normal():
    for name, tok in PATCH6.items():
        p = ROOT / "patches" / name
        check(f"patch pin {name}", p.exists() and sha_file(p) == tok,
              sha_file(p)[:12] if p.exists() else "missing")
    if not IMG.exists():
        block("img", f"missing {IMG}")
        return
    img = IMG.read_bytes()
    check("img sha256 pinned", sha(img) == IMG_SHA, sha(img)[:12])
    check("img size pinned 1564672", len(img) == IMG_SIZE, str(len(img)))
    check("header magic/version", img[:8] == b"ANDROID!"
          and struct.unpack_from("<I", img, 40)[0] == 1)
    ksize = struct.unpack_from("<I", img, 8)[0]
    check("kernel_size pinned 1559353", ksize == KERNEL_SIZE, str(ksize))
    kern = img[2048:2048 + ksize]
    dec = zlib.decompressobj(31)
    plain = dec.decompress(kern)
    check("gzip EOF + mtime 0 + DTB tail 388050", dec.eof
          and kern[4:8] == b"\x00\x00\x00\x00" and len(dec.unused_data) == 388050)
    shim, emb = plain[:464], plain[464:]
    check("BootShim sha pinned", sha(shim) == SHIM_SHA)
    check("embedded FD byte-equal pinned sha", sha(emb) == FD_SHA and len(emb) == FD_SIZE)
    check("raw Heap0=2 Upper=0 WLAN=1", emb.count(b"DXE Heap\x00") == 2
          and emb.count(b"DXE Heap Upper") == 0 and emb.count(b"WLAN MSA") == 1)
    descs, arr = parse_descs(emb)
    check("descriptor count 89", len(descs) == DESC_COUNT, f"count={len(descs)} arr={arr:#x}")
    heap = [x for x in descs if x[0] == "DXE Heap"]
    check("parsed DXE Heap 0x9A917000+0x012E9000 x1", len(heap) == 1
          and heap[0][1] == 0x9A917000 and heap[0][2] == 0x012E9000,
          str([(hex(a), hex(l)) for _, a, l, _ in heap]))
    check("parsed Upper absent", not any(x[0] == "DXE Heap Upper" for x in descs))
    names = [x[0] for x in descs]
    for nm in ("DRAM Above Kernel", "DRAM Above Kernel 2", "DRAM Above Kernel 3",
               "DRAM Above Kernel 4", "DRAM Above Kernel 5",
               "DRAM Above Payload", "DRAM Above Payload 2"):
        check(f"descriptor {nm!r} x1", names.count(nm) == 1, f"count={names.count(nm)}")
    qt = [x for x in descs if x[0] == "QTIMER"]
    check("QTIMER parsed len 0x100000", len(qt) == 1 and qt[0][2] == 0x100000,
          str([(hex(a), hex(l)) for _, a, l, _ in qt]))
    inn, ioff = inner_of(emb)
    check("inner FVMAIN LZMA decompress", inn is not None and len(inn) == 9232392, f"off={ioff:#x}")
    check("patched DSDT tables present in inner", inn is not None
          and b"DSDT" in inn and b"APIC" in inn and b"IORT" in inn, "byte proof in acpi log")
    for tok in TRACE:
        rc = emb.count(tok)
        ic = inn.count(tok) if inn else -1
        check(f"trace {tok.decode()} ABSENT raw=0 inner=0", rc == 0 and ic == 0, f"raw={rc} inner={ic}")
    gate = logtext("phase-fd18build1-gate.log")
    check("gate disk+G3 pins", "7441920000" in gate and "G3_PATCH_PINS_MATCH=True" in gate)
    clone = logtext("phase-fd18build1-clone.log")
    check("clone pins", HAKIOS_COMMIT in clone and "84da366b" in clone
          and "1dc35b3f" in clone and "6d85c36c" in clone)
    mp = logtext("phase-fd18build1-mapping.log")
    check("mapping desc 71->89 + el3 git-check",
          "el3 git_apply_check_rc=0" in mp and "desc_count_pristine=71" in mp
          and "desc_count_after=89" in mp)
    for name in ("windows-acpi", "mu-sister-sync", "fv-trim-fix", "moorea-fixed-acpi",
                 "memmap-msa", "memmap-fwregions", "memmap-reserved", "memmap-reserved2",
                 "D1", "D2", "D3", "D4", "D5",
                 "gic-timer-fix", "memmap-modem", "memmap-heap-fix", "memmap-heap2-fix",
                 "el3-cnt-enable", "xhci-input", "dwc3-host"):
        check(f"mapping {name} APPLIES", f"{name} APPLIES" in mp)
    mp2 = logtext("phase-fd18build1-mapping2.log")
    check("mapping2 G6 asserts", "G6_ASSERTS_ALL_OK=True" in mp2
          and "OK D3 DRAM Above Kernel 2" in mp2 and "OK D4 QTIMER 0x00100000" in mp2
          and "OK D5 CpuDeadLoop x5" in mp2)
    d2f = logtext("phase-fd18build1-d2fix.log")
    check("d2fix logged", "!EFI_ERROR (Status)" in d2f and "EFI_SUCCESS" in d2f)
    aml = logtext("phase-fd18build1-aml.log")
    check("aml moorea 7 + gpuv2 patch", "gpuv2 patch rc=0" in aml
          and "APIC.aml" in aml and "CSRT.aml after_delete_exists False" in aml)
    chk = logtext("phase-fd18build1-checker.log")
    check("checker patched actual 16/0/255 rc0", "SUMMARY pass=16 fail=0 warn=255" in chk
          and "checker_rc=0" in chk)
    base = logtext("phase-fd18build1-checker-baseline.log")
    check("checker baseline actual 16/0/247", "SUMMARY pass=16 fail=0 warn=247" in base)
    iasl = logtext("phase-fd18build1-iasl.log")
    check("iasl patched DSDT", "iasl_rc=0" in iasl and DSDT_SHA in iasl)
    dwc = logtext("phase-fd18build1-dwc3.log")
    check("dwc3 vendor match", "uefi_match=True" in dwc and "63cc92a0" in dwc)
    bld = logtext("phase-fd18build1-build.log")
    check("build rc0 wall FD sha", "BUILD_RC=0" in bld and "WALL_S=42.5" in bld and FD_SHA in bld)
    pk = logtext("phase-fd18build1-pack.log")
    check("pack rc0 shas", "pack-bootimg: OK" in pk and IMG_SHA in pk and FD_SHA in pk)
    ver = logtext("phase-fd18build1-verify.log")
    check("verify log", "descriptor_count 89" in ver
          and "embedded_byte_equal_fd= True" in ver and "VERIFY18_PASS= True" in ver
          and "T01-T07 ALL ABSENT (raw or inner)= True" in ver and DSDT_SHA in ver)
    ss = logtext("phase-fd18build1-stopscan.log")
    check("stopscan clean", "STOP_SCAN_CLEAN= True" in ss)
    ac = logtext("phase-fd18build1-acpi.log")
    check("acpi in inner", "patched_DSDT_in_inner True" in ac
          and "APIC.aml in_inner=True" in ac and "CSRT fixed_exists=False" in ac)
    fg = logtext("phase-fd18build1-flashgate.log")
    check("flashgate entry 18 dry", "entries_after=18" in fg and IMG_SHA in fg
          and "G12 dry fd18 rc=0 flash_calls=0 flipped rc=1" in fg)
    script = ROOT / "scripts/flash-a71-boot.sh"
    check("flash table entry 18 live", script.exists()
          and f'Mu-hakios-fd18.img)        EXPECTED="{IMG_SHA}" ;;' in script.read_text(errors="ignore"))
    if AUDIT.exists():
        check("audit tokens", audit_ok(AUDIT.read_text(errors="ignore")))
    else:
        block("audit", f"missing {AUDIT}")


def seed():
    scratch = ROOT / "tmp/phase-fd18build1/seed"
    scratch.mkdir(parents=True, exist_ok=True)
    try:
        if not AUDIT.exists():
            block("audit", "missing for seed")
            return
        flipped = ("0" if FD_SHA[0] != "0" else "1") + FD_SHA[1:]
        seed_audit = scratch / "FD18BUILD1-AUDIT-seed.md"
        seed_audit.write_text(AUDIT.read_text(errors="ignore").replace(FD_SHA, flipped))
        ok = audit_ok(seed_audit.read_text(errors="ignore"))
        check("seed flipped FD sha audit must FAIL", not ok,
              "audit_ok=False expected" if not ok else "audit_ok=True BUG")
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
        print("seed scratch removed:", not scratch.exists())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    if args.seed:
        seed()
        print("SEED_RESULT=FAIL_EXPECTED rc1")
        return 1
    normal()
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)} failed)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
