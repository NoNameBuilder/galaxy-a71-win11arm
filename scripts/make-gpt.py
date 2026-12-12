#!/usr/bin/env python3
"""Create a GPT disk image: ESP + Windows partitions, CRC-correct.

Pure stdlib. Partitions stay zeroed; build.sh populates them.
ponytail: zero-filled partitions, add content copy when ISO present.
"""
import argparse, struct, uuid, zlib
from pathlib import Path

SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")

def crc(b):
    return zlib.crc32(b) & 0xFFFFFFFF

def entry(typ, uniq, first, last, name):
    enc = name.encode("utf-16-le")
    if len(enc) > 72 or "\0" in name:
        raise ValueError(f"GPT entry name too long (>36 UTF-16 code units) or contains NUL: {name!r}")
    e = struct.pack("<16s16sQQQ", typ.bytes_le, uniq.bytes_le, first, last, 0)
    return e + enc.ljust(72, b"\0")

def header(my_lba, alt_lba, ent_lba, disk_guid, ent_crc, total):
    h = struct.pack("<8sIIIIQQQQ16sQIII", b"EFI PART", 0x00010000, 92, 0, 0,
                    my_lba, alt_lba, 34, total - 34, disk_guid.bytes_le,
                    ent_lba, 32, 128, ent_crc)
    h = h.ljust(92, b"\0")
    return h[:16] + struct.pack("<I", crc(h)) + h[20:]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--size-mib", type=int, required=True)
    ap.add_argument("--esp-mib", type=int, default=512)
    a = ap.parse_args()
    if a.esp_mib < 1:
        raise SystemExit(f"esp-mib must be >= 1: {a.esp_mib}")
    if a.size_mib < 0:
        raise SystemExit(f"image too small: {a.size_mib} MiB")
    total = a.size_mib * 1024 * 1024 // SECTOR
    gap = 34
    esp_first, esp_last = gap, gap + a.esp_mib * 2048 - 1
    win_first, win_last = esp_last + 1, total - gap - 1
    if win_last <= win_first:
        raise SystemExit(f"image too small: {a.size_mib} MiB")
    if max(esp_last, win_first, win_last, total - 1) > 0xFFFFFFFFFFFFFFFF:
        raise SystemExit(f"image too large: {a.size_mib} MiB esp-mib {a.esp_mib}")
    entries = entry(ESP_TYPE, uuid.uuid4(), esp_first, esp_last, "ESP")
    entries += entry(WIN_TYPE, uuid.uuid4(), win_first, win_last, "Windows")
    entries = entries.ljust(128 * 32, b"\0")
    ecrc = crc(entries)
    guid = uuid.uuid4()
    p = Path(a.out)
    try:
        p.parent.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise SystemExit(f"cannot create output parent dir {p.parent}: {e}")
    try:
        with open(p, "wb") as f:
            f.truncate(total * SECTOR)
            f.seek(446)
            f.write(bytes([0x00, 0x00, 0x02, 0x00, 0xEE, 0xFF, 0xFF, 0xFF]) + struct.pack("<II", 1, min(total - 1, 0xFFFFFFFF)))
            f.write(b"\0" * 48 + b"\x55\xaa")
            f.seek(SECTOR)
            f.write(header(1, total - 1, 2, guid, ecrc, total))
            f.seek(2 * SECTOR)
            f.write(entries)
            f.seek((total - 33) * SECTOR)
            f.write(entries)
            f.seek((total - 1) * SECTOR)
            f.write(header(total - 1, 1, total - 33, guid, ecrc, total))
    except (OSError, OverflowError) as e:
        raise SystemExit(f"cannot write output {p}: {e}")
    print(f"{p}: {a.size_mib} MiB ESP=[{esp_first},{esp_last}] Windows=[{win_first},{win_last}]")

if __name__ == "__main__":
    main()
