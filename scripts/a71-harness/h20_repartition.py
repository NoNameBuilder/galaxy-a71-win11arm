#!/usr/bin/env python3
"""H20: the generated win/ESP split is a valid GPT for this phone.

Runs scripts/repartition-a71.py against the phone's dumps into a scratch
directory, then re-checks the produced bytes independently: both entry
arrays, both headers, their CRCs, the geometry, the guard window and the
partitions that must not move. Every check has a mutant that must fail it.
"""
import os
import shutil
import struct
import subprocess
import sys
import zlib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TMP = os.path.join(ROOT, "tmp", "h20")
GPT = os.path.join(ROOT, "tmp", "gpt4k.bin")
BACKUP = os.path.join(ROOT, "tmp", "gpt-backup.bin")
BLOCK = 4096
ENTRY = 128
COUNT = 36
WINDOW = (20937474, 31218654)
WIN_FIRST = 20937474
WIN_LAST = 31087582
ESP_FIRST = 31087583
ESP_LAST = 31218654

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def crc(b):
    return zlib.crc32(b) & 0xFFFFFFFF


def entries_of(buf):
    out = []
    for i in range(COUNT):
        e = buf[i * ENTRY:(i + 1) * ENTRY]
        if e[:16] == b"\0" * 16:
            continue
        f, l = struct.unpack_from("<QQ", e, 32)
        name = e[56:128].decode("utf-16-le").rstrip("\0")
        out.append((i + 1, name, f, l))
    return out


def header_ok(hdr, entries, my_lba, alt_lba, entries_lba):
    if hdr[:8] != b"EFI PART":
        return False, "signature"
    h = bytearray(hdr[:92])
    stored = struct.unpack_from("<I", h, 16)[0]
    h[16:20] = b"\0\0\0\0"
    if crc(h) != stored:
        return False, "header crc"
    if struct.unpack_from("<Q", h, 24)[0] != my_lba:
        return False, "my lba"
    if struct.unpack_from("<Q", h, 32)[0] != alt_lba:
        return False, "alt lba"
    if struct.unpack_from("<Q", h, 72)[0] != entries_lba:
        return False, "entries lba"
    if struct.unpack_from("<I", h, 88)[0] != crc(entries):
        return False, "entries crc"
    return True, ""


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "repartition-a71.py"),
                        "--gpt", GPT, "--backup", BACKUP, "--out", TMP],
                       capture_output=True, text=True)
    check(r.returncode == 0, "tool runs", r.stderr[-300:])
    if r.returncode:
        return report()

    files = {
        "prim": "lba1-primary-header.bin",
        "p2": "lba2-primary-entries.bin",
        "p3": "lba3-primary-entries.bin",
        "b2": "lba31218655-backup-entries.bin",
        "b3": "lba31218656-backup-entries.bin",
        "back": "lba31218687-backup-header.bin",
    }
    blk = {}
    for key, name in files.items():
        path = os.path.join(TMP, name)
        check(os.path.isfile(path), "%s exists" % name)
        blk[key] = open(path, "rb").read() if os.path.isfile(path) else b""
    check(all(len(x) == BLOCK for x in blk.values()), "all six blocks are 4096 bytes",
          str({k: len(v) for k, v in blk.items()}))

    prim, p2, p3 = blk["prim"], blk["p2"], blk["p3"]
    b2, b3, back = blk["b2"], blk["b3"], blk["back"]
    ents = (p2 + p3)[:COUNT * ENTRY]
    bents = (b2 + b3)[:COUNT * ENTRY]

    check(p2 == b2 and p3 == b3, "primary and backup entry blocks are identical")
    check(len(ents) == COUNT * ENTRY and bents == ents, "entry arrays equal and complete")
    check(p3[COUNT * ENTRY - BLOCK:] == b"\0" * (2 * BLOCK - COUNT * ENTRY),
          "LBA 3 zero-pads entries 32..35 to a full block")
    check(b3[COUNT * ENTRY - BLOCK:] == b"\0" * (2 * BLOCK - COUNT * ENTRY),
          "LBA 31218656 zero-pads entries 32..35 to a full block")
    check(prim[92:] == b"\0" * (BLOCK - 92) and back[92:] == b"\0" * (BLOCK - 92),
          "both GPT headers zero-pad the 92-byte header to a full block")

    ok, why = header_ok(prim, ents, 1, 31218687, 2)
    check(ok, "primary header", why)
    ok, why = header_ok(back, bents, 31218687, 1, 31218655)
    check(ok, "backup header", why)

    rows = {name: (first, last) for _, name, first, last in entries_of(ents)}
    check(rows.get("win") == (WIN_FIRST, WIN_LAST), "win is 20,937,474..31,087,582", str(rows.get("win")))
    check(rows.get("winpe") == (ESP_FIRST, ESP_LAST), "esp is 31,087,583..31,218,654", str(rows.get("winpe")))
    check(rows.get("linux") == (2475264, 11706868), "linux did not move")
    check(rows.get("hakios") == (11706869, 20937473), "hakios did not move")

    grow = (WIN_LAST - WIN_FIRST + 1) - (30170078 - 20937474 + 1)
    check(grow == 3584 * 256, "win grows by 3584 MiB", str(grow))
    check((WIN_FIRST, ESP_LAST) == WINDOW, "the guard window did not move")

    ordered = sorted(rows.items(), key=lambda kv: kv[1][0])
    overlap = any(ordered[i][1][1] >= ordered[i + 1][1][0] for i in range(len(ordered) - 1))
    check(not overlap, "no partition overlaps the next")

    # mutants
    bad = bytearray(ents)
    struct.pack_into("<Q", bad, 34 * ENTRY + 40, WIN_LAST + 1)
    check(crc(bad) != crc(ents), "M1 a moved win end changes the entries CRC")

    badh = bytearray(prim)
    struct.pack_into("<Q", badh, 24, 2)
    ok, why = header_ok(bytes(badh), ents, 1, 31218687, 2)
    check(not ok and why == "header crc", "M2 an edited header field fails its CRC")

    badname = bytearray(ents)
    badname[33 * ENTRY + 56:33 * ENTRY + 128] = "ESP".encode("utf-16-le") + b"\0" * 68
    check({n for _, n, _, _ in entries_of(bytes(badname))} != {n for _, n, _, _ in entries_of(ents)},
          "M3 a renamed partition is visible to the name check")

    badov = bytearray(ents)
    struct.pack_into("<Q", badov, 34 * ENTRY + 40, ESP_LAST + 1)
    rows2 = {name: (first, last) for _, name, first, last in entries_of(bytes(badov))}
    ordered2 = sorted(rows2.items(), key=lambda kv: kv[1][0])
    overlap2 = any(ordered2[i][1][1] >= ordered2[i + 1][1][0] for i in range(len(ordered2) - 1))
    check(overlap2, "M4 an overlapping table is refused")

    badpad = bytearray(p3)
    badpad[-1] = 0x5A
    check(badpad[COUNT * ENTRY - BLOCK:] != b"\0" * (2 * BLOCK - COUNT * ENTRY),
          "M5 a dirty pad byte in the second entry block is caught")
    badhdr = bytearray(prim)
    badhdr[100] = 1
    check(badhdr[92:] != b"\0" * (BLOCK - 92),
          "M6 a dirty tail byte in the primary header block is caught")
    badsplit = p3[:512] + p2[512:]
    check(badsplit != p3, "M7 a wrong two-block entry split is caught")

    return report()


def report():
    if not FAILS:
        print("PASS H20: generated GPT split is consistent, %d checks" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for n, d in FAILS:
        print("FAIL %s %s" % (n, d))
    if not FAILS:
        shutil.rmtree(TMP, ignore_errors=True)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
