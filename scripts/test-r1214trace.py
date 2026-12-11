#!/usr/bin/env python3
"""R1214TRACE harness (stdlib only, host-only).

Binary asserts live against out/SILICIUM_UEFI-windows2.fd (FD2, R12/R14
absent), windows5.fd (FD5, R12 first present), windows9.fd (FD9, R14
first present) and windows10.fd (FD10), plus the FD2 embedded byte-equal
in out/Mu-a71-boot-bisect.img (gzip member at 0x800, BootShim 464 B prefix).
Parses the outer-SEC descriptor array (stride 0x48) from raw FD bytes.

Usage: python3 scripts/test-r1214trace.py [--seed]
Exit: 0 PASS, 1 FAIL.
--seed: copy windows10.fd to tmp/phase-r1214trace/seed-windows10.fd,
flip descriptor name byte 'Camera Mem'->'Camera Meq' at the parsed
descriptor offset, verify seeded copy -> FAIL rc1, production FD
untouched, seed copy removed.
"""
import hashlib
import pathlib
import struct
import sys
import zlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-r1214trace"
FD2 = ROOT / "out" / "SILICIUM_UEFI-windows2.fd"
FD5 = ROOT / "out" / "SILICIUM_UEFI-windows5.fd"
FD9 = ROOT / "out" / "SILICIUM_UEFI-windows9.fd"
FD10 = ROOT / "out" / "SILICIUM_UEFI-windows10.fd"
BISECT = ROOT / "out" / "Mu-a71-boot-bisect.img"
LIVE = pathlib.Path("/home/signalss/a71/uefi")
LIVE_MM = LIVE / "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
LIVE_DSC = LIVE / "Platforms/Samsung/a71Pkg/a71.dsc"
LIVE_INC = LIVE / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
LIVE_DEC = LIVE / "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec"
LIVE_IMG = LIVE / "Mu_Basecore/MdeModulePkg/Core/Dxe/Image/Image.c"
LIVE_BDS = LIVE / "Mu_Basecore/MdeModulePkg/Universal/BdsDxe/BdsEntry.c"
LIVE_SECINF = LIVE / "Silicon/Silicium/SiliciumPkg/Sec/Sec.inf"
LIVE_SEC = LIVE / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"

EXPECTED = {
    "windows2.fd": ("0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f", 71),
    "windows5.fd": ("b2aba2929ca94249e3bf9488627ff0cfb4c0bc556eb9f579ee47b5f1e3f3a852", 89),
    "windows9.fd": ("4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc", 89),
    "windows10.fd": ("11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd", 89),
}
BISECT_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"

# (name, addr, len, res, mem, off) — res/mem codes as in test-r0911trace.py:
# Conv = (0,7), Reserv = (5,0). Offsets identical FD5/FD9/FD10.
KERNEL_SPLIT = [
    ("DRAM Above Kernel", 0xA2B00000, 0x01500000, 0, 7, 0xC148),
    ("CDSP SEC", 0xA4000000, 0x00C00000, 5, 0, 0xC190),
    ("DRAM Above Kernel", 0xA4C00000, 0x0B500000, 0, 7, 0xC1D8),
    ("TIMA Region", 0xB0100000, 0x00100000, 5, 0, 0xC220),
    ("RKP Region", 0xB0200000, 0x00200000, 5, 0, 0xC268),
    ("DRAM Above Kernel", 0xB0400000, 0x09C00000, 0, 7, 0xC2B0),
    ("Modem Shared", 0xBA000000, 0x06000000, 5, 0, 0xC2F8),
    ("DRAM Above Kernel", 0xC0000000, 0x02000000, 0, 7, 0xC340),
    ("Camera Mem", 0xC2000000, 0x25800000, 5, 0, 0xC388),
    ("DRAM Above Kernel", 0xE7800000, 0x08800000, 0, 7, 0xC3D0),
]
PAYLOAD_SPLIT = [
    ("DRAM Above Payload", 0xF4000000, 0x0C000000, 0, 7, 0xC460),
    ("SEC DEBUG RDX", 0x100000000, 0x05900000, 5, 0, 0xC4A8),
    ("DRAM Above Payload", 0x105900000, 0xF7200000, 0, 7, 0xC4F0),
]
CARVES = ["CDSP SEC", "TIMA Region", "RKP Region", "Modem Shared", "Camera Mem", "SEC DEBUG RDX"]

fails = []
passes = 0


def check(cond, label):
    global passes
    if cond:
        passes += 1
        print(f"PASS {label}")
    else:
        fails.append(label)
        print(f"FAIL {label}")


def parse_descriptors(data):
    start = data.find(b"SEC DEBUG/LOG\x00")
    if start < 0:
        return []
    out = []
    off = start
    while off + 0x48 <= len(data):
        raw_name = data[off:off + 32].split(b"\x00")[0]
        try:
            name = raw_name.decode("ascii")
        except UnicodeDecodeError:
            break
        if not name or not all(32 <= ord(c) < 127 for c in name):
            break
        addr, length = struct.unpack_from("<QQ", data, off + 32)
        hob, res, attr, mem, arm = struct.unpack_from("<IIIII", data, off + 48)
        if addr % 0x1000 or length % 0x1000 or length == 0 or addr >= 0x200000000 or hob > 5 or mem > 16:
            break
        out.append({"off": off, "name": name, "addr": addr, "len": length,
                    "hob": hob, "res": res, "mem": mem})
        off += 0x48
    return out


def by_name(descs, name):
    return [d for d in descs if d["name"] == name]


def raw_count(data, tok):
    return data.count(tok)


def verify_common(data, label, sha_expected, count_expected):
    check(hashlib.sha256(data).hexdigest() == sha_expected, f"{label} sha256 {sha_expected[:12]}")
    check(len(data) == 3145728, f"{label} size 3145728 (got {len(data)})")
    descs = parse_descriptors(data)
    check(len(descs) == count_expected, f"{label} SEC descriptor count {count_expected} (got {len(descs)})")
    # R14 PCD names are compile-time: absent as strings in every raw FD.
    check(raw_count(data, b"PcdImageLargeAddressLoad") == 0, f"{label} raw PcdImageLargeAddressLoad absent (compiled value, not a string)")
    check(raw_count(data, b"PcdPlatformBootTimeOut") == 0, f"{label} raw PcdPlatformBootTimeOut absent (compiled value, not a string)")
    return descs


def verify_split_window(descs, label, split, lo, hi):
    got = [d for d in descs if lo <= d["off"] < hi]
    check(len(got) == len(split), f"{label} window descriptor count {len(split)} (got {len(got)})")
    ok = True
    for d, (name, addr, length, res, mem, off) in zip(got, split):
        if not (d["name"] == name and d["addr"] == addr and d["len"] == length
                and d["res"] == res and d["mem"] == mem and d["off"] == off and d["hob"] == 1):
            ok = False
            print(f"  mismatch got {d} want {(name, hex(addr), hex(length), res, mem, hex(off))}")
    check(ok, f"{label} split descriptors verbatim (name/addr/len/res/mem/off)")
    contiguous = all(got[i]["addr"] + got[i]["len"] == got[i + 1]["addr"]
                     for i in range(len(got) - 1)) if len(got) == len(split) else False
    check(contiguous, f"{label} window partitions exactly (contiguous, no overlap/gap)")
    check(all(d["addr"] % 0x1000 == 0 and d["len"] % 0x1000 == 0 for d in got),
          f"{label} addr/len all page-aligned")
    check(all(d["addr"] >= 0xA2B00000 for d in got),
          f"{label} all ranges above PHIT segment top 0x9BC00000")


def verify_fd2(data, label="FD2"):
    descs = verify_common(data, label, EXPECTED["windows2.fd"][0], 71)
    for tok in CARVES:
        check(raw_count(data, (tok + "\x00").encode()) == 0, f"{label} raw {tok!r} absent (pre-R12)")
    check(raw_count(data, b"DRAM Above Kernel\x00") == 1, f"{label} raw 'DRAM Above Kernel\\0' count 1")
    check(raw_count(data, b"DRAM Above Payload\x00") == 1, f"{label} raw 'DRAM Above Payload\\0' count 1")
    k = by_name(descs, "DRAM Above Kernel")
    check(len(k) == 1 and k[0]["addr"] == 0xA2B00000 and k[0]["len"] == 0x04D500000 and k[0]["res"] == 0 and k[0]["mem"] == 7,
          f"{label} single DRAM Above Kernel 0xA2B00000+0x04D500000 Conv (got {[(hex(d['addr']), hex(d['len'])) for d in k]})")
    p = by_name(descs, "DRAM Above Payload")
    check(len(p) == 1 and p[0]["addr"] == 0xF4000000 and p[0]["len"] == 0x0108B00000 and p[0]["res"] == 0 and p[0]["mem"] == 7,
          f"{label} single DRAM Above Payload 0xF4000000+0x0108B00000 Conv")
    if k:
        check(k[0]["addr"] + k[0]["len"] == 0xF0000000, f"{label} Above Kernel top 0xF0000000 (== Payload base)")
    if p:
        check(p[0]["addr"] + p[0]["len"] == 0x1FCB00000, f"{label} Above Payload top 0x1FCB00000")
    return descs


def verify_r12_present(data, label, key="windows10.fd"):
    descs = verify_common(data, label, EXPECTED[key][0], 89)
    for tok in CARVES:
        check(raw_count(data, (tok + "\x00").encode()) == 1, f"{label} raw {tok!r} count 1 (R12 carve)")
    check(raw_count(data, b"DRAM Above Kernel\x00") == 5, f"{label} raw 'DRAM Above Kernel\\0' count 5 (split Conv segments)")
    check(raw_count(data, b"DRAM Above Payload\x00") == 2, f"{label} raw 'DRAM Above Payload\\0' count 2 (split Conv segments)")
    verify_split_window(descs, f"{label}-kernel", KERNEL_SPLIT, 0xC148, 0xC418)
    verify_split_window(descs, f"{label}-payload", PAYLOAD_SPLIT, 0xC460, 0xC538)
    pay = by_name(descs, "Payload")
    check(len(pay) == 1 and pay[0]["addr"] == 0xF0000000 and pay[0]["len"] == 0x04000000,
          f"{label} Payload unchanged 0xF0000000+0x04000000 between the two windows")
    top = max(d["addr"] + d["len"] for d in descs if d["name"] == "DRAM Above Payload")
    check(top == 0x1FCB00000, f"{label} Above Payload top unchanged 0x1FCB00000")
    return descs


def verify_bisect_embed():
    if not BISECT.exists():
        print("SKIP bisect img absent")
        return
    data = BISECT.read_bytes()
    check(hashlib.sha256(data).hexdigest() == BISECT_SHA, "BISECTIMG sha256 c4ff708b")
    check(len(data) == 1517568, f"BISECTIMG size 1517568 (got {len(data)})")
    gz = data.find(b"\x1f\x8b")
    check(gz == 0x800, f"BISECTIMG gzip member @0x800 (got {gz:#x})")
    if gz < 0:
        return
    obj = zlib.decompressobj(31)
    plain = obj.decompress(data[gz:])
    check(obj.eof and len(plain) == 3146192, f"BISECTIMG gzip decompresses eof, 3146192 B (got {len(plain)})")
    embedded = plain[464:]
    check(hashlib.sha256(embedded).hexdigest() == EXPECTED["windows2.fd"][0],
          "BISECTIMG embedded FD sha == windows2.fd (FD2)")
    if FD2.exists():
        check(embedded == FD2.read_bytes(), "BISECTIMG embedded FD byte-equal windows2.fd")


def verify_static():
    def text(path):
        return path.read_text(errors="replace") if path.exists() else ""

    def patch_text(name):
        return text(ROOT / "patches" / name)

    r12 = patch_text("a71pkg-memmap-reserved2.patch")
    check('-  {"DRAM Above Kernel", 0xA2B00000, 0x04D500000,' in r12, "R12 patch removes pristine Above Kernel line")
    check('-  {"DRAM Above Payload", 0xF4000000, 0x0108B00000,' in r12, "R12 patch removes pristine Above Payload line")
    for tok in ('{"CDSP SEC", 0xA4000000, 0x00C00000,', '{"TIMA Region", 0xB0100000, 0x00100000,',
                '{"RKP Region", 0xB0200000, 0x00200000,', '{"Modem Shared", 0xBA000000, 0x06000000,',
                '{"Camera Mem", 0xC2000000, 0x25800000,', '{"SEC DEBUG RDX", 0x100000000, 0x05900000,'):
        check(tok in r12, f"R12 patch carve token {tok}")
    check('{"DRAM Above Kernel", 0xA2B00000, 0x01500000,' in r12, "R12 patch first Above Kernel segment token")

    r14 = patch_text("a71pkg-mu-sister-sync.patch")
    check("-  gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0" in r14, "R14 patch removes BootTimeOut|0 override")
    check("-  gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE" in r14, "R14 patch removes LargeAddressLoad|FALSE override")
    check("PcdPlatformBootTimeOut|3" in r14 and "PcdImageLargeAddressLoad|TRUE" in r14, "R14 patch comment cites defaults 3/TRUE")

    if LIVE_MM.exists():
        lines = LIVE_MM.read_text(errors="replace").splitlines()
        check(len(lines) >= 43 and lines[35].strip() ==
              '{"DRAM Above Kernel", 0xA2B00000, 0x04D500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
              "pristine MemoryMapLib.c:36 verbatim Above Kernel line")
        check(lines[42].strip() ==
              '{"DRAM Above Payload", 0xF4000000, 0x0108B00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
              "pristine MemoryMapLib.c:43 verbatim Above Payload line")
    else:
        print("SKIP pristine MemoryMapLib.c absent")
    if LIVE_DSC.exists():
        dsc = LIVE_DSC.read_text(errors="replace").splitlines()
        check(len(dsc) >= 63 and dsc[51].strip() == "gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|0",
              "pristine a71.dsc:52 BootTimeOut|0")
        check(dsc[62].strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|FALSE",
              "pristine a71.dsc:63 LargeAddressLoad|FALSE")
    else:
        print("SKIP pristine a71.dsc absent")
    check("gEfiMdePkgTokenSpaceGuid.PcdPlatformBootTimeOut|3" in text(LIVE_INC),
          "live SiliciumPkg.dsc.inc:89 BootTimeOut|3 default")
    check("gEfiMdeModulePkgTokenSpaceGuid.PcdImageLargeAddressLoad|TRUE|BOOLEAN|0x30001059" in text(LIVE_DEC),
          "live MdeModulePkg.dec:1366 LargeAddressLoad|TRUE default")
    check("PcdGetBool (PcdImageLargeAddressLoad)" in text(LIVE_IMG),
          "live Image.c consumes PcdImageLargeAddressLoad (CoreLoadImage)")
    check("PcdGet16 (PcdPlatformBootTimeOut)" in text(LIVE_BDS),
          "live BdsEntry.c consumes PcdPlatformBootTimeOut (BdsWait)")
    check("PcdImageLargeAddressLoad" not in text(LIVE_SECINF),
          "live Sec.inf does NOT consume PcdImageLargeAddressLoad (SEC loads DxeCore itself)")
    check("LoadDxeCoreFromFv (NULL, 0)" in text(LIVE_SEC),
          "live Sec.c:152 LoadDxeCoreFromFv (DxeCore load path, not CoreLoadImage)")


def main():
    seed = "--seed" in sys.argv
    if seed:
        if not FD10.exists():
            print("FAIL seed source windows10.fd absent")
            return 1
        orig = FD10.read_bytes()
        before = hashlib.sha256(orig).hexdigest()
        descs = parse_descriptors(orig)
        cam = by_name(descs, "Camera Mem")
        if len(cam) != 1:
            print(f"FAIL seed: expected 1 Camera Mem descriptor, got {len(cam)}")
            return 1
        off = cam[0]["off"]
        mutated = bytearray(orig)
        check(mutated[off:off + 10] == b"Camera Mem", "seed target is descriptor name 'Camera Mem'")
        mutated[off + 9:off + 10] = b"q"  # Camera Mem -> Camera Meq
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-windows10.fd"
        seed_path.write_bytes(bytes(mutated))
        print(f"SEED flipped descriptor name byte at {off:#x} Camera Mem -> Camera Meq in {seed_path}")
        verify_r12_present(seed_path.read_bytes(), "SEED-FD10")
        check(hashlib.sha256(FD10.read_bytes()).hexdigest() == before, "seed: production windows10.fd untouched")
        try:
            seed_path.unlink()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    if not FD2.exists() or not FD10.exists():
        print(f"FAIL FD absent: windows2={FD2.exists()} windows10={FD10.exists()}")
        return 1
    verify_fd2(FD2.read_bytes())
    verify_bisect_embed()
    for path, label, key in ((FD5, "FD5 (R12)", "windows5.fd"), (FD9, "FD9 (R12+R14)", "windows9.fd"), (FD10, "FD10 (R12+R14)", "windows10.fd")):
        if path.exists():
            verify_r12_present(path.read_bytes(), label, key)
        else:
            print(f"SKIP {label} absent ({path.name})")
    verify_static()
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
