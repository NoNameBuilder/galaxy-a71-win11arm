#!/usr/bin/env python3
"""H45: the write-enabled firmware's WinPE BCD testsigning patch (real source).

H37 checks the tracked old/patched BCD fixtures and the patch script. H32
checks that only the write FD embeds the patched hive and the patch strings.
This harness compiles the real `BootHasTestSigning` and
`BootEnableTestSigning` functions extracted from WinBoot.h against a small
mock EFI file-system/FAT layer and drives every branch of the firmware patch:

  - old 16 KiB BCD without testsigning: writes the pinned 16 KiB hive, flushes,
    reads back and returns TRUE; the resulting file is byte-equal to the
    pinned fixture;
  - patched BCD, a larger file that already names 16000049, and the tag at the
    last 8 bytes of a 16 KiB hive: returns TRUE without writing;
  - near-miss tag ("16000048"): not treated as testsigning, so the old hive is
    patched;
  - wrong BCD sizes (8192, 16383, 16385): refused without writing;
  - open-read failure, initial read failure, open-write failure, write failure,
    short write, SetPosition failure: refused with no flush/verification;
  - flush failure, read-back open failure, read-back byte mismatch, read-back
    short size: refused;
  - static audit: the patch is compiled only with A71_BCD_WRITE (which requires
    A71_UFS_WRITE_PATH), the read-only variant source defines neither, the
    call is fail-closed before bootmgfw/bootaa64 LoadImage, and the generated
    BcdWinPe.h matches the tracked fixture.

--self-test mutates the extracted firmware function (skip tag check, skip size
check, skip SetPosition, ignore short write, skip Flush, ignore Flush failure,
skip read-back size or CompareMem, skip the write) and requires each mutant to
fail the compiled patch tests.
"""

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = lib.PROJECT
DIR = os.path.join(lib.PKG, "Library/DeviceBootManagerLib")
WINBOOT = os.path.join(DIR, "WinBoot.h")
BCD_HEADER = os.path.join(DIR, "BcdWinPe.h")
ORIG = os.path.join(ROOT, "firmware", "BCD-winpe-orig.bin")
PATCHED = os.path.join(ROOT, "firmware", "BCD-winpe-test.bin")
BUILD = os.path.join(ROOT, "scripts", "build-a71-fd.py")
TMP = os.path.join(ROOT, "tmp", "harness-h45")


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


def audit_sources(winboot, build):
    fails = []
    if "#if !defined (A71_UFS_WRITE_PATH)" not in winboot or \
            '#error "A71_BCD_WRITE needs A71_UFS_WRITE_PATH"' not in winboot:
        fails.append("A71_BCD_WRITE is not gated on A71_UFS_WRITE_PATH")
    fn_at = winboot.find("STATIC\nBOOLEAN\nBootHasTestSigning (")
    enable_at = winboot.find("STATIC\nBOOLEAN\nBootEnableTestSigning (")
    guard_at = winboot.rfind("#ifdef A71_BCD_WRITE", 0, fn_at) if fn_at >= 0 else -1
    if fn_at < 0 or enable_at < 0 or guard_at < 0:
        fails.append("no #ifdef A71_BCD_WRITE block for the patch functions")
    else:
        end_at = winboot.find("#endif", guard_at)
        if not (guard_at < fn_at < enable_at < end_at):
            fails.append("BCD patch functions are not wholly inside #ifdef A71_BCD_WRITE")
    call = winboot.find("if (!BootEnableTestSigning (EspFs))")
    if call < 0:
        fails.append("BootEnableTestSigning is not called with the ESP file system")
    else:
        fail_ret = winboot.find("return FALSE;", call)
        boot_mgmt = winboot.find('BootCheckImage (EspFs, L"\\\\EFI\\\\Microsoft\\\\Boot\\\\bootmgfw.efi")')
        load_img = winboot.find("gBS->LoadImage (")
        if fail_ret < 0 or fail_ret - call > 400:
            fails.append("BootEnableTestSigning failure does not return FALSE")
        if boot_mgmt < 0 or call > boot_mgmt:
            fails.append("BCD patch call is not before the bootmgfw check")
        if load_img < 0 or call > load_img:
            fails.append("BCD patch call is not before LoadImage")

    read_block = build.split("WRITE_EXTRA =", 1)
    if len(read_block) != 2:
        fails.append("build-a71-fd.py has no WRITE_EXTRA variant block")
    else:
        variant_read = build.split("VARIANT_READ = ", 1)[1].split("WRITE_EXTRA =", 1)[0]
        write_extra = read_block[1].split("BCD_PATCH =", 1)[0]
        if "A71_BCD_WRITE" in variant_read or "A71_UFS_WRITE_PATH" in variant_read:
            fails.append("read-only variant defines write/BCD macros")
        if "#define A71_BCD_WRITE" not in write_extra or \
                "#define A71_UFS_WRITE_PATH" not in write_extra:
            fails.append("write variant does not define both write and BCD macros")
    return fails


SHIM = r"""
#include <stdint.h>
#include <stdio.h>
#include <string.h>

typedef uint8_t   UINT8;
typedef uint16_t  UINT16;
typedef uint32_t  UINT32;
typedef uint64_t  UINT64;
typedef uint64_t  UINTN;
typedef int64_t   INTN;
typedef uint64_t  EFI_STATUS;
typedef unsigned char BOOLEAN;
typedef uint16_t  CHAR16;
typedef char      CHAR8;
typedef void      VOID;

#define STATIC static
#define CONST const
#define IN
#define OUT
#define TRUE 1
#define FALSE 0
#define EFI_SUCCESS       0ULL
#define EFI_DEVICE_ERROR  0x8000000000000001ULL
#define EFI_ERROR(s)      (((INTN)(s)) < 0)
#define EFI_FILE_MODE_READ   0x0000000000000001ULL
#define EFI_FILE_MODE_WRITE  0x0000000000000002ULL
#define CompareMem(a, b, n)  memcmp ((a), (b), (n))
#define EFI_D_WARN 0x00000002
#define SAY(x) mock_say x

static void mock_say (int level, const char *fmt, ...) { (void)level; (void)fmt; }

struct _EFI_FILE_PROTOCOL;
typedef struct _EFI_FILE_PROTOCOL EFI_FILE_PROTOCOL;
struct _EFI_SIMPLE_FILE_SYSTEM_PROTOCOL;
typedef struct _EFI_SIMPLE_FILE_SYSTEM_PROTOCOL EFI_SIMPLE_FILE_SYSTEM_PROTOCOL;

struct _EFI_FILE_PROTOCOL {
  UINT64 Revision;
  EFI_STATUS (*Open)(EFI_FILE_PROTOCOL *This, EFI_FILE_PROTOCOL **NewHandle,
                     CHAR16 *FileName, UINT64 OpenMode, UINT64 Attributes);
  EFI_STATUS (*Close)(EFI_FILE_PROTOCOL *This);
  EFI_STATUS (*Read)(EFI_FILE_PROTOCOL *This, UINTN *BufferSize, VOID *Buffer);
  EFI_STATUS (*Write)(EFI_FILE_PROTOCOL *This, UINTN *BufferSize, VOID *Buffer);
  EFI_STATUS (*SetPosition)(EFI_FILE_PROTOCOL *This, UINT64 Position);
  EFI_STATUS (*Flush)(EFI_FILE_PROTOCOL *This);
};

struct _EFI_SIMPLE_FILE_SYSTEM_PROTOCOL {
  UINT64 Revision;
  EFI_STATUS (*OpenVolume)(EFI_SIMPLE_FILE_SYSTEM_PROTOCOL *This,
                           EFI_FILE_PROTOCOL **Root);
};

static UINT8 gFile[65536];
static UINTN gFileSize;
static UINTN gPos;
static int gOpenReadFail, gOpenReadFailAfterWrite, gReadFail;
static int gOpenWriteFail, gWriteFail, gShortWrite, gSetPosFail, gFlushFail;
static int gReadbackCorrupt, gReadbackShort;
static int gWriteCalls, gFlushCalls, gReadCalls, gOpenCalls, gSetPosCalls;
static int gWrote;
static EFI_FILE_PROTOCOL gFileHandle;
static EFI_FILE_PROTOCOL gRootHandle;
static EFI_SIMPLE_FILE_SYSTEM_PROTOCOL gFs;

static EFI_STATUS file_close (EFI_FILE_PROTOCOL *This) {
  (void)This;
  return EFI_SUCCESS;
}

static EFI_STATUS file_read (EFI_FILE_PROTOCOL *This, UINTN *Size, VOID *Buffer) {
  UINTN want, avail, n;
  (void)This;
  gReadCalls++;
  if (Size == NULL || Buffer == NULL) {
    return EFI_DEVICE_ERROR;
  }
  if (gReadFail && !gWrote) {
    return EFI_DEVICE_ERROR;
  }
  want = *Size;
  avail = (gPos < gFileSize) ? (gFileSize - gPos) : 0;
  n = (want < avail) ? want : avail;
  if (n != 0) {
    memcpy (Buffer, gFile + gPos, n);
  }
  gPos += n;
  *Size = n;
  if (gWrote && gReadbackShort) {
    *Size = 16383;
  }
  if (gWrote && gReadbackCorrupt && n > 0) {
    ((UINT8 *)Buffer)[0] ^= 0xFF;
  }
  return EFI_SUCCESS;
}

static EFI_STATUS file_write (EFI_FILE_PROTOCOL *This, UINTN *Size, VOID *Buffer) {
  UINTN want, n;
  (void)This;
  gWriteCalls++;
  if (Size == NULL || Buffer == NULL || gWriteFail) {
    return EFI_DEVICE_ERROR;
  }
  want = *Size;
  n = want;
  if (gShortWrite && n > 0) {
    n -= 1;
  }
  if (gPos > (UINTN)sizeof (gFile) || n > (UINTN)sizeof (gFile) - gPos) {
    return EFI_DEVICE_ERROR;
  }
  memcpy (gFile + gPos, Buffer, n);
  gPos += n;
  if (gPos > gFileSize) {
    gFileSize = gPos;
  }
  *Size = n;
  gWrote = 1;
  return EFI_SUCCESS;
}

static EFI_STATUS file_set_position (EFI_FILE_PROTOCOL *This, UINT64 Position) {
  (void)This;
  gSetPosCalls++;
  if (gSetPosFail) {
    return EFI_DEVICE_ERROR;
  }
  gPos = (UINTN)Position;
  return EFI_SUCCESS;
}

static EFI_STATUS file_flush (EFI_FILE_PROTOCOL *This) {
  (void)This;
  gFlushCalls++;
  return gFlushFail ? EFI_DEVICE_ERROR : EFI_SUCCESS;
}

static EFI_STATUS root_open (EFI_FILE_PROTOCOL *This, EFI_FILE_PROTOCOL **NewHandle,
                             CHAR16 *FileName, UINT64 OpenMode, UINT64 Attributes) {
  (void)This; (void)FileName; (void)Attributes;
  if (NewHandle == NULL) {
    return EFI_DEVICE_ERROR;
  }
  gOpenCalls++;
  if ((OpenMode & EFI_FILE_MODE_WRITE) != 0) {
    if (gOpenWriteFail) {
      return EFI_DEVICE_ERROR;
    }
  } else if (gOpenReadFail || (gOpenReadFailAfterWrite && gWrote)) {
    return EFI_DEVICE_ERROR;
  }
  gFileHandle.Revision = 1;
  gFileHandle.Open = root_open;
  gFileHandle.Close = file_close;
  gFileHandle.Read = file_read;
  gFileHandle.Write = file_write;
  gFileHandle.SetPosition = file_set_position;
  gFileHandle.Flush = file_flush;
  *NewHandle = &gFileHandle;
  gPos = 0;
  return EFI_SUCCESS;
}

static EFI_STATUS fs_open_volume (EFI_SIMPLE_FILE_SYSTEM_PROTOCOL *This,
                                  EFI_FILE_PROTOCOL **Root) {
  (void)This;
  if (Root == NULL) {
    return EFI_DEVICE_ERROR;
  }
  gRootHandle.Revision = 1;
  gRootHandle.Open = root_open;
  gRootHandle.Close = file_close;
  *Root = &gRootHandle;
  return EFI_SUCCESS;
}
"""

TESTS = r"""
static const UINT8 *gOrig;
static const UINT8 *gPinned;
static UINT8 gSaved[65536];
static int gFails;

#define EXPECT(cond, name) do { if (!(cond)) { \
  fprintf (stderr, "H45 FAIL %s\n", name); gFails++; } } while (0)

static void
reset_file (const UINT8 *data, UINTN len)
{
  if (len > (UINTN)sizeof (gFile)) {
    len = sizeof (gFile);
  }
  memset (gFile, 0, sizeof (gFile));
  if (data != NULL && len != 0) {
    memcpy (gFile, data, len);
  }
  gFileSize = len;
  gPos = 0;
  gOpenReadFail = gOpenReadFailAfterWrite = gReadFail = 0;
  gOpenWriteFail = gWriteFail = gShortWrite = gSetPosFail = gFlushFail = 0;
  gReadbackCorrupt = gReadbackShort = 0;
  gWriteCalls = gFlushCalls = gReadCalls = gOpenCalls = gSetPosCalls = 0;
  gWrote = 0;
  gFs.Revision = 1;
  gFs.OpenVolume = fs_open_volume;
  memset (gSaved, 0, sizeof (gSaved));
  memcpy (gSaved, gFile, gFileSize);
}

static void
test_old_patches (void)
{
  BOOLEAN r;
  reset_file (gOrig, 16384);
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == TRUE && gWriteCalls == 1 && gFlushCalls == 1 && gSetPosCalls == 1,
          "old 16 KiB BCD is patched, flushed and verified");
  EXPECT (gFileSize == 16384 && memcmp (gFile, gPinned, 16384) == 0,
          "patched file is byte-equal to the pinned fixture");
}

static void
test_already_patched (void)
{
  BOOLEAN r;
  reset_file (gPinned, 16384);
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == TRUE && gWriteCalls == 0 && gFlushCalls == 0,
          "patched 16 KiB BCD is left unchanged");
  EXPECT (memcmp (gFile, gSaved, 16384) == 0, "patched BCD bytes untouched");

  memset (gFile, 0, sizeof (gFile));
  memcpy (gFile, gOrig, 16384);
  gFileSize = 20000;
  memcpy (gFile + 100, "16000049", 8);
  gPos = 0;
  memset (gSaved, 0, sizeof (gSaved));
  memcpy (gSaved, gFile, gFileSize);
  gWriteCalls = gFlushCalls = gReadCalls = gOpenCalls = gSetPosCalls = 0;
  gWrote = 0;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == TRUE && gWriteCalls == 0 && memcmp (gFile, gSaved, gFileSize) == 0,
          "larger BCD already naming 16000049 is left unchanged");

  memcpy (gFile, gOrig, 16384);
  memcpy (gFile + 16376, "16000049", 8);
  gFileSize = 16384;
  gPos = 0;
  gWriteCalls = gFlushCalls = gReadCalls = gOpenCalls = gSetPosCalls = 0;
  gWrote = 0;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == TRUE && gWriteCalls == 0, "tag at the end of a 16 KiB hive is found");
}

static void
test_near_miss (void)
{
  BOOLEAN r;
  reset_file (gOrig, 16384);
  memcpy (gFile + 16376, "16000048", 8);
  memset (gSaved, 0, sizeof (gSaved));
  memcpy (gSaved, gFile, 16384);
  gWriteCalls = gFlushCalls = gReadCalls = gOpenCalls = gSetPosCalls = 0;
  gWrote = 0;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == TRUE && gWriteCalls == 1,
          "near-miss tag 16000048 is not treated as testsigning");
}

static void
test_sizes (void)
{
  BOOLEAN r;
  reset_file (gOrig, 8192);
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 0 && memcmp (gFile, gSaved, 8192) == 0,
          "8192-byte BCD is refused without writing");

  reset_file (gOrig, 16383);
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 0, "16383-byte BCD is refused without writing");

  reset_file (gOrig, 16384);
  gFile[16384] = 0;
  gFileSize = 16385;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 0, "16385-byte BCD is refused without writing");
}

static void
test_failures (void)
{
  BOOLEAN r;
  reset_file (gOrig, 16384);
  gOpenReadFail = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 0, "open-read failure refuses without writing");

  reset_file (gOrig, 16384);
  gReadFail = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 0, "initial read failure refuses without writing");

  reset_file (gOrig, 16384);
  gOpenWriteFail = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 0 && gFlushCalls == 0,
          "open-write failure refuses without flushing");

  reset_file (gOrig, 16384);
  gWriteFail = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gFlushCalls == 0, "write failure refuses without flushing");

  reset_file (gOrig, 16384);
  gShortWrite = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gFlushCalls == 0, "short write refuses without flushing");

  reset_file (gOrig, 16384);
  gSetPosFail = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 0 && gFlushCalls == 0,
          "SetPosition failure refuses without writing");

  reset_file (gOrig, 16384);
  gFlushFail = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 1, "flush failure is refused");

  reset_file (gOrig, 16384);
  gOpenReadFailAfterWrite = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 1, "read-back open failure is refused");

  reset_file (gOrig, 16384);
  gReadbackCorrupt = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 1 && gFlushCalls == 1,
          "read-back byte mismatch is refused");

  reset_file (gOrig, 16384);
  gReadbackShort = 1;
  r = BootEnableTestSigning (&gFs);
  EXPECT (r == FALSE && gWriteCalls == 1 && gFlushCalls == 1,
          "read-back short size is refused");
}

static UINT8 gOrigBuf[16384];
static UINT8 gPinnedBuf[16384];

static int
load_file (const char *path, UINT8 *buf, UINTN len)
{
  FILE *f = fopen (path, "rb");
  size_t n;
  if (f == NULL) {
    return 0;
  }
  n = fread (buf, 1, len, f);
  fclose (f);
  return n == len;
}

int
main (int argc, char **argv)
{
  if (argc != 3 || !load_file (argv[1], gOrigBuf, 16384) ||
      !load_file (argv[2], gPinnedBuf, 16384)) {
    fprintf (stderr, "H45 FAIL fixture load\n");
    return 2;
  }
  gOrig = gOrigBuf;
  gPinned = gPinnedBuf;
  EXPECT (A71_BCD_WINPE_BYTES == 16384, "embedded hive size is 16384");
  EXPECT (memcmp (mA71BcdWinPe, gPinnedBuf, 16384) == 0,
          "BcdWinPe.h bytes equal firmware/BCD-winpe-test.bin");
  test_old_patches ();
  test_already_patched ();
  test_near_miss ();
  test_sizes ();
  test_failures ();
  if (gFails != 0) {
    fprintf (stderr, "H45: %d failures\n", gFails);
    return 1;
  }
  return 0;
}
"""


def compile_test(has_text, enable_text, tag="base"):
    wd = os.path.join(TMP, tag)
    shutil.rmtree(wd, ignore_errors=True)
    os.makedirs(wd)
    src = os.path.join(wd, "test.c")
    with open(src, "w", encoding="utf-8") as f:
        f.write(SHIM + "\n")
        f.write('#include "BcdWinPe.h"\n')
        f.write("STATIC UINT8 mA71BcdRead[A71_BCD_WINPE_BYTES + 1];\n")
        f.write(has_text + "\n")
        f.write(enable_text + "\n")
        f.write(TESTS)
    exe = os.path.join(wd, "test")
    r = subprocess.run([
        "clang", "-O1", "-Wall", "-Wextra", "-Werror", "-fshort-wchar",
        "-Wno-unused-function", "-Wno-unused-parameter",
        "-I", DIR, src, "-o", exe
    ], capture_output=True, text=True)
    if r.returncode != 0:
        return None, (r.stderr or r.stdout)[-2000:]
    run = subprocess.run([exe, ORIG, PATCHED], capture_output=True, text=True,
                         timeout=30)
    return run.returncode == 0, (run.stdout + run.stderr).strip()


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    cs = lib.Checks()
    winboot = read(WINBOOT)
    build = read(BUILD)
    fails = audit_sources(winboot, build)
    cs.check(not fails, "real firmware BCD patch/gating/order pass the audit",
             "; ".join(fails[:4]))

    has_text = extract(winboot, "STATIC\nBOOLEAN\nBootHasTestSigning (")
    enable_text = extract(winboot, "STATIC\nBOOLEAN\nBootEnableTestSigning (")

    header = read(BCD_HEADER)
    fixture = open(PATCHED, "rb").read()
    hdr_ok = ("A71_BCD_WINPE_BYTES  16384u" in header and
              fixture[:4] == b"regf" and len(fixture) == 16384)
    cs.check(hdr_ok, "BcdWinPe.h and the pinned fixture are the 16 KiB BCD")

    ok, detail = compile_test(has_text, enable_text)
    cs.check(ok, "compiled BootEnableTestSigning passes patch/refusal tests",
             detail[-300:] if detail else "")

    if "--self-test" in sys.argv:
        mutants = [
            ("skip already-testsigning check",
             enable_text,
             "  if (BootHasTestSigning (mA71BcdRead, Size)) {",
             "  if (0 && BootHasTestSigning (mA71BcdRead, Size)) {"),
            ("skip size check",
             enable_text,
             "  if (Size != A71_BCD_WINPE_BYTES) {",
             "  if (0 && Size != A71_BCD_WINPE_BYTES) {"),
            ("tag scan never matches",
             has_text,
             "    if (CompareMem (Data + i, Tag, 8) == 0) {",
             "    if (0 && CompareMem (Data + i, Tag, 8) == 0) {"),
            ("skip SetPosition",
             enable_text,
             "  Status = File->SetPosition (File, 0);",
             "  Status = EFI_SUCCESS;"),
            ("ignore short write",
             enable_text,
             "  if (!EFI_ERROR (Status) && Size != A71_BCD_WINPE_BYTES) {\n"
             "    Status = EFI_DEVICE_ERROR;\n"
             "  }",
             "  if (0) {\n  }"),
            ("ignore flush failure",
             enable_text,
             "  if (!EFI_ERROR (Status)) {\n"
             "    Status = File->Flush (File);\n"
             "  }",
             "  if (!EFI_ERROR (Status)) {\n"
             "    (VOID)File->Flush (File);\n"
             "  }"),
            ("skip Flush call",
             enable_text,
             "    Status = File->Flush (File);",
             "    Status = EFI_SUCCESS;"),
            ("skip read-back size check",
             enable_text,
             "  Ok = !EFI_ERROR (Status) && Size == A71_BCD_WINPE_BYTES &&\n"
             "       CompareMem (mA71BcdRead, mA71BcdWinPe, A71_BCD_WINPE_BYTES) == 0;",
             "  Ok = !EFI_ERROR (Status) &&\n"
             "       CompareMem (mA71BcdRead, mA71BcdWinPe, A71_BCD_WINPE_BYTES) == 0;"),
            ("skip read-back CompareMem",
             enable_text,
             "       CompareMem (mA71BcdRead, mA71BcdWinPe, A71_BCD_WINPE_BYTES) == 0;",
             "       1;"),
            ("skip write",
             enable_text,
             "    Status = File->Write (File, &Size, (VOID *)mA71BcdWinPe);",
             "    Status = EFI_SUCCESS;"),
        ]
        for i, (name, text, old, new) in enumerate(mutants):
            if text.count(old) != 1:
                cs.check(False, "self-test mutation %s applies once" % name,
                         "count=%d" % text.count(old))
                continue
            mut_has = has_text.replace(old, new, 1) if text is has_text else has_text
            mut_en = enable_text.replace(old, new, 1) if text is enable_text else enable_text
            mok, mdetail = compile_test(mut_has, mut_en, tag="mut%d" % i)
            cs.check(mok is False, "self-test mutant rejected: %s" % name,
                     (mdetail or "")[-160:])
            if mok is True:
                cs.check(False, "self-test mutant %s produced no failure" % name)
    ok_all = cs.report()
    if ok_all:
        print("PASS H45: BCD patch firmware tests pass (%d checks)" % len(cs.rows))
    else:
        print("summary: PASS %d, FAIL %d" %
              (len(cs.rows) - len(cs.failed), len(cs.failed)))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
