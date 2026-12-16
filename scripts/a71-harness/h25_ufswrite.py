#!/usr/bin/env python3
"""H25: the A71 UFS write CDB, gate and UPIU descriptors, byte for byte.

Builds the canonical package UfsWrite.c (DeviceBootManagerLib) and drives it through ctypes. The expected bytes are
hand-written from the UFS 2.0/3.0 HCI layout (and the same command descriptors
the firmware's UfsRead.c SendRead path fills):

  - WRITE(10) CDB: opcode 0x2A, LBA big endian, transfer length big endian;
  - gate: guard-window arithmetic and budget charged only on success;
  - COMMAND UPIU: type 0x01, ordered|data-out flags BIT0|BIT5, LUN 0, task tag,
    expected length big endian, 16-byte CDB;
  - TRD: Ct 1, Dd 1 (UfsDataOut), OCS 0x0F, UCD >> 7 in DW4, upper address in
    DW5, response length 14 words / offset 128 words, PRDT length 1 / offset
    256 words;
  - PRDT: data address in DW0/DW1, byte count minus one in DbCount;
  - RESPONSE UPIU: type 0x21, LUN 0, task tag, response 0, status and residual.

--self-test corrupts each builder/gate one way at a time in a copy of the
source, rebuilds it, and requires the checks to catch every mutant.
"""
import ctypes
import os
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SRC = "/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/DeviceBootManagerLib"
TMP = os.path.join(ROOT, "tmp", "h25")

FIRST = 20937474
LAST = 31218654
META_FIRST = 1
META_LAST = 3
BACKUP_FIRST = 31218655
BACKUP_LAST = 31218656
BACK_HDR = 31218687
BUDGET_BLOCKS = 10281187


def build(workdir=None, c_text=None, h_text=None):
    workdir = workdir or TMP
    os.makedirs(workdir, exist_ok=True)
    if c_text is not None:
        with open(os.path.join(workdir, "UfsWrite.c"), "w") as f:
            f.write(c_text)
    else:
        shutil.copy(os.path.join(SRC, "UfsWrite.c"), workdir)
    if h_text is not None:
        with open(os.path.join(workdir, "UfsWrite.h"), "w") as f:
            f.write(h_text)
    else:
        shutil.copy(os.path.join(SRC, "UfsWrite.h"), workdir)
    so = os.path.join(workdir, "libufswrite.so")
    r = subprocess.run(["gcc", "-shared", "-fPIC", "-O1", "-Wall", "-Wextra", "-Werror",
                        "-DA71_UFS_WRITE_HOST", "-I", workdir, "-o", so,
                        os.path.join(workdir, "UfsWrite.c")], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("build failed: " + r.stderr)
    lib = ctypes.CDLL(so)
    lib.A71Write10.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint32, ctypes.c_uint32]
    lib.A71Write10.restype = ctypes.c_int
    lib.A71WriteRange.argtypes = [ctypes.c_uint32, ctypes.c_uint32,
                                  ctypes.POINTER(ctypes.c_uint32), ctypes.POINTER(ctypes.c_uint32)]
    lib.A71WriteRange.restype = ctypes.c_int
    lib.A71WriteGate.argtypes = [ctypes.c_int, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint32,
                                 ctypes.c_uint32, ctypes.c_uint32, ctypes.POINTER(ctypes.c_uint64)]
    lib.A71WriteGate.restype = ctypes.c_int
    lib.A71BuildWriteUpiu.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint8,
                                      ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint32]
    lib.A71BuildWriteUpiu.restype = ctypes.c_int
    lib.A71BuildWriteTrd.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint64, ctypes.c_uint32]
    lib.A71BuildWriteTrd.restype = ctypes.c_int
    lib.A71BuildWritePrdt.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint64, ctypes.c_uint32]
    lib.A71BuildWritePrdt.restype = ctypes.c_int
    lib.A71CheckWriteResponse.argtypes = [ctypes.POINTER(ctypes.c_uint8), ctypes.c_uint32,
                                          ctypes.c_uint8, ctypes.POINTER(ctypes.c_uint8)]
    lib.A71CheckWriteResponse.restype = ctypes.c_int
    return lib


def cdb(lib, lba, count):
    buf = (ctypes.c_uint8 * 16)()
    ok = lib.A71Write10(buf, lba, count)
    return ok, bytes(buf)


def gate(lib, enabled, lba, count, nbytes, first=FIRST, last=LAST, budget=None):
    b = ctypes.c_uint64(0 if budget is None else budget)
    st = lib.A71WriteGate(enabled, lba, count, nbytes, first, last, ctypes.byref(b))
    return st, b.value


def wrange(lib, lba, count):
    first = ctypes.c_uint32(0xDEADBEEF)
    last = ctypes.c_uint32(0xDEADBEEF)
    ok = lib.A71WriteRange(lba, count, ctypes.byref(first), ctypes.byref(last))
    return ok, first.value, last.value


def upiu(lib, tag, cdb_bytes, nbytes):
    out = (ctypes.c_uint8 * 32)(*([0xA5] * 32))
    cb = (ctypes.c_uint8 * 16)(*cdb_bytes)
    ok = lib.A71BuildWriteUpiu(out, tag, cb, nbytes)
    return ok, bytes(out)


def trd(lib, ucd, nbytes):
    out = (ctypes.c_uint8 * 32)(*([0xA5] * 32))
    ok = lib.A71BuildWriteTrd(out, ucd, nbytes)
    return ok, bytes(out)


def prdt(lib, addr, nbytes):
    out = (ctypes.c_uint8 * 16)(*([0xA5] * 16))
    ok = lib.A71BuildWritePrdt(out, addr, nbytes)
    return ok, bytes(out)


def resp_check(lib, resp, nbytes, tag):
    st = ctypes.c_uint8(0xEE)
    rb = (ctypes.c_uint8 * len(resp))(*resp) if resp is not None else None
    rc = lib.A71CheckWriteResponse(rb, nbytes, tag, ctypes.byref(st))
    return rc, st.value


def run_tests(lib):
    check = []
    npass = [0]

    def ck(ok, name, detail=""):
        check.append((bool(ok), name, detail))
        if ok:
            npass[0] += 1

    # T1 the CDB is exactly the SCSI WRITE(10) for LBA 0x01020304, 0x0506 blocks
    ok, c = cdb(lib, 0x01020304, 0x0506)
    want_cdb = bytes([0x2A, 0x00, 0x01, 0x02, 0x03, 0x04, 0x00, 0x05, 0x06, 0x00] + [0] * 6)
    ck(ok == 1 and c == want_cdb, "T1 WRITE(10) CDB byte for byte", c.hex())

    # T2 the guard window's first block
    ok, c = cdb(lib, FIRST, 1)
    want = bytes([0x2A, 0x00, 0x01, 0x3F, 0x7B, 0x02, 0x00, 0x00, 0x01, 0x00] + [0] * 6)
    ck(ok == 1 and c == want, "T2 CDB for the window's first block", c.hex())

    # T3 a full 0xFFFF block transfer
    ok, c = cdb(lib, LAST - 0xFFFF + 1, 0xFFFF)
    ck(ok == 1 and c[7:9] == b"\xff\xff", "T3 maximum transfer length", c[7:9].hex())

    # T4 refusals in the CDB builder
    for name, lba, count in (("a zero count", 1, 0), ("more than 0xFFFF", 1, 0x10000)):
        ok, c = cdb(lib, lba, count)
        ck(ok == 0 and c == bytes(16), "T4 %s is refused" % name, c.hex())
    buf16 = (ctypes.c_uint8 * 16)()
    ck(lib.A71Write10(None, 1, 1) == 0, "T4 NULL CDB is refused")

    # T5 the gate accepts a write inside the window and charges the budget
    st, left = gate(lib, 1, FIRST, 8, 8 * 4096, budget=100)
    ck(st == 0 and left == 92, "T5 an inside write passes and is charged", "%d/%d" % (st, left))

    # T6 the last block of the window, exactly
    st, left = gate(lib, 1, LAST, 1, 4096, budget=1)
    ck(st == 0 and left == 0, "T6 the last block is writable", "%d/%d" % (st, left))

    # T7 every refusal
    st, _ = gate(lib, 0, FIRST, 1, 4096, budget=100)
    ck(st == 1, "T7 a build without writes refuses", str(st))
    st, _ = gate(lib, 1, FIRST - 1, 1, 4096, budget=100)
    ck(st == 4, "T7 one block before the window is refused", str(st))
    st, _ = gate(lib, 1, LAST - 1, 2, 2 * 4096, budget=100)
    ck(st == 0, "T7 two blocks ending on the last are allowed", str(st))
    st, _ = gate(lib, 1, LAST, 2, 2 * 4096, budget=100)
    ck(st == 4, "T7 a write past the last block is refused", str(st))
    st, _ = gate(lib, 1, FIRST, 2, 4096, budget=100)
    ck(st == 3, "T7 a byte count that disagrees with the count is refused", str(st))
    st, _ = gate(lib, 1, FIRST, 1, 4095, budget=100)
    ck(st == 3, "T7 a partial block is refused", str(st))
    st, _ = gate(lib, 1, FIRST, 5, 5 * 4096, budget=4)
    ck(st == 5, "T7 a budget of 4 blocks refuses 5", str(st))
    st, _ = gate(lib, 1, 0, 1, 4096, first=10, last=5, budget=100)
    ck(st == 4, "T7 an inverted window refuses everything", str(st))
    st, _ = gate(lib, 1, 0xFFFFFFF0, 0x20, 0x20 * 4096, budget=100)
    ck(st == 2, "T7 an LBA/count overflow is a CDB refusal", str(st))
    st = lib.A71WriteGate(1, FIRST, 1, 4096, FIRST, LAST, None)
    ck(st == 5, "T7 a NULL budget is refused", str(st))

    # T8 a refused write must not charge the budget
    b = ctypes.c_uint64(10)
    st = lib.A71WriteGate(1, FIRST, 11, 11 * 4096, FIRST, LAST, ctypes.byref(b))
    ck(st == 5 and b.value == 10, "T8 a refusal leaves the budget alone", "%d/%d" % (st, b.value))

    # T9 the budget is exactly exhausted, not over-drawn
    b = ctypes.c_uint64(3)
    st = lib.A71WriteGate(1, FIRST, 3, 3 * 4096, FIRST, LAST, ctypes.byref(b))
    st2 = lib.A71WriteGate(1, FIRST, 1, 4096, FIRST, LAST, ctypes.byref(b))
    ck(st == 0 and b.value == 0 and st2 == 5, "T9 the budget cannot go negative",
       "%d/%d/%d" % (st, b.value, st2))

    # T10 COMMAND UPIU exact bytes, tag 5, LBA 0x01020304, 0x0506 blocks
    ok, cb = cdb(lib, 0x01020304, 0x0506)
    ok2, u = upiu(lib, 5, cb, 0x0506 * 4096)
    want_u = (bytes([0x01, 0x21, 0x00, 0x05, 0, 0, 0, 0, 0, 0, 0, 0, 0x00, 0x50, 0x60, 0x00])
              + want_cdb)
    ck(ok == 1 and ok2 == 1 and u == want_u, "T10 COMMAND UPIU byte for byte", u.hex())

    # T11 UPIU refusals: tag, opcode, reserved CDB bytes, length mismatch, NULL
    ok3, u3 = upiu(lib, 0x20, cb, 0x0506 * 4096)
    ck(ok3 == 0 and u3 == bytes([0xA5] * 32), "T11 tag above 0x1F refused", str(ok3))
    bad_read = bytes([0x28]) + cb[1:]
    ok4, _ = upiu(lib, 5, bad_read, 0x0506 * 4096)
    ck(ok4 == 0, "T11 a READ(10) CDB cannot become a write UPIU", str(ok4))
    bad_res = bytearray(cb)
    bad_res[6] = 1
    ok5, _ = upiu(lib, 5, bytes(bad_res), 0x0506 * 4096)
    ck(ok5 == 0, "T11 a non-zero CDB reserved byte is refused", str(ok5))
    ok6, _ = upiu(lib, 5, cb, 0x0506 * 4096 + 4096)
    ck(ok6 == 0, "T11 UPIU length mismatch refused", str(ok6))
    ok7, _ = upiu(lib, 5, cb, 0x0506 * 4096 - 2048)
    ck(ok7 == 0, "T11 UPIU non-block length refused", str(ok7))
    ok8, _ = upiu(lib, 5, bytes([0x2A]) + bytes(15), 4096)
    ck(ok8 == 0, "T11 zero CDB count refused", str(ok8))
    ck(lib.A71BuildWriteUpiu(None, 5, (ctypes.c_uint8 * 16)(*cb), 4096) == 0,
       "T11 NULL UPIU refused")
    ck(lib.A71BuildWriteUpiu((ctypes.c_uint8 * 32)(), 5, None, 4096) == 0,
       "T11 NULL CDB refused")

    # T12 TRD exact bytes for UCD above 4 GiB
    ok, t = trd(lib, 0x0000000123456780, 0x8000)
    want_t = bytes.fromhex(
        "00000012" "00000000" "0f000000" "00000000"
        "80674523" "01000000" "0e008000" "01000001")
    ck(ok == 1 and t == want_t, "T12 TRD byte for byte", t.hex())
    ck(t[0:4] == b"\x00\x00\x00\x12", "T12 TRD is command type 1, data-out")
    ck(t[8:12] == b"\x0f\x00\x00\x00", "T12 TRD OCS initial value 0x0F")

    # T13 TRD refusals
    for name, ucd, nbytes in (("zero UCD", 0, 4096),
                              ("misaligned UCD", 0x1001, 4096),
                              ("UCD at 2^57", 1 << 57, 4096),
                              ("zero length", 0x1000, 0),
                              ("length above 0x40000", 0x1000, 0x40001)):
        okm, tm = trd(lib, ucd, nbytes)
        ck(okm == 0 and tm == bytes([0xA5] * 32), "T13 %s refused" % name, str(okm))
    ck(lib.A71BuildWriteTrd(None, 0x1000, 4096) == 0, "T13 NULL TRD refused")

    # T14 PRDT exact bytes
    ok, p = prdt(lib, 0x0000000112345678, 0x8000)
    want_p = bytes.fromhex("78563412" "01000000" "00000000" "ff7f0000")
    ck(ok == 1 and p == want_p, "T14 PRDT byte for byte", p.hex())
    ok, p = prdt(lib, 0x1000, 0x40000)
    ck(ok == 1 and p[12:16] == b"\xff\xff\x03\x00", "T14 maximum DbCount is bytes-1", p.hex())

    # T15 PRDT refusals
    for name, addr, nbytes in (("NULL address", 0, 4096),
                               ("misaligned address", 0x1002, 4096),
                               ("address at 2^62", 1 << 62, 4096),
                               ("zero length", 0x1000, 0),
                               ("length above 0x40000", 0x1000, 0x40001)):
        okm, pm = prdt(lib, addr, nbytes)
        ck(okm == 0 and pm == bytes([0xA5] * 16), "T15 %s refused" % name, str(okm))
    ck(lib.A71BuildWritePrdt(None, 0x1000, 4096) == 0, "T15 NULL PRDT refused")

    # T16 RESPONSE UPIU: accepted, status, residual, shape
    good = bytearray(32)
    good[0] = 0x21
    good[1] = 0x20               # Dd bit set on the response, status still 0
    good[2] = 0
    good[3] = 9
    good[6] = 0
    good[7] = 0
    rc, st = resp_check(lib, bytes(good), 32, 9)
    ck(rc == 0 and st == 0, "T16 valid response accepted", "%d/%d" % (rc, st))
    good_dd = bytearray(good)
    good_dd[0] = 0x61            # TransCode low 6 bits still 0x21
    rc, st = resp_check(lib, bytes(good_dd), 32, 9)
    ck(rc == 0 and st == 0, "T16 TransCode is checked as its low 6 bits", "%d/%d" % (rc, st))

    st2 = bytearray(good)
    st2[7] = 2
    rc, st = resp_check(lib, bytes(st2), 32, 9)
    ck(rc == 2 and st == 2, "T16 CHECK CONDITION reports status 2", "%d/%d" % (rc, st))

    res = bytearray(good)
    res[12:16] = b"\x00\x00\x10\x00"
    rc, st = resp_check(lib, bytes(res), 32, 9)
    ck(rc == 3 and st == 0, "T16 non-zero residual refused", "%d/%d" % (rc, st))

    shapes = [
        ("zeroed page", bytes(32), 32, 9),
        ("wrong tag", bytes(good[:3] + bytes([10]) + good[4:]), 32, 9),
        ("LUN 1", bytes(good[:2] + bytes([1]) + good[3:]), 32, 9),
        ("command type", bytes([0x01] + list(good[1:])), 32, 9),
        ("transcode 0x20", bytes([0x20] + list(good[1:])), 32, 9),
        ("target response failure", bytes(good[:6] + bytes([1]) + good[7:]), 32, 9),
        ("short buffer", bytes(good), 31, 9),
    ]
    for name, rb, ln, tag in shapes:
        rc, st = resp_check(lib, rb, ln, tag)
        ck(rc == 1 and st == 0xFF, "T16 %s refused" % name, "%d/%d" % (rc, st))
    rc, st = resp_check(lib, None, 32, 9)
    ck(rc == 1 and st == 0xFF, "T16 NULL response refused", "%d/%d" % (rc, st))

    # T17 the complete write allow-list: primary metadata 1..3, the guard
    # window, backup entries, backup header. Nothing else, and no straddling.
    for name, lba, count, want in (
            ("primary header", META_FIRST, 1, (META_FIRST, META_LAST)),
            ("all primary metadata", META_FIRST, 3, (META_FIRST, META_LAST)),
            ("entries block 2..3", 2, 2, (META_FIRST, META_LAST)),
            ("window first", FIRST, 1, (FIRST, LAST)),
            ("window last", LAST, 1, (FIRST, LAST)),
            ("backup entries", BACKUP_FIRST, 2, (BACKUP_FIRST, BACKUP_LAST)),
            ("backup header", BACK_HDR, 1, (BACK_HDR, BACK_HDR))):
        okr, rf, rl = wrange(lib, lba, count)
        ck(okr == 1 and (rf, rl) == want, "T17 allowed %s" % name, "%d/%d..%d" % (okr, rf, rl))

    for name, lba, count in (
            ("protective MBR LBA 0", 0, 1),
            ("first gap block 4", 4, 1),
            ("one before window", FIRST - 1, 1),
            ("straddle window/backup entries", LAST, 2),
            ("past backup entries", BACKUP_FIRST, 3),
            ("last backup entry plus one", BACKUP_LAST + 1, 1),
            ("one before backup header", BACK_HDR - 1, 1),
            ("past backup header", BACK_HDR + 1, 1),
            ("backup header straddle", BACK_HDR, 2),
            ("LBA/count overflow", 0xFFFFFFFE, 4),
            ("zero count", FIRST, 0)):
        okr, rf, rl = wrange(lib, lba, count)
        ck(okr == 0 and (rf, rl) == (0xDEADBEEF, 0xDEADBEEF),
           "T17 refused %s" % name, "%d/%08x/%08x" % (okr, rf, rl))
    ck(lib.A71WriteRange(META_FIRST, 1, None, None) == 1, "T17 NULL outputs accepted for a valid range")
    ck(lib.A71WriteRange(0, 1, None, None) == 0, "T17 NULL outputs refused for LBA 0")

    # T18 the gate accepts metadata writes with the range A71WriteRange returns
    st, left = gate(lib, 1, META_FIRST, 3, 3 * 4096, META_FIRST, META_LAST, budget=10)
    ck(st == 0 and left == 7, "T18 metadata write passes and is charged", "%d/%d" % (st, left))
    st, left = gate(lib, 1, BACK_HDR, 1, 4096, BACK_HDR, BACK_HDR, budget=1)
    ck(st == 0 and left == 0, "T18 backup header write passes and is charged", "%d/%d" % (st, left))
    st, _ = gate(lib, 1, META_FIRST - 1, 1, 4096, META_FIRST, META_LAST, budget=10)
    ck(st == 4, "T18 LBA 0 in the metadata range is refused", str(st))
    st, _ = gate(lib, 1, META_FIRST, 1, 4096, 0, META_LAST, budget=10)
    ck(st == 4, "T18 forged First bound is refused", str(st))
    st, _ = gate(lib, 1, FIRST, 1, 4096, FIRST, LAST - 1, budget=10)
    ck(st == 4, "T18 forged Last bound is refused", str(st))

    hdr = open(os.path.join(SRC, "UfsWrite.h")).read()
    total = ((META_LAST - META_FIRST + 1) + (LAST - FIRST + 1) +
             (BACKUP_LAST - BACKUP_FIRST + 1) + (BACK_HDR - BACK_HDR + 1))
    ck(total == BUDGET_BLOCKS, "T19 allow-list block total matches the default budget",
       "%d vs %d" % (total, BUDGET_BLOCKS))
    ck(("#define A71_WRITE_BUDGET_BLOCKS       %du" % BUDGET_BLOCKS) in hdr,
       "T19 default write budget is pinned in the header")

    return check, npass[0]


MUTANTS = [
    ("write opcode becomes READ(10)", "Cdb[0] = A71_CDB_WRITE10;", "Cdb[0] = 0x28;"),
    ("disabled build accepts", "if (!WriteEnabled) {", "if (WriteEnabled == 2) {"),
    ("gate trusts forged bounds", "  if (!A71WriteRange (Lba, Count, &RangeFirst, &RangeLast) ||\n      First != RangeFirst || Last != RangeLast) {",
     "  if (!A71WriteRange (Lba, Count, &RangeFirst, &RangeLast) ||\n      (First != RangeFirst && Last != RangeLast)) {"),
    ("last window block refused", "Lba > Last ||", "Lba >= Last ||"),
    ("LBA 0 allowed", "{ A71_WRITE_META_FIRST,           A71_WRITE_META_LAST           },",
     "{ 0u,                             A71_WRITE_META_LAST           },"),
    ("range end checks only start", "if (Lba >= Ranges[Index][0] && End <= Ranges[Index][1]) {",
     "if (End >= Ranges[Index][0] && Lba <= Ranges[Index][1]) {"),
    ("range overflow ignored", "if (Count == 0 || Count - 1u > 0xFFFFFFFFu - Lba) {",
     "if (Count == 0) {"),
    ("UPIU flags read direction", "Upiu[1]  = 0x21;", "Upiu[1]  = 0x41;"),
    ("UPIU length endian", "Upiu[13] = (uint8_t)(Bytes >> 16);",
     "Upiu[13] = (uint8_t)Bytes;"),
    ("TRD data direction", "A71WPut32 (Trd + 0, 0x12000000u);",
     "A71WPut32 (Trd + 0, 0x14000000u);"),
    ("TRD UCD not shifted", "A71WPut32 (Trd + 16, (uint32_t)(UcdAddress & 0xFFFFFF80u));",
     "A71WPut32 (Trd + 16, (uint32_t)(UcdAddress >> 7));"),
    ("TRD PRDT offset wrong", "A71WPut16 (Trd + 30, 256);", "A71WPut16 (Trd + 30, 128);"),
    ("PRDT count not minus one", "A71WPut32 (Prdt + 12, Bytes - 1);",
     "A71WPut32 (Prdt + 12, Bytes);"),
    ("response type not masked", "(Resp[0] & 0x3Fu) != 0x21", "Resp[0] != 0x21"),
    ("response tag ignored", "Resp[3] != Tag", "(Tag == 0xFF && Resp[3] != Tag)"),
    ("residual ignored", "if (A71WGet32Be (Resp + 12) != 0) {", "if (A71WGet32Be (Resp + 12) != 0 && RespBytes == 0) {"),
]


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    real = build(TMP)
    checks, npass = run_tests(real)
    fails = [(n, d) for ok, n, d in checks if not ok]
    for n, d in fails:
        print("FAIL %s %s" % (n, d))
    print("summary: PASS %d, FAIL %d" % (npass, len(fails)))
    rc = 0 if not fails else 1

    if "--self-test" in sys.argv and rc == 0:
        c_text = open(os.path.join(SRC, "UfsWrite.c")).read()
        bad = 0
        for i, (name, old, new) in enumerate(MUTANTS):
            if old not in c_text:
                print("SELF-TEST ERROR: mutation '%s' did not apply" % name)
                bad += 1
                continue
            mdir = os.path.join(TMP, "mut%d" % i)
            try:
                ml = build(mdir, c_text=c_text.replace(old, new, 1))
                mchecks, _ = run_tests(ml)
                mfails = [n for ok, n, _d in mchecks if not ok]
            except Exception as e:
                print("SELF-TEST ERROR: mutant '%s' did not build: %s" % (name, e))
                bad += 1
                continue
            if not mfails:
                print("SELF-TEST FAIL: mutant '%s' passed every check" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(MUTANTS) - bad, len(MUTANTS)))
        if bad:
            rc = 1

    if rc == 0:
        print("PASS H25: UFS WRITE(10) CDB, gate and UPIU descriptors, %d checks" % npass)
    shutil.rmtree(TMP, ignore_errors=True)
    return rc


if __name__ == "__main__":
    sys.exit(main())
