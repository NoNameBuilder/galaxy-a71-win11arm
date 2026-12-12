#!/usr/bin/env python3
"""Create the `pe` partition on a GPT image by shrinking `userdata`.

Plan (TEST-GUIDE.md Step 2 step 4, pe-only deploy): shrink userdata by
1638332 sectors = 838825984 B (1638332*512), create `pe`
[U0e-1638331, U0e] where U0e is the old userdata last LBA (= last usable
LBA). Whole-image dd is PROHIBITED; this tool never implements it.

Default is dry-run: prints the plan, writes NOTHING. --execute writes a
GPT backup copy to IMAGE.bak-gpt, then patches primary+backup GPT entry
tables and headers only -- partition contents are never touched.
Contents push into `pe` is NOT done by this tool (partition creation
only; --pe-image is accepted for information and is never copied).

Stdlib only. GPT format matches scripts/make-gpt.py (512 B sectors,
128-byte entries, header crc32 + entries crc32). All reads are
bounds-checked; every failure is a clean FAIL rc 1, never a traceback.
"""
import argparse
import os
import stat
import struct
import sys
import uuid
import zlib
from pathlib import Path

SECTOR = 512
SHRINK_SECTORS = 1638332
SHRINK_BYTES = SHRINK_SECTORS * SECTOR  # 838825984, verified below
assert SHRINK_BYTES == 838825984 == 1638332 * 512
# Minimum-rule (tool rule, stated): after the shrink, userdata must keep
# at least 2048 sectors (1 MiB); refuse userdata smaller than
# SHRINK_SECTORS + MIN_REMAINDER_SECTORS.
MIN_REMAINDER_SECTORS = 2048
PE_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")  # basic data (make-gpt WIN_TYPE / make-winpe-image PE_TYPE)
HDR_FMT = "<8sIIIIQQQQ16sQIII"
HDR_SIZE = struct.calcsize(HDR_FMT)  # 92
ENT_PREFIX = struct.calcsize("<16s16sQQQ")  # 56; name follows


class Fail(Exception):
    pass


def crc(b):
    return zlib.crc32(b) & 0xFFFFFFFF


def read_at(f, off, n, what):
    if off < 0 or n < 0:
        raise Fail(f"bad bounds reading {what}: off={off} n={n}")
    f.seek(off)
    data = f.read(n)
    if len(data) != n:
        raise Fail(f"truncated {what}: wanted {n} B at {off}, got {len(data)} B")
    return data


def parse_header(raw, expect_lba, what):
    """raw is one 512 B sector; bounds-checked before every unpack."""
    if len(raw) < HDR_SIZE:
        raise Fail(f"truncated {what} header: {len(raw)} B < {HDR_SIZE} B")
    if raw[:8] != b"EFI PART":
        raise Fail(f"bad {what} GPT signature {raw[:8]!r} (expected b'EFI PART')")
    (_sig, rev, hsize, hcrc, _res, my_lba, alt_lba, first_usable,
     last_usable, guid, ent_lba, num_ent, ent_size, ent_crc) = struct.unpack_from(HDR_FMT, raw, 0)
    if not (HDR_SIZE <= hsize <= SECTOR):
        raise Fail(f"bad {what} header size {hsize} (want {HDR_SIZE}..{SECTOR})")
    if my_lba != expect_lba:
        raise Fail(f"{what} header my_lba={my_lba}, expected {expect_lba}")
    # GPT entry = 56 B prefix + 72 B (36 UTF-16 units) name; smaller truncates names.
    if ent_size < ENT_PREFIX + 72 or num_ent == 0 or num_ent > 16384:
        raise Fail(f"bad {what} entry geometry: num={num_ent} size={ent_size}")
    zeroed = raw[:16] + b"\0" * 4 + raw[20:hsize]
    if crc(zeroed) != hcrc:
        raise Fail(f"{what} header CRC mismatch (stored {hcrc:#010x}, computed {crc(zeroed):#010x})")
    return {"hsize": hsize, "rev": rev, "my_lba": my_lba, "alt_lba": alt_lba,
            "first_usable": first_usable, "last_usable": last_usable, "guid": guid,
            "ent_lba": ent_lba, "num": num_ent, "ent_size": ent_size,
            "ent_crc": ent_crc, "raw_hdr": bytearray(raw[:hsize])}


def parse_entries(raw, ent_size, num, first_usable, last_usable, what):
    if len(raw) != ent_size * num:
        raise Fail(f"internal: {what} entries len {len(raw)} != {ent_size * num}")
    out = []
    for i in range(num):
        e = raw[i * ent_size:(i + 1) * ent_size]
        if e[:16] == b"\0" * 16:
            out.append(None)
            continue
        if len(e) < ENT_PREFIX:
            raise Fail(f"truncated {what} entry {i}")
        _t, _u, first, last, _a = struct.unpack_from("<16s16sQQQ", e, 0)
        name_raw = e[ENT_PREFIX:]
        try:
            name = name_raw.decode("utf-16-le").split("\0")[0]
        except UnicodeDecodeError as ex:
            raise Fail(f"bad UTF-16 name in {what} entry {i}: {ex}")
        if first > last or first < first_usable or last > last_usable:
            raise Fail(f"{what} entry {i} ({name!r}) out of bounds: [{first},{last}] "
                       f"usable=[{first_usable},{last_usable}]")
        out.append({"idx": i, "name": name, "first": first, "last": last,
                    "type": e[:16]})
    ranges = sorted((e["first"], e["last"], e["idx"], e["name"]) for e in out if e)
    for (f1, l1, i1, n1), (f2, l2, i2, n2) in zip(ranges, ranges[1:]):
        if f2 <= l1:
            raise Fail(f"{what} entries [{i1}] {n1!r} [{f1},{l1}] and [{i2}] {n2!r} "
                       f"[{f2},{l2}] overlap (inconsistent GPT)")
    return out


def load_gpt(f, size):
    if size < SECTOR:
        raise Fail(f"truncated image: {size} B < one {SECTOR} B sector (no GPT header)")
    if size % SECTOR:
        raise Fail(f"image size {size} B is not a whole number of {SECTOR} B sectors (truncated?)")
    total = size // SECTOR
    if total < 34 + 1:
        raise Fail(f"truncated GPT: {total} sectors too small for primary+backup GPT")
    prim_raw = read_at(f, SECTOR, SECTOR, "primary")
    prim = parse_header(prim_raw, 1, "primary")
    if prim["alt_lba"] != total - 1:
        raise Fail(f"primary alt_lba={prim['alt_lba']}, expected last sector {total - 1} (backup GPT not at EOF; truncated or not this disk?)")
    if prim["last_usable"] != total - 34:
        raise Fail(f"primary last_usable={prim['last_usable']}, expected total-34={total - 34} (inconsistent GPT)")
    if prim["first_usable"] > prim["last_usable"]:
        raise Fail(f"primary first_usable={prim['first_usable']} > last_usable={prim['last_usable']} (inconsistent GPT)")
    ent_bytes = prim["num"] * prim["ent_size"]
    ent_off = prim["ent_lba"] * SECTOR
    if ent_off + ent_bytes > size:
        raise Fail(f"truncated primary entries: need {ent_bytes} B at {ent_off}, file {size} B")
    ent_end = prim["ent_lba"] + (ent_bytes + SECTOR - 1) // SECTOR
    if prim["ent_lba"] < 2 or ent_end > prim["first_usable"]:
        raise Fail(f"primary entry area at LBA {prim['ent_lba']} (ends sector {ent_end}) "
                   f"inconsistent with first_usable={prim['first_usable']} (inconsistent GPT)")
    prim_entries_raw = read_at(f, ent_off, ent_bytes, "primary entries")
    if crc(prim_entries_raw) != prim["ent_crc"]:
        raise Fail("primary entries CRC mismatch")
    prim_entries = parse_entries(prim_entries_raw, prim["ent_size"], prim["num"],
                                 prim["first_usable"], prim["last_usable"], "primary")

    # Backup GPT must exist and be readable/writable for --execute.
    bak_raw = read_at(f, prim["alt_lba"] * SECTOR, SECTOR, "backup")
    bak = parse_header(bak_raw, prim["alt_lba"], "backup")
    if bak["alt_lba"] != 1:
        raise Fail(f"backup header alt_lba={bak['alt_lba']}, expected 1")
    if (bak["num"] != prim["num"] or bak["ent_size"] != prim["ent_size"]
            or bak["ent_crc"] != prim["ent_crc"] or bak["hsize"] != prim["hsize"]
            or bak["rev"] != prim["rev"] or bak["guid"] != prim["guid"]
            or bak["first_usable"] != prim["first_usable"]
            or bak["last_usable"] != prim["last_usable"]):
        raise Fail("backup GPT geometry/entries-CRC/usable/GUID/revision/header-size differs from primary (inconsistent GPT)")
    bak_ent_off = bak["ent_lba"] * SECTOR
    if bak_ent_off + ent_bytes > size:
        raise Fail("truncated backup entries (no writable GPT backup area)")
    bak_ent_end = bak["ent_lba"] + (ent_bytes + SECTOR - 1) // SECTOR
    if bak["ent_lba"] <= prim["last_usable"] or bak_ent_end > total - 1:
        raise Fail(f"backup entry area at LBA {bak['ent_lba']} (ends sector {bak_ent_end}) "
                   f"inconsistent with last_usable={prim['last_usable']}/backup header {total - 1} (inconsistent GPT)")
    bak_entries_raw = read_at(f, bak_ent_off, ent_bytes, "backup entries")
    if crc(bak_entries_raw) != bak["ent_crc"]:
        raise Fail("backup entries CRC mismatch")
    if bak_entries_raw != prim_entries_raw:
        raise Fail("primary and backup partition entries differ (inconsistent GPT)")
    return {"total": total, "prim": prim, "bak": bak,
            "entries": prim_entries, "entries_raw": bytearray(prim_entries_raw)}


def build_header(raw_hdr, ent_crc):
    """Recompute header CRC (over the full hsize bytes) with new entries CRC."""
    h = bytearray(raw_hdr)
    struct.pack_into("<I", h, 88, ent_crc)
    struct.pack_into("<I", h, 16, 0)
    struct.pack_into("<I", h, 16, crc(bytes(h)))
    return bytes(h)


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    # Refuse any whole-disk flag before argparse (rc 1, not argparse's 2).
    for tok in argv:
        if tok == "--whole" or tok.startswith("--whole-") or tok.startswith("--whole="):
            print("FAIL refused --whole flag: whole-image dd/deployment is PROHIBITED "
                  "(TEST-GUIDE Step 2: only the pe slice may be dd'ed, never the whole image)")
            return 1
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("image", help="GPT disk image file (regular file only)")
    ap.add_argument("--dry-run", action="store_true", help="print plan, write nothing (default)")
    ap.add_argument("--execute", action="store_true", help="patch primary+backup GPT (writes IMAGE.bak-gpt first)")
    ap.add_argument("--pe-image", default=None,
                    help="informational only: pe slice/image to deploy later; contents are NOT pushed by this tool")
    a = ap.parse_args(argv)
    if a.dry_run and a.execute:
        print("FAIL --dry-run and --execute are mutually exclusive")
        return 1
    execute = a.execute
    image = Path(a.image)
    try:
        st = image.stat()
    except OSError as e:
        print(f"FAIL cannot stat image {image}: {e}")
        return 1
    if not stat.S_ISREG(st.st_mode):
        print(f"FAIL image {image} is not a regular file (device/disk ops refused by this tool)")
        return 1
    if execute and not (st.st_mode & 0o222):
        print(f"FAIL image {image} has no write permission bits (no GPT area writable)")
        return 1
    if a.pe_image:
        pp = Path(a.pe_image)
        try:
            pst = pp.stat()
        except OSError as e:
            print(f"FAIL --pe-image {pp}: {e}")
            return 1
        if not stat.S_ISREG(pst.st_mode):
            print(f"FAIL --pe-image {pp} is not a regular file")
            return 1
        print(f"INFO --pe-image {pp} size={pst.st_size} B (informational only; contents push NOT done by this tool)")

    try:
        with open(image, "rb") as f:
            g = load_gpt(f, st.st_size)
        prim, entries = g["prim"], g["entries"]
        print(f"INFO image={image} size={st.st_size} B sectors={g['total']} "
              f"last_usable={prim['last_usable']} entries={prim['num']}x{prim['ent_size']}B")
        for e in entries:
            if e:
                print(f"PART [{e['idx']}] name={e['name']!r} LBA [{e['first']},{e['last']}] "
                      f"sectors={e['last'] - e['first'] + 1} bytes={(e['last'] - e['first'] + 1) * SECTOR}")

        if any(e and e["name"].lower() == "pe" for e in entries):
            raise Fail("`pe` partition already exists; refusing (idempotency guard)")
        targets = [e for e in entries if e and e["name"].lower() == "userdata"]
        warn_fallback = False
        if not targets:
            wins = [e for e in entries if e and e["name"].lower() == "windows"]
            if len(wins) == 1:
                targets = wins
                warn_fallback = True
        if len(targets) != 1:
            raise Fail(f"expected exactly one `userdata` partition, found {len(targets)}")
        tgt = targets[0]
        if warn_fallback:
            print(f"WARN no `userdata` partition; using make-gpt.py `Windows` partition "
                  f"[{tgt['idx']}] as userdata stand-in (synthetic-image fallback)")
        # First empty raw slot (zero type GUID):
        free_idx = next((i for i in range(prim["num"])
                         if g["entries_raw"][i * prim["ent_size"]:(i + 1) * prim["ent_size"]][:16] == b"\0" * 16), None)
        if free_idx is None:
            raise Fail("no free GPT entry slot for `pe`")

        old_size = tgt["last"] - tgt["first"] + 1
        need = SHRINK_SECTORS + MIN_REMAINDER_SECTORS
        if old_size < need:
            raise Fail(f"userdata [{tgt['idx']}] too small: {old_size} sectors < shrink {SHRINK_SECTORS} "
                       f"+ minimum remainder {MIN_REMAINDER_SECTORS} = {need} sectors "
                       f"({old_size * SECTOR} B < {need * SECTOR} B)")
        u0e = tgt["last"]
        if u0e > prim["last_usable"]:
            raise Fail(f"userdata end {u0e} past last usable {prim['last_usable']} (would overlap backup GPT)")
        new_last = u0e - SHRINK_SECTORS
        pe_first, pe_last = u0e - SHRINK_SECTORS + 1, u0e
        for e in entries:
            if e and e["idx"] != tgt["idx"] and e["first"] <= pe_last and pe_first <= e["last"]:
                raise Fail(f"`pe` [{pe_first},{pe_last}] overlaps partition [{e['idx']}] {e['name']!r}")

        print("PLAN shrink_sectors=%d shrink_bytes=%d (verify %d*%d=%d)"
              % (SHRINK_SECTORS, SHRINK_BYTES, SHRINK_SECTORS, SECTOR, SHRINK_SECTORS * SECTOR))
        print(f"PLAN userdata [{tgt['idx']}] name={tgt['name']!r} LBA [{tgt['first']},{u0e}] "
              f"sectors={old_size} -> [{tgt['first']},{new_last}] sectors={new_last - tgt['first'] + 1}")
        print(f"PLAN pe new entry [{free_idx}] name='pe' LBA [{pe_first},{pe_last}] "
              f"sectors={pe_last - pe_first + 1} bytes={(pe_last - pe_first + 1) * SECTOR} "
              f"offset_bytes={pe_first * SECTOR} type=basic-data")
        print("PLAN pe-only per TEST-GUIDE (mkpart pe fat32 <U0e-1638331> <U0e>); "
              "host carrier slice is dd skip=1638434 count=1638332 (LBA 1638434-3276765, byte 838878208) -- "
              "whole-image dd PROHIBITED")
        print("LIMIT contents push NOT done: partition creation only, partition contents never touched")

        if not execute:
            print("DRY-RUN default: plan printed, NOTHING written (pass --execute to patch GPT)")
            return 0

        bak_path = Path(str(image) + ".bak-gpt")
        if bak_path.exists():
            raise Fail(f"GPT backup copy {bak_path} already exists; refusing to overwrite")
        ent_bytes = prim["num"] * prim["ent_size"]
        with open(image, "r+b") as f:
            # Backup copy first: primary area (PMBR+header+entries) + backup
            # entries+header, concatenated. Never partition contents.
            prim_area = read_at(f, 0, prim["ent_lba"] * SECTOR + ent_bytes, "primary GPT area")
            bak_area = read_at(f, g["bak"]["ent_lba"] * SECTOR,
                               (g["total"] - g["bak"]["ent_lba"]) * SECTOR, "backup GPT area")
            with open(bak_path, "xb") as bf:
                bf.write(prim_area)
                bf.write(bak_area)
            print(f"EXECUTE GPT backup copy written: {bak_path} ({len(prim_area) + len(bak_area)} B)")

            raw = g["entries_raw"]
            es = prim["ent_size"]
            struct.pack_into("<Q", raw, tgt["idx"] * es + 40, new_last)
            pe_entry = struct.pack("<16s16sQQQ", PE_TYPE.bytes_le, uuid.uuid4().bytes_le,
                                   pe_first, pe_last, 0)
            pe_entry += "pe".encode("utf-16-le").ljust(es - ENT_PREFIX, b"\0")
            raw[free_idx * es:(free_idx + 1) * es] = pe_entry[:es]
            ent_crc = crc(bytes(raw))
            for hdr, what in ((prim, "primary"), (g["bak"], "backup")):
                f.seek(hdr["ent_lba"] * SECTOR)
                f.write(bytes(raw))
                f.seek(hdr["my_lba"] * SECTOR)
                f.write(build_header(hdr["raw_hdr"], ent_crc))
            f.flush()
        print(f"DONE execute: userdata shrunk to [{tgt['first']},{new_last}], "
              f"pe created [{pe_first},{pe_last}] ({SHRINK_BYTES} B); "
              f"primary+backup GPT patched, contents untouched. Backup: {bak_path}")
        return 0
    except Fail as e:
        print(f"FAIL {e}")
        return 1
    except (OSError, struct.error, OverflowError, ValueError) as e:
        print(f"FAIL clean error (no traceback): {e}")
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(1)
    except Exception as e:  # last-resort clean FAIL, never a traceback
        print(f"FAIL clean error (no traceback): {e}")
        sys.exit(1)
