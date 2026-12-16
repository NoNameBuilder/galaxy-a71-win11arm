"""H9: device paths built by the firmware must name the phone's real partitions.

WinBootCore.h is compiled and asked for the three paths it hands the UEFI:
the whole-disk vendor path, the esp path and the win path. The bytes are compared
with paths computed independently from the GPT dump:

    disk: VenHw(6B1D2C0E-5A71-4F0B-9D3A-715F0000A020)
    part: 04 01 2A 00 <entry> <first LBA> <count> <unique GUID> 02 02
          (GPT, signature is a GUID, as the partition driver names it)

Wrong partition number, range, GUID or a path length other than 66 breaks the
LocateDevicePath match, so this is where a silent "no Windows" would come from.

--self-test recompiles with the esp entry number moved and requires a mismatch.
"""

import os
import re
import shutil
import struct
import subprocess
import sys
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
TMP = os.path.join(lib.PROJECT, "tmp", "harness-h9")

SHIM = r"""
#include <stdio.h>
#include <stdint.h>

typedef uint8_t  UINT8;
typedef uint32_t UINT32;
typedef uint64_t UINT64;
typedef int32_t  INT32;
typedef int      BOOLEAN;
typedef void     VOID;

#define STATIC static
#define IN
#define OUT
#define CONST const
#define TRUE  1
#define FALSE 0

#include "WinBootCore.h"

static void dump (const UINT8 *p, UINT32 n)
{
  UINT32 i;
  for (i = 0; i < n; i++) printf ("%02x", p[i]);
  printf ("\n");
}

int
main (void)
{
  UINT8 disk[A71B_DISK_PATH_BYTES];
  UINT8 esp[A71B_PART_PATH_BYTES];
  UINT8 win[A71B_PART_PATH_BYTES];
  UINT8 bad[A71B_PART_PATH_BYTES];
  BOOLEAN e, w, b;

  A71BootBuildDiskPath (disk);
  e = A71BootBuildPartPath (esp, FALSE, 2);
  w = A71BootBuildPartPath (win, TRUE, 2);
  b = A71BootBuildPartPath (bad, TRUE, 3);
  printf ("%d %d %d\n", e ? 1 : 0, w ? 1 : 0, b ? 1 : 0);
  dump (disk, sizeof (disk));
  dump (esp, sizeof (esp));
  dump (win, sizeof (win));
  printf ("%d\n", bad[0] | bad[1] | bad[2] | bad[3]);
  return 0;
}
"""

VENDOR = bytes.fromhex("0e2c1d6b715a0b4f9d3a715f0000a020")


def build(workdir, header_text):
    os.makedirs(workdir, exist_ok=True)
    with open(os.path.join(workdir, "WinBootCore.h"), "w") as f:
        f.write(header_text)
    with open(os.path.join(workdir, "shim.c"), "w") as f:
        f.write(SHIM)
    exe = os.path.join(workdir, "paths")
    subprocess.run(["cc", "-O2", "-w", "-o", exe, os.path.join(workdir, "shim.c"),
                    "-I", workdir], check=True)
    return exe


def expected_part(entry, unique):
    return (b"\x04\x01\x2a\x00" + struct.pack("<I", entry["index"]) +
            struct.pack("<Q", entry["first"]) +
            struct.pack("<Q", entry["last"] - entry["first"] + 1) +
            unique + b"\x02\x02" + b"\x7f\xff\x04\x00")


def main():
    header = open(os.path.join(DIR, "WinBootCore.h")).read()
    shutil.rmtree(TMP, ignore_errors=True)
    exe = build(os.path.join(TMP, "real"), header)
    lines = subprocess.run([exe], capture_output=True, text=True, check=True).stdout.strip().splitlines()
    flags = [int(x) for x in lines[0].split()]
    disk, esp, win = (bytes.fromhex(x) for x in lines[1:4])
    zero = int(lines[4])

    E = lib.gpt_entries(open(os.path.join(lib.PROJECT, "tmp/gpt4k.bin"), "rb").read())
    esp_e, win_e = E[32], E[34]
    want_disk = b"\x01\x04\x14\x00" + VENDOR + b"\x7f\xff\x04\x00"
    want_esp = b"\x01\x04\x14\x00" + VENDOR + expected_part(esp_e, esp_e["unique"])
    want_win = b"\x01\x04\x14\x00" + VENDOR + expected_part(win_e, win_e["unique"])

    fails = []
    if flags != [1, 1, 0]:
        fails.append("builder flags %r, plan 3 must be refused" % flags)
    if zero != 0:
        fails.append("refused plan left bytes: %d" % zero)
    if disk != want_disk:
        fails.append("disk path %s != %s" % (disk.hex(), want_disk.hex()))
    if esp != want_esp:
        fails.append("esp path %s != %s" % (esp.hex(), want_esp.hex()))
    if win != want_win:
        fails.append("win path %s != %s" % (win.hex(), want_win.hex()))
    for name, path, e in (("esp", esp, esp_e), ("win", win, win_e)):
        if len(path) != 66:
            fails.append("%s path is %d bytes" % (name, len(path)))
        node = path[20:]                                  # after VenHw node
        if node[0:4] != b"\x04\x01\x2a\x00":
            fails.append("%s path hard-drive node header" % name)
        if node[4:8] != struct.pack("<I", e["index"]):
            fails.append("%s path partition number" % name)
        if node[8:16] != struct.pack("<Q", e["first"]):
            fails.append("%s path first LBA" % name)
        if node[16:24] != struct.pack("<Q", e["last"] - e["first"] + 1):
            fails.append("%s path block count" % name)
        if node[24:40] != e["unique"]:
            fails.append("%s path unique GUID" % name)
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H9: disk/esp/win paths == GPT entries 33 and 35, plan 3 refused")

    if "--self-test" in sys.argv:
        mut = re.sub(r"(A71BootPut \(Node \+ 4, Win \? 35 : )33",
                     r"\g<1>34", header)
        if mut == header:
            print("SELF-TEST FAIL: header mutation did not apply")
            return 1
        mut_exe = build(os.path.join(TMP, "mut"), mut)
        mlines = subprocess.run([mut_exe], capture_output=True, text=True, check=True).stdout.strip().splitlines()
        if bytes.fromhex(mlines[2]) == want_esp:
            print("SELF-TEST FAIL: esp entry mutant produced the same path")
            return 1
        print("self-test: esp entry mutant rejected")
    shutil.rmtree(TMP, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
