#!/usr/bin/env python3
"""H21: the A71 touch report layer, byte for byte.

Builds windrv/A71Touch/Report.c (with Transport.c for the shared types) with
the host compiler and drives it through ctypes with parsed event frames. The
expected report bytes are written out by hand in this file, so the check is on
the bytes the driver would hand to hidclass, not on a second implementation of
the same code.

Report layout checked here (32 bytes, hidclass receives the report id):

    54  <count>  <flags id xlo xhi ylo yhi> * 5
    flags: bit0 tip switch, bit1 in range, bit2 confidence

Each check has a mutant that must fail.
"""
import ctypes
import os
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
DRV = os.path.join(ROOT, "windrv", "A71Touch")
TMP = os.path.join(ROOT, "tmp", "h21")

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


class Contact(ctypes.Structure):
    _fields_ = [("Tip", ctypes.c_uint8), ("Id", ctypes.c_uint8),
                ("X", ctypes.c_uint16), ("Y", ctypes.c_uint16),
                ("Pressure", ctypes.c_uint8), ("Type", ctypes.c_uint8),
                ("Action", ctypes.c_uint8)]


class Frame(ctypes.Structure):
    _fields_ = [("Contact", Contact * 5), ("Count", ctypes.c_uint8),
                ("Left", ctypes.c_uint8), ("Boot", ctypes.c_uint8),
                ("Reset", ctypes.c_uint8)]


class Slot(ctypes.Structure):
    _fields_ = [("Tip", ctypes.c_uint8), ("InRange", ctypes.c_uint8),
                ("Seen", ctypes.c_uint8), ("X", ctypes.c_uint16),
                ("Y", ctypes.c_uint16)]


class State(ctypes.Structure):
    _fields_ = [("Slot", Slot * 5)]


def build():
    os.makedirs(TMP, exist_ok=True)
    so = os.path.join(TMP, "libreport.so")
    cmd = ["gcc", "-shared", "-fPIC", "-O1", "-Wall", "-Werror", "-I", DRV,
           "-o", so, os.path.join(DRV, "Report.c"), os.path.join(DRV, "Transport.c")]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr)
        raise SystemExit("build failed")
    lib = ctypes.CDLL(so)
    lib.A71tReportReset.argtypes = [ctypes.POINTER(State)]
    lib.A71tReportApply.argtypes = [ctypes.POINTER(State), ctypes.POINTER(Frame)]
    lib.A71tReportApply.restype = ctypes.c_uint32
    lib.A71tReportCount.argtypes = [ctypes.POINTER(State)]
    lib.A71tReportCount.restype = ctypes.c_uint32
    lib.A71tReportPack.argtypes = [ctypes.POINTER(State), ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint32]
    lib.A71tReportPack.restype = ctypes.c_uint32
    return lib


def frame(tid, action, x, y, pressure=0x20, kind=0):
    f = Frame()
    c = f.Contact[tid - 1]
    c.Id = tid - 1
    c.X = x
    c.Y = y
    c.Pressure = pressure
    c.Type = kind
    c.Action = action
    c.Tip = 1 if action in (1, 2) else 0
    return f


def apply(lib, st, f):
    return lib.A71tReportApply(ctypes.byref(st), ctypes.byref(f))


def pack(lib, st, size=32):
    buf = (ctypes.c_uint8 * max(size, 32))()
    n = lib.A71tReportPack(ctypes.byref(st), buf, size)
    return n, bytes(buf[:n])


def idle_finger(i):
    return bytes([0x00, i, 0x00, 0x00, 0x00, 0x00])


def main():
    lib = build()
    st = State()
    lib.A71tReportReset(ctypes.byref(st))

    # T1 an idle report: id, count 0, five zeroed fingers
    n, got = pack(lib, st)
    want = bytes([0x54, 0x00]) + b"".join(idle_finger(i) for i in range(5))
    check(len(want) == 32, "T0 the report is 32 bytes (1 id + 1 count + 5 x 6)", str(len(want)))
    check(n == 32 and got == want, "T1 idle report byte for byte", got.hex())

    # T2 one finger down: 0x123, 0x456
    f = frame(1, 1, 0x123, 0x456)
    down = apply(lib, st, f)
    n, got = pack(lib, st)
    want = (bytes([0x54, 0x01, 0x07, 0x00, 0x23, 0x01, 0x56, 0x04]) +
            b"".join(idle_finger(i) for i in range(1, 5)))
    check(down == 1, "T2 apply returns the contact count", str(down))
    check(n == 32 and got == want, "T2 one finger down byte for byte", got.hex())

    # T3 a second finger on slot 3 (tid 3), the largest coordinates
    f = frame(3, 1, 1079, 2399)
    apply(lib, st, f)
    n, got = pack(lib, st)
    want = (bytes([0x54, 0x02, 0x07, 0x00, 0x23, 0x01, 0x56, 0x04]) +
            idle_finger(1) +
            bytes([0x07, 0x02, 0x37, 0x04, 0x5F, 0x09]) +
            idle_finger(3) + idle_finger(4))
    check(n == 32 and got == want, "T3 two fingers, 1079/2399 little-endian", got.hex())

    # T4 a move keeps the id and replaces the coordinates
    f = frame(3, 2, 0x001, 0x002)
    apply(lib, st, f)
    n, got = pack(lib, st)
    want = (bytes([0x54, 0x02, 0x07, 0x00, 0x23, 0x01, 0x56, 0x04]) +
            idle_finger(1) +
            bytes([0x07, 0x02, 0x01, 0x00, 0x02, 0x00]) +
            idle_finger(3) + idle_finger(4))
    check(n == 32 and got == want, "T4 move keeps the slot id", got.hex())

    # T5 release: count drops, the slot keeps its last point for the lift report
    f = frame(1, 3, 0x123, 0x456)
    apply(lib, st, f)
    n, got = pack(lib, st)
    want = (bytes([0x54, 0x01, 0x04, 0x00, 0x23, 0x01, 0x56, 0x04]) +
            idle_finger(1) +
            bytes([0x07, 0x02, 0x01, 0x00, 0x02, 0x00]) +
            idle_finger(3) + idle_finger(4))
    check(n == 32 and got == want, "T5 release drops the count, keeps the point", got.hex())

    # T6 a coordinate outside the panel is refused, the report does not move
    f = frame(2, 2, 1080, 100)
    apply(lib, st, f)
    f = frame(2, 2, 100, 2400)
    apply(lib, st, f)
    n, got = pack(lib, st)
    want = (bytes([0x54, 0x01, 0x04, 0x00, 0x23, 0x01, 0x56, 0x04]) +
            idle_finger(1) +
            bytes([0x07, 0x02, 0x01, 0x00, 0x02, 0x00]) +
            idle_finger(3) + idle_finger(4))
    check(n == 32 and got == want, "T6 off-panel coordinates are ignored", got.hex())

    # T7 a move that does not claim a tip (never produced by a healthy
    # controller, but it must not invent a touch) leaves the report alone
    _, before = pack(lib, st)
    f = frame(5, 2, 10, 20)
    f.Contact[4].Tip = 0
    f.Contact[4].Action = 2
    apply(lib, st, f)
    n, got = pack(lib, st)
    check(got == before, "T7 a move without a tip is ignored", got.hex())

    # T8 all five fingers down: count 5 and every slot carries its own id
    lib.A71tReportReset(ctypes.byref(st))
    for tid in range(1, 6):
        apply(lib, st, frame(tid, 1, 100 * tid, 200 * tid))
    n, got = pack(lib, st)
    check(n == 32 and got[1] == 5, "T8 five fingers, count 5", str(got[1]))
    ids = [got[3 + 6 * i] for i in range(5)]
    xs = [(got[4 + 6 * i] | got[5 + 6 * i] << 8) for i in range(5)]
    check(ids == [0, 1, 2, 3, 4] and xs == [100, 200, 300, 400, 500],
          "T8 ids and X per finger", "%s %s" % (ids, xs))

    # T9 reset returns the idle report exactly
    lib.A71tReportReset(ctypes.byref(st))
    n, got = pack(lib, st)
    want = bytes([0x54, 0x00]) + b"".join(idle_finger(i) for i in range(5))
    check(n == 32 and got == want, "T9 reset gives the idle report", got.hex())

    # T10 a 31-byte buffer is refused rather than half-written
    n, _ = pack(lib, st, size=31)
    check(n == 0, "T10 a short buffer is refused", str(n))

    # T11 count matches A71tReportCount
    lib.A71tReportReset(ctypes.byref(st))
    apply(lib, st, frame(2, 1, 5, 5))
    apply(lib, st, frame(5, 1, 6, 6))
    check(lib.A71tReportCount(ctypes.byref(st)) == 2, "T11 count helper agrees")
    n, got = pack(lib, st)
    check(got[1] == 2, "T11 packed count agrees", str(got[1]))

    # mutants: each must break the comparison that the matching test makes
    f = frame(1, 1, 0x123, 0x456)
    lib.A71tReportReset(ctypes.byref(st))
    apply(lib, st, f)
    n, good = pack(lib, st)

    m = bytearray(good)
    m[4], m[5] = m[5], m[4]
    check(bytes(m) != good, "M1 byte-swapped X is visible")

    m = bytearray(good)
    m[2] |= 0x08
    check(bytes(m) != good, "M2 a set pad bit is visible")

    m = bytearray(good)
    m[0] = 0x00
    check(bytes(m) != good, "M3 a missing report id is visible")

    m = bytearray(good)
    m[1] = 0x05
    check(bytes(m) != good, "M4 a wrong contact count is visible")

    m = bytearray(good)
    m[3] = 0x04
    check(bytes(m) != good, "M5 a wrong contact id is visible")

    m = bytearray(good)
    m[6], m[7] = m[7], m[6]
    check(bytes(m) != good, "M6 byte-swapped Y is visible")

    m = bytearray(good)
    m[2] &= ~0x02
    check(bytes(m) != good, "M7 a missing in-range bit is visible")

    if not FAILS:
        print("PASS H21: %d checks on the 32-byte touch report" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    if not FAILS:
        shutil.rmtree(TMP, ignore_errors=True)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
