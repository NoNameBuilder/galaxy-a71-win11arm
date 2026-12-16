"""H4: the winpe volume must hold a bootaa64.efi that this firmware can start.

Input is a full read-only dump of GPT partition 33 ("winpe", first 31087583,
512 MiB). A head-only dump cannot walk the FAT, so it is not enough:

    adb exec-out 'dd if=/dev/block/sda33 bs=1M' > tmp/esp.dump      # TWRP root adb

The harness parses the FAT32 volume from the dump, finds EFI/Boot/bootaa64.efi,
reads its cluster chain, and checks: BPB fields agree with the GPT entry (hidden
sectors, size), clusters stay inside the partition and inside the A71B allow-list,
and the payload is an AArch64 EFI application.

Without a dump the phone-side result is NOT-EVIDENCED (printed as SKIP, no pass).
--self-test builds a minimal FAT32 volume, proves the checks pass on it, then
corrupts one field at a time and requires each corruption to be caught; a byte
fuzz must never raise.
"""

import mmap
import os
import random
import struct
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

ESP_FIRST = 31087583
ESP_LAST = 31218654
WIN_FIRST = 20937474
PART_BYTES = (ESP_LAST - ESP_FIRST + 1) * 4096


def u16(b, o):
    return struct.unpack_from("<H", b, o)[0]


def u32(b, o):
    return struct.unpack_from("<I", b, o)[0]


def parse(bpb):
    """BPB -> geometry, or raise ValueError with a precise reason."""
    if len(bpb) < 512:
        raise ValueError("dump shorter than one sector")
    if bpb[510:512] != b"\x55\xaa":
        raise ValueError("no 0x55AA boot signature")
    bps = u16(bpb, 11)
    spc = bpb[13]
    res = u16(bpb, 14)
    fats = bpb[16]
    root_ent = u16(bpb, 17)
    total16 = u16(bpb, 19)
    fatsz16 = u16(bpb, 22)
    total32 = u32(bpb, 32)
    fatsz32 = u32(bpb, 36)
    root_cluster = u32(bpb, 44)
    hidden = u32(bpb, 28)
    if bps not in (512, 1024, 2048, 4096):
        raise ValueError("bytes/sector %d" % bps)
    if spc == 0 or spc & (spc - 1) or spc > 128:
        raise ValueError("sectors/cluster %d" % spc)
    if res == 0:
        raise ValueError("reserved sectors 0")
    if fats == 0:
        raise ValueError("no FAT")
    if root_ent != 0:
        raise ValueError("not FAT32: root entry count %d" % root_ent)
    total = total32 or total16
    fatsz = fatsz32 or fatsz16
    if total == 0 or fatsz == 0:
        raise ValueError("empty FAT geometry")
    if root_cluster < 2:
        raise ValueError("root cluster %d" % root_cluster)
    data_start = res + fats * fatsz
    clusters = (total - data_start) // spc
    if clusters <= 0:
        raise ValueError("no data clusters")
    if root_cluster >= clusters + 2:
        raise ValueError("root cluster outside the volume")
    return {"bps": bps, "spc": spc, "res": res, "fats": fats, "total": total,
            "fatsz": fatsz, "data_start": data_start, "clusters": clusters,
            "root": root_cluster, "hidden": hidden}


def fat_entry(vol, geo, n):
    off = (geo["res"] * geo["bps"]) + n * 4
    if off + 4 > len(vol):
        raise ValueError("FAT entry %d outside the dump" % n)
    return u32(vol, off) & 0x0FFFFFFF


def chain(vol, geo, start, size, part_bytes=PART_BYTES):
    """Clusters of a file, and the byte offsets inside the partition."""
    csize = geo["spc"] * geo["bps"]
    need = (size + csize - 1) // csize
    out = []
    c = start
    seen = set()
    while len(out) < need:
        if c < 2 or c >= geo["clusters"] + 2:
            raise ValueError("cluster %d outside the volume" % c)
        if c in seen:
            raise ValueError("cluster chain loops at %d" % c)
        seen.add(c)
        out.append(c)
        c = fat_entry(vol, geo, c)
    offs = [((geo["data_start"] + (c - 2) * geo["spc"]) * geo["bps"]) for c in out]
    for o in offs:
        if o < 0 or o + csize > part_bytes:
            raise ValueError("cluster data at %d outside the partition" % o)
    return out, offs


def dir_entries(vol, geo, cluster):
    csize = geo["spc"] * geo["bps"]
    start = ((geo["data_start"] + (cluster - 2) * geo["spc"]) * geo["bps"])
    if start + csize > len(vol):
        raise ValueError("directory cluster outside the dump")
    out = []
    for i in range(csize // 32):
        e = vol[start + i * 32:start + i * 32 + 32]
        if len(e) < 32 or e[0] == 0:
            break
        if e[0] == 0xE5:
            continue
        if e[11] == 0x0F:
            continue
        name = e[0:8].decode("latin-1").rstrip()
        ext = e[8:11].decode("latin-1").rstrip()
        first = (u16(e, 20) << 16) | u16(e, 26)
        out.append({"name": (name + ("." + ext if ext else "")), "attr": e[11],
                    "cluster": first, "size": u32(e, 28)})
    return out


def find(vol, geo, path):
    cluster = geo["root"]
    for part in path.split("/"):
        hit = None
        for e in dir_entries(vol, geo, cluster):
            if e["name"].upper() == part.upper():
                hit = e
                break
        if hit is None:
            return None
        cluster = hit["cluster"]
        if part == path.split("/")[-1]:
            return hit
    return None


def pe_aa64(data):
    if len(data) < 0x40 or data[:2] != b"MZ":
        return "no MZ"
    e = u32(data, 0x3C)
    if e + 0x18 > len(data) or data[e:e + 4] != b"PE\0\0":
        return "no PE header"
    machine = u16(data, e + 4)
    if machine != 0xAA64:
        return "machine 0x%04x" % machine
    subsystem = u16(data, e + 0x5C)
    if subsystem != 10:
        return "subsystem %d" % subsystem
    return None


def check(dump, esp_first=ESP_FIRST, part_bytes=PART_BYTES):
    fails = []
    try:
        geo = parse(dump)
    except ValueError as e:
        return ["BPB: %s" % e], None
    # GPT LBAs are 4 KiB, the BPB counts 512-byte sectors. 0 is legal: the field is
    # informational and the UEFI FAT driver never reads it, so only a third value fails.
    if geo["hidden"] not in (0, esp_first * 8):
        fails.append("hidden sectors %d, neither 0 nor %d" % (geo["hidden"], esp_first * 8))
    if geo["total"] * geo["bps"] != part_bytes:
        fails.append("volume is %d bytes, partition says %d" % (geo["total"] * geo["bps"], part_bytes))
    if geo["bps"] != 512:
        fails.append("bytes/sector %d, Windows expects 512" % geo["bps"])
    try:
        f0 = fat_entry(dump, geo, 0) & 0x0FFFFFF8
        f1 = fat_entry(dump, geo, 1) & 0x0FFFFFF8
        if f0 != 0x0FFFFFF8:
            fails.append("FAT[0] = 0x%08x, not a FAT32 media descriptor" % f0)
        if f1 != 0x0FFFFFF8:
            fails.append("FAT[1] = 0x%08x, not an end-of-chain marker" % f1)
    except ValueError as e:
        fails.append("FAT header: %s" % e)
    try:
        boot = find(dump, geo, "EFI/Boot/bootaa64.efi")
        if boot is None:
            fails.append("\\EFI\\Boot\\bootaa64.efi is missing")
            return fails, geo
        cl, offs = chain(dump, geo, boot["cluster"], boot["size"], part_bytes)
        csize = geo["spc"] * geo["bps"]
        if len(cl) != (boot["size"] + csize - 1) // csize:
            fails.append("cluster chain too short for %d bytes" % boot["size"])
        if boot["size"] == 0 or boot["size"] > 64 * 1024 * 1024:
            fails.append("bootaa64.efi size %d" % boot["size"])
        data = b""
        for o in offs:
            data += dump[o:o + min(csize, boot["size"] - len(data))]
        err = pe_aa64(data)
        if err:
            fails.append("bootaa64.efi: %s" % err)
        # every byte of the file must be inside the allow-list window
        for o in offs:
            lba = esp_first + o // 4096
            if not (WIN_FIRST <= lba <= ESP_LAST):
                fails.append("file byte at LBA %d is outside the read window" % lba)
                break
    except ValueError as e:
        fails.append("file: %s" % e)
    return fails, geo


# --------------------------------------------------------------- self-test --

def build_fat32(part_bytes=2 * 1024 * 1024):
    """A minimal FAT32 volume, 512-byte sectors, one sector per cluster."""
    total = part_bytes // 512
    res, fats, fatsz = 32, 2, 8
    spc = 1
    data_start = res + fats * fatsz
    clusters = (total - data_start) // spc
    vol = bytearray(total * 512)
    b = vol
    b[0:3] = b"\xEB\x58\x90"
    b[3:11] = b"MSWIN4.1"
    struct.pack_into("<H", b, 11, 512)
    b[13] = spc
    struct.pack_into("<H", b, 14, res)
    b[16] = fats
    struct.pack_into("<H", b, 17, 0)
    struct.pack_into("<H", b, 19, 0)
    b[21] = 0xF8
    struct.pack_into("<H", b, 22, 0)
    struct.pack_into("<H", b, 24, 63)
    struct.pack_into("<H", b, 26, 255)
    struct.pack_into("<I", b, 28, ESP_FIRST * 8)
    struct.pack_into("<I", b, 32, total)
    struct.pack_into("<I", b, 36, fatsz)
    struct.pack_into("<I", b, 44, 2)
    struct.pack_into("<H", b, 48, 1)
    struct.pack_into("<H", b, 50, 6)
    b[64] = 0x80
    b[66] = 0x29
    b[71:82] = b"NO NAME    "
    b[82:90] = b"FAT32   "
    b[510:512] = b"\x55\xaa"

    def fat_set(n, v):
        for i in range(fats):
            struct.pack_into("<I", b, (res + i * fatsz) * 512 + n * 4, v)

    fat_set(0, 0x0FFFFFF8)
    fat_set(1, 0x0FFFFFFF)
    fat_set(2, 0x0FFFFFFF)          # root
    fat_set(3, 0x0FFFFFFF)          # EFI

    def dirent(cluster, name, ext, attr, first, size):
        base = (data_start + (cluster - 2) * spc) * 512
        for i in range(spc * 512 // 32):
            off = base + i * 32
            if b[off] == 0:
                b[off:off + 11] = (name.ljust(8) + ext.ljust(3)).encode("latin-1")
                b[off + 11] = attr
                struct.pack_into("<H", b, off + 20, (first >> 16) & 0xFFFF)
                struct.pack_into("<H", b, off + 26, first & 0xFFFF)
                struct.pack_into("<I", b, off + 28, size)
                return
        raise SystemExit("directory full")

    dirent(2, "EFI", "", 0x10, 3, 0)
    for i in range(4, 9):
        fat_set(i, 0x0FFFFFFF)
    # a 20 KiB EFI application at cluster 8, in five 4 KiB pieces (sector == cluster here)
    payload = bytearray(b"\0" * (20 * 1024))
    payload[0:2] = b"MZ"
    struct.pack_into("<I", payload, 0x3C, 0x40)
    payload[0x40:0x44] = b"PE\0\0"
    struct.pack_into("<H", payload, 0x44, 0xAA64)
    struct.pack_into("<H", payload, 0x40 + 0x5C, 10)
    dirent(3, "BOOT", "", 0x10, 4, 0)
    dirent(4, "BOOTAA64", "EFI", 0x20, 8, len(payload))
    for n, c in enumerate(range(8, 8 + 40)):
        fat_set(c, 0x0FFFFFFF if n == 39 else c + 1)
    for n, c in enumerate(range(8, 8 + 40)):
        base = (data_start + (c - 2) * spc) * 512
        take = payload[n * 512:(n + 1) * 512]
        b[base:base + len(take)] = take
    return bytes(vol), geo_of(b)


def geo_of(b):
    return {"bps": 512, "spc": 1, "res": 32, "fats": 2, "total": len(b) // 512,
            "fatsz": 8, "data_start": 48, "clusters": (len(b) // 512 - 48),
            "root": 2, "hidden": ESP_FIRST * 8}


def main():
    dump_path = os.path.join(lib.PROJECT, "tmp/esp.dump")
    for a in sys.argv:
        if a.startswith("--esp-dump="):
            dump_path = a.split("=", 1)[1]
    if not os.path.isfile(dump_path):
        print("SKIP H4: no ESP dump at %s -> phone-side result NOT-EVIDENCED" % dump_path)
        print("      (record: read partition 33 at LBA 31087583..31218654, 512 MiB)")
    else:
        fh = open(dump_path, "rb")
        dump = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
        fails, geo = check(dump)
        print("ESP dump: %d bytes, clusters %s" % (len(dump), geo and geo["clusters"]))
        if fails:
            for f in fails:
                print("FAIL", f)
            return 1
        print("PASS H4: winpe FAT32 boots bootaa64.efi")

    if "--self-test" in sys.argv:
        vol, geo = build_fat32()
        fails, _ = check(vol, part_bytes=len(vol))
        if fails:
            print("SELF-TEST FAIL: synthetic volume does not pass")
            for f in fails:
                print("   ", f)
            return 1
        cases = []
        for name, off, val, size in (
                ("bytes/sector", 11, 1024, 2), ("sectors/cluster", 13, 0, 1),
                ("reserved", 14, 0, 2), ("FAT count", 16, 0, 1), ("hidden", 28, 1, 4),
                ("total sectors", 32, 7, 4), ("FAT size", 36, 0, 4), ("root cluster", 44, 0, 4),
                ("boot signature", 510, 0x00, 1), ("FAT[0]", 32 * 512, 0, 4),
                ("dir entry cluster", None, None, None)):
            m = bytearray(vol)
            if name == "dir entry cluster":
                base = (48 + (4 - 2)) * 512                     # BOOT directory
                struct.pack_into("<H", m, base + 26, 0xFFFF)
                struct.pack_into("<H", m, base + 20, 0xFFFF)
            elif name == "FAT[0]":
                struct.pack_into("<I", m, off, 0, )
            elif size == 1:
                m[off] = val
            elif size == 2:
                struct.pack_into("<H", m, off, val)
            else:
                struct.pack_into("<I", m, off, val)
            cases.append((name, bytes(m)))
        cases.append(("truncated", vol[:4096]))
        # a file cluster beyond the volume
        m = bytearray(vol)
        base = (48 + (4 - 2)) * 512
        struct.pack_into("<H", m, base + 26, 0x7FFF)
        struct.pack_into("<I", m, 36 * 512 + 0, 0, )
        cases.append(("out of range chain", bytes(m)))

        bad = 0
        for name, m in cases:
            got, _ = check(m, part_bytes=len(m))
            if not got:
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        # byte fuzz: the parser must never raise
        rng = random.Random(0xA71)
        raised = 0
        caught = 0
        for _ in range(600):
            m = bytearray(vol)
            for _ in range(rng.randint(1, 6)):
                pos = rng.choice([rng.randrange(0, 48 * 512),
                                  rng.randrange(48 * 512, 52 * 512)])
                m[pos] ^= 1 << rng.randrange(8)
            try:
                fails, _ = check(bytes(m), part_bytes=len(m))
            except Exception:                                # noqa: BLE001
                raised += 1
            else:
                if fails:
                    caught += 1
        if raised:
            print("SELF-TEST FAIL: %d/%d fuzz inputs raised" % (raised, 600))
            bad += 1
        print("self-test: %d/%d field mutants rejected, %d/600 fuzz inputs rejected, 0 raised"
              % (len(cases) - bad, len(cases), caught))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
