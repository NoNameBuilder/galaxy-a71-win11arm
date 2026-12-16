"""H35: differential test of A71Guard's policy core (GuardCore.c).

Compiles the same GuardCore.c the kernel driver links and asks it two things
against a Python model:

  - A71GCheckCdb(): thousands of SCSI CDBs (WRITE(6/10/12/16), WRITE AND
    VERIFY, WRITE SAME, UNMAP/COMPARE-AND-WRITE/data-out, format/sanitize/
    mode-select, reads/inquiry/sync-cache) in every guard mode. The model and
    C must agree on allow/deny and deny reason for block 0, all four write
    ranges, straddles, truncated CDBs and unknown data-out commands.
  - A71GDefault/A71GConfigure/A71GArmWindow: the 64-byte report and request
    ABI, including bad magic/version/size/role, identity mismatches and the
    exact LUN0 window (20937474..31218654). Only the phone's UFS LUN 0 can be
    armed; everything else stays DENY.
  - A71GRequestOk/A71GSelectorOk: header and selector bounds (BusType
    nonzero, PathId/TargetId/Lun <= 0xFF) for the control-device requests.

The constants are checked against A71Lun0Core.h and WinBootCore.h so the guard
cannot drift from the UEFI write policy.

--self-test applies five GuardCore.c mutations (block 0 made writable, mode
check removed, data-out deny removed, window pin removed, straddle check
broken) and requires each to disagree with the fixed model.
"""

import os
import random
import re
import shutil
import struct
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

GUARD = os.path.join(lib.PROJECT, "windrv", "A71Guard")
DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
TMP = os.path.join(lib.PROJECT, "tmp", "harness-h35")

SHIM = r"""
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include "GuardCore.h"

int main (void)
{
  char line[4096];
  while (fgets (line, sizeof (line), stdin)) {
    if (line[0] == 'C') {
      unsigned long long mode, bus, path, target, lun, blocks, bsize, first, last;
      int dataout = 0;
      char hex[128];
      uint8_t cdb[16];
      unsigned int i, n = 0, hi, lo;
      A71G_REPORT r;
      if (sscanf (line + 1, "%llu %llu %llu %llu %llu %llu %llu %llu %llu %d %127s",
                  &mode, &bus, &path, &target, &lun, &blocks, &bsize, &first, &last,
                  &dataout, hex) != 11) {
        continue;
      }
      A71GDefault (&r);
      r.Mode = (uint32_t)mode;
      r.BusType = (uint32_t)bus;
      r.PathId = (uint32_t)path;
      r.TargetId = (uint32_t)target;
      r.Lun = (uint32_t)lun;
      r.Blocks = blocks;
      r.BlockSize = (uint32_t)bsize;
      r.First = first;
      r.Last = last;
      for (i = 0; hex[i] != 0 && hex[i + 1] != 0 && n < sizeof (cdb); i += 2) {
        if (hex[i] >= '0' && hex[i] <= '9') hi = (unsigned)(hex[i] - '0');
        else hi = (unsigned)(hex[i] >= 'a' ? hex[i] - 'a' + 10 : hex[i] - 'A' + 10);
        if (hex[i + 1] >= '0' && hex[i + 1] <= '9') lo = (unsigned)(hex[i + 1] - '0');
        else lo = (unsigned)(hex[i + 1] >= 'a' ? hex[i + 1] - 'a' + 10 : hex[i + 1] - 'A' + 10);
        cdb[n++] = (uint8_t)((hi << 4) | lo);
      }
      printf ("%d\n", A71GCheckCdb (&r, cdb, n, dataout));
    } else if (line[0] == 'S') {
      A71G_REPORT r;
      A71G_REQUEST q;
      unsigned long long magic, ver, size, role;
      unsigned long long cb, cp, ct, cl, cblk, cbs;
      unsigned long long ab, ap, at, al, ablk, abs;
      unsigned long long first, last;
      int c1, c2;
      if (sscanf (line + 1,
                  "%llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu %llu",
                  &magic, &ver, &size, &role,
                  &cb, &cp, &ct, &cl, &cblk, &cbs,
                  &ab, &ap, &at, &al, &ablk, &abs, &first, &last) != 18) {
        continue;
      }
      memset (&q, 0, sizeof (q));
      q.Magic = (uint32_t)magic;
      q.Version = (uint32_t)ver;
      q.Size = (uint32_t)size;
      q.Role = (uint32_t)role;
      q.BusType = (uint32_t)cb;
      q.PathId = (uint32_t)cp;
      q.TargetId = (uint32_t)ct;
      q.Lun = (uint32_t)cl;
      q.Blocks = cblk;
      q.BlockSize = (uint32_t)cbs;
      A71GDefault (&r);
      c1 = A71GConfigure (&r, &q);
      q.BusType = (uint32_t)ab;
      q.PathId = (uint32_t)ap;
      q.TargetId = (uint32_t)at;
      q.Lun = (uint32_t)al;
      q.Blocks = ablk;
      q.BlockSize = (uint32_t)abs;
      q.First = first;
      q.Last = last;
      c2 = A71GArmWindow (&r, &q);
      printf ("%d %d %u %u %u %u %u %u %u %u %u %llu %u %llu %llu\n",
              c1, c2, r.Mode, r.Magic, r.Version, r.Role, r.BusType, r.PathId,
              r.TargetId, r.Lun, r.BlockSize, (unsigned long long)r.Blocks,
              r.BlockSize, (unsigned long long)r.First, (unsigned long long)r.Last);
    } else if (line[0] == 'V') {
      A71G_REQUEST q;
      unsigned long long magic, ver, size, role, bus, path, target, lun;
      if (sscanf (line + 1, "%llu %llu %llu %llu %llu %llu %llu %llu",
                  &magic, &ver, &size, &role, &bus, &path, &target, &lun) != 8) {
        continue;
      }
      memset (&q, 0, sizeof (q));
      q.Magic = (uint32_t)magic;
      q.Version = (uint32_t)ver;
      q.Size = (uint32_t)size;
      q.Role = (uint32_t)role;
      q.BusType = (uint32_t)bus;
      q.PathId = (uint32_t)path;
      q.TargetId = (uint32_t)target;
      q.Lun = (uint32_t)lun;
      printf ("%d %d\n", A71GRequestOk (&q), A71GSelectorOk (&q));
    }
  }
  return 0;
}
"""


def build(workdir, core_text, header_text=None):
    os.makedirs(workdir, exist_ok=True)
    with open(os.path.join(workdir, "GuardCore.h"), "w") as f:
        f.write(header_text if header_text is not None else open(os.path.join(GUARD, "GuardCore.h")).read())
    with open(os.path.join(workdir, "GuardCore.c"), "w") as f:
        f.write(core_text)
    with open(os.path.join(workdir, "shim.c"), "w") as f:
        f.write(SHIM)
    exe = os.path.join(workdir, "shim")
    subprocess.run(["cc", "-O1", "-w", "-o", exe, os.path.join(workdir, "shim.c"),
                    os.path.join(workdir, "GuardCore.c"), "-I", workdir], check=True)
    return exe


def consts():
    h = open(os.path.join(GUARD, "GuardCore.h")).read()

    def c(name):
        m = re.search(r"#define\s+%s\s+\(?([0-9xXa-fA-F]+)[uUlL]*\)?" % name, h)
        if not m:
            raise SystemExit("missing %s" % name)
        return int(m.group(1), 0)

    names = ["A71G_MAGIC", "A71G_VERSION", "A71G_ROLE_DISK", "A71G_MODE_UNKNOWN",
             "A71G_MODE_DENY", "A71G_MODE_WINDOW", "A71G_BLOCK", "A71G_DISK_BLOCKS",
             "A71G_BUS_UFS", "A71G_WINDOW_FIRST", "A71G_WINDOW_LAST",
             "A71G_HEAD_FIRST", "A71G_HEAD_LAST", "A71G_TAIL_ENTRIES",
             "A71G_TAIL_ENTRIES_END", "A71G_TAIL_HEADER", "A71G_REPORT_SIZE",
             "A71G_REQUEST_SIZE"]
    k = {n: c(n) for n in names}
    # ioctl encoding and 64-bit struct layout
    k["IOCTL_QUERY"] = (0x7 << 16) | (1 << 14) | (0x8A0 << 2)
    k["IOCTL_CONFIGURE"] = (0x7 << 16) | (3 << 14) | (0x8A1 << 2)
    k["IOCTL_WINDOW"] = (0x7 << 16) | (3 << 14) | (0x8A2 << 2)
    k["IOCTL_DENY"] = (0x7 << 16) | (3 << 14) | (0x8A3 << 2)
    return k


def cdb_write6(op, lba, count):
    return bytes([op, (lba >> 16) & 0x1F, (lba >> 8) & 0xFF, lba & 0xFF, count & 0xFF, 0])


def cdb_write10(op, lba, count, length=10):
    return bytes([op, 0, (lba >> 24) & 0xFF, (lba >> 16) & 0xFF, (lba >> 8) & 0xFF, lba & 0xFF, 0,
                  (count >> 8) & 0xFF, count & 0xFF, 0])[:length]


def cdb_write12(op, lba, count, length=12):
    b = bytearray([op, 0])
    b += struct.pack(">I", lba & 0xFFFFFFFF)
    b += struct.pack(">I", count & 0xFFFFFFFF)
    b += b"\0\0"
    return bytes(b[:length])


def cdb_write16(op, lba, count, length=16):
    b = bytearray([op, 0])
    b += struct.pack(">Q", lba & 0xFFFFFFFFFFFFFFFF)
    b += struct.pack(">I", count & 0xFFFFFFFF)
    b += b"\0\0"
    return bytes(b[:length])


class Model:
    def __init__(self, k):
        self.k = k

    def range_ok(self, r, lba, count):
        k = self.k
        if r["Mode"] != k["A71G_MODE_WINDOW"]:
            return False
        if (r["BusType"] != k["A71G_BUS_UFS"] or r["PathId"] != 0 or
                r["TargetId"] != 0 or r["Lun"] != 0 or
                r["BlockSize"] != k["A71G_BLOCK"] or r["Blocks"] != k["A71G_DISK_BLOCKS"]):
            return False
        if count == 0 or lba < 0 or lba >= k["A71G_DISK_BLOCKS"] or count > k["A71G_DISK_BLOCKS"] - lba:
            return False
        for f, l in ((k["A71G_HEAD_FIRST"], k["A71G_HEAD_LAST"]),
                     (r["First"], r["Last"]),
                     (k["A71G_TAIL_ENTRIES"], k["A71G_TAIL_ENTRIES_END"]),
                     (k["A71G_TAIL_HEADER"], k["A71G_TAIL_HEADER"])):
            if f <= lba <= l and count <= l - lba + 1:
                return True
        return False

    def check(self, r, cdb, dataout):
        k = self.k
        if len(cdb) < 6:
            return 5
        op = cdb[0]
        if op in (0x04, 0x15, 0x33, 0x3B, 0x3F, 0x42, 0x48, 0x55, 0xB5, 0x85, 0xA1, 0x7F, 0x89):
            return 2
        lba = count = None
        if op in (0x0A, 0x0E):
            lba = ((cdb[1] & 0x1F) << 16) | (cdb[2] << 8) | cdb[3]
            count = cdb[4]
        elif op in (0x2A, 0x2E, 0x41):
            if len(cdb) < 10:
                return 5
            lba = struct.unpack(">I", cdb[2:6])[0]
            count = struct.unpack(">H", cdb[7:9])[0]
        elif op in (0xAA, 0xAE):
            if len(cdb) < 12:
                return 5
            lba = struct.unpack(">I", cdb[2:6])[0]
            count = struct.unpack(">I", cdb[6:10])[0]
        elif op in (0x8A, 0x8E):
            if len(cdb) < 16:
                return 5
            lba = struct.unpack(">Q", cdb[2:10])[0]
            count = struct.unpack(">I", cdb[10:14])[0]
        elif op == 0x93:
            if len(cdb) < 16:
                return 5
            lba = struct.unpack(">Q", cdb[2:10])[0]
            count = struct.unpack(">I", cdb[10:14])[0]
        else:
            return 4 if dataout else 0
        if r["Mode"] != k["A71G_MODE_WINDOW"]:
            return 1
        if count == 0:
            return 5
        if not self.range_ok(r, lba, count):
            return 3
        return 0

    def scenario(self, case):
        k = self.k
        (magic, ver, size, role, cb, cp, ct, cl, cblk, cbs,
         ab, ap, at, al, ablk, abs_, first, last) = case
        r = {"Mode": k["A71G_MODE_DENY"], "Magic": k["A71G_MAGIC"], "Version": k["A71G_VERSION"],
             "Role": k["A71G_ROLE_DISK"], "BusType": 0, "PathId": 0, "TargetId": 0,
             "Lun": 0, "BlockSize": 0, "Blocks": 0, "First": 0, "Last": 0}

        def req_ok():
            return magic == k["A71G_MAGIC"] and ver == k["A71G_VERSION"] and \
                size == k["A71G_REQUEST_SIZE"] and role == k["A71G_ROLE_DISK"]

        c1 = 0
        if req_ok() and cbs == k["A71G_BLOCK"] and 0 < cblk <= k["A71G_DISK_BLOCKS"] and \
                cb != 0 and cp <= 0xFF and ct <= 0xFF and cl <= 0xFF:
            r.update({"Mode": k["A71G_MODE_DENY"], "BusType": cb, "PathId": cp,
                      "TargetId": ct, "Lun": cl, "BlockSize": cbs, "Blocks": cblk,
                      "First": 0, "Last": 0})
            c1 = 1
        c2 = 0
        if req_ok() and r["Role"] == k["A71G_ROLE_DISK"] and \
                r["BusType"] == k["A71G_BUS_UFS"] and r["PathId"] == 0 and \
                r["TargetId"] == 0 and r["Lun"] == 0 and \
                r["BlockSize"] == k["A71G_BLOCK"] and r["Blocks"] == k["A71G_DISK_BLOCKS"] and \
                ab == r["BusType"] and ap == r["PathId"] and at == r["TargetId"] and \
                al == r["Lun"] and ablk == r["Blocks"] and abs_ == r["BlockSize"] and \
                first == k["A71G_WINDOW_FIRST"] and last == k["A71G_WINDOW_LAST"]:
            r["First"] = first
            r["Last"] = last
            r["Mode"] = k["A71G_MODE_WINDOW"]
            c2 = 1
        return "%d %d %d %d %d %d %d %d %d %d %d %d %d %d %d" % (
            c1, c2, r["Mode"], r["Magic"], r["Version"], r["Role"], r["BusType"],
            r["PathId"], r["TargetId"], r["Lun"], r["BlockSize"], r["Blocks"],
            r["BlockSize"], r["First"], r["Last"])


def check_cases(k):
    cases = []
    good = dict(Mode=k["A71G_MODE_WINDOW"], BusType=k["A71G_BUS_UFS"], PathId=0,
                TargetId=0, Lun=0, Blocks=k["A71G_DISK_BLOCKS"], BlockSize=k["A71G_BLOCK"],
                First=k["A71G_WINDOW_FIRST"], Last=k["A71G_WINDOW_LAST"])
    lbas = {0, 1, 3, 4, k["A71G_WINDOW_FIRST"] - 1, k["A71G_WINDOW_FIRST"],
            k["A71G_WINDOW_FIRST"] + 1, k["A71G_WINDOW_LAST"] - 1,
            k["A71G_WINDOW_LAST"], k["A71G_WINDOW_LAST"] + 1,
            k["A71G_TAIL_ENTRIES"] - 1, k["A71G_TAIL_ENTRIES"],
            k["A71G_TAIL_ENTRIES_END"], k["A71G_TAIL_ENTRIES_END"] + 1,
            k["A71G_TAIL_HEADER"] - 1, k["A71G_TAIL_HEADER"],
            k["A71G_TAIL_HEADER"] + 1, k["A71G_DISK_BLOCKS"] - 1, k["A71G_DISK_BLOCKS"]}
    for mode in (0, 1, 2):
        for lba in sorted(lbas):
            for count in (0, 1, 2, 3, 4, 8, 0x100):
                for op, mk in ((0x0A, lambda o, l, c: cdb_write6(o, l, c)),
                               (0x2A, lambda o, l, c: cdb_write10(o, l, c)),
                               (0x8A, lambda o, l, c: cdb_write16(o, l, c))):
                    cdb = mk(op, lba, count)
                    for dataout in (0, 1):
                        cases.append((mode, lba, cdb, dataout))
    # all write forms and destructive opcodes
    for op in (0x0A, 0x0E, 0x2A, 0x2E, 0x41, 0xAA, 0xAE, 0x8A, 0x8E, 0x93,
               0x04, 0x15, 0x3B, 0x3F, 0x48, 0x55, 0xB5, 0x42, 0x33, 0x1B, 0x35, 0x25, 0x12, 0x28,
               0x85, 0xA1, 0x7F, 0x89):
        for dataout in (0, 1):
            for lba in (0, 1, 3, 4, k["A71G_WINDOW_FIRST"], k["A71G_WINDOW_LAST"], k["A71G_TAIL_HEADER"]):
                if op in (0x0A, 0x0E):
                    cdb = cdb_write6(op, lba, 2)
                elif op in (0xAA, 0xAE):
                    cdb = cdb_write12(op, lba, 2)
                elif op in (0x8A, 0x8E, 0x93):
                    cdb = cdb_write16(op, lba, 2)
                elif op in (0x2A, 0x2E, 0x41):
                    cdb = cdb_write10(op, lba, 2)
                else:
                    cdb = bytes([op, 0, 0, 0, 0, 0] + [0] * 10)
                cases.append((2, lba, cdb, dataout))
    # truncations and random pass-through / random CDBs
    rng = random.Random(3509)
    for _ in range(4000):
        op = rng.randrange(0, 256)
        ln = rng.choice([0, 5, 6, 9, 10, 11, 12, 15, 16])
        cdb = bytes([op]) + bytes(rng.randrange(0, 256) for _ in range(max(0, ln - 1)))
        if op in (0x2A, 0x2E, 0x41, 0xAA, 0xAE, 0x8A, 0x8E, 0x93, 0x0A, 0x0E):
            lba = rng.choice([rng.randrange(0, k["A71G_DISK_BLOCKS"] + 8),
                              rng.randrange(max(0, k["A71G_WINDOW_FIRST"] - 3),
                                            k["A71G_WINDOW_LAST"] + 3),
                              rng.randrange(max(0, k["A71G_TAIL_ENTRIES"] - 2),
                                            k["A71G_TAIL_HEADER"] + 2)])
            count = rng.choice([0, 1, 2, 3, 8, 9, rng.randrange(0, 300)])
            if op in (0x0A, 0x0E):
                cdb = cdb_write6(op, lba, count)
            elif op in (0x2A, 0x2E, 0x41):
                cdb = cdb_write10(op, lba, count, rng.choice([6, 9, 10]))
            elif op in (0xAA, 0xAE):
                cdb = cdb_write12(op, lba, count, rng.choice([10, 11, 12]))
            else:
                cdb = cdb_write16(op, lba, count, rng.choice([12, 15, 16]))
        mode = rng.choice([0, 1, 2, 2, 2])
        cases.append((mode, 0, cdb, int(rng.random() < 0.5)))
    return good, cases


def ask(exe, lines):
    out = subprocess.run([exe], input="".join(lines), capture_output=True, text=True, check=True).stdout
    return [line.strip() for line in out.strip().splitlines()]


def chk_line(k, good, case):
    mode, lba, cdb, dataout = case
    r = dict(good)
    r["Mode"] = mode
    return "C %d %d %d %d %d %d %d %d %d %d %s\n" % (
        r["Mode"], r["BusType"], r["PathId"], r["TargetId"], r["Lun"], r["Blocks"],
        r["BlockSize"], r["First"], r["Last"], dataout, cdb.hex())


def selector_cases(k):
    base = [k["A71G_MAGIC"], k["A71G_VERSION"], k["A71G_REQUEST_SIZE"],
            k["A71G_ROLE_DISK"], k["A71G_BUS_UFS"], 0, 0, 0]
    s = [base]
    for idx, bad in ((0, 0), (0, 0x12345678), (1, 2), (1, 4),
                     (2, 32), (2, 128), (3, 1)):
        c = list(base); c[idx] = bad; s.append(c)
    for idx, bad in ((4, 0), (5, 0x100), (6, 0x100), (7, 0x100)):
        c = list(base); c[idx] = bad; s.append(c)
    c = list(base); c[4:8] = [1, 0xFF, 0xFF, 0xFF]; s.append(c)
    c = list(base); c[4:8] = [0xFFFFFFFF, 0xFF, 0xFF, 0xFF]; s.append(c)
    return s


def selector_model(k, case):
    magic, ver, size, role, bus, path, target, lun = case
    req = (magic == k["A71G_MAGIC"] and ver == k["A71G_VERSION"] and
           size == k["A71G_REQUEST_SIZE"] and role == k["A71G_ROLE_DISK"])
    sel = req and bus != 0 and path <= 0xFF and target <= 0xFF and lun <= 0xFF
    return "%d %d" % (1 if req else 0, 1 if sel else 0)


def scenarios(k):
    good_id = (k["A71G_BUS_UFS"], 0, 0, 0, k["A71G_DISK_BLOCKS"], k["A71G_BLOCK"])
    win = (k["A71G_WINDOW_FIRST"], k["A71G_WINDOW_LAST"])
    s = []
    # (magic, ver, size, role, cfg6, arm6, first, last)
    base = [k["A71G_MAGIC"], k["A71G_VERSION"], k["A71G_REQUEST_SIZE"], k["A71G_ROLE_DISK"]] + \
           list(good_id) + list(good_id) + list(win)
    s.append(base)
    for idx, bad in ((0, 0x12345678), (1, 2), (2, 32), (3, 1)):
        c = list(base); c[idx] = bad; s.append(c)
    for idx, bad in ((4, 0x12), (5, 1), (6, 1), (7, 1), (8, k["A71G_DISK_BLOCKS"] - 1), (9, 512)):
        c = list(base); c[idx] = bad; s.append(c)
    for idx, bad in ((10, 0x12), (11, 1), (12, 1), (13, 1), (14, k["A71G_DISK_BLOCKS"] - 1), (15, 512)):
        c = list(base); c[idx] = bad; s.append(c)
    for idx, bad in ((16, k["A71G_WINDOW_FIRST"] - 1), (16, 0), (17, k["A71G_WINDOW_LAST"] + 1), (17, 0)):
        c = list(base); c[idx] = bad; s.append(c)
    # non-LUN0 disk identity cannot arm even with the right window
    for idx, bad in ((4, 1), (5, 1), (6, 1), (7, 1), (8, 2048), (9, 4096)):
        c = list(base); c[idx] = bad; c[10 + (idx - 4)] = bad; s.append(c)
    return s


def main():
    k = consts()
    # constants must match the UEFI policy
    h_l = open(os.path.join(DIR, "A71Lun0Core.h")).read()
    h_w = open(os.path.join(DIR, "WinBootCore.h")).read()
    def cval(text, name):
        m = re.search(r"#define\s+%s\s+\(?([0-9xXa-fA-F]+)[uUlL]*\)?" % name, text)
        return int(m.group(1), 0) if m else None
    checks = [
        (k["A71G_WINDOW_FIRST"] == cval(h_l, "A71L_WINDOW_FIRST"), "window first == A71Lun0Core.h"),
        (k["A71G_WINDOW_LAST"] == cval(h_l, "A71L_WINDOW_LAST"), "window last == A71Lun0Core.h"),
        (k["A71G_WINDOW_FIRST"] == cval(h_w, "A71B_WINDOW_FIRST"), "window first == WinBootCore.h"),
        (k["A71G_WINDOW_LAST"] == cval(h_w, "A71B_WINDOW_LAST"), "window last == WinBootCore.h"),
        (k["A71G_TAIL_ENTRIES"] == cval(h_w, "A71B_TAIL_ENTRIES"), "backup entries"),
        (k["A71G_TAIL_ENTRIES_END"] == cval(h_w, "A71B_TAIL_ENTRIES_END"), "backup entries end"),
        (k["A71G_TAIL_HEADER"] == cval(h_w, "A71B_TAIL_HEADER"), "backup header"),
        (k["A71G_HEAD_FIRST"] == 1 and k["A71G_HEAD_LAST"] == 3, "primary GPT blocks 1..3"),
        (k["A71G_MAGIC"] == cval(h_l, "A71L_GUARD_MAGIC"), "guard magic == A71Lun0Core.h"),
        (k["A71G_VERSION"] == 3, "guard version 3"),
        (k["A71G_MODE_WINDOW"] == cval(h_l, "A71L_GUARD_WINDOW"), "window mode == A71Lun0Core.h"),
        (k["A71G_MODE_DENY"] == cval(h_l, "A71L_GUARD_DENY"), "deny mode == A71Lun0Core.h"),
        (k["A71G_MODE_UNKNOWN"] == cval(h_l, "A71L_GUARD_UNKNOWN"), "unknown mode == A71Lun0Core.h"),
        (k["A71G_ROLE_DISK"] == 0, "disk guard role is 0"),
        (k["A71G_BUS_UFS"] == cval(h_l, "A71L_BUS_UFS"), "UFS bus type == A71Lun0Core.h"),
        (k["A71G_DISK_BLOCKS"] == cval(h_l, "A71L_DISK_BLOCKS"), "disk blocks == A71Lun0Core.h"),
        (k["A71G_REPORT_SIZE"] == 64 and k["A71G_REQUEST_SIZE"] == 64, "ABI structs are 64 bytes"),
        (k["IOCTL_QUERY"] == 0x76280, "ioctl query encodes"),
        (k["IOCTL_CONFIGURE"] == 0x7E284, "ioctl configure encodes"),
        (k["IOCTL_WINDOW"] == 0x7E288, "ioctl window encodes"),
        (k["IOCTL_DENY"] == 0x7E28C, "ioctl deny encodes"),
    ]
    badc = [name for ok, name in checks if not ok]
    if badc:
        for name in badc:
            print("FAIL", name)
        return 1

    core = open(os.path.join(GUARD, "GuardCore.c")).read()
    shutil.rmtree(TMP, ignore_errors=True)
    exe = build(os.path.join(TMP, "real"), core)
    good, cases = check_cases(k)
    lines = [chk_line(k, good, c) for c in cases]
    sc = scenarios(k)
    slines = ["S " + " ".join(str(x) for x in c) + "\n" for c in sc]
    vc = selector_cases(k)
    vlines = ["V " + " ".join(str(x) for x in c) + "\n" for c in vc]
    n_c = len(lines)
    n_s = len(slines)
    got = ask(exe, lines + slines + vlines)
    model = Model(k)
    mism = 0
    for case, line in zip(cases, got[:n_c]):
        want = str(model.check(dict(good, Mode=case[0]), case[2], case[3]))
        if line != want:
            mism += 1
            if mism <= 5:
                print("MISMATCH", case[0], case[2].hex(), case[3], "C", line, "model", want)
    for case, line in zip(sc, got[n_c:n_c + n_s]):
        want = model.scenario(case)
        if line != want:
            mism += 1
            if mism <= 5:
                print("SCENARIO MISMATCH", case)
                print("  C    ", line)
                print("  model", want)
    for case, line in zip(vc, got[n_c + n_s:]):
        want = selector_model(k, case)
        if line != want:
            mism += 1
            if mism <= 5:
                print("SELECTOR MISMATCH", case, "C", line, "model", want)
    print("H35: %d CDB cases, %d ABI scenarios, %d selector cases, %d mismatches" %
          (len(cases), len(sc), len(vc), mism))
    if mism:
        shutil.rmtree(TMP, ignore_errors=True)
        return 1
    print("PASS H35: GuardCore matches the model (%d/%d checks)" % (len(checks), len(checks)))

    if "--self-test" in sys.argv:
        mutants = [
            ("block 0 writable", "header", "#define A71G_HEAD_FIRST       1ull",
             "#define A71G_HEAD_FIRST       0ull"),
            ("mode check removed", "core",
             "  if (R == 0 || R->Mode != A71G_MODE_WINDOW) {\n    return A71G_DENY_MODE;",
             "  if (R == 0 || 0) {\n    return A71G_DENY_MODE;"),
            ("data-out deny removed", "core",
             "      if (DataOut) {\n        return A71G_DENY_DATAOUT;",
             "      if (0) {\n        return A71G_DENY_DATAOUT;"),
            ("window pin removed", "core",
             "if (Q->First != A71G_WINDOW_FIRST || Q->Last != A71G_WINDOW_LAST) {",
             "if (0) {"),
            ("straddle check broken", "core",
             "Count <= Ranges[i].Last - Lba + 1",
             "Count <= Ranges[i].Last"),
        ]
        probe_cases = cases
        probe_lines = [chk_line(k, good, c) for c in probe_cases] + slines + vlines
        real_probe = ask(exe, probe_lines)
        rej = 0
        header = open(os.path.join(GUARD, "GuardCore.h")).read()
        for name, where, old, new in mutants:
            src = header if where == "header" else core
            if old not in src:
                print("SELF-TEST FAIL: cannot find mutation '%s'" % name)
                continue
            mut_header = header.replace(old, new, 1) if where == "header" else None
            mut_core = core.replace(old, new, 1) if where == "core" else core
            mut_exe = build(os.path.join(TMP, "m" + str(rej)), mut_core, mut_header)
            if ask(mut_exe, probe_lines) != real_probe:
                rej += 1
            else:
                print("SELF-TEST FAIL: mutant '%s' behaves like the real core" % name)
        print("self-test: %d/%d mutants rejected" % (rej, len(mutants)))
        shutil.rmtree(TMP, ignore_errors=True)
        return 0 if rej == len(mutants) else 1
    shutil.rmtree(TMP, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
