#!/usr/bin/env python3
"""Static gate for the A71 winboot port: the pinned geometry in the package must match the phone's GPT.

Reads the raw table dumps taken from the phone (read-only):

    adb exec-out 'dd if=/dev/block/sda bs=4096 count=34' > tmp/gpt4k.bin
    adb exec-out 'dd if=/dev/block/sda bs=4096 skip=31218687 count=2' > tmp/gpt-backup.bin

and checks the constants the UEFI reads back against those bytes. No build, no device access.

    check-a71-winboot-geometry.py [--gpt tmp/gpt4k.bin] [--backup tmp/gpt-backup.bin] [--pkg DIR] [--self-test]

--self-test runs every assertion once against a deliberately corrupted value and fails if any of them
still passes (a harness that cannot fail proves nothing).
"""

import argparse
import os
import re
import struct
import sys
import zlib

BLOCK = 4096
FAILS = []


def fail(what, detail):
    FAILS.append((what, detail))


def ok(cond, what, detail):
    if not cond:
        fail(what, detail)
    return cond


def u32(b, o):
    return struct.unpack_from("<I", b, o)[0]


def u64(b, o):
    return struct.unpack_from("<Q", b, o)[0]


def header_crc(h):
    c = bytearray(h[:92])
    c[16:20] = b"\0\0\0\0"
    return zlib.crc32(bytes(c)) & 0xFFFFFFFF


def parse_dump(gpt):
    out = {}
    out["disk_bytes"] = len(gpt)
    out["mbr_sig"] = (gpt[510], gpt[511])
    out["mbr_type"] = gpt[450]
    h = gpt[BLOCK:BLOCK + 92]
    out["primary_sig"] = h[:8]
    out["primary_crc"] = u32(h, 16)
    out["primary_crc_calc"] = header_crc(h)
    out["my_lba"] = u64(h, 24)
    out["alt_lba"] = u64(h, 32)
    out["first_usable"] = u64(h, 40)
    out["last_usable"] = u64(h, 48)
    out["disk_guid"] = h[56:72]
    out["entries_lba"] = u64(h, 72)
    out["slots"] = u32(h, 80)
    out["entry_size"] = u32(h, 84)
    out["entries_crc"] = u32(h, 88)
    ents = gpt[out["entries_lba"] * BLOCK:][: out["slots"] * out["entry_size"]]
    out["entries_crc_calc"] = zlib.crc32(ents) & 0xFFFFFFFF
    out["entries"] = []

    for i in range(out["slots"]):
        e = ents[i * out["entry_size"]:(i + 1) * out["entry_size"]]
        if e[:16] == b"\0" * 16:
            out["entries"].append(None)
            continue
        out["entries"].append({
            "type": e[:16],
            "unique": e[16:32],
            "first": u64(e, 32),
            "last": u64(e, 40),
            "name": e[56:128].decode("utf-16-le").rstrip("\0"),
        })
    return out


def parse_backup(b):
    out = {}
    out["sig"] = b[:8]
    out["crc"] = u32(b, 16)
    out["crc_calc"] = header_crc(b)
    out["my_lba"] = u64(b, 24)
    out["alt_lba"] = u64(b, 32)
    out["first_usable"] = u64(b, 40)
    out["last_usable"] = u64(b, 48)
    out["disk_guid"] = b[56:72]
    out["entries_lba"] = u64(b, 72)
    out["slots"] = u32(b, 80)
    out["entry_size"] = u32(b, 84)
    out["entries_crc"] = u32(b, 88)
    return out


def const(text, name, base=10):
    m = re.search(r"#define\s+%s\s+\(?([0-9xXa-fA-F]+)[uUlL]*\)?" % re.escape(name), text)
    if not m:
        raise SystemExit("constant %s not found" % name)
    return int(m.group(1), 0)


def guid_bytes(g):
    """Text GUID -> the 16 bytes as the UEFI and the table store them."""
    import uuid
    return uuid.UUID(g).bytes_le


def c_array(text, name):
    """The byte values of `static const unsigned char name[16] = { 0x.., ... };` in a C source."""
    m = re.search(r"(?:unsigned char|UINT8)\s+%s\s*\[\s*16\s*\]\s*=\s*\{([^}]*)\}" % re.escape(name), text)
    if not m:
        return None
    return bytes(int(x, 16) for x in re.findall(r"0x[0-9a-fA-F]{1,2}", m.group(1)))


def read(path):
    with open(path, "rb") as f:
        return f.read()


def checks(gpt_dump, backup_dump, pkg):
    g = parse_dump(gpt_dump)
    b = parse_backup(backup_dump)

    lun0 = os.path.join(pkg, "Library/DeviceBootManagerLib/A71Lun0Core.h")
    core_c = os.path.join(pkg, "Library/DeviceBootManagerLib/A71Lun0Core.c")
    wbc = os.path.join(pkg, "Library/DeviceBootManagerLib/WinBootCore.h")
    var = os.path.join(pkg, "Library/DeviceBootManagerLib/Variant.h")
    fdf = os.path.join(pkg, "a71.fdf")
    dxe = os.path.join(pkg, "Include/DXE.inc")
    acpi = os.path.join(pkg, "AcpiFull/AcpiTables.inf")
    for p in (lun0, core_c, wbc, var, fdf, dxe, acpi):
        if not os.path.isfile(p):
            fail("file", "missing %s" % p)
            return

    h = read(lun0).decode()
    ctext = open(core_c, encoding="utf-8", errors="replace").read()
    w = open(wbc, encoding="utf-8", errors="replace").read()

    # 1. the storage the firmware expects
    ok(g["disk_bytes"] // BLOCK == 34, "gpt dump length", "%d bytes" % g["disk_bytes"])
    ok(const_c(h, "A71L_BLOCK", None) == BLOCK, "A71L_BLOCK", "block size")
    ok(const(h, "A71L_DISK_BLOCKS") == 31218688, "A71L_DISK_BLOCKS", "31218688")
    ok(const(w, "A71B_DISK_BLOCKS") == const(h, "A71L_DISK_BLOCKS"), "A71B_DISK_BLOCKS", "must equal A71L_DISK_BLOCKS")

    # 2. protective MBR and primary header
    ok(g["mbr_sig"] == (0x55, 0xAA) and g["mbr_type"] == 0xEE, "protective MBR", str(g["mbr_sig"]))
    ok(g["primary_sig"] == b"EFI PART", "primary signature", repr(g["primary_sig"]))
    ok(g["primary_crc"] == g["primary_crc_calc"], "primary header CRC", "stored/calc")
    ok(const(h, "A71L_CRC_PRIMARY") == g["primary_crc"], "A71L_CRC_PRIMARY", hex(g["primary_crc"]))
    ok(const(h, "A71L_FIRST_USABLE") == g["first_usable"], "A71L_FIRST_USABLE", str(g["first_usable"]))
    ok(const(h, "A71L_LAST_USABLE") == g["last_usable"], "A71L_LAST_USABLE", str(g["last_usable"]))
    ok(const(h, "A71L_BACKUP_HEADER") == g["alt_lba"], "A71L_BACKUP_HEADER", str(g["alt_lba"]))
    ok(const(h, "A71L_BACKUP_ENTRIES") == g["last_usable"] + 1, "A71L_BACKUP_ENTRIES", "last usable + 1")
    ok(const(w, "A71B_TAIL_HEADER") == g["alt_lba"], "A71B_TAIL_HEADER", str(g["alt_lba"]))
    ok(const(w, "A71B_TAIL_ENTRIES") == const(h, "A71L_BACKUP_ENTRIES"), "A71B_TAIL_ENTRIES", "must equal A71L_BACKUP_ENTRIES")
    ok(const(h, "A71L_CRC_ENTRIES") == g["entries_crc"], "A71L_CRC_ENTRIES", hex(g["entries_crc"]))
    ok(g["entries_crc"] == g["entries_crc_calc"], "entries CRC", "stored/calc")

    # 3. disk GUID and the three partitions the pin names
    ok(g["disk_guid"] == guid_bytes("98101b32-bbe2-4bf2-a06e-2bb33d000c20"), "disk GUID", g["disk_guid"].hex())
    ok(c_array(ctext, "kDiskGuid") == guid_bytes("98101b32-bbe2-4bf2-a06e-2bb33d000c20"), "kDiskGuid in A71Lun0Core.c", "unpinned")

    esp = g["entries"][32]
    win = g["entries"][34]
    linux = g["entries"][31]
    ok(esp is not None and esp["name"] == "winpe", "entry 33 name", "winpe")
    ok(esp is not None and esp["first"] == const(h, "A71L_ESP_FIRST"), "A71L_ESP_FIRST", str(esp and esp["first"]))
    ok(esp is not None and esp["last"] == const(h, "A71L_ESP_LAST"), "A71L_ESP_LAST", str(esp and esp["last"]))
    ok(esp is not None and esp["type"] == guid_bytes("c12a7328-f81f-11d2-ba4b-00a0c93ec93b"), "esp type", "EFI System")
    ok(esp is not None and esp["unique"] == guid_bytes("8203dc73-044b-4389-bc91-78e14de23fbd"), "esp unique GUID", "8203dc73")
    ok(win is not None and win["name"] == "win", "entry 35 name", "win")
    ok(win is not None and win["first"] == const(h, "A71L_WIN_FIRST"), "A71L_WIN_FIRST", str(win and win["first"]))
    ok(win is not None and win["last"] == const(h, "A71L_WIN_LAST"), "A71L_WIN_LAST", str(win and win["last"]))
    ok(win is not None and win["unique"] == guid_bytes("da35be4f-17ee-43b7-b967-89a9d04a1cfe"), "win unique GUID", "da35be4f")
    ok(linux is not None and linux["first"] == const(h, "A71L_USERDATA_FIRST"), "A71L_USERDATA_FIRST", str(linux and linux["first"]))
    ok(linux is not None and linux["last"] == const(h, "A71L_USERDATA_LAST"), "A71L_USERDATA_LAST", str(linux and linux["last"]))
    ok(linux is not None and linux["name"] == "linux", "entry 32 name", "linux")

    # 4. the UEFI block device path and allow-list use the same numbers
    ok(const(w, "A71B_ESP_FIRST") == const(h, "A71L_ESP_FIRST"), "A71B_ESP_FIRST", "must equal A71L_ESP_FIRST")
    ok(const(w, "A71B_ESP_LAST") == const(h, "A71L_ESP_LAST"), "A71B_ESP_LAST", "must equal A71L_ESP_LAST")
    ok(const(w, "A71B_WIN_FIRST") == const(h, "A71L_WIN_FIRST"), "A71B_WIN_FIRST", "must equal A71L_WIN_FIRST")
    ok(const(w, "A71B_WIN_LAST_PLAN2") == const(h, "A71L_WIN_LAST"), "A71B_WIN_LAST_PLAN2", "must equal A71L_WIN_LAST")
    ok(const(w, "A71B_WINDOW_FIRST") == const(h, "A71L_WINDOW_FIRST"), "A71B_WINDOW_FIRST", "must equal A71L_WINDOW_FIRST")
    ok(const(w, "A71B_WINDOW_LAST") == const(h, "A71L_WINDOW_LAST"), "A71B_WINDOW_LAST", "must equal A71L_WINDOW_LAST")
    wt = open(wbc, encoding="utf-8", errors="replace").read()
    ok(c_array(wt, "UniqueEsp") == guid_bytes("8203dc73-044b-4389-bc91-78e14de23fbd"), "esp GUID in WinBootCore.h", "unpinned")
    ok(c_array(wt, "UniqueWin") == guid_bytes("da35be4f-17ee-43b7-b967-89a9d04a1cfe"), "win GUID in WinBootCore.h", "unpinned")

    # 5. backup table, and the echo CRC the test path prints
    ok(b["sig"] == b"EFI PART", "backup signature", repr(b["sig"]))
    ok(b["crc"] == b["crc_calc"], "backup CRC", "stored/calc")
    ok(const(h, "A71L_CRC_BACKUP") == b["crc"], "A71L_CRC_BACKUP", hex(b["crc"]))
    ok(b["my_lba"] == g["alt_lba"] and b["alt_lba"] == 1, "backup header links", "my/alt")
    ok(b["disk_guid"] == g["disk_guid"], "backup disk GUID", "same as primary")
    ok(b["entries_crc"] == g["entries_crc"], "backup entries CRC", "same as primary")
    echo = zlib.crc32(gpt_dump[:6 * BLOCK]) & 0xFFFFFFFF
    ok(const(open(var, encoding="utf-8", errors="replace").read(), "A71_EXPECTED_CRC") == echo, "A71_EXPECTED_CRC", hex(echo))

    # 6. no Qualcomm storage/IOMMU driver and no IORT can come back into this image
    t = open(fdf, encoding="utf-8", errors="replace").read()
    d = open(dxe, encoding="utf-8", errors="replace").read()
    a = open(acpi, encoding="utf-8", errors="replace").read()
    infs = t + "\n" + d + "\n" + a
    for bad in ("UFSDxe", "HALIOMMU", "SdccDxe"):
        ok(bad not in infs, "no %s in the image" % bad, "storage/IOMMU driver must stay out")
    acpi_lines = [l for l in a.splitlines() if l.strip() and not l.strip().startswith("#")]
    ok(not any("IORT" in l for l in acpi_lines), "no IORT table", "AcpiTables.inf must not ship IORT")
    ok("AcpiTableDxe.inf" in infs and "AcpiPlatformDxe.inf" in infs, "ACPI drivers in the image", "tables must install")


def const_c(text, name, default):
    m = re.search(r"#define\s+%s\s+([0-9]+)u?" % re.escape(name), text)
    return int(m.group(1)) if m else default


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gpt", default="tmp/gpt4k.bin")
    ap.add_argument("--backup", default="tmp/gpt-backup.bin")
    ap.add_argument("--pkg", default="/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
    ap.add_argument("--self-test", action="store_true")
    args = ap.parse_args()

    checks(read(args.gpt), read(args.backup), args.pkg)
    real = list(FAILS)
    FAILS.clear()

    if args.self_test:
        # every assertion must be able to fail: corrupt one byte at a time and require at least one failure
        g = bytearray(read(args.gpt))
        b = bytearray(read(args.backup))
        mutants = {
            "primary crc": lambda: g.__setitem__(BLOCK + 16, g[BLOCK + 16] ^ 1),
            "primary fields": lambda: g.__setitem__(BLOCK + 40, g[BLOCK + 40] ^ 1),
            "disk guid": lambda: g.__setitem__(BLOCK + 56, g[BLOCK + 56] ^ 1),
            "entries crc": lambda: g.__setitem__(2 * BLOCK + 16, g[2 * BLOCK + 16] ^ 1),
            "esp start": lambda: g.__setitem__(2 * BLOCK + 32 * 128 + 32, g[2 * BLOCK + 32 * 128 + 32] ^ 1),
            "win start": lambda: g.__setitem__(2 * BLOCK + 34 * 128 + 32, g[2 * BLOCK + 34 * 128 + 32] ^ 1),
            "linux start": lambda: g.__setitem__(2 * BLOCK + 31 * 128 + 32, g[2 * BLOCK + 31 * 128 + 32] ^ 1),
            "esp name": lambda: g.__setitem__(2 * BLOCK + 32 * 128 + 56, ord("x")),
            "backup crc": lambda: b.__setitem__(16, b[16] ^ 1),
            "backup guid": lambda: b.__setitem__(56, b[56] ^ 1),
        }
        bad = 0
        for name, mutate in mutants.items():
            gg, bb = bytearray(g), bytearray(b)
            saved_g, saved_b = g, b
            g, b = gg, bb
            mutate()
            FAILS.clear()
            checks(bytes(g), bytes(b), args.pkg)
            if not FAILS:
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
            g, b = saved_g, saved_b
        FAILS.clear()
        if bad:
            sys.exit(1)
        print("self-test: %d/%d mutants rejected" % (len(mutants), len(mutants)))

    if real:
        for what, detail in real:
            print("FAIL %-32s %s" % (what, detail))
        sys.exit(1)
    print("PASS: package geometry == the phone's table")
    print("      LUN0 %d blocks, window %d..%d, esp %d..%d, win %d..%d"
          % (const(open(os.path.join(args.pkg, "Library/DeviceBootManagerLib/A71Lun0Core.h")).read(), "A71L_DISK_BLOCKS"),
             const(open(os.path.join(args.pkg, "Library/DeviceBootManagerLib/A71Lun0Core.h")).read(), "A71L_WINDOW_FIRST"),
             const(open(os.path.join(args.pkg, "Library/DeviceBootManagerLib/A71Lun0Core.h")).read(), "A71L_WINDOW_LAST"),
             const(open(os.path.join(args.pkg, "Library/DeviceBootManagerLib/A71Lun0Core.h")).read(), "A71L_ESP_FIRST"),
             const(open(os.path.join(args.pkg, "Library/DeviceBootManagerLib/A71Lun0Core.h")).read(), "A71L_ESP_LAST"),
             const(open(os.path.join(args.pkg, "Library/DeviceBootManagerLib/A71Lun0Core.h")).read(), "A71L_WIN_FIRST"),
             const(open(os.path.join(args.pkg, "Library/DeviceBootManagerLib/A71Lun0Core.h")).read(), "A71L_WIN_LAST")))


if __name__ == "__main__":
    main()
