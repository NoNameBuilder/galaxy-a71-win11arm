"""H11: the UFS reader's own limits agree with the block device on top of it.

The reader (UfsRead.c/UfsCore.h) is what the block device (WinBootCore.h) calls.
If the two disagree on block size, command size or range clamping, a read either
gets refused (no Windows) or reaches further than intended.

Checked on the sources:

  - block size 4096 everywhere; one command is at most 8 blocks (32 KiB);
  - A71CdbAllowed admits only TUR, INQUIRY, READ CAPACITY(10) and READ(10), and
    a READ(10) length must equal the block count in the CDB;
  - A71UfsReadBlocks re-checks block count, range start and range end on every
    call before a command is built;
  - A71UfsSetRange refuses an empty or out-of-capacity range;
  - A71UfsSetWindow refuses misalignment, over-4-GiB and its own pages, and
    proves the identity mapping of every page before accepting the buffer;
  - the block device media is ReadOnly with LastBlock = disk blocks - 1 and the
    exact-size pin rejects one block more.

--self-test moves one limit at a time and requires a failure.
"""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")


def load():
    out = {}
    for name in ("UfsCore.h", "UfsRead.c", "WinBoot.h", "WinBootCore.h", "A71Lun0Core.h"):
        with open(os.path.join(DIR, name), encoding="utf-8", errors="replace") as f:
            out[name] = f.read()
    return out


def define(text, name, default=None):
    m = re.search(r"#define\s+%s\s+(0[xX][0-9a-fA-F]+|[0-9]+)[uUlL]*" % re.escape(name), text)
    return int(m.group(1), 0) if m else default


def run(src):
    core, rd, wb, wbc, lun = (src[n] for n in ("UfsCore.h", "UfsRead.c", "WinBoot.h",
                                               "WinBootCore.h", "A71Lun0Core.h"))
    fails = []
    block = define(core, "A71_BLOCK_SIZE")
    xfer = define(core, "A71_MAX_TRANSFER")
    max_cmd = define(wbc, "A71B_MAX_COMMAND")
    if block != 4096:
        fails.append("A71_BLOCK_SIZE %r" % block)
    if xfer != 8 * 4096:
        fails.append("A71_MAX_TRANSFER %r" % xfer)
    if xfer and block and xfer // block != max_cmd:
        fails.append("command size %d blocks, block device says %d" % (xfer // block, max_cmd))
    if define(wbc, "A71B_BLOCK") != block:
        fails.append("A71B_BLOCK != A71_BLOCK_SIZE")
    if define(rd, "DATA_PAGES", 0) * 4096 < xfer:
        fails.append("data pages smaller than one command")
    if define(rd, "DATA_PAGES") != max_cmd:
        fails.append("DATA_PAGES %r != %r" % (define(rd, "DATA_PAGES"), max_cmd))

    # the only commands that can be built
    allowed = {0x00: "test unit ready", 0x12: "inquiry", 0x25: "read capacity", 0x28: "read10"}
    defs = {int(v, 16): k for k, v in re.findall(r"#define\s+(A71_CDB_\w+)\s+(0x[0-9a-fA-F]+)", core)}
    for op, name in defs.items():
        if op not in allowed:
            fails.append("%s opcode 0x%02x is not read-only" % (name, op))
    if sorted(defs) != sorted(allowed):
        fails.append("opcode set %r" % sorted(defs))
    if not re.search(r"switch\s*\(Cdb\[0\]\)", core):
        fails.append("no CDB allow-list switch")
    if "DataLength == ((((UINT32)Cdb[7] << 8) | Cdb[8]) * A71_BLOCK_SIZE)" not in core:
        fails.append("READ(10) length is not tied to the CDB block count")
    if "no write command" not in core:
        fails.append("the no-write statement is gone")

    probe = rd[rd.find("A71UfsReadBlocks ("):]
    probe = probe[:probe.find("\n}\n") + 3] if "\n}\n" in probe else probe
    for needle in ("Count > A71_MAX_TRANSFER / A71_BLOCK_SIZE", "Lba < mLbaFirst",
                   "Lba >= mLbaEnd", "Count > mLbaEnd - Lba", "A71BuildRead10 (Cdb"):
        if needle not in probe:
            fails.append("A71UfsReadBlocks misses %r" % needle)
    setrange = rd[rd.find("A71UfsSetRange ("):]
    setrange = setrange[:setrange.find("\n}\n") + 3]
    for needle in ("FirstBlock >= EndBlock", "EndBlock > mBlocks"):
        if needle not in setrange:
            fails.append("A71UfsSetRange misses %r" % needle)
    window = rd[rd.find("A71UfsSetWindow ("):]
    window = window[:window.find("\n}\n") + 3]
    for needle in ("Base & (SIZE_4KB - 1)", "Length > SIZE_4GB", "Base > SIZE_4GB - Length",
                   "Base < mMemory + ALL_PAGES * SIZE_4KB", "Identity (Base + Offset"):
        if needle not in window:
            fails.append("A71UfsSetWindow misses %r" % needle)

    # the DMA target of one command: inside the accepted window, and never compared by subtraction before its end is checked
    send = rd[rd.find("SendRead ("):]
    send = send[:send.find("\n}\n") + 3]
    for needle in ("ExternalAddress < mBufBase", "ExternalAddress > mBufEnd",
                   "DataLength > mBufEnd - ExternalAddress", "ExternalAddress & (SIZE_4KB - 1)"):
        if needle not in send:
            fails.append("SendRead misses %r" % needle)

    # block device media and the size pin
    if not re.search(r"ReadOnly\s*=\s*TRUE", wb):
        fails.append("media not read-only")
    if not re.search(r"LastBlock\s*=\s*A71B_DISK_BLOCKS - 1", wb):
        fails.append("LastBlock is not disk blocks - 1")
    if wb.count("A71UfsSetRange (0,") != 3:
        fails.append("expected size accept, size reject and head range")
    for needle in ("A71UfsSetRange (0, A71B_DISK_BLOCKS)",
                   "A71UfsSetRange (0, A71B_DISK_BLOCKS + 1)",
                   "A71UfsSetRange (0, A71B_HEAD_LAST + 1)"):
        if needle not in wb:
            fails.append("missing %r" % needle)
    if define(wbc, "A71B_HEAD_LAST") != 3:
        fails.append("head range is not blocks 0..3")
    if define(lun, "A71L_DISK_BLOCKS") != define(wbc, "A71B_DISK_BLOCKS"):
        fails.append("LUN0 size differs between pin and block device")
    return fails


def main():
    src = load()
    fails = run(src)
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H11: reader and block device share one 4096-byte, 8-block, LUN 0 limit")

    if "--self-test" in sys.argv:
        muts = [
            ("bigger command", "UfsCore.h", r"(#define\s+A71_MAX_TRANSFER\s+)\S+", r"\g<1>0x10000U"),
            ("bigger block", "UfsCore.h", r"(#define\s+A71_BLOCK_SIZE\s+)\S+", r"\g<1>0x2000U"),
            ("extra opcode", "UfsCore.h", r"(#define\s+A71_CDB_READ10\s+0x28)",
             r"\g<1>\n#define A71_CDB_WRITE10 0x2a"),
            ("no count cap", "UfsRead.c", r"Count > A71_MAX_TRANSFER / A71_BLOCK_SIZE", "FALSE"),
            ("no range end", "UfsRead.c", r"EndBlock > mBlocks", "FALSE"),
            ("no window proof", "UfsRead.c", r"Identity \(Base \+ Offset", "TRUE"),
            ("target past window end", "UfsRead.c", r"\|\| ExternalAddress > mBufEnd \|\|", "||"),
            ("wider block device", "WinBootCore.h", r"(#define\s+A71B_MAX_COMMAND\s+)\S+", r"\g<1>16U"),
            ("writable media", "WinBoot.h", r"ReadOnly(\s*)=(\s*)TRUE", r"ReadOnly\g<1>=\g<2>FALSE"),
            ("last block +1", "WinBoot.h", r"LastBlock(\s*)=(\s*)A71B_DISK_BLOCKS - 1",
             r"LastBlock\g<1>=\g<2>A71B_DISK_BLOCKS"),
        ]
        bad = 0
        for name, fname, pattern, repl in muts:
            m = dict(src)
            m[fname] = re.sub(pattern, repl, src[fname], count=1)
            if m[fname] == src[fname]:
                print("SELF-TEST ERROR: mutation '%s' did not apply" % name)
                bad += 1
                continue
            if not run(m):
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(muts) - bad, len(muts)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
