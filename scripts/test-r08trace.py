#!/usr/bin/env python3
"""R08TRACE harness (stdlib only, host-only).

Binary token asserts live against out/SILICIUM_UEFI-windows2.fd (FD2,
pre-R08), windows5.fd (FD3+ era: msa+fwregions+reserved+reserved2) and
windows10.fd (FD10, R18 rename), plus windows3.fd isolation (R08+R09
co-bundled). Parses the outer-SEC descriptor array (Name[32] + Addr +
Len + 5 enums, stride 0x48) directly from raw FD bytes. Pure-R08 state
(head DXE Heap 0x97700000+0x03000000 + Upper 0x9A880000+0x01380000) was
never built alone: asserted absent in every artifact.

Usage: python3 scripts/test-r08trace.py [--seed]
Exit: 0 PASS, 1 FAIL.
--seed: copy windows5.fd to tmp/phase-r08trace/seed-windows5.fd, flip
descriptor name byte 'WLAN MSA'->'WLAN MSq' at the parsed descriptor
offset, verify seeded copy -> FAIL rc1, production FD untouched,
seed copy removed.
"""
import hashlib
import pathlib
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-r08trace"
FD2 = ROOT / "out" / "SILICIUM_UEFI-windows2.fd"
FD3 = ROOT / "out" / "SILICIUM_UEFI-windows3.fd"
FD5 = ROOT / "out" / "SILICIUM_UEFI-windows5.fd"
FD10 = ROOT / "out" / "SILICIUM_UEFI-windows10.fd"
LIVE_MM = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
LIVE_SEC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")
LIVE_HELPER = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c")
LIVE_PEIM = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c")

EXPECTED = {
    "windows2.fd": ("0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f", 71),
    "windows3.fd": ("e5c80aaf7186bd29440e7d79c229379ac14f3d14445070db3cac721475f9542b", 75),
    "windows5.fd": ("b2aba2929ca94249e3bf9488627ff0cfb4c0bc556eb9f579ee47b5f1e3f3a852", 89),
    "windows10.fd": ("11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd", 89),
}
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
    """Walk SEC descriptor array from 'SEC DEBUG/LOG' entry, stride 0x48."""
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


def check_no_pure_r08(descs, label):
    """Pure-R08 tokens never built: head 0x97700000+0x03000000 named
    DXE Heap, Upper 0x9A880000+0x01380000."""
    bad = [d for d in descs if d["name"] == "DXE Heap" and d["addr"] == 0x97700000 and d["len"] == 0x03000000]
    check(not bad, f"{label} pure-R08 head DXE Heap 0x97700000+0x03000000 absent (never built alone)")
    bad = [d for d in descs if d["name"] == "DXE Heap Upper" and d["addr"] == 0x9A880000 and d["len"] == 0x01380000]
    check(not bad, f"{label} pure-R08 Upper 0x9A880000+0x01380000 absent (never built alone)")


def verify_common(data, label, sha_expected, count_expected):
    check(hashlib.sha256(data).hexdigest() == sha_expected, f"{label} sha256 {sha_expected[:12]}")
    check(len(data) == 3145728, f"{label} size 3145728 (got {len(data)})")
    descs = parse_descriptors(data)
    check(len(descs) == count_expected, f"{label} SEC descriptor count {count_expected} (got {len(descs)})")
    check(raw_count(data, b'Failed to Locate "DXE Heap" Memory Region!') == 1,
          f"{label} raw SEC failure literal count 1 (presence only)")
    check_no_pure_r08(descs, label)
    return descs


def verify_fd2(data, label="FD2"):
    descs = verify_common(data, label, EXPECTED["windows2.fd"][0], 71)
    check(raw_count(data, b"DXE Heap\x00") == 2, f"{label} raw 'DXE Heap\\0' count 2 (lookup+descriptor)")
    check(raw_count(data, b"WLAN MSA\x00") == 0, f"{label} raw 'WLAN MSA\\0' absent (pre-R08)")
    check(raw_count(data, b"DXE Heap Upper") == 0, f"{label} raw 'DXE Heap Upper' absent (pre-R08)")
    heap = by_name(descs, "DXE Heap")
    check(len(heap) == 1, f"{label} parsed exactly one 'DXE Heap' descriptor (got {len(heap)})")
    if heap:
        d = heap[0]
        check(d["off"] == 0xC340, f"{label} DXE Heap descriptor @0xc340 (got {d['off']:#x})")
        check(d["addr"] == 0x97700000 and d["len"] == 0x04500000,
              f"{label} DXE Heap pristine 0x97700000+0x04500000 (got {d['addr']:#x}+{d['len']:#x})")
        check(d["hob"] == 1 and d["res"] == 0 and d["mem"] == 7,
              f"{label} DXE Heap AddMem/SYS_MEM/Conv (hob={d['hob']} res={d['res']} mem={d['mem']})")
        check(d["addr"] + d["len"] == 0x9BC00000, f"{label} DXE Heap top 0x9BC00000")
    check(not by_name(descs, "WLAN MSA"), f"{label} no parsed WLAN MSA (pre-R08)")
    check(not by_name(descs, "DXE Heap Upper"), f"{label} no parsed DXE Heap Upper (pre-R08)")
    return descs


def verify_fd3(data, label="FD3"):
    descs = verify_common(data, label, EXPECTED["windows3.fd"][0], 75)
    check(raw_count(data, b"DXE Heap\x00") == 1, f"{label} raw 'DXE Heap\\0' count 1 (lookup only, R09 co-bundled)")
    check(not by_name(descs, "DXE Heap"), f"{label} no parsed 'DXE Heap' descriptor (R09 name gone)")
    wlan = by_name(descs, "WLAN MSA")
    check(len(wlan) == 1, f"{label} parsed exactly one 'WLAN MSA' (R08 token, got {len(wlan)})")
    if wlan:
        d = wlan[0]
        check(d["off"] == 0xC3D0, f"{label} WLAN MSA descriptor @0xc3d0 (got {d['off']:#x})")
        check(d["addr"] == 0x9A700000 and d["len"] == 0x00180000 and d["res"] == 5 and d["mem"] == 0,
              f"{label} WLAN MSA 0x9A700000+0x00180000 Reserv (got {d['addr']:#x}+{d['len']:#x} res={d['res']} mem={d['mem']})")
    up = by_name(descs, "DXE Heap Upper")
    check(len(up) == 1 and up[0]["addr"] == 0x9A900000 and up[0]["len"] == 0x01300000,
          f"{label} 'DXE Heap Upper' R09-shifted 0x9A900000+0x01300000 (got {[(hex(d['addr']), hex(d['len'])) for d in up]})")
    for tok in (b"PIL CDSP Heap Tail\x00", b"PIL ADSP\x00"):
        check(raw_count(data, tok) == 1, f"{label} raw {tok!r} count 1 (R09 co-bundled, pure R08 never built)")
    return descs


def verify_fd5(data, label="FD5"):
    descs = verify_common(data, label, EXPECTED["windows5.fd"][0], 89)
    check(raw_count(data, b"DXE Heap\x00") == 1, f"{label} raw 'DXE Heap\\0' count 1 (lookup only)")
    check(raw_count(data, b"WLAN MSA\x00") == 1, f"{label} raw 'WLAN MSA\\0' count 1")
    check(not by_name(descs, "DXE Heap"), f"{label} no parsed 'DXE Heap' descriptor (pre-R18)")
    wlan = by_name(descs, "WLAN MSA")
    check(len(wlan) == 1, f"{label} parsed exactly one 'WLAN MSA' (R08 token, got {len(wlan)})")
    if wlan:
        d = wlan[0]
        check(d["off"] == 0xC6E8, f"{label} WLAN MSA descriptor @0xc6e8 (got {d['off']:#x})")
        check(d["addr"] == 0x9A700000 and d["len"] == 0x00180000 and d["res"] == 5 and d["mem"] == 0,
              f"{label} WLAN MSA 0x9A700000+0x00180000 Reserv (got {d['addr']:#x}+{d['len']:#x} res={d['res']} mem={d['mem']})")
    up = by_name(descs, "DXE Heap Upper")
    check(len(up) == 1 and up[0]["off"] == 0xC850 and up[0]["addr"] == 0x9A917000 and up[0]["len"] == 0x012E9000,
          f"{label} 'DXE Heap Upper' R11 tail 0x9A917000+0x012E9000 (got {[(hex(d['addr']), hex(d['len'])) for d in up]})")
    return descs


def verify_fd10(data, label="FD10"):
    descs = verify_common(data, label, EXPECTED["windows10.fd"][0], 89)
    check(raw_count(data, b"DXE Heap\x00") == 2, f"{label} raw 'DXE Heap\\0' count 2 (lookup+R18 descriptor)")
    check(raw_count(data, b"WLAN MSA\x00") == 1, f"{label} raw 'WLAN MSA\\0' count 1 (R08 token survives)")
    check(raw_count(data, b"DXE Heap Upper") == 0, f"{label} raw 'DXE Heap Upper' absent (R18 rename)")
    wlan = by_name(descs, "WLAN MSA")
    check(len(wlan) == 1, f"{label} parsed exactly one 'WLAN MSA' (got {len(wlan)})")
    if wlan:
        d = wlan[0]
        check(d["off"] == 0xC6E8 and d["addr"] == 0x9A700000 and d["len"] == 0x00180000,
              f"{label} WLAN MSA @0xc6e8 0x9A700000+0x00180000 identical to FD5 (got @{d['off']:#x} {d['addr']:#x}+{d['len']:#x})")
    heap = by_name(descs, "DXE Heap")
    check(len(heap) == 1 and heap[0]["addr"] == 0x9A917000 and heap[0]["len"] == 0x012E9000,
          f"{label} DXE Heap is R18-renamed R11 tail 0x9A917000+0x012E9000 (got {[(hex(d['addr']), hex(d['len'])) for d in heap]})")
    return descs


def verify_arithmetic():
    check(0x03000000 + 0x00180000 + 0x01380000 == 0x04500000,
          "R08 partition exact: 0x3000000+0x180000+0x1380000 == pristine 0x4500000")
    check(0x04500000 - 0x03000000 == 0x01500000, "R08 pure named-head shrink 0x1500000 (top 0x9BC00000->0x9A700000)")
    check(0x97700000 + 0x03000000 == 0x9A700000, "R08 head top == WLAN MSA base 0x9A700000")
    check(0x9A880000 + 0x01380000 == 0x9BC00000, "R08 Upper top == pristine top 0x9BC00000")
    check(0x04500000 - 0x012E9000 == 0x03217000, "pristine->FD10 named shrink total 0x3217000")
    check(0x03000000 + 0x00180000 + 0x00080000 + 0x00017000 == 0x03217000,
          "FD10 shrink decomposition: R09 head 0x3000000 + WLAN 0x180000 + NPU 0x80000 + R11 0x17000")
    check(0x966000 - 0x1D2000 == 0x794000, "GCD modelled margin 0x794000 (Length 0x966000 - Minimal 0x1D2000)")
    check(all(v % 0x1000 == 0 for v in (0x97700000, 0x04500000, 0x03000000, 0x9A700000, 0x00180000, 0x9A880000, 0x01380000)),
          "R08 pristine+patch addr/len all page-aligned")


def verify_static():
    def patch_text(name):
        p = ROOT / "patches" / name
        return p.read_text(errors="replace") if p.exists() else ""
    msa = patch_text("a71pkg-memmap-msa.patch")
    check('-  {"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},' in msa,
          "R08 patch deletes pristine DXE Heap line verbatim")
    check('{"DXE Heap", 0x97700000, 0x03000000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},' in msa,
          "R08 patch head DXE Heap 0x97700000+0x03000000 token")
    check('{"WLAN MSA", 0x9A700000, 0x00180000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_BACK_XN},' in msa,
          "R08 patch WLAN MSA Reserv token")
    check('{"DXE Heap Upper", 0x9A880000, 0x01380000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},' in msa,
          "R08 patch DXE Heap Upper 0x9A880000+0x01380000 token")
    check('{"PIL CDSP Heap Tail", 0x97700000, 0x00800000,' in patch_text("a71pkg-memmap-fwregions.patch"),
          "R09 patch anchor confirms post-R08 intermediate (context)")
    if LIVE_MM.exists():
        lines = LIVE_MM.read_text(errors="replace").splitlines()
        check(len(lines) >= 48 and lines[47].strip() ==
              '{"DXE Heap", 0x97700000, 0x04500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},',
              "pristine MemoryMapLib.c:48 verbatim DXE Heap line")
    else:
        print("SKIP pristine MemoryMapLib.c absent")
    if LIVE_SEC.exists():
        sec = LIVE_SEC.read_text(errors="replace")
        check('LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);' in sec, "live Sec.c:62 DXE Heap lookup")
        check('LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);' in sec, "live Sec.c:63 DXE_Heap fallback lookup")
        check('Failed to Locate \\"DXE Heap\\" Memory Region!' in sec, "live Sec.c:71 failure literal")
        check("Status = InitializeMemory ();" in sec, "live Sec.c:118 InitializeMemory call")
        check("Status = DecompressFirstFv ();" in sec, "live Sec.c:145 DecompressFirstFv call")
        check("Status = LoadDxeCoreFromFv (NULL, 0);" in sec, "live Sec.c:152 LoadDxeCoreFromFv call")
    else:
        print("SKIP live Sec.c absent")
    if LIVE_HELPER.exists():
        helper = LIVE_HELPER.read_text(errors="replace")
        check("AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)" in helper,
              "live MemoryMapHelper.c:23 full-string case-insensitive name compare (first match wins)")
    else:
        print("SKIP live MemoryMapHelper.c absent")
    if LIVE_PEIM.exists():
        peim = LIVE_PEIM.read_text(errors="replace")
        check("BuildResourceDescriptorHob (MemoryRegion.ResourceType, MemoryRegion.ResourceAttribute, MemoryRegion.Address, MemoryRegion.Length);" in peim,
              "live MemoryInitPei.c:93 resource HOB per AddMem descriptor")
        check("BuildMemoryAllocationHob (MemoryRegion.Address, MemoryRegion.Length, MemoryRegion.MemoryType);" in peim,
              "live MemoryInitPei.c:98 allocation HOB per SYS_MEM descriptor")
    else:
        print("SKIP live MemoryInitPei.c absent")


def main():
    seed = "--seed" in sys.argv
    if seed:
        if not FD5.exists():
            print("FAIL seed source windows5.fd absent")
            return 1
        orig = FD5.read_bytes()
        before = hashlib.sha256(orig).hexdigest()
        descs = parse_descriptors(orig)
        wlan = by_name(descs, "WLAN MSA")
        if len(wlan) != 1:
            print(f"FAIL seed: expected 1 WLAN MSA descriptor, got {len(wlan)}")
            return 1
        off = wlan[0]["off"]
        mutated = bytearray(orig)
        check(mutated[off:off + 8] == b"WLAN MSA", "seed target is descriptor name 'WLAN MSA'")
        mutated[off + 7:off + 8] = b"q"  # WLAN MSA -> WLAN MSq
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-windows5.fd"
        seed_path.write_bytes(bytes(mutated))
        print(f"SEED flipped descriptor name byte at {off:#x} WLAN MSA -> WLAN MSq in {seed_path}")
        # sha pin catches the flip even before token checks
        verify_fd5(seed_path.read_bytes(), label="SEED-FD5")
        check(hashlib.sha256(FD5.read_bytes()).hexdigest() == before, "seed: production windows5.fd untouched")
        try:
            seed_path.unlink()
        except OSError:
            pass
        print(f"RESULT seed passes={passes} fails={len(fails)}")
        return 1 if fails else 0

    if not FD2.exists() or not FD5.exists() or not FD10.exists():
        print(f"FAIL FD absent: windows2={FD2.exists()} windows5={FD5.exists()} windows10={FD10.exists()}")
        return 1
    verify_fd2(FD2.read_bytes())
    if FD3.exists():
        verify_fd3(FD3.read_bytes())
    else:
        print(f"SKIP FD3 absent ({FD3.name})")
    verify_fd5(FD5.read_bytes())
    verify_fd10(FD10.read_bytes())
    verify_arithmetic()
    verify_static()
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
