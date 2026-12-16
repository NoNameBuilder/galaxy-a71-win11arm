#!/usr/bin/env python3
"""Build a Windows UEFI BCD hive for the A71 GPT from the BCDfresh template.

The template is the minimal Windows UEFI BCD (one Boot Manager object, one
OS Loader object).  Only the GPT disk GUID and the partition GUIDs change:

  loader device / osdevice   11000001 / 21000001  -> win   partition GUID
  boot manager device        11000001             -> winpe (ESP) GUID
  every disk GUID                                 -> GPT disk GUID

Byte lengths are unchanged, so the registry hive stays valid.

Usage:
  scripts/make-bcd.py --gpt tmp/gpt4k.bin --template FILE --out BCD
"""
import argparse
import struct
import sys
from pathlib import Path

# Template GUIDs (BCDfresh, pybcd test/) in on-disk (bytes_le) order.
TPL_DISK = bytes.fromhex("4720b367fabe224b906c207b4b651b93")
TPL_WIN = bytes.fromhex("aa4498cd2a408d439efdb8f24a474cd6")
TPL_ESP = bytes.fromhex("c22dab22a4c9724b8042cd9a1365c79b")
# element 11000001/21000001 tag inside the template hive
GUID_LEN = 16


class Fail(Exception):
    pass


def parse_gpt(gpt_bytes):
    """Return (disk_guid_le, {name: guid_le}) from a primary GPT dump."""
    if len(gpt_bytes) < 8192:
        raise Fail("GPT dump too small")
    hdr = gpt_bytes[4096:4096 + 92]
    if hdr[:8] != b"EFI PART":
        raise Fail("no EFI PART signature")
    disk_guid = hdr[56:72]
    first_lba, num_entries, entry_size = struct.unpack_from("<QII", hdr, 72)
    entries_off = first_lba * 4096
    part_guid = {}
    for i in range(num_entries):
        off = entries_off + i * entry_size
        e = gpt_bytes[off:off + entry_size]
        if len(e) < entry_size:
            break
        if e[:16] == b"\0" * 16:
            continue
        name = e[56:128].decode("utf-16le").rstrip("\0")
        part_guid[name] = e[16:32]
    if "win" not in part_guid or "winpe" not in part_guid:
        raise Fail("GPT lacks win or winpe entry")
    return disk_guid, part_guid


def build(template, disk_guid, win_guid, esp_guid):
    data = bytearray(template)
    res = {
        TPL_DISK: (disk_guid, 3),
        TPL_WIN: (win_guid, 2),
        TPL_ESP: (esp_guid, 1),
    }
    for old, (new, want) in res.items():
        if len(new) != GUID_LEN:
            raise Fail("bad GUID length")
        n = data.count(old)
        if n != want:
            raise Fail(f"template GUID {old.hex()} found {n} times, want {want}")
        data = data.replace(old, new)
    return bytes(data)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gpt", required=True)
    ap.add_argument("--template", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--disk-guid", help="override disk GUID (32 hex, bytes_le)")
    ap.add_argument("--win-guid", help="override win GUID (32 hex, bytes_le)")
    ap.add_argument("--esp-guid", help="override ESP GUID (32 hex, bytes_le)")
    a = ap.parse_args()
    try:
        disk, parts = parse_gpt(Path(a.gpt).read_bytes())
        if a.disk_guid:
            disk = bytes.fromhex(a.disk_guid)
        win = bytes.fromhex(a.win_guid) if a.win_guid else parts["win"]
        esp = bytes.fromhex(a.esp_guid) if a.esp_guid else parts["winpe"]
        tpl = Path(a.template).read_bytes()
        out = build(tpl, disk, win, esp)
        Path(a.out).write_bytes(out)
    except (Fail, OSError, ValueError) as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 1
    print(f"wrote {a.out} ({len(out)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
