"""H34: differential fuzz of the write-enabled WinBootCore.h path.

H5 covers the read path. The write-enabled build (`A71_UFS_WRITE_PATH`) has a
second path in the same header: A71BootWriteData(). It is compiled with the
real header and fed random requests; a Python model of the write rules must
agree on every one: status, backend calls with exact LBA/count/data, blocks
written, refusals, Writes/Commands/Written counters, and the failed/closed
latches.

The write allow-list differs from the read list in one kernel place: block 0
(the protective MBR) is NOT writable. Writes straddling a range boundary are
refused before any backend call; valid writes are cut into pieces of at most
A71B_MAX_COMMAND blocks.

--self-test compiles four source mutations (block 0 made writable, the
straddle check removed, the piece cap reduced, the closed/failed latch made an
AND) and requires each to disagree with the fixed model.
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
TMP = os.path.join(lib.PROJECT, "tmp", "harness-h34")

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

#define A71_UFS_WRITE_PATH

#include "WinBootCore.h"

static UINT32 gCalls;
static UINT32 gCallHash = 2166136261u;
static UINT32 gFailAt;

static void
hash_byte (UINT8 b)
{
  gCallHash ^= b;
  gCallHash *= 16777619u;
}

static void
hash_u32 (UINT32 v)
{
  hash_byte ((UINT8)(v));
  hash_byte ((UINT8)(v >> 8));
  hash_byte ((UINT8)(v >> 16));
  hash_byte ((UINT8)(v >> 24));
}

static BOOLEAN
Backend (
  IN  VOID   *Context,
  IN  UINT32  Lba,
  IN  UINT32  Count,
  IN  UINT8  *Source)
{
  UINT64 i;
  (void)Context;
  gCalls++;
  if (gFailAt != 0 && gCalls == gFailAt) {
    return FALSE;
  }
  hash_u32 (Lba);
  hash_u32 (Count);
  for (i = 0; i < (UINT64)Count * A71B_BLOCK; i++) {
    hash_byte (Source[i]);
  }
  return TRUE;
}

int
main (void)
{
  char line[256];
  A71B_STATE st;
  static UINT8 big[512 * A71B_BLOCK];
  UINT32 seq = 1;
  while (fgets (line, sizeof (line), stdin)) {
    unsigned long long media, lba, size;
    int closed, failed, nullbackend;
    UINT64 i, want;
    A71B_STATUS rc;
    if (sscanf (line, "%llu %llu %llu %d %d %d %u", &media, &lba, &size, &closed, &failed,
                &nullbackend, &gFailAt) != 7) {
      continue;
    }
    want = size > sizeof (big) ? sizeof (big) : size;
    for (i = 0; i < want; i++) {
      big[i] = (UINT8)(((lba + i) * 131u + seq * 17u) & 0xFF);
    }
    memset (&st, 0, sizeof (st));
    st.Closed = closed ? TRUE : FALSE;
    st.Failed = failed ? TRUE : FALSE;
    gCalls = 0;
    gCallHash = 2166136261u;
    rc = A71BootWriteData (&st, (UINT32)media, lba, size, big,
                           nullbackend ? NULL : Backend, NULL);
    printf ("%d %llu %llu %llu %llu %llu %d %d %u %u\n", (int)rc,
            (unsigned long long)st.Commands, (unsigned long long)st.Written,
            (unsigned long long)st.Refused, (unsigned long long)st.Writes,
            (unsigned long long)st.Blocks, st.Failed, st.Closed,
            gCalls, gCallHash);
    seq++;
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
    import re
    def c(name):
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
        self.write_ranges = [(1, k["A71B_HEAD_LAST"]),
                             (k["A71B_WINDOW_FIRST"], k["A71B_WINDOW_LAST"]),
                             (k["A71B_TAIL_ENTRIES"], k["A71B_TAIL_ENTRIES_END"]),
                             (k["A71B_TAIL_HEADER"], k["A71B_TAIL_HEADER"])]

    def range_of(self, lba, count):
        k = self.k
        if count == 0 or lba >= k["A71B_DISK_BLOCKS"] or count > k["A71B_DISK_BLOCKS"] - lba:
            return -1
        for i, (f, l) in enumerate(self.write_ranges):
            if lba >= f and lba <= l and count <= l - lba + 1:
                return i
        return -1

    def write(self, media, lba, size, closed, failed, nullbackend, failat, seq):
        k = self.k
        st = {"Commands": 0, "Written": 0, "Refused": 0, "Writes": 0,
              "Failed": bool(failed), "Closed": bool(closed)}
        st["Writes"] += 1
        if media != k["A71B_MEDIA_ID"]:
            st["Refused"] += 1
            return 1, st, 0, 2166136261
        if nullbackend and size == 0:
            # NULL backend is only used if a piece is sent; zero-size does not send
            pass
        if size != 0 and size % k["A71B_BLOCK"] != 0:
            st["Refused"] += 1
            return 2, st, 0, 2166136261
        count = size // k["A71B_BLOCK"]
        if size != 0 and (lba < 0 or lba >= k["A71B_DISK_BLOCKS"] or count > k["A71B_DISK_BLOCKS"] - lba):
            st["Refused"] += 1
            return 3, st, 0, 2166136261
        if st["Failed"] or st["Closed"]:
            st["Refused"] += 1
            return 4, st, 0, 2166136261
        if count == 0:
            return 0, st, 0, 2166136261
        if self.range_of(lba, count) < 0:
            st["Refused"] += 1
            return 5, st, 0, 2166136261

        calls = 0
        h = 2166136261
        at = lba
        blocks = count
        data = bytearray()
        want = min(size, 512 * k["A71B_BLOCK"] - 0)
        for i in range(want):
            data.append(((lba + i) * 131 + seq * 17) & 0xFF)
        off = 0
        while blocks:
            n = min(blocks, k["A71B_MAX_COMMAND"])
            if n == 0 or n > k["A71B_MAX_COMMAND"] or self.range_of(at, n) < 0 or nullbackend:
                st["Failed"] = True
                st["Refused"] += 1
                return 4, st, calls, h
            calls += 1
            if failat != 0 and calls == failat:
                # the backend is called and returns FALSE: its failed call still
                # counts as a call in the C shim before the return check
                st["Failed"] = True
                st["Refused"] += 1
                return 4, st, calls, h
            for v in (at, n):
                for b in struct.pack("<I", v):
                    h ^= b
                    h = (h * 16777619) & 0xFFFFFFFF
            chunk = data[off:off + n * k["A71B_BLOCK"]]
            for b in chunk:
                h ^= b
                h = (h * 16777619) & 0xFFFFFFFF
            st["Commands"] += 1
            st["Written"] += n
            off += n * k["A71B_BLOCK"]
            at += n
            blocks -= n
        return 0, st, calls, h


def fmt(row):
    status, st, calls, h = row
    return "%d %d %d %d %d %d %d %d %d %d" % (
        status, st["Commands"], st["Written"], st["Refused"], st["Writes"],
        st.get("Blocks", 0), int(st["Failed"]), int(st["Closed"]), calls, h)


def vectors(k):
    v = []
    ranges = [(1, k["A71B_HEAD_LAST"]),
              (k["A71B_WINDOW_FIRST"], k["A71B_WINDOW_LAST"]),
              (k["A71B_TAIL_ENTRIES"], k["A71B_TAIL_ENTRIES_END"]),
              (k["A71B_TAIL_HEADER"], k["A71B_TAIL_HEADER"])]
    probe_lbas = {0, 1, 3, 4, 5, 6, 7, k["A71B_DISK_BLOCKS"] - 1, k["A71B_DISK_BLOCKS"]}
    for f, l in ranges:
        for d in (-1, 0, 1):
            probe_lbas.add(max(0, min(k["A71B_DISK_BLOCKS"], f + d)))
            probe_lbas.add(max(0, min(k["A71B_DISK_BLOCKS"], l + d)))
    for lba in sorted(probe_lbas):
        for blocks in (0, 1, 2, 8, 9, 17, 64, 512):
            size = blocks * k["A71B_BLOCK"]
            v.append((k["A71B_MEDIA_ID"], lba, size, 0, 0, 0, 0))
            v.append((k["A71B_MEDIA_ID"], lba, size, 1, 0, 0, 0))
            v.append((k["A71B_MEDIA_ID"], lba, size, 0, 1, 0, 0))
            v.append((k["A71B_MEDIA_ID"], lba, size, 0, 0, 0, 1))
            v.append((k["A71B_MEDIA_ID"], lba, size, 0, 0, 0, 2))
            v.append((k["A71B_MEDIA_ID"], lba, size, 0, 0, 0, 3))
            v.append((k["A71B_MEDIA_ID"], lba, size, 0, 0, 1, 0))
            v.append((k["A71B_MEDIA_ID"] + 1, lba, size, 0, 0, 0, 0))
    v.append((k["A71B_MEDIA_ID"], 0, k["A71B_BLOCK"] // 2, 0, 0, 0, 0))
    v.append((k["A71B_MEDIA_ID"], 0, 0, 0, 0, 0, 0))
    v.append((k["A71B_MEDIA_ID"], k["A71B_DISK_BLOCKS"] + 1000, k["A71B_BLOCK"], 0, 0, 0, 0))
    return v


def ask(exe, cases):
    text = "".join("%d %d %d %d %d %d %d\n" % c for c in cases)
    out = subprocess.run([exe], input=text, capture_output=True, text=True, check=True).stdout
    return [line.strip() for line in out.strip().splitlines()]


def fuzz(k, n=4000, seed=7134):
    rng = random.Random(seed)
    cases = list(vectors(k))
    starts = [1, k["A71B_WINDOW_FIRST"], k["A71B_TAIL_ENTRIES"], k["A71B_TAIL_HEADER"]]
    for _ in range(n):
        media = k["A71B_MEDIA_ID"] if rng.random() < 0.9 else rng.randrange(0, 1 << 32)
        lba = rng.choice([rng.randrange(0, k["A71B_DISK_BLOCKS"] + 8),
                          rng.choice(starts) + rng.randrange(-2, 3),
                          rng.choice([0, 4, k["A71B_TAIL_ENTRIES_END"] + 1,
                                      k["A71B_TAIL_HEADER"] - 1])])
        blocks = rng.choice([0, 1, 2, 3, 7, 8, 9, 16, 17, 63, rng.randrange(0, 400)])
        size = blocks * k["A71B_BLOCK"] + (rng.choice([0, 0, 1, 512]) if rng.random() < 0.1 else 0)
        cases.append((media, lba, size, int(rng.random() < 0.1), int(rng.random() < 0.1),
                      int(rng.random() < 0.03), rng.choice([0, 0, 0, 1, 2, 3])))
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
    for seq, (case, line) in enumerate(zip(cases, got), 1):
        want = fmt(model.write(case[0], case[1], case[2], case[3], case[4],
                               case[5], case[6], seq))
        if line != want:
            bad += 1
            if bad <= 5:
                print("MISMATCH", case)
                print("  C    ", line)
                print("  model", want)
    print("H34: %d write requests, %d mismatches" % (len(cases), bad))
    if bad:
        shutil.rmtree(TMP, ignore_errors=True)
        return 1
    print("PASS H34: C write path == model (block 0 refused, four ranges, 8-block pieces, stop)")

    if "--self-test" in sys.argv:
        mutants = [
            ("block 0 writable", "#define A71B_WRITE_HEAD_FIRST 1U",
             "#define A71B_WRITE_HEAD_FIRST 0U"),
            ("straddle check removed",
             "  for (UINT32 i = 0; i < A71B_WRITE_RANGES; i++) {\n    A71B_RANGE R = A71BootWriteRange (i);\n\n    if (Lba >= R.First && Lba <= R.Last && Count <= (UINT64)R.Last - Lba + 1) {",
             "  for (UINT32 i = 0; i < A71B_WRITE_RANGES; i++) {\n    A71B_RANGE R = A71BootWriteRange (i);\n\n    if (Lba >= R.First && Lba <= R.Last && Count <= A71B_DISK_BLOCKS) {"),
            ("piece cap reduced", "#define A71B_MAX_COMMAND      8U",
             "#define A71B_MAX_COMMAND      4U"),
            ("closed/failed latch ANDed",
             "  if (State->Failed || State->Closed) {\n    State->Refused++;\n    return A71BootDeviceError;\n  }\n\n  if (Blocks == 0) {\n    return A71BootOk;\n  }",
             "  if (State->Failed && State->Closed) {\n    State->Refused++;\n    return A71BootDeviceError;\n  }\n\n  if (Blocks == 0) {\n    return A71BootOk;\n  }"),
        ]
        rejected = 0
        for name, old, new in mutants:
            if old not in header:
                print("SELF-TEST FAIL: cannot find mutation '%s'" % name)
                continue
            mut_header = header.replace(old, new, 1)
            mut_exe = build(os.path.join(TMP, "mut-" + str(rejected)), mut_header)
            probe = list(vectors(k)) + fuzz(k, n=300, seed=991)
            rl = ask(exe, probe)
            ml = ask(mut_exe, probe)
            if rl != ml:
                rejected += 1
            else:
                print("SELF-TEST FAIL: mutant '%s' behaves like the real code" % name)
        print("self-test: %d/%d mutants rejected" % (rejected, len(mutants)))
        if rejected != len(mutants):
            shutil.rmtree(TMP, ignore_errors=True)
            return 1
    shutil.rmtree(TMP, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
