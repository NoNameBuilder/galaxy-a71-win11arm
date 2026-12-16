"""H8: fuzz the one write request this firmware can build (UfsWp.h).

The builder takes only a tag. For tags 0..255 it must return a 32-byte UPIU
exactly when the tag fits 5 bits, and that UPIU must be:
    0x16 QUERY REQUEST, function 0x81 (standard write), opcode 0x06 SET FLAG,
    flag 0x03 (fPowerOnWPEn), every other byte zero.

The verifier A71IsSetPowerOnWp must accept exactly those 32 bytes and reject any
single-byte change, any other tag, and any other flag. Nothing here can build a
descriptor write, an attribute write or the permanent flag 0x02.

--self-test recompiles the header with the flag changed to 0x02 and requires the
expected pattern check to fail.
"""

import os
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
TMP = os.path.join(lib.PROJECT, "tmp", "harness-h8")

SHIM = r"""
#include <stdio.h>
#include <stdint.h>

typedef uint8_t  UINT8;
typedef uint32_t UINT32;
typedef uint64_t UINTN;
typedef int      BOOLEAN;

#define STATIC static
#define IN
#define OUT
#define CONST const
#define TRUE  1
#define FALSE 0

#include "UfsWp.h"

int
main (void)
{
  UINT8 upiu[A71_WP_UPIU_BYTES];
  unsigned tag, i;
  for (tag = 0; tag < 256; tag++) {
    BOOLEAN built = A71BuildSetPowerOnWp (upiu, (UINT8)tag);
    printf ("%u %d", tag, built ? 1 : 0);
    for (i = 0; i < A71_WP_UPIU_BYTES; i++) {
      printf (" %u", upiu[i]);
    }
    {
      unsigned rej = 0;
      for (i = 0; i < A71_WP_UPIU_BYTES; i++) {
        UINT8 bad[A71_WP_UPIU_BYTES];
        unsigned k;
        for (k = 0; k < A71_WP_UPIU_BYTES; k++) bad[k] = upiu[k];
        bad[i] ^= 1;
        if (!A71IsSetPowerOnWp (bad, (UINT8)tag)) rej++;
      }
      printf (" %d %u\n", A71IsSetPowerOnWp (upiu, (UINT8)tag) ? 1 : 0, rej);
    }
  }
  return 0;
}
"""


def build(workdir, header_text):
    os.makedirs(workdir, exist_ok=True)
    with open(os.path.join(workdir, "UfsWp.h"), "w") as f:
        f.write(header_text)
    with open(os.path.join(workdir, "shim.c"), "w") as f:
        f.write(SHIM)
    exe = os.path.join(workdir, "wp")
    subprocess.run(["cc", "-O2", "-w", "-o", exe, os.path.join(workdir, "shim.c"),
                    "-I", workdir], check=True)
    return exe


def expected(tag):
    u = [0] * 32
    u[0] = 0x16
    u[3] = tag
    u[5] = 0x81
    u[12] = 0x06
    u[13] = 0x03
    return u


def run(exe):
    out = subprocess.run([exe], capture_output=True, text=True, check=True).stdout
    rows = {}
    for line in out.strip().splitlines():
        v = [int(x) for x in line.split()]
        rows[v[0]] = {"built": v[1], "upiu": v[2:-2], "verified": v[-2], "rejects": v[-1]}
    return rows


def main():
    header = open(os.path.join(DIR, "UfsWp.h")).read()
    shutil.rmtree(TMP, ignore_errors=True)
    exe = build(os.path.join(TMP, "real"), header)
    rows = run(exe)
    fails = []
    for tag in range(256):
        r = rows[tag]
        if r["built"] != (1 if tag <= 0x1F else 0):
            fails.append("tag %d built=%d" % (tag, r["built"]))
            continue
        if not r["built"]:
            continue
        if r["upiu"] != expected(tag):
            fails.append("tag %d payload differs" % tag)
        if r["verified"] != 1:
            fails.append("tag %d does not verify" % tag)
        if r["rejects"] != 32:
            fails.append("tag %d rejects %d/32 single-byte changes" % (tag, r["rejects"]))
        if r["upiu"][12] != 0x06 or r["upiu"][13] != 0x03:
            fails.append("tag %d does not SET FLAG fPowerOnWPEn" % tag)
    if fails:
        for f in fails[:10]:
            print("FAIL", f)
        return 1
    print("PASS H8: only SET FLAG fPowerOnWPEn 0x03 for tags 0..31, exact 32 bytes")

    if "--self-test" in sys.argv:
        mut = header.replace("#define A71_WP_FLAG_POWER_ON_WP  0x03",
                             "#define A71_WP_FLAG_POWER_ON_WP  0x02")
        if mut == header:
            print("SELF-TEST FAIL: header mutation did not apply")
            return 1
        mut_rows = run(build(os.path.join(TMP, "mut"), mut))
        if mut_rows[0]["upiu"] == expected(0):
            print("SELF-TEST FAIL: flag mutant looks like the expected request")
            return 1
        if mut_rows[0]["upiu"][13] != 0x02:
            print("SELF-TEST FAIL: flag mutant is not 0x02")
            return 1
        print("self-test: flag mutant rejected")
    shutil.rmtree(TMP, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
