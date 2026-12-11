#!/usr/bin/env python3
"""R0911TRACE harness (stdlib only, host-only).

Binary token asserts live against out/SILICIUM_UEFI-windows2.fd (FD2)
and out/SILICIUM_UEFI-windows10.fd (FD10); optional FD3/FD5 intermediates
when present isolate R09 (fwregions) vs R11 (reserved).
Parses the outer-SEC descriptor array (Name[32] + Addr + Len + 5 enums,
stride 0x48) directly from raw FD bytes.

Usage: python3 scripts/test-r0911trace.py [--seed]
Exit: 0 PASS, 1 FAIL.
--seed: copy windows10.fd to tmp/phase-r0911trace/seed-windows10.fd,
flip descriptor name byte 'DXE Heap'->'DXE Heaq' at the parsed
descriptor offset, verify seeded copy -> FAIL rc1, production FD
untouched, seed copy removed.
"""
import hashlib
import pathlib
import struct
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp" / "phase-r0911trace"
FD2 = ROOT / "out" / "SILICIUM_UEFI-windows2.fd"
FD3 = ROOT / "out" / "SILICIUM_UEFI-windows3.fd"
FD5 = ROOT / "out" / "SILICIUM_UEFI-windows5.fd"
FD10 = ROOT / "out" / "SILICIUM_UEFI-windows10.fd"
LIVE_MM = pathlib.Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c")
LIVE_SEC = pathlib.Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c")

EXPECTED = {
    "windows2.fd": ("0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f", 71),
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


def verify_common(data, label, sha_expected, count_expected):
    check(hashlib.sha256(data).hexdigest() == sha_expected, f"{label} sha256 {sha_expected[:12]}")
    check(len(data) == 3145728, f"{label} size 3145728 (got {len(data)})")
    descs = parse_descriptors(data)
    check(len(descs) == count_expected, f"{label} SEC descriptor count {count_expected} (got {len(descs)})")
    check(raw_count(data, b"DXE_Heap\x00") == 1, f"{label} raw DXE_Heap fallback literal count 1")
    check(raw_count(data, b'Failed to Locate "DXE Heap" Memory Region!') == 1,
          f"{label} raw SEC failure literal count 1 (presence only)")
    return descs


def verify_fd2(data, label="FD2"):
    descs = verify_common(data, label, EXPECTED["windows2.fd"][0], 71)
    check(raw_count(data, b"DXE Heap\x00") == 2, f"{label} raw 'DXE Heap\\0' count 2 (lookup+descriptor)")
    check(raw_count(data, b"DXE Heap Upper") == 0, f"{label} raw 'DXE Heap Upper' absent")
    for tok in (b"PIL CDSP Heap Tail\x00", b"PIL ADSP\x00", b"PIL NPU\x00",
                b"PIL IPA FW\x00", b"PIL IPA GSI\x00", b"PIL GPU\x00", b"WLAN MSA\x00"):
        check(raw_count(data, tok) == 0, f"{label} raw {tok!r} absent")
    heap = by_name(descs, "DXE Heap")
    check(len(heap) == 1, f"{label} parsed exactly one 'DXE Heap' descriptor (got {len(heap)})")
    if heap:
        d = heap[0]
        check(d["off"] == 0xC340, f"{label} DXE Heap descriptor @0xc340 (got {d['off']:#x})")
        check(d["addr"] == 0x97700000 and d["len"] == 0x04500000,
              f"{label} DXE Heap 0x97700000+0x04500000 (got {d['addr']:#x}+{d['len']:#x})")
        check(d["hob"] == 1 and d["res"] == 0 and d["mem"] == 7,
              f"{label} DXE Heap AddMem/SYS_MEM/Conv (hob={d['hob']} res={d['res']} mem={d['mem']})")
        check(d["addr"] + d["len"] == 0x9BC00000, f"{label} DXE Heap top 0x9BC00000")
    check(not by_name(descs, "DXE Heap Upper"), f"{label} no parsed DXE Heap Upper")
    return descs


def verify_fd10(data, label="FD10"):
    descs = verify_common(data, label, EXPECTED["windows10.fd"][0], 89)
    check(raw_count(data, b"DXE Heap\x00") == 2, f"{label} raw 'DXE Heap\\0' count 2 (lookup+renamed descriptor)")
    check(raw_count(data, b"DXE Heap Upper") == 0, f"{label} raw 'DXE Heap Upper' absent (R18 rename)")
    for tok in (b"PIL CDSP Heap Tail\x00", b"PIL ADSP\x00", b"PIL NPU\x00",
                b"PIL IPA FW\x00", b"PIL IPA GSI\x00", b"PIL GPU\x00", b"WLAN MSA\x00"):
        check(raw_count(data, tok) == 1, f"{label} raw {tok!r} count 1")
    heap = by_name(descs, "DXE Heap")
    check(len(heap) == 1, f"{label} parsed exactly one 'DXE Heap' descriptor (got {len(heap)})")
    if heap:
        d = heap[0]
        check(d["off"] == 0xC850, f"{label} DXE Heap descriptor @0xc850 (got {d['off']:#x})")
        check(d["addr"] == 0x9A917000 and d["len"] == 0x012E9000,
              f"{label} DXE Heap is R11 tail 0x9A917000+0x012E9000 (got {d['addr']:#x}+{d['len']:#x})")
        check(d["hob"] == 1 and d["res"] == 0 and d["mem"] == 7,
              f"{label} DXE Heap AddMem/SYS_MEM/Conv (hob={d['hob']} res={d['res']} mem={d['mem']})")
    check(not by_name(descs, "DXE Heap Upper"), f"{label} no parsed DXE Heap Upper")
    expect = {
        "PIL CDSP Heap Tail": (0x97700000, 0x00800000, 5, 0),
        "PIL ADSP": (0x97F00000, 0x02800000, 5, 0),
        "WLAN MSA": (0x9A700000, 0x00180000, 5, 0),
        "PIL NPU": (0x9A880000, 0x00080000, 5, 0),
        "PIL IPA FW": (0x9A900000, 0x00010000, 5, 0),
        "PIL IPA GSI": (0x9A910000, 0x00005000, 5, 0),
        "PIL GPU": (0x9A915000, 0x00002000, 5, 0),
    }
    window = ["PIL CDSP Heap Tail", "PIL ADSP", "WLAN MSA", "PIL NPU",
              "PIL IPA FW", "PIL IPA GSI", "PIL GPU", "DXE Heap"]
    seq = []
    for name, (addr, length, res, mem) in expect.items():
        got = by_name(descs, name)
        check(len(got) == 1, f"{label} parsed '{name}' exactly once (got {len(got)})")
        if got:
            d = got[0]
            check(d["addr"] == addr and d["len"] == length and d["res"] == res and d["mem"] == mem,
                  f"{label} {name} {addr:#x}+{length:#x} Reserv (got {d['addr']:#x}+{d['len']:#x} res={d['res']} mem={d['mem']})")
            seq.append((name, d))
    if heap:
        seq.append(("DXE Heap", heap[0]))
        seq.sort(key=lambda kv: kv[1]["addr"])
    check([n for n, _ in seq] == window, f"{label} heap-window order {'->'.join(window)}")
    contiguous = all(seq[i][1]["addr"] + seq[i][1]["len"] == seq[i + 1][1]["addr"]
                     for i in range(len(seq) - 1)) if len(seq) == len(window) else False
    check(contiguous, f"{label} heap window partitions exactly (contiguous)")
    if seq:
        check(seq[-1][1]["addr"] + seq[-1][1]["len"] == 0x9BC00000,
              f"{label} heap window top 0x9BC00000 (== Sched Heap base)")
    check(all(d["addr"] % 0x1000 == 0 and d["len"] % 0x1000 == 0 for _, d in seq),
          f"{label} heap-window addr/len all page-aligned")
    return descs


def verify_intermediate(path, label, upper_addr, upper_len, ipa_present):
    if not path.exists():
        print(f"SKIP {label} absent ({path.name})")
        return
    data = path.read_bytes()
    descs = parse_descriptors(data)
    check(not by_name(descs, "DXE Heap"), f"{label} no parsed 'DXE Heap' descriptor (R09 name gone)")
    check(raw_count(data, b"DXE Heap\x00") == 1, f"{label} raw 'DXE Heap\\0' count 1 (lookup literal only)")
    up = by_name(descs, "DXE Heap Upper")
    check(len(up) == 1 and up[0]["addr"] == upper_addr and up[0]["len"] == upper_len,
          f"{label} 'DXE Heap Upper' {upper_addr:#x}+{upper_len:#x} (got {[(hex(d['addr']), hex(d['len'])) for d in up]})")
    for tok in (b"PIL IPA FW\x00", b"PIL IPA GSI\x00", b"PIL GPU\x00"):
        if ipa_present:
            check(raw_count(data, tok) == 1, f"{label} raw {tok!r} count 1 (R11 present)")
        else:
            check(raw_count(data, tok) == 0, f"{label} raw {tok!r} absent (pre-R11)")


def verify_static():
    def patch_text(name):
        p = ROOT / "patches" / name
        return p.read_text(errors="replace") if p.exists() else ""
    r09 = patch_text("a71pkg-memmap-fwregions.patch")
    check('{"DXE Heap", 0x97700000, 0x03000000,' in r09, "R09 patch removes post-R08 DXE Heap line")
    check('{"PIL CDSP Heap Tail", 0x97700000, 0x00800000,' in r09, "R09 patch PIL CDSP Heap Tail token")
    check('{"DXE Heap Upper", 0x9A900000, 0x01300000,' in r09, "R09 patch DXE Heap Upper 0x9A900000+0x01300000 token")
    r11 = patch_text("a71pkg-memmap-reserved.patch")
    check('{"DXE Heap Upper", 0x9A900000, 0x01300000,' in r11, "R11 patch anchor post-R09 Upper line")
    check('{"PIL IPA FW", 0x9A900000, 0x00010000,' in r11, "R11 patch PIL IPA FW token")
    check('{"DXE Heap Upper", 0x9A917000, 0x012E9000,' in r11, "R11 patch tail 0x9A917000+0x012E9000 token")
    check('{"DXE Heap", 0x9A917000, 0x012E9000,' in patch_text("memmap-heap-fix.patch"),
          "R18 heap-fix renames R11 tail to DXE Heap")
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
        check('Failed to Locate \\"DXE Heap\\" Memory Region!' in sec, "live Sec.c:71 failure literal")
    else:
        print("SKIP live Sec.c absent")


def main():
    seed = "--seed" in sys.argv
    if seed:
        if not FD10.exists():
            print("FAIL seed source windows10.fd absent")
            return 1
        orig = FD10.read_bytes()
        before = hashlib.sha256(orig).hexdigest()
        descs = parse_descriptors(orig)
        heap = by_name(descs, "DXE Heap")
        if len(heap) != 1:
            print(f"FAIL seed: expected 1 DXE Heap descriptor, got {len(heap)}")
            return 1
        off = heap[0]["off"]
        mutated = bytearray(orig)
        check(mutated[off:off + 8] == b"DXE Heap", "seed target is descriptor name 'DXE Heap'")
        mutated[off + 7:off + 8] = b"q"  # DXE Heap -> DXE Heaq
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-windows10.fd"
        seed_path.write_bytes(bytes(mutated))
        print(f"SEED flipped descriptor name byte at {off:#x} DXE Heap -> DXE Heaq in {seed_path}")
        verify_fd10(seed_path.read_bytes(), label="SEED-FD10")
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
    verify_fd10(FD10.read_bytes())
    verify_intermediate(FD3, "FD3(R09)", 0x9A900000, 0x01300000, ipa_present=False)
    verify_intermediate(FD5, "FD5(R09+R11)", 0x9A917000, 0x012E9000, ipa_present=True)
    verify_static()
    print(f"RESULT passes={passes} fails={len(fails)}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
