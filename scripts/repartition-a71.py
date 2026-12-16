#!/usr/bin/env python3
"""Split the A71's win+ESP region into a bigger win and a 512 MiB ESP.

Reads the phone's GPT dumps (tmp/gpt4k.bin, tmp/gpt-backup.bin), moves the
boundary between partition 35 (win) and partition 33 (winpe/ESP), recomputes
both entry arrays and both headers, and prints the constants the firmware
pins. Default is a dry-run; `--out DIR` writes the six new 4096-byte blocks
there: LBA 1, 2, 3, 31,218,655, 31,218,656 and 31,218,687.

The 36-entry array is 4608 bytes, so each copy spans two blocks: entries
0..31 in the first block and entries 32..35 plus zero padding in the second.
Headers are 92 bytes plus zero padding to one 4096-byte block.

Layout after the change (4 KiB blocks):

    win  20,937,474 .. 31,087,582   10,150,109 blocks  39,648 MiB
    ESP  31,087,583 .. 31,218,654      131,072 blocks     512 MiB

The guard window (win.first .. ESP.last) is unchanged.
"""
import argparse
import os
import struct
import sys
import zlib

BLOCK = 4096
ENTRY = 128
COUNT = 36
WIN_FIRST = 20937474
REGION_LAST = 31218654
ESP_BLOCKS = 131072
BACKUP_ENTRIES_LBA = 31218655
BACKUP_HEADER_LBA = 31218687


def crc(b):
    return zlib.crc32(b) & 0xFFFFFFFF


def parse(dump, backup_entries=None, backup_header=None):
    hdr = dump[BLOCK:2 * BLOCK]
    if hdr[:8] != b"EFI PART":
        raise SystemExit("no EFI PART in the primary header")
    if struct.unpack_from("<I", hdr, 12)[0] != 92:
        raise SystemExit("unexpected header size")
    ents_lba = struct.unpack_from("<Q", hdr, 72)[0]
    n, sz = struct.unpack_from("<II", hdr, 80)[0], struct.unpack_from("<I", hdr, 84)[0]
    if (n, sz) != (COUNT, ENTRY) or n * sz != 4608:
        raise SystemExit("unexpected entry geometry %d/%d" % (n, sz))
    off = ents_lba * BLOCK
    entries = dump[off:off + COUNT * ENTRY]
    prim = bytearray(hdr[:struct.unpack_from("<I", hdr, 12)[0]])
    stored = struct.unpack_from("<I", prim, 16)[0]
    prim[16:20] = b"\0\0\0\0"
    if crc(prim) != stored:
        raise SystemExit("primary header CRC mismatch")
    if crc(entries) != struct.unpack_from("<I", hdr, 88)[0]:
        raise SystemExit("primary entries CRC mismatch")
    return hdr, entries


def ids(entries):
    out = []
    for i in range(COUNT):
        e = entries[i * ENTRY:(i + 1) * ENTRY]
        if e[:16] == b"\0" * 16:
            continue
        first, last = struct.unpack_from("<QQ", e, 32)
        name = e[56:128].decode("utf-16-le").rstrip("\0")
        out.append((i + 1, name, first, last))
    return out


def rebuild(entries, esp_blocks):
    new = bytearray(entries)
    win_last = REGION_LAST - esp_blocks
    esp_first = win_last + 1
    for i in range(COUNT):
        e = bytearray(new[i * ENTRY:(i + 1) * ENTRY])
        if e[:16] == b"\0" * 16:
            continue
        name = e[56:128].decode("utf-16-le").rstrip("\0")
        if i + 1 == 35 and name == "win":
            struct.pack_into("<Q", e, 40, win_last)
        elif i + 1 == 33 and name in ("winpe", "ESP"):
            struct.pack_into("<Q", e, 32, esp_first)
            struct.pack_into("<Q", e, 40, REGION_LAST)
            # the name stays "winpe": the firmware compares it, and renaming it
            # would need a firmware change for no gain
        new[i * ENTRY:(i + 1) * ENTRY] = e
    return new, win_last, esp_first


def header(template, my_lba, alt_lba, entries_lba, entries, is_backup):
    h = bytearray(template[:92])
    struct.pack_into("<Q", h, 24, my_lba)
    struct.pack_into("<Q", h, 32, alt_lba)
    struct.pack_into("<Q", h, 72, entries_lba)
    struct.pack_into("<I", h, 88, crc(entries))
    h[16:20] = b"\0\0\0\0"
    struct.pack_into("<I", h, 16, crc(h))
    block = bytearray(BLOCK)
    block[:len(h)] = h
    return bytes(block)


def entries_blocks(entries):
    """Split the 4608-byte entry array into two complete, zero-padded blocks."""
    first = bytearray(BLOCK)
    second = bytearray(BLOCK)
    first[:BLOCK] = entries[:BLOCK]
    tail = entries[BLOCK:]
    second[:len(tail)] = tail
    return bytes(first), bytes(second)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gpt", default="tmp/gpt4k.bin")
    ap.add_argument("--backup", default="tmp/gpt-backup.bin")
    ap.add_argument("--esp-blocks", type=int, default=ESP_BLOCKS)
    ap.add_argument("--out")
    a = ap.parse_args()

    dump = open(a.gpt, "rb").read()
    hdr, entries = parse(dump)
    before = ids(entries)
    new, win_last, esp_first = rebuild(entries, a.esp_blocks)
    after = ids(new)

    print("before:")
    for i, n, f, l in before[-4:]:
        print("  %2d %-6s %11d..%-11d %6d MiB" % (i, n, f, l, (l - f + 1) * BLOCK // (1 << 20)))
    print("after:")
    for i, n, f, l in after[-4:]:
        print("  %2d %-6s %11d..%-11d %6d MiB" % (i, n, f, l, (l - f + 1) * BLOCK // (1 << 20)))

    if any(n == "win" and f == WIN_FIRST and l == win_last for _, n, f, l in after) is False:
        raise SystemExit("win was not found or not moved")

    prim = header(hdr, 1, BACKUP_HEADER_LBA, 2, new, False)
    back = header(hdr, BACKUP_HEADER_LBA, 1, BACKUP_ENTRIES_LBA, new, True)
    ent2, ent3 = entries_blocks(new)

    print("entries CRC32 0x%08x" % crc(new))
    print("primary CRC32 0x%08x" % struct.unpack_from("<I", prim, 16)[0])
    print("backup  CRC32 0x%08x" % struct.unpack_from("<I", back, 16)[0])

    if a.out:
        os.makedirs(a.out, exist_ok=True)
        files = {
            "lba1-primary-header.bin": prim,
            "lba2-primary-entries.bin": ent2,
            "lba3-primary-entries.bin": ent3,
            "lba31218655-backup-entries.bin": ent2,
            "lba31218656-backup-entries.bin": ent3,
            "lba31218687-backup-header.bin": back,
        }
        for name, data in files.items():
            assert len(data) == BLOCK
            open(os.path.join(a.out, name), "wb").write(data)
        print("wrote %d blocks (%d bytes) to %s" % (len(files), len(files) * BLOCK, a.out))
    else:
        print("dry-run: nothing written (pass --out DIR)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
