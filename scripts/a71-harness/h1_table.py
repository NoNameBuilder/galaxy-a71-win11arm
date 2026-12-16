"""H1: the pinned geometry in the package must be the phone's own GPT, byte for byte.

Inputs are the two read-only dumps taken from the phone:

    adb exec-out 'dd if=/dev/block/sda bs=4096 count=34'            > tmp/gpt4k.bin
    adb exec-out 'dd if=/dev/block/sda bs=4096 skip=31218687 count=2' > tmp/gpt-backup.bin

Checks: protective MBR, both headers and their CRCs, the entry array, every
partition the pin names, the reuse of the stock unique GUID, the allow-list
union, the constants in A71Lun0Core.h / WinBootCore.h / Variant.h and the
published log line. --self-test corrupts the dumps and the constants in turn.
"""

import os
import re
import struct
import sys
import uuid
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

BLOCK = 4096
FAILS = []


def parse_header(h):
    return {
        "sig": h[0:8],
        "rev": struct.unpack_from("<I", h, 8)[0],
        "size": struct.unpack_from("<I", h, 12)[0],
        "crc": struct.unpack_from("<I", h, 16)[0],
        "my": struct.unpack_from("<Q", h, 24)[0],
        "alt": struct.unpack_from("<Q", h, 32)[0],
        "first": struct.unpack_from("<Q", h, 40)[0],
        "last": struct.unpack_from("<Q", h, 48)[0],
        "guid": h[56:72],
        "entries": struct.unpack_from("<Q", h, 72)[0],
        "slots": struct.unpack_from("<I", h, 80)[0],
        "esize": struct.unpack_from("<I", h, 84)[0],
        "ecrc": struct.unpack_from("<I", h, 88)[0],
    }


def hdr_crc(h):
    c = bytearray(h[:92])
    c[16:20] = b"\0\0\0\0"
    return zlib.crc32(bytes(c)) & 0xFFFFFFFF


def cconst(text, name, default=None):
    m = re.search(r"#define\s+%s\s+\(?([0-9xXa-fA-F]+)[uUlL]*\)?" % re.escape(name), text)
    return int(m.group(1), 0) if m else default


def carr(text, name):
    m = re.search(r"(?:unsigned char|UINT8)\s+%s\s*\[\s*16\s*\]\s*=\s*\{([^}]*)\}" % re.escape(name), text)
    if not m:
        return None
    return bytes(int(x, 16) for x in re.findall(r"0x[0-9a-fA-F]{1,2}", m.group(1)))


def gb(text):
    return uuid.UUID(text).bytes_le


def texts():
    out = {}
    for rel in ("A71Lun0Core.h", "A71Lun0Core.c", "WinBootCore.h", "WinBootPin.c",
                "WinBoot.h", "Variant.h"):
        with open(os.path.join(lib.PKG, "Library/DeviceBootManagerLib", rel), encoding="utf-8",
                  errors="replace") as f:
            out[rel] = f.read()
    return out


def run(gpt, backup, src=None, ctx="", backup_entries=None):
    src = src or texts()
    L, C, W = src["A71Lun0Core.h"], src["A71Lun0Core.c"], src["WinBootCore.h"]
    F = FAILS.append

    def ok(cond, what, detail=""):
        if not cond:
            F("%s%s: %s" % (ctx, what, detail))

    # dumps
    ok(len(gpt) == 34 * BLOCK, "gpt dump length", "%d bytes" % len(gpt))
    if len(gpt) != 34 * BLOCK:
        return
    h = parse_header(gpt[BLOCK:BLOCK + 92])
    b = parse_header(backup[:92])
    ents = gpt[2 * BLOCK: 2 * BLOCK + 36 * 128]

    # 1. protective MBR
    ok(gpt[510:512] == b"\x55\xaa", "MBR signature")
    ok(gpt[450] == 0xEE, "MBR type EE")
    ok(struct.unpack_from("<I", gpt, 454)[0] == 1, "MBR start LBA 1")
    ok(struct.unpack_from("<I", gpt, 458)[0] == 31218687, "MBR size = disk - 1")

    # 2. primary header
    ok(h["sig"] == b"EFI PART", "primary signature")
    ok(h["rev"] == 0x00010000, "primary revision")
    ok(h["size"] == 92, "primary header size")
    ok(h["crc"] == hdr_crc(gpt[BLOCK:BLOCK + 92]), "primary CRC")
    ok(h["my"] == 1, "primary my LBA")
    ok(h["alt"] == 31218687, "primary alt LBA")
    ok(h["first"] == 6, "first usable")
    ok(h["last"] == 31218654, "last usable")
    ok(h["entries"] == 2, "entries LBA")
    ok(h["slots"] == 36 and h["esize"] == 128, "slots / entry size")
    ok(h["guid"] == gb("98101b32-bbe2-4bf2-a06e-2bb33d000c20"), "disk GUID")
    ok(h["ecrc"] == zlib.crc32(ents) & 0xFFFFFFFF, "entries CRC")

    # 3. the pinned partitions
    E = lib.gpt_entries(gpt)
    want = {
        32: ("linux", 2475264, 11706868),
        33: ("winpe", 31087583, 31218654),
        34: ("hakios", 11706869, 20937473),
        35: ("win", 20937474, 31087582),
    }
    for idx, (name, first, last) in want.items():
        e = E[idx - 1]
        ok(e is not None, "entry %d present" % idx)
        if e:
            ok(e["name"] == name, "entry %d name" % idx, e["name"])
            ok((e["first"], e["last"]) == (first, last), "entry %d range" % idx,
               "%d..%d" % (e["first"], e["last"]))
    ok(E[35] is None, "entry 36 empty")
    ok(E[32]["type"] == gb("c12a7328-f81f-11d2-ba4b-00a0c93ec93b"), "winpe type = EFI System")
    ok(E[32]["unique"] == gb("8203dc73-044b-4389-bc91-78e14de23fbd"), "winpe unique GUID")
    ok(E[34]["unique"] == gb("da35be4f-17ee-43b7-b967-89a9d04a1cfe"), "win unique GUID")
    ok(E[34]["type"] == gb("ebd0a0a2-b9e5-4433-87c0-68b6b6b644a7"), "win type = Microsoft basic data")

    # 4. stock table shape: nothing overlaps, nothing outside usable, one GUID reused 12 times
    used = [e for e in E if e]
    ok(len(used) == 35, "35 partitions", str(len(used)))
    overlap = False
    for i, a in enumerate(used):
        if a["first"] < 6 or a["last"] > 31218654 or a["first"] > a["last"]:
            overlap = True
        for c in used[:i]:
            if not (a["last"] < c["first"] or a["first"] > c["last"]):
                overlap = True
    ok(not overlap, "no overlap, inside usable")
    counts = {}
    for e in used:
        counts[e["unique"]] = counts.get(e["unique"], 0) + 1
    ok(max(counts.values()) == 12, "stock unique GUID reused 12 times", str(max(counts.values())))
    ok(len(counts) == 35 - 12 + 1, "unique count", str(len(counts)))

    # 5. backup table
    ok(b["sig"] == b"EFI PART", "backup signature")
    ok(b["crc"] == hdr_crc(backup[:92]), "backup CRC")
    ok(b["my"] == 31218687 and b["alt"] == 1, "backup links")
    ok(b["entries"] == 31218655, "backup entries LBA")
    ok(b["guid"] == h["guid"], "backup disk GUID")
    ok(b["ecrc"] == h["ecrc"], "backup entries CRC")
    if backup_entries is not None:
        arr = h["slots"] * h["esize"]                  # 36 * 128 bytes; the dump is 2 blocks
        ok(len(backup_entries) >= arr, "backup entries dump length", str(len(backup_entries)))
        ok(backup_entries[:arr] == ents, "backup entries == primary entries")
        ok(zlib.crc32(backup_entries[:arr]) & 0xFFFFFFFF == h["ecrc"],
           "backup entries CRC == header")

    # 6. package constants
    ok(cconst(L, "A71L_BLOCK") == BLOCK, "A71L_BLOCK")
    ok(cconst(L, "A71L_DISK_BLOCKS") == 31218688, "A71L_DISK_BLOCKS")
    ok(cconst(L, "A71L_FIRST_USABLE") == h["first"], "A71L_FIRST_USABLE")
    ok(cconst(L, "A71L_LAST_USABLE") == h["last"], "A71L_LAST_USABLE")
    ok(cconst(L, "A71L_BACKUP_ENTRIES") == h["last"] + 1, "A71L_BACKUP_ENTRIES")
    ok(cconst(L, "A71L_BACKUP_HEADER") == h["alt"], "A71L_BACKUP_HEADER")
    ok(cconst(L, "A71L_SLOTS") == h["slots"], "A71L_SLOTS")
    ok(cconst(L, "A71L_ENTRY_SIZE") == h["esize"], "A71L_ENTRY_SIZE")
    ok(cconst(L, "A71L_CRC_ENTRIES") == h["ecrc"], "A71L_CRC_ENTRIES", hex(h["ecrc"]))
    ok(cconst(L, "A71L_CRC_PRIMARY") == h["crc"], "A71L_CRC_PRIMARY", hex(h["crc"]))
    ok(cconst(L, "A71L_CRC_BACKUP") == b["crc"], "A71L_CRC_BACKUP", hex(b["crc"]))
    ok(cconst(L, "A71L_ESP_FIRST") == E[32]["first"], "A71L_ESP_FIRST")
    ok(cconst(L, "A71L_ESP_LAST") == E[32]["last"], "A71L_ESP_LAST")
    ok(cconst(L, "A71L_WIN_FIRST") == E[34]["first"], "A71L_WIN_FIRST")
    ok(cconst(L, "A71L_WIN_LAST") == E[34]["last"], "A71L_WIN_LAST")
    ok(cconst(L, "A71L_USERDATA_FIRST") == E[31]["first"], "A71L_USERDATA_FIRST")
    ok(cconst(L, "A71L_USERDATA_LAST") == E[31]["last"], "A71L_USERDATA_LAST")
    ok(cconst(L, "A71L_WINDOW_FIRST") == E[34]["first"], "A71L_WINDOW_FIRST")
    ok(cconst(L, "A71L_WINDOW_LAST") == E[32]["last"], "A71L_WINDOW_LAST")
    ok(carr(C, "kDiskGuid") == h["guid"], "kDiskGuid bytes")
    ok(carr(C, "kEspGuid") == E[32]["unique"], "kEspGuid bytes")
    ok(carr(C, "kWinGuid") == E[34]["unique"], "kWinGuid bytes")
    ok(carr(C, "kEspType") == E[32]["type"], "kEspType bytes")
    ok(carr(C, "kWinType") == E[34]["type"], "kWinType bytes")

    # 7. the WinBootCore allow-list uses the same numbers
    ok(cconst(W, "A71B_DISK_BLOCKS") == cconst(L, "A71L_DISK_BLOCKS"), "A71B_DISK_BLOCKS")
    ok(cconst(W, "A71B_HEAD_LAST") == 3, "A71B_HEAD_LAST")
    ok(cconst(W, "A71B_ESP_FIRST") == cconst(L, "A71L_ESP_FIRST"), "A71B_ESP_FIRST")
    ok(cconst(W, "A71B_ESP_LAST") == cconst(L, "A71L_ESP_LAST"), "A71B_ESP_LAST")
    ok(cconst(W, "A71B_WIN_FIRST") == cconst(L, "A71L_WIN_FIRST"), "A71B_WIN_FIRST")
    ok(cconst(W, "A71B_WIN_LAST_PLAN2") == cconst(L, "A71L_WIN_LAST"), "A71B_WIN_LAST_PLAN2")
    ok(cconst(W, "A71B_WINDOW_FIRST") == cconst(L, "A71L_WINDOW_FIRST"), "A71B_WINDOW_FIRST")
    ok(cconst(W, "A71B_WINDOW_LAST") == cconst(L, "A71L_WINDOW_LAST"), "A71B_WINDOW_LAST")
    ok(cconst(W, "A71B_TAIL_ENTRIES") == cconst(L, "A71L_BACKUP_ENTRIES"), "A71B_TAIL_ENTRIES")
    ok(cconst(W, "A71B_TAIL_ENTRIES_END") == cconst(L, "A71L_BACKUP_ENTRIES") + 1, "A71B_TAIL_ENTRIES_END")
    ok(cconst(W, "A71B_TAIL_HEADER") == cconst(L, "A71L_BACKUP_HEADER"), "A71B_TAIL_HEADER")
    ok(carr(W, "UniqueEsp") == E[32]["unique"], "UniqueEsp bytes")
    ok(carr(W, "UniqueWin") == E[34]["unique"], "UniqueWin bytes")

    # 8. the one line that is printed on the phone must not lie
    log = src["WinBoot.h"]
    for n in (cconst(L, "A71L_WINDOW_FIRST"), cconst(L, "A71L_WINDOW_LAST"),
              cconst(L, "A71L_BACKUP_ENTRIES"), cconst(L, "A71L_BACKUP_HEADER")):
        ok(str(n) in log, "published range mentions %d" % n)

    # 9. the echo CRC of the test read path
    echo = zlib.crc32(gpt[:6 * BLOCK]) & 0xFFFFFFFF
    ok(cconst(src["Variant.h"], "A71_EXPECTED_CRC") == echo, "A71_EXPECTED_CRC", hex(echo))

    # 10. the image must fit the boot partition it is flashed to (GPT entry 21)
    boot = E[20]
    ok(boot is not None and boot["name"] == "boot", "entry 21 is boot")
    if boot and os.path.isfile(lib.FD):
        size = os.path.getsize(lib.FD)
        room = (boot["last"] - boot["first"] + 1) * BLOCK
        ok(size <= room, "FD fits boot partition", "%d of %d bytes" % (size, room))


def real():
    gpt = open(os.path.join(lib.PROJECT, "tmp/gpt4k.bin"), "rb").read()
    backup = open(os.path.join(lib.PROJECT, "tmp/gpt-backup.bin"), "rb").read()
    entries = None
    path = os.path.join(lib.PROJECT, "tmp/gpt-backup-entries.bin")
    if os.path.isfile(path):
        entries = open(path, "rb").read()
    return gpt, backup, entries


def main():
    gpt, backup, backup_entries = real()
    src = texts()

    run(gpt, backup, src, backup_entries=backup_entries)
    if FAILS:
        for f in FAILS:
            print("FAIL", f)
        return 1
    if backup_entries is None:
        print("NOT-EVIDENCED: backup entry array bytes (dump tmp/gpt-backup-entries.bin missing)")
    print("PASS H1: package geometry == the phone's table")
    print("      window %d..%d, esp %d..%d, win %d..%d" % (
        cconst(src["A71Lun0Core.h"], "A71L_WINDOW_FIRST"),
        cconst(src["A71Lun0Core.h"], "A71L_WINDOW_LAST"),
        cconst(src["A71Lun0Core.h"], "A71L_ESP_FIRST"),
        cconst(src["A71Lun0Core.h"], "A71L_ESP_LAST"),
        cconst(src["A71Lun0Core.h"], "A71L_WIN_FIRST"),
        cconst(src["A71Lun0Core.h"], "A71L_WIN_LAST")))

    if "--self-test" in sys.argv:
        mutants = []
        for name, pos in (("primary crc", BLOCK + 16), ("primary first usable", BLOCK + 40),
                          ("disk guid", BLOCK + 56), ("entries crc", 2 * BLOCK + 16),
                          ("esp start", 2 * BLOCK + 32 * 128 + 32),
                          ("win start", 2 * BLOCK + 34 * 128 + 32),
                          ("linux name", 2 * BLOCK + 31 * 128 + 56),
                          ("backup crc", None), ("backup header field", None)):
            g, b = bytearray(gpt), bytearray(backup)
            if pos is not None:
                g[pos] ^= 1
            elif name == "backup crc":
                b[16] ^= 1
            else:
                b[24] ^= 1
            mutants.append((name, bytes(g), bytes(b), src))
        for key, const, bad_value in (
                ("A71Lun0Core.h", "A71L_CRC_ENTRIES", "0x7c5db794ul"),
                ("A71Lun0Core.h", "A71L_ESP_FIRST", "31087584ull"),
                ("A71Lun0Core.h", "A71L_WIN_LAST", "31087581ull"),
                ("WinBootCore.h", "A71B_WINDOW_LAST", "31218655U"),
                ("A71Lun0Core.c", "kWinType", "{ 0 }")):
            bad = dict(src)
            if key.endswith(".c"):
                bad[key] = re.sub(r"(kWinType\s*\[16\]\s*=\s*)\{[^}]*\}",
                                  r"\g<1>" + bad_value, src[key], count=1)
            else:
                bad[key] = re.sub(r"(#define\s+%s\s+)\S+" % const,
                                  r"\g<1>" + bad_value, src[key], count=1)
            if bad[key] == src[key]:
                print("SELF-TEST ERROR: mutation %s did not apply" % const)
                return 1
            mutants.append(("constant " + const, gpt, backup, bad))

        bad = 0
        for name, g, b, s in mutants:
            FAILS.clear()
            run(g, b, s, ctx="[%s] " % name)
            if not FAILS:
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        FAILS.clear()
        print("self-test: %d/%d mutants rejected" % (len(mutants) - bad, len(mutants)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
