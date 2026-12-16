"""H33: the real WRITE(10) transport in UfsRead.c, against a controller model.

H25 proves the CDB/UPIU/TRD/PRDT builders and the gate. Nothing yet proves the
code that actually drives the controller: SendWrite() and A71UfsWriteBlocks()
in UfsRead.c. Those two functions are extracted from the real file by brace
matching (no hand copy), compiled with a small EDK2 shim, and run against a
UFS host-controller model:

  - happy path: one doorbell, the COMMAND UPIU and TRD/PRDT carry the caller's
    LBA, block count and buffer address, the budget is charged, tag advances;
  - allow-list and bounds refusals happen before any register is written;
  - a busy doorbell, a timeout, a wrong tag/type and a residual stop for good
    and never ring the doorbell again;
  - CHECK CONDITION returns the SCSI status and does not stop the reader;
  - an exhausted budget refuses without touching the controller.

The model completes a command by clearing TRD OCS (the builder leaves the HCI
initial value 0x0F) and writing a RESPONSE UPIU at UCD+0x200, exactly what the
controller does.

--self-test applies five source mutations (gate disabled, block cap raised,
timeout latch removed, wrong doorbell bit, SendWrite allow-list check removed)
and requires each build to fail.
"""

import os
import re
import shutil
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
TMP = os.path.join(lib.PROJECT, "tmp", "harness-h33")
SRC = os.path.join(DIR, "UfsRead.c")
MDE = os.path.join(lib.UEFI, "Mu_Basecore", "MdePkg", "Include")

BASE_SHIM = r"""#pragma once
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include <stdarg.h>

typedef uint8_t   UINT8;
typedef uint16_t  UINT16;
typedef uint32_t  UINT32;
typedef uint64_t  UINT64;
typedef int32_t   INT32;
typedef uint64_t  UINTN;
typedef int       BOOLEAN;
typedef char      CHAR8;
typedef uint16_t  CHAR16;
typedef void      VOID;

#define IN
#define OUT
#define CONST const
#define STATIC static
#define TRUE  1
#define FALSE 0

#define BIT0  0x00000001u
#define BIT1  0x00000002u
#define BIT2  0x00000004u
#define BIT3  0x00000008u
#define BIT4  0x00000010u
#define BIT5  0x00000020u
#define BIT6  0x00000040u
#define BIT7  0x00000080u
#define BIT8  0x00000100u
#define BIT9  0x00000200u
#define BIT10 0x00000400u
#define BIT11 0x00000800u
#define BIT12 0x00001000u
#define BIT16 0x00010000u
#define BIT17 0x00020000u
#define BIT18 0x00040000u

#define SIZE_4KB   0x1000ULL
#define SIZE_4GB   0x100000000ULL
#define MAX_UINT64 0xFFFFFFFFFFFFFFFFULL
"""

MODEL = r"""
#include <Base.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

#include "UfsCore.h"
#include "UfsWrite.h"
#include <IndustryStandard/UfsHci.h>

#define LIST_PAGE          0
#define UCD_PAGE           1
#define DATA_PAGE          2
#define RESPONSE_OFFSET    0x200
#define PRDT_OFFSET        0x400
#define COMMAND_TIMEOUT_MS 3000
#define A71_MAX_WRITE_BLOCKS (A71_MAX_TRANSFER / A71_BLOCK_SIZE)
#define EFI_D_WARN 0

STATIC UINT64   mMemory;
STATIC UINT64   mBufBase;
STATIC UINT64   mBufEnd;
STATIC UINT64   mCbBase;
STATIC UINT32   mBlocks;
STATIC UINT64   mWriteBudget;
STATIC UINT8    mTag;
STATIC BOOLEAN  mDead;

/* --- controller model --- */
static int      gDoorbells;
static int      gPending;
static int      gCompleteAfter;
static int      gBusy;
static int      gType;
static int      gLun;
static int      gTagOk;
static int      gResp;
static int      gStatus;
static UINT32   gResidual;
static int      gHealthy;

static void
h33_say (int Level, const char *Fmt, ...)
{
  (void)Level; (void)Fmt;
}

#define SAY(a) h33_say a

static void *
h33_zeromem (void *p, UINTN n)
{
  return memset (p, 0, (size_t)n);
}

#define ZeroMem h33_zeromem

static void
h33_flush (void *p, UINTN n)
{
  (void)p; (void)n;
}

#define WriteBackInvalidateDataCacheRange h33_flush
#define InvalidateDataCacheRange h33_flush
#define MemoryFence() __sync_synchronize()

typedef struct {
  void (*Stall) (UINTN);
} H33_BS;

static void
h33_stall (UINTN Us)
{
  (void)Us;
}

static H33_BS h33_bs = { h33_stall };
#define gBS (&h33_bs)

static UINT32
MmioRead32 (UINTN Address)
{
  (void)Address;
  return 0;
}

static UINT64
MmioRead64 (UINTN Address)
{
  (void)Address;
  return 0;
}

static UINT32
UfsRegRead (UINT32 Offset)
{
  if (Offset == UFS_HC_UTRLRSR_OFFSET) {
    return 1;
  }
  if (Offset == UFS_HC_UTRLDBR_OFFSET) {
    if (gBusy) {
      return BIT0;
    }
    if (gPending) {
      if (--gPending <= 0) {
        UINT8 *Trd  = (UINT8 *)(UINTN)(mMemory + LIST_PAGE * SIZE_4KB);
        UINT8 *Ucd  = (UINT8 *)(UINTN)(mMemory + UCD_PAGE * SIZE_4KB);
        UINT8 *Resp = Ucd + RESPONSE_OFFSET;
        UINT32 i;
        gPending = 0;
        for (i = 8; i < 12; i++) {
          Trd[i] = 0;                       /* OCS 0x0F -> 0 on completion */
        }
        memset (Resp, 0, A71_WRITE_RESP_BYTES);
        Resp[0]  = (UINT8)gType;
        Resp[2]  = (UINT8)gLun;
        Resp[3]  = (UINT8)(gTagOk ? mTag : (mTag ^ 0x1F));
        Resp[6]  = (UINT8)gResp;
        Resp[7]  = (UINT8)gStatus;
        Resp[12] = (UINT8)(gResidual >> 24);
        Resp[13] = (UINT8)(gResidual >> 16);
        Resp[14] = (UINT8)(gResidual >> 8);
        Resp[15] = (UINT8)gResidual;
      }
      return gPending ? BIT0 : 0;
    }
  }
  return 0;
}

static void
UfsRegWrite (UINT32 Offset, UINT32 Value)
{
  if (Offset == UFS_HC_UTRLDBR_OFFSET && (Value & BIT0) != 0) {
    gDoorbells++;
    gPending = gCompleteAfter;
  }
}

static BOOLEAN
StillHealthy (CONST CHAR8 *Name)
{
  (void)Name;
  return gHealthy ? TRUE : FALSE;
}

"""

TESTS = r"""
static UINT8 *gPages;
static UINT8 *gData;
static int    gFails;

static int gChecks;
#define EXPECT(c, m) do { gChecks++; if (!(c)) { printf ("FAIL %s\n", m); gFails++; } } while (0)

static UINT32
rd32 (const UINT8 *p)
{
  return (UINT32)p[0] | ((UINT32)p[1] << 8) | ((UINT32)p[2] << 16) | ((UINT32)p[3] << 24);
}

static UINT32
rd32be (const UINT8 *p)
{
  return ((UINT32)p[0] << 24) | ((UINT32)p[1] << 16) | ((UINT32)p[2] << 8) | (UINT32)p[3];
}

static void
reset (void)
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
happy (void)
{
  UINT8 *Trd;
  UINT8 *Ucd;
  UINT32 UcdAddr;
  int    ok;

  reset ();
  UcdAddr = (UINT32)((mMemory + UCD_PAGE * SIZE_4KB) & 0xFFFFFF80ULL);
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 2, mBufBase);
  Trd = (UINT8 *)(UINTN)(mMemory + LIST_PAGE * SIZE_4KB);
  Ucd = (UINT8 *)(UINTN)(mMemory + UCD_PAGE * SIZE_4KB);

  EXPECT (ok == 1, "happy: write refused");
  EXPECT (gDoorbells == 1, "happy: doorbell count");
  EXPECT (mWriteBudget == A71_WRITE_BUDGET_BLOCKS - 2, "happy: budget");
  EXPECT (mTag == 1, "happy: tag did not advance");
  EXPECT (Ucd[0] == 0x01 && Ucd[1] == 0x21 && Ucd[2] == 0 && Ucd[3] == mTag, "happy: COMMAND UPIU header");
  EXPECT (rd32be (Ucd + 12) == 8192, "happy: expected transfer length");
  EXPECT (Ucd[16] == 0x2A, "happy: CDB opcode");
  EXPECT (rd32be (Ucd + 18) == A71_WRITE_WINDOW_FIRST, "happy: CDB LBA");
  EXPECT ((((UINT32)Ucd[23] << 8) | Ucd[24]) == 2, "happy: CDB length");
  EXPECT (rd32 (Trd + 0) == 0x12000000u, "happy: TRD DW0");
  EXPECT (Trd[8] == 0 && Trd[9] == 0 && Trd[10] == 0 && Trd[11] == 0, "happy: TRD OCS not cleared");
  EXPECT (rd32 (Trd + 16) == UcdAddr, "happy: TRD UCD address");
  EXPECT (rd32 (Trd + 20) == (UINT32)((mMemory + UCD_PAGE * SIZE_4KB) >> 32), "happy: TRD UCD upper");
  EXPECT ((rd32 (Trd + 24) & 0xFFFFu) == 14, "happy: TRD RuL");
  EXPECT ((rd32 (Trd + 24) >> 16) == 128, "happy: TRD RuO");
  EXPECT ((rd32 (Trd + 28) & 0xFFFFu) == 1, "happy: TRD PrdtL");
  EXPECT ((rd32 (Trd + 28) >> 16) == 256, "happy: TRD PrdtO");
  EXPECT (rd32 (Ucd + PRDT_OFFSET) == (UINT32)(mBufBase & 0xFFFFFFFCULL), "happy: PRDT address");
  EXPECT (rd32 (Ucd + PRDT_OFFSET + 4) == (UINT32)(mBufBase >> 32), "happy: PRDT upper");
  EXPECT (rd32 (Ucd + PRDT_OFFSET + 12) == 8191, "happy: PRDT count");
  EXPECT (mDead == FALSE, "happy: stopped");

  reset ();
  mTag = 0x1F;
  ok = A71UfsWriteBlocks (A71_WRITE_META_FIRST, 1, mBufBase);
  EXPECT (ok == 1 && mTag == 0, "happy: tag wrap");
}

static void
refusals (void)
{
  int ok;

  reset ();
  ok = A71UfsWriteBlocks (4, 1, mBufBase);
  EXPECT (ok == 0 && gDoorbells == 0 && !mDead,
          "refusal: block outside the allow-list");

  reset ();
  ok = SendWrite ("direct", 4, 1, mBufBase);
  EXPECT (ok == 0xFF && gDoorbells == 0 && mDead,
          "refusal: direct SendWrite block outside the allow-list");

  reset ();
  ok = SendWrite ("direct", A71_WRITE_WINDOW_FIRST, 9, mBufBase);
  EXPECT (ok == 0xFF && gDoorbells == 0 && mDead,
          "refusal: direct SendWrite over the block cap");

  reset ();
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 9, mBufBase);
  EXPECT (ok == 0 && gDoorbells == 0 && mDead == FALSE, "refusal: nine blocks");

  reset ();
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufEnd);
  EXPECT (ok == 0 && gDoorbells == 0 && mDead == FALSE, "refusal: source outside the window");

  reset ();
  mBufEnd = mBufBase + SIZE_4KB;
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 2, mBufBase);
  EXPECT (ok == 0 && gDoorbells == 0, "refusal: source overruns the window");

  reset ();
  gBusy = 1;
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase);
  EXPECT (ok == 0 && gDoorbells == 0 && mDead, "refusal: doorbell not idle");
}

static void
failures (void)
{
  int ok;

  reset ();
  gCompleteAfter = 1 << 30;
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase);
  EXPECT (ok == 0 && gDoorbells == 1 && mDead, "timeout: first write");
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase);
  EXPECT (ok == 0 && gDoorbells == 1, "timeout: second doorbell after stop");

  reset ();
  gType = 0x41;
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase);
  EXPECT (ok == 0 && mDead, "failure: wrong response type");

  reset ();
  gTagOk = 0;
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase);
  EXPECT (ok == 0 && mDead, "failure: wrong task tag");

  reset ();
  gResidual = 4096;
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase);
  EXPECT (ok == 0 && mDead, "failure: residual data");

  reset ();
  gStatus = 2;
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase);
  EXPECT (ok == 0 && mDead == FALSE && gDoorbells == 1, "failure: CHECK CONDITION returns FALSE but keeps reading");
  EXPECT (mWriteBudget == A71_WRITE_BUDGET_BLOCKS - 1, "failure: status budget");

  reset ();
  mWriteBudget = 2;
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 2, mBufBase);
  EXPECT (ok == 1 && mWriteBudget == 0, "budget: last write");
  ok = A71UfsWriteBlocks (A71_WRITE_WINDOW_FIRST, 1, mBufBase);
  EXPECT (ok == 0 && gDoorbells == 1 && mDead == FALSE, "budget: exhausted");
}

int
main (void)
{
  gPages = (UINT8 *)aligned_alloc (4096, DATA_PAGE * SIZE_4KB + 64 * SIZE_4KB + 4096);
  gData  = (UINT8 *)aligned_alloc (4096, 64 * SIZE_4KB);
  if (gPages == NULL || gData == NULL) {
    printf ("FAIL allocation\n");
    return 1;
  }
  happy ();
  refusals ();
  failures ();
  if (gFails != 0) {
    printf ("FAIL H33: %d checks failed\n", gFails);
    return 1;
  }
  printf ("PASS H33: %d checks on the real SendWrite/A71UfsWriteBlocks against a controller model\n", gChecks);
  return 0;
}
"""


def extract(text, prefix):
    start = text.index(prefix)
    brace = text.index("{", start)
    depth = 0
    i = brace
    while i < len(text):
        c = text[i]
        if c == "/" and text[i:i + 2] == "/*":
            i = text.index("*/", i + 2) + 2
            continue
        if c == "/" and text[i:i + 2] == "//":
            i = text.index("\n", i) + 1
            continue
        if c == '"' or c == "'":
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


def source():
    text = open(SRC, encoding="utf-8", errors="replace").read()
    send = extract(text, "STATIC\nUINT8\nSendWrite (\n")
    blocks = extract(text, "BOOLEAN\nA71UfsWriteBlocks (\n")
    return send, blocks


def write_model(path, send, blocks):
    body = MODEL + send + "\n\n" + blocks + "\n" + TESTS
    with open(path, "w", encoding="utf-8") as f:
        f.write(body)


def compile_run(path, tag):
    shim = os.path.join(TMP, "shim")
    os.makedirs(os.path.join(shim, "IndustryStandard"), exist_ok=True)
    with open(os.path.join(shim, "Base.h"), "w", encoding="utf-8") as f:
        f.write(BASE_SHIM)
    binary = os.path.join(TMP, "model-" + tag)
    cmd = [
        "clang",
        "-O1",
        "-Wall",
        "-Wextra",
        "-Werror",
        "-Wno-unused-function",
        "-Wno-unused-parameter",
        "-Wno-unused-variable",
        "-Wno-missing-field-initializers",
        "-DA71_UFS_WRITE_HOST",
        "-I", shim,
        "-I", DIR,
        "-I", MDE,
        path,
        os.path.join(DIR, "UfsWrite.c"),
        "-o", binary,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        return None, "compile failed:\n" + (r.stdout + r.stderr)[-3000:]
    run = subprocess.run([binary], capture_output=True, text=True)
    return run.returncode, (run.stdout + run.stderr).strip()


def main():
    if not os.path.isfile(SRC):
        print("FAIL missing %s" % SRC)
        return 1
    if shutil.which("clang") is None:
        print("SKIP H33 clang not installed")
        return 0

    os.makedirs(TMP, exist_ok=True)
    send, blocks = source()
    model = os.path.join(TMP, "model.c")
    write_model(model, send, blocks)
    rc, out = compile_run(model, "base")
    if rc is None:
        print("FAIL", out)
        return 1
    if rc != 0:
        print(out)
        return 1
    print(out)

    if "--self-test" in sys.argv:
        mutants = {
            "gate disabled": (blocks, "A71WriteGate (1,", "A71WriteGate (0,"),
            "block cap raised": (blocks, "Count > A71_MAX_WRITE_BLOCKS ||", "Count > 100 ||"),
            "timeout latch removed": (send, "Never ring the doorbell again.\n    mDead = TRUE;",
                                      "Never ring the doorbell again."),
            "wrong doorbell bit": (send, "UfsRegWrite (UFS_HC_UTRLDBR_OFFSET, BIT0);",
                                   "UfsRegWrite (UFS_HC_UTRLDBR_OFFSET, BIT1);"),
            "SendWrite range gate removed": (
                send,
                "      !A71WriteRange (Lba, Count, &First, &Last) ||\n"
                "      !A71Write10 (Cdb, Lba, Count)) {",
                "      !A71Write10 (Cdb, Lba, Count)) {"),
        }
        bad = 0
        for i, (name, (body, old, new)) in enumerate(mutants.items()):
            if old not in body:
                print("SELF-TEST FAIL: cannot find mutation '%s'" % name)
                bad += 1
                continue
            mutated = body.replace(old, new, 1)
            ms = mutated if body is send else send
            mb = mutated if body is blocks else blocks
            path = os.path.join(TMP, "model-mut%d.c" % i)
            write_model(path, ms, mb)
            rc, out = compile_run(path, "mut%d" % i)
            if rc is None:
                print("SELF-TEST FAIL: mutant '%s' did not compile" % name)
                bad += 1
            elif rc == 0:
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(mutants) - bad, len(mutants)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
