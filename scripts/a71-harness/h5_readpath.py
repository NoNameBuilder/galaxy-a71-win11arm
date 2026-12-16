"""H5: differential fuzz of the real read-path code against a Python model.

WinBootCore.h is compiled as C (with a few typedef shims) and fed random
requests; a Python model of the same rules must agree on every one: status,
pieces sent to the backend, blocks read, zero-filled blocks, refused counts,
failed/closed flags, and the CRC of the caller's buffer.

That is what keeps the allow-list honest: the backend is only called for listed
blocks, the request is cut at A71B_MAX_COMMAND, unlisted blocks are zeros, and a
failed or closed state stops everything.

--self-test recompiles the shim against a header copy with a corrupted window
and requires a mismatch with the model.
"""

import os
import random
import shutil
import struct
import subprocess
import sys
import zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
TMP = os.path.join(lib.PROJECT, "tmp", "harness-h5")
PAT = bytes(i & 0xFF for i in range(4096))

SHIM = r"""
#include <stdio.h>
#include <stdint.h>
#include <string.h>

typedef uint8_t  UINT8;
typedef uint32_t UINT32;
typedef uint64_t UINT64;
typedef int32_t  INT32;
typedef int      BOOLEAN;
typedef char     CHAR8;
typedef void     VOID;

#define STATIC static
#define IN
#define OUT
#define CONST const
#define TRUE  1
#define FALSE 0

#include "WinBootCore.h"

static BOOLEAN
Backend (
  IN  VOID   *Context,
  IN  UINT32  Lba,
  IN  UINT32  Count,
  OUT UINT8  *Target)
{
  UINT32 i;
  (void)Context;
  for (i = 0; i < Count; i++) {
    UINT8 *b = Target + (UINT64)i * A71B_BLOCK;
    UINT32 j;
    UINT64 v = ((UINT64)Lba + i) * 0x9E3779B97F4A7C15ull;
    for (j = 0; j < A71B_BLOCK; j++) {
      b[j] = (UINT8)(v >> ((j & 7) * 8)) ^ (UINT8)j;
    }
  }
  return TRUE;
}

static UINT32
Crc32 (const UINT8 *p, UINT64 n)
{
  UINT32 c = 0xFFFFFFFFu;
  UINT64 i;
  UINT32 k;
  for (i = 0; i < n; i++) {
    c ^= p[i];
    for (k = 0; k < 8; k++) {
      c = (c >> 1) ^ (0xEDB88320u & (UINT32)(-(INT32)(c & 1)));
    }
  }
  return c ^ 0xFFFFFFFFu;
}

int
main (void)
{
  char line[256];
  A71B_STATE st;
  static UINT8 big[512 * A71B_BLOCK];
  while (fgets (line, sizeof (line), stdin)) {
    unsigned long long media, lba, size;
    int closed, failed;
    UINT64 want;
    A71B_STATUS rc;
    if (sscanf (line, "%llu %llu %llu %d %d", &media, &lba, &size, &closed, &failed) != 5) {
      continue;
    }
    want = size > sizeof (big) ? sizeof (big) : size;   /* cap the buffer */
    memset (&st, 0, sizeof (st));
    st.Closed = closed ? TRUE : FALSE;
    st.Failed = failed ? TRUE : FALSE;
    memset (big, 0xA5, sizeof (big));
    rc = A71BootRead (&st, (UINT32)media, lba, size, big, Backend, NULL);
    printf ("%d %llu %llu %llu %llu %llu %d %d %u\n", (int)rc,
            (unsigned long long)st.Commands, (unsigned long long)st.Blocks,
            (unsigned long long)st.Zeros, (unsigned long long)st.Refused,
            (unsigned long long)st.Writes, st.Failed, st.Closed,
            Crc32 (big, want));
  }
  return 0;
}
"""


def build(workdir, header_text):
    os.makedirs(workdir, exist_ok=True)
    with open(os.path.join(workdir, "WinBootCore.h"), "w") as f:
        f.write(header_text)
    src = os.path.join(workdir, "shim.c")
    with open(src, "w") as f:
        f.write(SHIM)
    exe = os.path.join(workdir, "shim")
    subprocess.run(["cc", "-O1", "-w", "-o", exe, src, "-I", workdir], check=True)
    return exe


def constants(header):
    def c(name):
        import re
        m = re.search(r"#define\s+%s\s+(0[xX][0-9a-fA-F]+|[0-9]+)[uUlL]*" % name, header)
        if not m:
            raise SystemExit("missing %s" % name)
        return int(m.group(1), 0)
    return {n: c(n) for n in ("A71B_BLOCK", "A71B_DISK_BLOCKS", "A71B_HEAD_LAST",
                              "A71B_WINDOW_FIRST", "A71B_WINDOW_LAST", "A71B_TAIL_ENTRIES",
                              "A71B_TAIL_ENTRIES_END", "A71B_TAIL_HEADER",
                              "A71B_MAX_COMMAND", "A71B_MEDIA_ID")}


class Model:
    def __init__(self, k):
        self.k = k
        self.ranges = [(0, k["A71B_HEAD_LAST"]),
                       (k["A71B_WINDOW_FIRST"], k["A71B_WINDOW_LAST"]),
                       (k["A71B_TAIL_ENTRIES"], k["A71B_TAIL_ENTRIES_END"]),
                       (k["A71B_TAIL_HEADER"], k["A71B_TAIL_HEADER"])]

    def range_of(self, lba, count):
        k = self.k
        if count == 0 or lba >= k["A71B_DISK_BLOCKS"] or count > k["A71B_DISK_BLOCKS"] - lba:
            return -1
        for i, (f, l) in enumerate(self.ranges):
            if lba >= f and lba <= l and count <= l - lba + 1:
                return i
        return -1

    def piece(self, lba, count, maxn):
        """Lba inside a range decides; the piece stops at the range end, at Max, or at the next range."""
        k = self.k
        nxt = k["A71B_DISK_BLOCKS"]
        for f, l in self.ranges:
            if f <= lba <= l:
                return min(count, l - lba + 1, maxn), True
            if f > lba and f < nxt:
                nxt = f
        return min(count, nxt - lba), False

    def read(self, media, lba, size, closed, failed):
        k = self.k
        st = {"Commands": 0, "Blocks": 0, "Zeros": 0, "Refused": 0, "Writes": 0,
              "Failed": bool(failed), "Closed": bool(closed)}
        buf = bytearray(b"\xA5" * min(size, 512 * k["A71B_BLOCK"]))
        want = len(buf)
        if media != k["A71B_MEDIA_ID"]:
            st["Refused"] += 1
            return 1, st, zlib.crc32(bytes(buf)) & 0xFFFFFFFF
        if size != 0 and size % k["A71B_BLOCK"] != 0:
            st["Refused"] += 1
            return 2, st, zlib.crc32(bytes(buf)) & 0xFFFFFFFF
        count = size // k["A71B_BLOCK"]
        if lba >= k["A71B_DISK_BLOCKS"] or (count and count > k["A71B_DISK_BLOCKS"] - lba):
            st["Refused"] += 1
            return 3, st, zlib.crc32(bytes(buf)) & 0xFFFFFFFF
        if st["Failed"] or st["Closed"]:
            st["Refused"] += 1
            return 4, st, zlib.crc32(bytes(buf)) & 0xFFFFFFFF
        at, blocks = lba, count
        off = 0
        while blocks:
            n, listed = self.piece(at, blocks, k["A71B_MAX_COMMAND"])
            if listed:
                if n == 0 or n > k["A71B_MAX_COMMAND"] or self.range_of(at, n) < 0:
                    st["Failed"] = True
                    st["Refused"] += 1
                    return 4, st, zlib.crc32(bytes(buf)) & 0xFFFFFFFF
                for i in range(n):
                    val = (at + i) * 0x9E3779B97F4A7C15 & 0xFFFFFFFFFFFFFFFF
                    tile = (struct.pack("<Q", val) * (k["A71B_BLOCK"] // 8))
                    data = (int.from_bytes(tile, "little") ^ int.from_bytes(PAT, "little")).to_bytes(k["A71B_BLOCK"], "little")
                    take = min(k["A71B_BLOCK"], want - off)
                    buf[off:off + take] = data[:take]
                    off += k["A71B_BLOCK"]
                st["Commands"] += 1
                st["Blocks"] += n
            else:
                take = min(n * k["A71B_BLOCK"], want - off)
                buf[off:off + take] = b"\0" * take
                off += n * k["A71B_BLOCK"]
                st["Zeros"] += n
            at += n
            blocks -= n
        return 0, st, zlib.crc32(bytes(buf)) & 0xFFFFFFFF


def fmt(row):
    status, st, crc = row
    return "%d %d %d %d %d %d %d %d %d" % (status, st["Commands"], st["Blocks"],
                                           st["Zeros"], st["Refused"], st["Writes"],
                                           int(st["Failed"]), int(st["Closed"]), crc)


def vectors(k):
    v = []
    for lba in (0, 1, 3, 4, 5, 6, 7,
                k["A71B_WINDOW_FIRST"] - 1, k["A71B_WINDOW_FIRST"],
                k["A71B_WINDOW_FIRST"] + 1, k["A71B_WINDOW_LAST"] - 1,
                k["A71B_WINDOW_LAST"], k["A71B_WINDOW_LAST"] + 1,
                k["A71B_TAIL_ENTRIES"] - 1, k["A71B_TAIL_ENTRIES"],
                k["A71B_TAIL_ENTRIES_END"], k["A71B_TAIL_ENTRIES_END"] + 1,
                k["A71B_TAIL_HEADER"], k["A71B_DISK_BLOCKS"] - 1, k["A71B_DISK_BLOCKS"]):
        for blocks in (0, 1, 2, 8, 9, 64):
            if 0 <= lba < k["A71B_DISK_BLOCKS"]:
                v.append((k["A71B_MEDIA_ID"], lba, blocks * k["A71B_BLOCK"], 0, 0))
                v.append((k["A71B_MEDIA_ID"], lba, blocks * k["A71B_BLOCK"], 1, 0))
                v.append((k["A71B_MEDIA_ID"], lba, blocks * k["A71B_BLOCK"], 0, 1))
            v.append((k["A71B_MEDIA_ID"] + 1, lba, blocks * k["A71B_BLOCK"], 0, 0))
    v.append((k["A71B_MEDIA_ID"], 0, k["A71B_BLOCK"] // 2, 0, 0))
    v.append((k["A71B_MEDIA_ID"], 0, 0, 0, 0))
    v.append((k["A71B_MEDIA_ID"], k["A71B_DISK_BLOCKS"] + 1000, k["A71B_BLOCK"], 0, 0))
    return v


def ask(exe, cases):
    text = "".join("%d %d %d %d %d\n" % c for c in cases)
    out = subprocess.run([exe], input=text, capture_output=True, text=True, check=True).stdout
    return [line.strip() for line in out.strip().splitlines()]


def fuzz(k, n=4000, seed=7150):
    rng = random.Random(seed)
    cases = list(vectors(k))
    for _ in range(n):
        media = k["A71B_MEDIA_ID"] if rng.random() < 0.9 else rng.randrange(0, 1 << 32)
        lba = rng.choice([rng.randrange(0, k["A71B_DISK_BLOCKS"] + 8),
                          rng.randrange(max(0, k["A71B_WINDOW_FIRST"] - 4),
                                        k["A71B_WINDOW_LAST"] + 4)])
        blocks = rng.choice([0, 1, 2, 7, 8, 9, 63, 64, rng.randrange(0, 400)])
        size = blocks * k["A71B_BLOCK"] + (rng.choice([0, 0, 1, 512]) if rng.random() < 0.1 else 0)
        cases.append((media, lba, size, int(rng.random() < 0.1), int(rng.random() < 0.1)))
    return cases


def main():
    header = open(os.path.join(DIR, "WinBootCore.h")).read()
    k = constants(header)
    shutil.rmtree(TMP, ignore_errors=True)
    exe = build(os.path.join(TMP, "real"), header)
    cases = fuzz(k)
    got = ask(exe, cases)
    model = Model(k)
    bad = 0
    for case, line in zip(cases, got):
        want = fmt(model.read(case[0], case[1], case[2], case[3], case[4]))
        if line != want:
            bad += 1
            if bad <= 5:
                print("MISMATCH", case)
                print("  C    ", line)
                print("  model", want)
    print("H5: %d requests, %d mismatches" % (len(cases), bad))
    if bad:
        shutil.rmtree(TMP, ignore_errors=True)
        return 1
    print("PASS H5: C read path == model (allow-list, 8-block pieces, zeros, stop)")

    if "--self-test" in sys.argv:
        mut_header = header.replace("#define A71B_WINDOW_FIRST     20937474U",
                                    "#define A71B_WINDOW_FIRST     20937473U")
        assert mut_header != header, "window mutant did not apply"
        mut = build(os.path.join(TMP, "mut"), mut_header)
        probe = [(k["A71B_MEDIA_ID"], k["A71B_WINDOW_FIRST"] - 1, k["A71B_BLOCK"], 0, 0),
                 (k["A71B_MEDIA_ID"], k["A71B_TAIL_HEADER"] - 1, k["A71B_BLOCK"], 0, 0)]
        mline = ask(mut, probe)
        rline = ask(exe, probe)
        if mline == rline:
            print("SELF-TEST FAIL: window mutant behaves like the real code")
            return 1
        # model mutation: forget the backup header range
        m2 = Model(k)
        m2.ranges = m2.ranges[:3]
        case = (k["A71B_MEDIA_ID"], k["A71B_TAIL_HEADER"], k["A71B_BLOCK"], 0, 0)
        if fmt(m2.read(*case)) == fmt(model.read(*case)):
            print("SELF-TEST FAIL: range model mutant passed")
            return 1
        print("self-test: 2/2 mutants rejected")
    shutil.rmtree(TMP, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
