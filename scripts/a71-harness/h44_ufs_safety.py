#!/usr/bin/env python3
"""H44: adversarial UFS write safety audit across guard, gate and device transport.

H25/H33/H35/H38 prove the individual pieces. This harness checks the safety
properties that join them, using the real source bytes and compiled code:

  - A71Guard.c selector matching holds the extension lock, requires observed
    Path/Target/Lun plus every observed BusType/capacity field, and only
    matches disks with at least one observed identity; control IOCTLs recheck
    identity under the extension lock before CONFIGURE/WINDOW/DENY.
  - CONFIGURE requires observed BusType AND capacity, copies only the observed
    geometry into its canonical request and never trusts caller geometry.
  - READ CAPACITY completion shape requires EXECUTE_SCSI, DATA_IN without
    DATA_OUT, full CDB length and the right service action; it is checked both
    when attaching the completion hook and when recording capacity.
  - A71WriteGate re-derives the canonical allow-list range and rejects forged
    First/Last bounds, bad block counts/bytes, overflow and exhausted budget
    without charging the budget. Forged-bound and response-shape tests run
    against the compiled real UfsWrite.c.
  - SendWrite extracted from UfsRead.c has its own A71WriteRange check before
    the single doorbell; an out-of-range direct call is refused before any
    controller register write. Timeout, wrong type/tag and residual latch
    mDead and stop; CHECK CONDITION returns the status without latching.
  - A71CheckWriteResponse enforces response type, LUN 0, tag, response code,
    CHECK CONDITION status and zero residual count.

--self-test mutates the real sources and extracted transport and requires each
safety check to fail.
"""

import ctypes
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib
import h33_write_transport as h33

ROOT = lib.PROJECT
GUARD = os.path.join(ROOT, "windrv", "A71Guard")
DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
TMP = os.path.join(ROOT, "tmp", "harness-h44")


def read(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        return f.read()


def extract(text, prefix):
    start = text.index(prefix)
    brace = text.index("{", start)
    depth = 0
    i = brace
    while i < len(text):
        c = text[i]
        if text[i:i + 2] == "/*":
            i = text.index("*/", i + 2) + 2
            continue
        if text[i:i + 2] == "//":
            i = text.index("\n", i) + 1
            continue
        if c in "\"'":
            q = c
            i += 1
            while i < len(text):
                if text[i] == "\\":
                    i += 2
                    continue
                if text[i] == q:
                    i += 1
                    break
                i += 1
            continue
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                return text[start:i + 1]
        i += 1
    raise ValueError("unbalanced braces for %r" % prefix)


def audit_sources(src):
    fails = []
    g = src["guard"]

    def need(hay, needle, label):
        if needle not in hay:
            fails.append(label + " misses %r" % needle)

    def need_pos(hay, earlier, later, label):
        a = hay.find(earlier)
        b = hay.find(later)
        if a < 0 or b < 0:
            fails.append(label + " misses %r or %r" % (earlier, later))
        elif a >= b:
            fails.append(label + " needs %r before %r" % (earlier, later))

    ident = extract(g, "A71GIdentityMatchLocked (\n")
    for n in ("!ext->HaveSeen", "ext->SeenPath != Request->PathId",
              "ext->SeenTarget != Request->TargetId", "ext->SeenLun != Request->Lun",
              "!ext->HaveBus && !ext->HaveCapacity",
              "ext->HaveBus && ext->SeenBus != Request->BusType",
              "ext->HaveCapacity &&", "ext->SeenBlockSize != Request->BlockSize",
              "ext->SeenBlocks != Request->Blocks"):
        need(ident, n, "identity matcher")

    geom = extract(g, "A71GObservedGeometryLocked (\n")
    for n in ("ext->HaveBus && ext->HaveCapacity", "ext->SeenBus == Request->BusType",
              "ext->SeenBlockSize == Request->BlockSize",
              "ext->SeenBlocks == Request->Blocks"):
        need(geom, n, "CONFIGURE observed-geometry check")

    find = extract(g, "A71GFindLocked (\n")
    need_pos(find, "KeAcquireSpinLock (&ext->Lock", "A71GIdentityMatchLocked (ext, Request)",
             "selector lookup")
    need_pos(find, "A71GIdentityMatchLocked (ext, Request)",
             "KeReleaseSpinLock (&ext->Lock", "selector lookup")
    need(find, "STATUS_OBJECT_NAME_COLLISION", "selector lookup")

    ctl = extract(g, "A71GControlIoctl (\n")
    ctl_idx = ctl.find("A71GFindLocked (&request")
    ctl_tail = ctl[ctl_idx:] if ctl_idx >= 0 else ""
    need_pos(ctl_tail, "KeAcquireSpinLock (&ext->Lock",
             "if (!A71GIdentityMatchLocked (ext, &request))", "control action")
    need_pos(ctl_tail, "if (!A71GIdentityMatchLocked (ext, &request))", "switch (code)",
             "control action")
    need_pos(ctl, "A71GObservedGeometryLocked (ext, &request)",
             "A71G_REQUEST observed = request;", "CONFIGURE action")
    for n in ("observed.BusType = ext->SeenBus;",
              "observed.BlockSize = (ULONG)ext->SeenBlockSize;",
              "observed.Blocks = ext->SeenBlocks;",
              "A71GConfigure (&ext->Report, &observed)"):
        need(ctl, n, "CONFIGURE canonical report")
    if "A71GConfigure (&ext->Report, &request)" in ctl:
        fails.append("CONFIGURE still passes the caller request to the core")

    shape = extract(g, "A71GCapacityReplyShape (\n")
    for n in ("SrbGetSrbFunction (srb) != SRB_FUNCTION_EXECUTE_SCSI",
              "(flags & SRB_FLAGS_DATA_IN) == 0",
              "(flags & SRB_FLAGS_DATA_OUT) != 0",
              "SrbGetCdbLength (srb) >= 10",
              "SrbGetCdbLength (srb) >= 16", "(cdb[1] & 0x1F) == 0x10"):
        need(shape, n, "capacity completion shape")

    complete = extract(g, "A71GCapacityComplete (\n")
    need(complete, "A71GCapacityReplyShape (srb)", "capacity completion")
    need(complete, "if (Irp->PendingReturned)", "capacity pending propagation")
    need(complete, "IoMarkIrpPending (Irp)", "capacity pending propagation")
    dispatch = extract(g, "A71GDispatchScsi (\n")
    need_pos(dispatch, "A71GCheckCdb (&ext->Report", "A71GCapacityReplyShape (srb)",
             "capacity dispatch hook")
    need_pos(dispatch, "A71GCapacityReplyShape (srb)", "IoCallDriver (ext->Lower, Irp)",
             "capacity dispatch hook")
    if "A71GCapacityReplyShape (srb)" in dispatch:
        need(dispatch, "if (rc != A71G_OK)", "capacity dispatch hook")

    wc = src["ufs_write"]
    gate = extract(wc, "A71WriteGate (\n")
    need(gate, "A71WriteRange (Lba, Count, &RangeFirst, &RangeLast)", "write gate")
    need(gate, "First != RangeFirst || Last != RangeLast", "write gate")
    need_pos(gate, "First != RangeFirst || Last != RangeLast", "*Budget -= Need;",
             "write gate budget charge")
    need_pos(gate, "Lba > 0xFFFFFFFFu - Count", "*Budget -= Need;", "write gate overflow")
    resp = extract(wc, "A71CheckWriteResponse (\n")
    for n in ("RespBytes < A71_WRITE_RESP_BYTES", "(Resp[0] & 0x3Fu) != 0x21",
              "Resp[2] != 0", "Resp[3] != Tag", "Resp[6] != 0",
              "*Status = Resp[7];", "A71WGet32Be (Resp + 12) != 0"):
        need(resp, n, "write response check")

    rd = src["ufs_read"]
    send = extract(rd, "STATIC\nUINT8\nSendWrite (\n")
    if send.count("UfsRegWrite (") != 1:
        fails.append("SendWrite must contain exactly one doorbell write")
    for n in ("if (mDead)", "A71WriteRange (Lba, Count, &First, &Last)",
              "A71Write10 (Cdb, Lba, Count)", "A71BuildWriteUpiu (Ucd, mTag, Cdb, DataLength)",
              "A71BuildWriteTrd ((UINT8 *)Trd, UcdAddress, DataLength)",
              "A71BuildWritePrdt (Prdt, ExternalAddress, DataLength)",
              "A71CheckWriteResponse (Response, A71_WRITE_RESP_BYTES, mTag, &Status)",
              "A71WR_STATUS", "A71WR_RESIDUAL"):
        need(send, n, "SendWrite")
    need_pos(send, "A71WriteRange (Lba, Count, &First, &Last)", "UfsRegWrite (",
             "SendWrite range gate")
    need_pos(send, "A71BuildWriteUpiu (Ucd, mTag, Cdb, DataLength)", "UfsRegWrite (",
             "SendWrite request build")
    need_pos(send, "A71BuildWritePrdt (Prdt, ExternalAddress, DataLength)", "UfsRegWrite (",
             "SendWrite request build")
    timeout_start = send.find("if (Waited >= COMMAND_TIMEOUT_MS * 10)")
    if timeout_start < 0:
        fails.append("SendWrite misses timeout branch")
    else:
        timeout = send[timeout_start:send.find("InvalidateDataCacheRange", timeout_start)]
        need(timeout, "mDead = TRUE;", "SendWrite timeout latch")
    r_idx = send.find("if (Result == A71WR_RESIDUAL)")
    if r_idx < 0:
        fails.append("SendWrite misses residual handling")
    elif "mDead = TRUE;" not in send[r_idx:]:
        fails.append("SendWrite residual path does not latch mDead")
    status_idx = send.find("if (Result == A71WR_STATUS)")
    if status_idx < 0:
        fails.append("SendWrite misses status return")
    else:
        seg = send[status_idx:send.find("if (Result == A71WR_RESIDUAL)", status_idx)]
        if "mDead = TRUE" in seg:
            fails.append("SendWrite CHECK CONDITION must not latch mDead")
        need(seg, "return Status;", "SendWrite status return")

    blocks = extract(rd, "BOOLEAN\nA71UfsWriteBlocks (\n")
    need(blocks, "A71WriteRange (Lba, Count, &First, &Last)", "A71UfsWriteBlocks")
    need(blocks, "A71WriteGate (1, Lba, Count, Bytes, First, Last, &mWriteBudget)",
         "A71UfsWriteBlocks")
    need(blocks, "return SendWrite (\"WRITE\", Lba, Count, Address) == 0;",
         "A71UfsWriteBlocks")
    need_pos(blocks, "A71WriteRange (Lba, Count, &First, &Last)", "A71WriteGate (",
             "A71UfsWriteBlocks")
    need_pos(blocks, "if (Gate != A71W_OK)", "SendWrite (\"WRITE\"",
             "A71UfsWriteBlocks")
    if rd.count("SendWrite (\"WRITE\"") != 1:
        fails.append("SendWrite has more than one call site in UfsRead.c")

    wh = src["ufs_write_h"]
    for n in ("#define A71_WRITE_WINDOW_FIRST        20937474u",
              "#define A71_WRITE_WINDOW_LAST         31218654u",
              "#define A71_WRITE_BACKUP_ENTRIES_FIRST 31218655u",
              "#define A71_WRITE_BACKUP_ENTRIES_LAST  31218656u",
              "#define A71_WRITE_BACKUP_HEADER       31218687u",
              "#define A71_WRITE_BUDGET_BLOCKS       10281187u"):
        need(wh, n, "UfsWrite.h allow-list")
    return fails


GATE_TESTS = [
    ("disabled build refuses", (0, 20937474, 1, 4096, 20937474, 31218654, 7), 1, 7),
    ("zero count refused", (1, 20937474, 0, 0, 20937474, 31218654, 9), 2, 9),
    ("overflowing LBA/count refused", (1, 0xFFFFFFFE, 4, 4 * 4096,
                                       1, 31218654, 9), 2, 9),
    ("partial block bytes refused", (1, 20937474, 1, 4095,
                                     20937474, 31218654, 9), 3, 9),
    ("byte/count mismatch refused", (1, 20937474, 2, 4096,
                                     20937474, 31218654, 9), 3, 9),
    ("forged metadata label for block 4 refused", (1, 4, 1, 4096,
                                                    4, 4, 9), 4, 9),
    ("forged window label for block 4 refused", (1, 4, 1, 4096,
                                                  20937474, 31218654, 9), 4, 9),
    ("forged metadata label for window start refused", (1, 20937474, 1, 4096,
                                                         1, 3, 9), 4, 9),
    ("forged full-disk label for block 0 refused", (1, 0, 1, 4096,
                                                     0, 31218687, 9), 4, 9),
    ("inverted forged bounds refused", (1, 0, 1, 4096, 10, 5, 9), 4, 9),
    ("straddle window end refused", (1, 31218654, 2, 2 * 4096,
                                     20937474, 31218654, 9), 4, 9),
    ("block 4 outside all ranges refused", (1, 4, 1, 4096,
                                            1, 3, 9), 4, 9),
    ("budget one short refused", (1, 20937474, 5, 5 * 4096,
                                  20937474, 31218654, 4), 5, 4),
]

GATE_GOOD = [
    ("primary metadata 1..3", (1, 1, 3, 3 * 4096, 1, 3, 5), 2),
    ("window start", (1, 20937474, 2, 2 * 4096, 20937474, 31218654, 5), 3),
    ("window last block", (1, 31218654, 1, 4096, 20937474, 31218654, 2), 1),
    ("backup entries", (1, 31218655, 2, 2 * 4096, 31218655, 31218656, 3), 1),
    ("backup header", (1, 31218687, 1, 4096, 31218687, 31218687, 1), 0),
]


def build_ufs_write(c_text=None, tag="gate"):
    wd = os.path.join(TMP, tag)
    os.makedirs(wd, exist_ok=True)
    shutil.copy(os.path.join(DIR, "UfsWrite.h"), wd)
    with open(os.path.join(wd, "UfsWrite.c"), "w", encoding="utf-8") as f:
        f.write(c_text if c_text is not None else read(os.path.join(DIR, "UfsWrite.c")))
    so = os.path.join(wd, "libufswrite.so")
    r = subprocess.run(["gcc", "-shared", "-fPIC", "-O1", "-Wall", "-Wextra",
                        "-Werror", "-DA71_UFS_WRITE_HOST", "-I", wd, "-o", so,
                        os.path.join(wd, "UfsWrite.c")],
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("UfsWrite build failed: " + (r.stderr or r.stdout)[-800:])
    libc = ctypes.CDLL(so)
    libc.A71WriteGate.argtypes = [ctypes.c_int, ctypes.c_uint32, ctypes.c_uint32,
                                  ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint32,
                                  ctypes.POINTER(ctypes.c_uint64)]
    libc.A71WriteGate.restype = ctypes.c_int
    libc.A71CheckWriteResponse.argtypes = [ctypes.POINTER(ctypes.c_uint8),
                                           ctypes.c_uint32, ctypes.c_uint8,
                                           ctypes.POINTER(ctypes.c_uint8)]
    libc.A71CheckWriteResponse.restype = ctypes.c_int
    return libc


def gate_tests(libc):
    fails = []
    for name, args, want, left in GATE_TESTS:
        b = ctypes.c_uint64(args[6])
        st = libc.A71WriteGate(args[0], args[1], args[2], args[3], args[4], args[5],
                               ctypes.byref(b))
        if st != want or b.value != left:
            fails.append("%s: got status %d budget %d, want %d/%d" %
                         (name, st, b.value, want, left))
    for name, args, left in GATE_GOOD:
        b = ctypes.c_uint64(args[6])
        st = libc.A71WriteGate(args[0], args[1], args[2], args[3], args[4], args[5],
                               ctypes.byref(b))
        if st != 0 or b.value != left:
            fails.append("%s accepted failed: status %d budget %d" % (name, st, b.value))

    good = bytearray(32)
    good[0], good[1], good[2], good[3], good[6] = 0x21, 0x20, 0, 7, 0
    status = ctypes.c_uint8(0)
    rb = (ctypes.c_uint8 * 32)(*good)
    rc = libc.A71CheckWriteResponse(rb, 32, 7, ctypes.byref(status))
    if rc != 0 or status.value != 0:
        fails.append("valid response refused: rc=%d status=%d" % (rc, status.value))
    for label, mutate, want_rc, want_status in (
            ("wrong LUN", lambda b: b.__setitem__(2, 1), 1, 0xFF),
            ("wrong tag", lambda b: b.__setitem__(3, 8), 1, 0xFF),
            ("wrong response code", lambda b: b.__setitem__(6, 1), 1, 0xFF),
            ("CHECK CONDITION", lambda b: b.__setitem__(7, 2), 2, 2),
            ("non-zero residual", lambda b: b.__setitem__(slice(12, 16), b"\0\0\x10\0"),
             3, 0)):
        bad = bytearray(good)
        mutate(bad)
        rb = (ctypes.c_uint8 * 32)(*bad)
        status = ctypes.c_uint8(0)
        rc = libc.A71CheckWriteResponse(rb, 32, 7, ctypes.byref(status))
        if rc != want_rc or status.value != want_status:
            fails.append("%s: got rc=%d status=%d want %d/%d" %
                         (label, rc, status.value, want_rc, want_status))
    rb = (ctypes.c_uint8 * 32)(*good)
    status = ctypes.c_uint8(0)
    if libc.A71CheckWriteResponse(rb, 31, 7, ctypes.byref(status)) != 1:
        fails.append("short response was not refused")
    return fails


MODEL_TESTS = r"""
static UINT8 *gPages;
static UINT64 gBase;
static int gFails;

#define EXPECT(c, m) do { if (!(c)) { fprintf (stderr, "H44 model FAIL %s\n", m); gFails++; } } while (0)

static void
reset_state (void)
{
  memset (gPages, 0, DATA_PAGE * SIZE_4KB + 64 * SIZE_4KB);
  mMemory      = (UINT64)(UINTN)gPages;
  mBufBase     = mMemory + DATA_PAGE * SIZE_4KB;
  mBufEnd      = mBufBase + 64 * SIZE_4KB;
  mBlocks      = A71_WRITE_BACKUP_HEADER + 1;
  mWriteBudget = A71_WRITE_BUDGET_BLOCKS;
  mDead        = FALSE;
  mTag         = 0;
  mCbBase      = 0;
  gDoorbells   = 0;
  gPending     = 0;
  gCompleteAfter = 2;
  gBusy        = 0;
  gType        = 0x21;
  gLun         = 0;
  gTagOk       = 1;
  gResp        = 0;
  gStatus      = 0;
  gResidual    = 0;
  gHealthy     = 1;
}

static void
test_bounds_budget_window (void)
{
  reset_state ();
  EXPECT (A71UfsWriteBlocks (4, 1, mBufBase) == 0 && gDoorbells == 0 && !mDead,
          "block 4 outside allow-list");
  reset_state ();
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_LAST, 2, mBufBase) == 0 &&
          gDoorbells == 0 && !mDead, "straddle window end");
  reset_state ();
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 9, mBufBase) == 0 &&
          gDoorbells == 0 && !mDead, "nine blocks above cap");
  reset_state ();
  mBufEnd = mBufBase + SIZE_4KB;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 2, mBufBase) == 0 &&
          gDoorbells == 0 && !mDead, "source crosses buffer end");
  reset_state ();
  mWriteBudget = 0;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 0 && !mDead && mWriteBudget == 0,
          "exhausted budget leaves controller idle");
  reset_state ();
  gBusy = 1;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 0 && mDead, "busy controller stops before doorbell");
}

static void
test_direct_sendwrite_range (void)
{
  reset_state ();
  EXPECT (SendWrite ("direct", 4, 1, mBufBase) == 0xFF &&
          gDoorbells == 0 && mDead, "direct SendWrite block 4 refused before doorbell");
  reset_state ();
  EXPECT (SendWrite ("direct", A71_WRITE_WINDOW_FIRST, 9, mBufBase) == 0xFF &&
          gDoorbells == 0 && mDead, "direct SendWrite over cap refused before doorbell");
  reset_state ();
  EXPECT (SendWrite ("direct", A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 1 && !mDead, "direct SendWrite in range reaches one doorbell");
}

static void
test_latches (void)
{
  reset_state ();
  gCompleteAfter = 1 << 30;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 1 && mDead, "timeout latches");
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 1, "timeout never rings again");

  reset_state ();
  gType = 0x41;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 1 && mDead, "wrong response type latches");
  reset_state ();
  gTagOk = 0;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 1 && mDead, "wrong tag latches");
  reset_state ();
  gResidual = 4096;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 1 && mDead, "residual latches");

  reset_state ();
  gStatus = 2;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 1 && !mDead, "CHECK CONDITION returns status without latch");
  EXPECT (mWriteBudget == A71_WRITE_BUDGET_BLOCKS - 1,
          "CHECK CONDITION write charged its block budget");
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase) == 0 &&
          gDoorbells == 2 && !mDead, "after CHECK CONDITION a later write can run");
}

static void
test_valid_budget (void)
{
  reset_state ();
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 2, mBufBase) == 1 &&
          gDoorbells == 1 && mWriteBudget == A71_WRITE_BUDGET_BLOCKS - 2,
          "valid write charges exactly two blocks");
  reset_state ();
  mWriteBudget = 1;
  EXPECT (A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 2, mBufBase) == 0 &&
          gDoorbells == 0 && mWriteBudget == 1,
          "insufficient budget does not charge or ring");
}

int
main (void)
{
  gPages = (UINT8 *)aligned_alloc (4096, DATA_PAGE * SIZE_4KB + 64 * SIZE_4KB + 4096);
  if (gPages == NULL) {
    return 2;
  }
  test_bounds_budget_window ();
  test_direct_sendwrite_range ();
  test_latches ();
  test_valid_budget ();
  free (gPages);
  if (gFails != 0) {
    fprintf (stderr, "H44 model: %d failures\n", gFails);
    return 1;
  }
  return 0;
}
"""


def compile_model(send_text, blocks_text):
    wd = os.path.join(TMP, "transport")
    shim = os.path.join(wd, "shim")
    os.makedirs(os.path.join(shim, "IndustryStandard"), exist_ok=True)
    with open(os.path.join(shim, "Base.h"), "w", encoding="utf-8") as f:
        f.write(h33.BASE_SHIM)
    path = os.path.join(wd, "model.c")
    with open(path, "w", encoding="utf-8") as f:
        f.write(h33.MODEL + "\n" + send_text + "\n" + blocks_text + "\n" + MODEL_TESTS)
    exe = os.path.join(wd, "model")
    r = subprocess.run([
        "clang", "-O1", "-Wall", "-Wextra", "-Werror",
        "-Wno-unused-function", "-Wno-unused-parameter", "-Wno-unused-variable",
        "-Wno-missing-field-initializers", "-DA71_UFS_WRITE_HOST",
        "-I", shim, "-I", DIR, "-I", h33.MDE, path,
        os.path.join(DIR, "UfsWrite.c"), "-o", exe
    ], capture_output=True, text=True)
    if r.returncode != 0:
        return False, (r.stderr or r.stdout)[-2000:]
    run = subprocess.run([exe], capture_output=True, text=True, timeout=30)
    return run.returncode == 0, (run.stdout + run.stderr).strip()


def load_sources():
    return {
        "guard": read(os.path.join(GUARD, "A71Guard.c")),
        "ufs_write": read(os.path.join(DIR, "UfsWrite.c")),
        "ufs_write_h": read(os.path.join(DIR, "UfsWrite.h")),
        "ufs_read": read(os.path.join(DIR, "UfsRead.c")),
    }


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    cs = lib.Checks()
    src = load_sources()
    fails = audit_sources(src)
    cs.check(not fails, "real guard/write/transport sources pass the safety audit",
             "; ".join(fails[:4]))

    try:
        libc = build_ufs_write()
    except Exception as e:
        cs.check(False, "real UfsWrite.c compiles for hostile bound tests", str(e))
        libc = None
    if libc is not None:
        gfails = gate_tests(libc)
        cs.check(not gfails, "compiled A71WriteGate rejects forged bounds and budget abuse",
                 "; ".join(gfails[:4]))

    send, blocks = h33.source()
    ok, detail = compile_model(send, blocks)
    cs.check(ok, "real SendWrite refuses out-of-range direct calls before the doorbell",
             detail[-300:])

    if "--self-test" in sys.argv:
        static_mutants = [
            ("selector identity unlocked",
             "guard",
             "    KeAcquireSpinLock (&ext->Lock, &old);\n"
             "    identity = A71GIdentityMatchLocked (ext, Request);\n"
             "    KeReleaseSpinLock (&ext->Lock, old);",
             "    identity = A71GIdentityMatchLocked (ext, Request);",
             "selector lookup needs lock"),
            ("control action does not recheck identity",
             "guard",
             "      if (!A71GIdentityMatchLocked (ext, &request)) {",
             "      if (0 && !A71GIdentityMatchLocked (ext, &request)) {",
             "control action needs role check"),
            ("CONFIGURE skips observed geometry",
             "guard",
             "            if (A71GObservedGeometryLocked (ext, &request)) {",
             "            if (1) {",
             "CONFIGURE action"),
            ("CONFIGURE fills caller geometry",
             "guard",
             "              observed.Blocks = ext->SeenBlocks;",
             "              observed.Blocks = request.Blocks;",
             "CONFIGURE action"),
            ("capacity shape ignores SRB function",
             "guard",
             "  if (srb == NULL || SrbGetSrbFunction (srb) != SRB_FUNCTION_EXECUTE_SCSI) {",
             "  if (srb == NULL) {",
             "capacity completion shape"),
            ("capacity shape ignores DATA_IN",
             "guard",
             "  if ((flags & SRB_FLAGS_DATA_IN) == 0 || (flags & SRB_FLAGS_DATA_OUT) != 0) {",
             "  if ((flags & SRB_FLAGS_DATA_OUT) != 0) {",
             "capacity completion shape"),
            ("write gate skips canonical re-derivation",
             "ufs_write",
             "  if (!A71WriteRange (Lba, Count, &RangeFirst, &RangeLast) ||\n"
             "      First != RangeFirst || Last != RangeLast) {",
             "  if (First > Last) {",
             "write gate"),
            ("response accepts non-zero residual",
             "ufs_write",
             "  if (A71WGet32Be (Resp + 12) != 0) {",
             "  if (0) {",
             "write response check"),
            ("SendWrite loses its range gate",
             "ufs_read",
             "      !A71WriteRange (Lba, Count, &First, &Last) ||\n"
             "      !A71Write10 (Cdb, Lba, Count)) {",
             "      !A71Write10 (Cdb, Lba, Count)) {",
             "SendWrite range gate"),
        ]
        bad = 0
        for name, key, old, new, expect_frag in static_mutants:
            if src[key].count(old) != 1:
                cs.check(False, "self-test mutation %s applies once" % name,
                         "count=%d" % src[key].count(old))
                bad += 1
                continue
            mut = dict(src)
            mut[key] = src[key].replace(old, new, 1)
            mfails = audit_sources(mut)
            caught = bool(mfails)
            cs.check(caught, "self-test static mutant rejected: %s" % name,
                     "; ".join(mfails[:2]))
            if not caught:
                bad += 1

        if libc is not None:
            old = "  if (!A71WriteRange (Lba, Count, &RangeFirst, &RangeLast) ||\n" \
                  "      First != RangeFirst || Last != RangeLast) {\n" \
                  "    return A71W_RANGE;\n" \
                  "  }"
            new = "  RangeFirst = 0;\n" \
                  "  RangeLast = 0;\n" \
                  "  if (First == RangeFirst && Last == RangeLast) {\n" \
                  "    return A71W_RANGE;\n" \
                  "  }"
            c_text = src["ufs_write"]
            if c_text.count(old) == 1:
                try:
                    ml = build_ufs_write(c_text.replace(old, new, 1), tag="gate-mut")
                    mf = gate_tests(ml)
                except Exception as e:
                    cs.check(False, "self-test gate mutant compiles", str(e))
                    mf = []
                cs.check(bool(mf), "self-test compiled gate mutant rejects forged bounds",
                         "; ".join(mf[:2]))
            else:
                cs.check(False, "self-test gate mutation site unique",
                         "count=%d" % c_text.count(old))

        mut_send = send.replace(
            "      !A71WriteRange (Lba, Count, &First, &Last) ||\n"
            "      !A71Write10 (Cdb, Lba, Count)) {",
            "      !A71Write10 (Cdb, Lba, Count)) {", 1)
        if mut_send == send:
            cs.check(False, "self-test transport mutation applies", "not found")
        else:
            mok, mdetail = compile_model(mut_send, blocks)
            cs.check(not mok, "self-test transport mutant reaches doorbell out of range",
                     mdetail[-200:])

    ok_all = cs.report()
    if ok_all:
        print("PASS H44: UFS safety audit passes (%d checks)" % len(cs.rows))
    else:
        print("summary: PASS %d, FAIL %d" %
              (len(cs.rows) - len(cs.failed), len(cs.failed)))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
