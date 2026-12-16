"""H7: fuzz the real GPT pin checker (A71Lun0Core.c) with the phone's own table.

A71Lun0Core.c is compiled as plain C on the host. It accepts the real seven table
blocks (MBR + primary header + entries, backup entries, backup header) and with
PinCrc = 1 it must reject every single-byte change anywhere in a byte it reads:

    MBR 450, 510, 511                                      (3 bytes)
    primary header 0..91                                   (92 bytes)
    36 entries, 128 bytes each                             (4608 bytes)
    backup header 0..91                                    (92 bytes)

So the harness feeds one case per asserted byte (XOR 0xFF), then random
multi-byte corruptions, and requires zero escapes. It also feeds one change in an
unasserted byte (MBR partition start LBA) and requires the checker to ignore it,
which documents exactly how wide the pin is.

--self-test recompiles the checker with the window moved by one block and requires
the real table to be rejected, so the pass cannot come from stale constants.
"""

import os
import random
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
TMP = os.path.join(lib.PROJECT, "tmp", "harness-h7")
BLOCK = 4096
CASE = 7 * BLOCK

SHIM = r"""
#include <stdio.h>
#include "A71Lun0Core.h"

int
main (void)
{
  static unsigned char buf[7 * 4096];
  while (fread (buf, 1, sizeof (buf), stdin) == sizeof (buf)) {
    int plan = -1;
    int r = A71Lun0CheckTable (buf, buf + 4 * 4096, buf + 6 * 4096, 1, &plan);
    printf ("%d %d\n", r, plan);
  }
  return 0;
}
"""


def build(workdir, header_text, core_text):
    os.makedirs(workdir, exist_ok=True)
    with open(os.path.join(workdir, "A71Lun0Core.h"), "w") as f:
        f.write(header_text)
    with open(os.path.join(workdir, "A71Lun0Core.c"), "w") as f:
        f.write(core_text)
    with open(os.path.join(workdir, "shim.c"), "w") as f:
        f.write(SHIM)
    exe = os.path.join(workdir, "pin")
    subprocess.run(["cc", "-O2", "-w", "-o", exe, os.path.join(workdir, "shim.c"),
                    os.path.join(workdir, "A71Lun0Core.c"), "-I", workdir], check=True)
    return exe


def base_case():
    gpt = open(os.path.join(lib.PROJECT, "tmp/gpt4k.bin"), "rb").read()
    back = open(os.path.join(lib.PROJECT, "tmp/gpt-backup.bin"), "rb").read()
    head = gpt[:4 * BLOCK]
    ents = gpt[2 * BLOCK:4 * BLOCK]                    # the backup copy is byte-identical (H1)
    bhead = back[:BLOCK]
    assert len(head) == 4 * BLOCK and len(ents) == 2 * BLOCK and len(bhead) == BLOCK
    return bytearray(head + ents + bhead)


def asserted_offsets():
    """(offset, length, why) ranges the checker reads with PinCrc = 1."""
    return [(450, 1, "MBR type"), (510, 1, "MBR sig0"), (511, 1, "MBR sig1"),
            (BLOCK, 92, "primary header"), (6 * BLOCK, 92, "backup header"),
            (2 * BLOCK, 36 * 128, "entries")]


def run(exe, cases):
    blob = b"".join(bytes(c) for c in cases)
    out = subprocess.run([exe], input=blob, capture_output=True, check=True).stdout.decode()
    lines = out.strip().splitlines()
    if len(lines) != len(cases):
        raise SystemExit("shim answered %d of %d cases" % (len(lines), len(cases)))
    return [tuple(int(x) for x in line.split()) for line in lines]


def main():
    header = open(os.path.join(DIR, "A71Lun0Core.h")).read()
    core = open(os.path.join(DIR, "A71Lun0Core.c")).read()
    shutil.rmtree(TMP, ignore_errors=True)
    exe = build(os.path.join(TMP, "real"), header, core)
    base = base_case()

    ok = run(exe, [base])
    if ok[0][0] != 0 or ok[0][1] != 2:
        print("FAIL H7: the phone's table is rejected: %r" % (ok[0],))
        return 1
    print("accepted: result %d, plan %d" % ok[0])

    cases = []
    for off, length, why in asserted_offsets():
        for i in range(off, off + length):
            m = bytearray(base)
            m[i] ^= 0xFF
            cases.append((i, why, bytes(m)))
    single = run(exe, [c[2] for c in cases])
    escapes = [(c[0], c[1]) for c, r in zip(cases, single) if r[0] == 0]
    if escapes:
        for off, why in escapes[:10]:
            print("ESCAPE at offset %d (%s)" % (off, why))
        print("FAIL H7: %d/%d single-byte corruptions accepted" % (len(escapes), len(cases)))
        return 1
    print("single-byte: %d/%d corruptions rejected" % (len(cases), len(cases)))

    rng = random.Random(0xA715F)
    multi = []
    for _ in range(800):
        m = bytearray(base)
        for _ in range(rng.randint(2, 8)):
            off, length, _why = asserted_offsets()[rng.randrange(len(asserted_offsets()))]
            m[off + rng.randrange(length)] ^= 1 << rng.randrange(8)
        multi.append(bytes(m))
    got = run(exe, multi)
    bad = sum(1 for r in got if r[0] == 0)
    print("multi-byte: %d/%d corruptions rejected" % (len(multi) - bad, len(multi)))
    if bad:
        print("FAIL H7: %d multi-byte corruptions accepted" % bad)
        return 1
    print("PASS H7: pin checker rejects every asserted-byte change")

    if "--self-test" in sys.argv:
        mut = header.replace("#define A71L_WIN_LAST       31087582ull",
                             "#define A71L_WIN_LAST       31087581ull")
        if mut == header:
            print("SELF-TEST FAIL: header mutation did not apply")
            return 1
        mut_exe = build(os.path.join(TMP, "mut"), mut, core)
        if run(mut_exe, [base])[0][0] == 0:
            print("SELF-TEST FAIL: window mutant still accepts the real table")
            return 1
        # a byte the checker does not look at is accepted by design: prove the pin boundary
        loose = bytearray(base)
        loose[454] ^= 0xFF                                  # MBR partition start LBA
        if run(exe, [loose])[0][0] != 0:
            print("SELF-TEST FAIL: unasserted MBR byte was rejected (scope note is wrong)")
            return 1
        print("self-test: window mutant rejected, unasserted byte accepted as documented")
    shutil.rmtree(TMP, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
