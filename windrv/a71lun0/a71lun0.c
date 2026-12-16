/*
 * a71lun0.exe: verify the Galaxy A71 UFS layout and arm the A71Guard window.
 *
 * Runs early in WinPE (before diskpart/install) and at Windows startup. The
 * guard starts with every disk in DENY mode. This tool opens each physical
 * drive, reads its bus/address/size/attributes and A71Guard report, reads the
 * seven GPT blocks from LUN 0 and checks the pinned table with
 * A71Lun0CheckTable(). Only when that table is the phone's exact plan:
 *
 *   - CONFIGURE every guarded disk (leaves all of them DENY),
 *   - arm WINDOW 20937474..31218654 on UFS path 0 target 0 LUN 0 only,
 *   - mark UFS LUN 1..3 offline and read-only for Windows,
 *   - re-query everything and require A71Lun0CheckSystem() to pass.
 *
 * On any failure all guarded disks are returned to DENY and the process exits
 * non-zero. It uses only kernel32 imports (no CRT) so it is one small ARM64
 * PE built with the WDK SDK headers and llvm-dlltool/lld-link.
 *
 * SPDX-License-Identifier: BSD-2-Clause-Patent
 */

#include <Windows.h>
#include <winioctl.h>
#include <ntddscsi.h>

#include "GuardCore.h"
#include "A71Lun0Core.h"

#define MAX_DISKS 16

typedef struct {
  int        present;
  HANDLE     handle;
  int        has_port;
  unsigned   port;
  A71L_DISK  d;
} DISK;

static DISK gDisks[MAX_DISKS];
static HANDLE gGuard = INVALID_HANDLE_VALUE;
static char gOut[2048];
static unsigned gOutLen;

static void
Zero (void *P, unsigned long N)
{
  unsigned char *p = (unsigned char *)P;
  while (N-- != 0) {
    *p++ = 0;
  }
}

static unsigned
StrLen (const char *s)
{
  unsigned n = 0;
  while (s[n] != 0) {
    n++;
  }
  return n;
}

static void
Emit (const char *s)
{
  unsigned n = StrLen (s);
  if (gOutLen + n < sizeof (gOut)) {
    unsigned i;
    for (i = 0; i < n; i++) {
      gOut[gOutLen + i] = s[i];
    }
    gOutLen += n;
  }
}

static void
EmitDec (unsigned long long v)
{
  char tmp[24];
  unsigned n = 0;
  if (v == 0) {
    Emit ("0");
    return;
  }
  while (v != 0) {
    tmp[n++] = (char)('0' + (v % 10));
    v /= 10;
  }
  while (n != 0) {
    char c[2];
    c[0] = tmp[--n];
    c[1] = 0;
    Emit (c);
  }
}

static void
EmitHex (unsigned long long v)
{
  char tmp[20];
  unsigned n = 0;
  if (v == 0) {
    Emit ("0");
    return;
  }
  while (v != 0) {
    unsigned d = (unsigned)(v & 0xF);
    tmp[n++] = (char)(d < 10 ? '0' + d : 'a' + (d - 10));
    v >>= 4;
  }
  while (n != 0) {
    char c[2];
    c[0] = tmp[--n];
    c[1] = 0;
    Emit (c);
  }
}

static void
Flush (void)
{
  DWORD written = 0;
  HANDLE h = GetStdHandle ((DWORD)-11);
  if (gOutLen != 0 && h != NULL && h != (HANDLE)-1) {
    WriteFile (h, gOut, gOutLen, &written, NULL);
  }
  gOutLen = 0;
}

static int
Fail (const char *msg)
{
  Emit ("FAIL a71lun0: ");
  Emit (msg);
  Emit ("\r\n");
  Flush();
  return 1;
}

static void
BuildDiskPath (wchar_t *dst, unsigned index)
{
  const wchar_t *prefix = L"\\\\.\\PhysicalDrive";
  wchar_t digits[8];
  unsigned n = 0, i = 0;

  while (prefix[i] != 0) {
    dst[i] = prefix[i];
    i++;
  }
  do {
    digits[n++] = (wchar_t)(L'0' + (index % 10));
    index /= 10;
  } while (index != 0);
  while (n != 0) {
    dst[i++] = digits[--n];
  }
  dst[i] = 0;
}

static int
OpenGuard (void)
{
  if (gGuard != INVALID_HANDLE_VALUE) {
    return 1;
  }
  gGuard = CreateFileW (L"\\\\.\\A71Guard", GENERIC_READ | GENERIC_WRITE,
                        FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, OPEN_EXISTING,
                        FILE_ATTRIBUTE_NORMAL, NULL);
  return gGuard != INVALID_HANDLE_VALUE;
}

static void
FillRequest (A71G_REQUEST *q, const A71L_DISK *d, int window)
{
  Zero (q, sizeof (*q));
  q->Size = A71G_REQUEST_SIZE;
  q->Magic = A71G_MAGIC;
  q->Version = A71G_VERSION;
  q->Mode = window ? A71G_MODE_WINDOW : A71G_MODE_DENY;
  q->Role = A71G_ROLE_DISK;
  q->BusType = d->BusType;
  q->PathId = d->PathId;
  q->TargetId = d->TargetId;
  q->Lun = d->Lun;
  q->BlockSize = d->BlockSize;
  q->Blocks = d->Blocks;
  q->First = window ? A71G_WINDOW_FIRST : 0;
  q->Last = window ? A71G_WINDOW_LAST : 0;
}

static void
QueryDisk (DISK *dk)
{
  A71L_DISK *d = &dk->d;
  DWORD ret = 0;
  A71G_REPORT rep;

  Zero (d, sizeof (*d));
  dk->has_port = 0;

  {
    STORAGE_PROPERTY_QUERY q;
    unsigned char buf[1024];
    Zero (&q, sizeof (q));
    q.PropertyId = StorageDeviceProperty;
    q.QueryType = PropertyStandardQuery;
    Zero (buf, sizeof (buf));
    if (DeviceIoControl (dk->handle, IOCTL_STORAGE_QUERY_PROPERTY, &q, sizeof (q),
                         buf, sizeof (buf), &ret, NULL) &&
        ret >= sizeof (STORAGE_DEVICE_DESCRIPTOR)) {
      STORAGE_DEVICE_DESCRIPTOR *desc = (STORAGE_DEVICE_DESCRIPTOR *)buf;
      d->HaveBus = 1;
      d->BusType = desc->BusType;
    }
  }

  {
    SCSI_ADDRESS sa;
    Zero (&sa, sizeof (sa));
    sa.Length = sizeof (sa);
    if (DeviceIoControl (dk->handle, IOCTL_SCSI_GET_ADDRESS, NULL, 0, &sa, sizeof (sa), &ret, NULL)) {
      d->HaveAddress = 1;
      d->PathId = sa.PathId;
      d->TargetId = sa.TargetId;
      d->Lun = sa.Lun;
      dk->has_port = 1;
      dk->port = sa.PortNumber;
    }
  }

  {
    DISK_GEOMETRY_EX geo;
    Zero (&geo, sizeof (geo));
    if (DeviceIoControl (dk->handle, IOCTL_DISK_GET_DRIVE_GEOMETRY_EX, NULL, 0,
                         &geo, sizeof (geo), &ret, NULL)) {
      d->HaveSize = 1;
      d->BlockSize = geo.Geometry.BytesPerSector;
      if (d->BlockSize != 0) {
        d->Blocks = (unsigned long long)(geo.DiskSize.QuadPart / d->BlockSize);
      }
    }
  }

  {
    GET_DISK_ATTRIBUTES ga;
    Zero (&ga, sizeof (ga));
    if (DeviceIoControl (dk->handle, IOCTL_DISK_GET_DISK_ATTRIBUTES, NULL, 0,
                         &ga, sizeof (ga), &ret, NULL)) {
      d->HaveAttributes = 1;
      d->Offline = (ga.Attributes & DISK_ATTRIBUTE_OFFLINE) ? 1 : 0;
      d->ReadOnly = (ga.Attributes & DISK_ATTRIBUTE_READ_ONLY) ? 1 : 0;
    }
  }

  Zero (&rep, sizeof (rep));
  if (gGuard != INVALID_HANDLE_VALUE && d->HaveBus && d->HaveAddress) {
    A71G_REQUEST q;
    FillRequest (&q, d, 0);
    if (DeviceIoControl (gGuard, IOCTL_A71GUARD_QUERY, &q, sizeof (q),
                         &rep, sizeof (rep), &ret, NULL) &&
        ret == sizeof (rep) && rep.Size == A71G_REPORT_SIZE && rep.Magic == A71G_MAGIC) {
      d->HaveGuard = 1;
      d->GuardMagic = rep.Magic;
      d->GuardVersion = rep.Version;
      d->GuardMode = rep.Mode;
      d->GuardRole = rep.Role;
      d->GuardBus = rep.BusType;
      d->GuardPath = rep.PathId;
      d->GuardTarget = rep.TargetId;
      d->GuardLun = rep.Lun;
      d->GuardBlockSize = rep.BlockSize;
      d->GuardBlocks = rep.Blocks;
      d->GuardFirst = rep.First;
      d->GuardLast = rep.Last;
    }
  }
}

static int
ReadBlocks (HANDLE h, unsigned long long lba, unsigned blockSize, void *buf, unsigned bytes)
{
  LARGE_INTEGER off;
  DWORD got = 0;
  if (blockSize == 0 || bytes == 0) {
    return 0;
  }
  off.QuadPart = (long long)(lba * (unsigned long long)blockSize);
  if (!SetFilePointerEx (h, off, NULL, FILE_BEGIN)) {
    return 0;
  }
  return ReadFile (h, buf, bytes, &got, NULL) && got == bytes;
}

static int
SetOfflineReadOnly (HANDLE h)
{
  SET_DISK_ATTRIBUTES sa;
  DWORD ret = 0;
  Zero (&sa, sizeof (sa));
  sa.Version = sizeof (sa);
  sa.Persist = FALSE;
  sa.Attributes = DISK_ATTRIBUTE_OFFLINE | DISK_ATTRIBUTE_READ_ONLY;
  sa.AttributesMask = DISK_ATTRIBUTE_OFFLINE | DISK_ATTRIBUTE_READ_ONLY;
  return DeviceIoControl (h, IOCTL_DISK_SET_DISK_ATTRIBUTES, &sa, sizeof (sa),
                          NULL, 0, &ret, NULL) ? 1 : 0;
}

static int
GuardRequest (ULONG code, A71G_REQUEST *q)
{
  A71G_REPORT rep;
  DWORD ret = 0;
  if (gGuard == INVALID_HANDLE_VALUE) {
    return 0;
  }
  Zero (&rep, sizeof (rep));
  if (!DeviceIoControl (gGuard, code, q, sizeof (*q), &rep, sizeof (rep), &ret, NULL)) {
    return 0;
  }
  return ret == sizeof (rep) && rep.Size == A71G_REPORT_SIZE && rep.Magic == A71G_MAGIC;
}

static void
DenyAll (void)
{
  A71G_REQUEST q;
  if (gGuard == INVALID_HANDLE_VALUE) {
    return;
  }
  Zero (&q, sizeof (q));
  q.Size = A71G_REQUEST_SIZE;
  q.Magic = A71G_MAGIC;
  q.Version = A71G_VERSION;
  q.Role = A71G_ROLE_DISK;
  GuardRequest (IOCTL_A71GUARD_DENY, &q);
}

static int
Run (void)
{
  unsigned i, count = 0, ufsPorts = 0, ufsPortsGuarded = 0;
  unsigned ports[MAX_DISKS];
  int portOK[MAX_DISKS];
  int lun0 = -1;
  int tableResult, plan = 0;
  int sysResult, sysLun0 = -1;
  A71L_DISK all[MAX_DISKS];

  Zero (gDisks, sizeof (gDisks));
  if (!OpenGuard()) {
    return Fail ("cannot open \\\\.\\A71Guard control device");
  }

  for (i = 0; i < MAX_DISKS; i++) {
    wchar_t path[40];
    HANDLE h;
    BuildDiskPath (path, i);
    h = CreateFileW (path, GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE,
                     NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
    if (h == INVALID_HANDLE_VALUE) {
      continue;
    }
    gDisks[count].present = 1;
    gDisks[count].handle = h;
    QueryDisk (&gDisks[count]);
    Emit ("a71lun0: disk ");
    EmitDec (i);
    Emit (" bus=");
    EmitHex (gDisks[count].d.BusType);
    Emit (" path=");
    EmitDec (gDisks[count].d.PathId);
    Emit (" target=");
    EmitDec (gDisks[count].d.TargetId);
    Emit (" lun=");
    EmitDec (gDisks[count].d.Lun);
    Emit (" blocks=");
    EmitDec (gDisks[count].d.Blocks);
    Emit (" guard=");
    Emit (gDisks[count].d.HaveGuard ? "yes" : "no");
    Emit ("\r\n");
    count++;
  }
  Flush();

  if (count == 0) {
    return Fail ("no physical drives could be opened");
  }

  /* Find the one UFS path0/target0/lun0 disk with the phone's size. */
  for (i = 0; i < count; i++) {
    A71L_DISK *d = &gDisks[i].d;
    if (d->HaveBus && d->BusType == A71G_BUS_UFS && d->HaveAddress &&
        d->PathId == 0 && d->TargetId == 0 && d->Lun == 0 &&
        d->HaveSize && d->BlockSize == A71G_BLOCK && d->Blocks == A71G_DISK_BLOCKS) {
      if (lun0 >= 0) {
        return Fail ("more than one UFS LUN 0 candidate");
      }
      lun0 = (int)i;
    }
  }
  if (lun0 < 0) {
    return Fail ("no UFS path0 target0 LUN0 of 31218688 blocks");
  }

  {
    __declspec(align(4096)) static unsigned char raw[7 * 4096];
    Zero (raw, sizeof (raw));
    if (!ReadBlocks (gDisks[lun0].handle, 0, A71G_BLOCK, raw, 4u * A71G_BLOCK) ||
        !ReadBlocks (gDisks[lun0].handle, A71G_TAIL_ENTRIES, A71G_BLOCK,
                     raw + 4u * A71G_BLOCK, 2u * A71G_BLOCK) ||
        !ReadBlocks (gDisks[lun0].handle, A71G_TAIL_HEADER, A71G_BLOCK,
                     raw + 6u * A71G_BLOCK, 1u * A71G_BLOCK)) {
      return Fail ("could not read the seven GPT blocks from LUN 0");
    }
    tableResult = A71Lun0CheckTable (raw, raw + 4u * A71G_BLOCK, raw + 6u * A71G_BLOCK, 1, &plan);
    if (tableResult != A71L_OK || plan != 2) {
      Emit ("FAIL a71lun0: GPT table refused: ");
      Emit (A71Lun0Reason (tableResult));
      Emit ("\r\n");
      Flush();
      return 1;
    }
  }

  /* Every UFS disk must carry the guard; configure all guarded disks as DENY. */
  for (i = 0; i < count; i++) {
    A71L_DISK *d = &gDisks[i].d;
    if (d->HaveBus && d->BusType == A71G_BUS_UFS) {
      if (!d->HaveGuard) {
        DenyAll();
        return Fail ("a UFS disk has no A71Guard below it");
      }
      {
        A71G_REQUEST q;
        FillRequest (&q, d, 0);
        if (!GuardRequest (IOCTL_A71GUARD_CONFIGURE, &q)) {
          DenyAll();
          return Fail ("A71GUARD_CONFIGURE failed on a UFS disk");
        }
      }
    }
  }

  {
    A71G_REQUEST q;
    FillRequest (&q, &gDisks[lun0].d, 1);
    if (!GuardRequest (IOCTL_A71GUARD_WINDOW, &q)) {
      DenyAll();
      return Fail ("A71GUARD_WINDOW refused LUN 0");
    }
  }

  /* UFS LUN 1-3: offline and read-only for Windows. */
  for (i = 0; i < count; i++) {
    A71L_DISK *d = &gDisks[i].d;
    if (d->HaveBus && d->BusType == A71G_BUS_UFS && d->HaveAddress &&
        d->PathId == 0 && d->TargetId == 0 && d->Lun >= 1 && d->Lun <= 3) {
      if (!SetOfflineReadOnly (gDisks[i].handle)) {
        DenyAll();
        return Fail ("could not mark a boot LUN offline and read-only");
      }
    }
  }

  /* Re-read the state the way A71Lun0CheckSystem sees it. */
  for (i = 0; i < count; i++) {
    QueryDisk (&gDisks[i]);
  }

  for (i = 0; i < count; i++) {
    A71L_DISK *d = &gDisks[i].d;
    int j;
    if (!(d->HaveBus && d->BusType == A71G_BUS_UFS)) {
      continue;
    }
    for (j = 0; j < (int)ufsPorts; j++) {
      if (ports[j] == gDisks[i].port) {
        break;
      }
    }
    if (j == (int)ufsPorts) {
      if (ufsPorts >= MAX_DISKS) {
        DenyAll();
        return Fail ("too many UFS adapters");
      }
      ports[ufsPorts] = gDisks[i].port;
      portOK[ufsPorts] = 1;
      ufsPorts++;
    }
    if (!(d->HaveGuard && d->GuardMagic == A71G_MAGIC && d->GuardVersion >= A71G_VERSION &&
          d->GuardRole == A71G_ROLE_DISK)) {
      portOK[j] = 0;
    }
  }
  for (i = 0; i < ufsPorts; i++) {
    if (portOK[i]) {
      ufsPortsGuarded++;
    }
  }

  for (i = 0; i < count; i++) {
    all[i] = gDisks[i].d;
  }
  sysResult = A71Lun0CheckSystem (all, (int)count,
                                  (int)ufsPorts, (int)ufsPortsGuarded, &sysLun0);
  if (sysResult != A71L_OK) {
    DenyAll();
    Emit ("FAIL a71lun0: system check: ");
    Emit (A71Lun0Reason (sysResult));
    Emit ("\r\n");
    Flush();
    return 1;
  }

  Emit ("PASS a71lun0: LUN0 window armed, boot LUNs offline+RO, plan 2\r\n");
  Flush();
  return 0;
}

static int
CommandHasSwitch (const char *Switch)
{
  wchar_t *cmd = GetCommandLineW ();
  wchar_t want[32];
  unsigned n = 0, i, j;

  if (cmd == NULL) {
    return 0;
  }
  while (Switch[n] != 0 && n + 1 < sizeof (want) / sizeof (want[0])) {
    want[n] = (wchar_t)(unsigned char)Switch[n];
    n++;
  }
  want[n] = 0;
  for (i = 0; cmd[i] != 0; i++) {
    for (j = 0; j < n && cmd[i + j] == want[j]; j++) {
    }
    if (j == n) {
      return 1;
    }
  }
  return 0;
}

static int
WriteDiskpartScript (void)
{
  static char   tpl[4096];
  HANDLE        h;
  DWORD         got = 0;
  unsigned      i, matches = 0;
  int           lun0 = -1;
  int           first = -1, second = -1;

  h = CreateFileW (L"X:\\a71\\diskpart.txt", GENERIC_READ, FILE_SHARE_READ,
                   NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
  if (h == INVALID_HANDLE_VALUE) {
    return Fail ("cannot open X:\\a71\\diskpart.txt template");
  }
  if (!ReadFile (h, tpl, sizeof (tpl) - 1, &got, NULL) || got == 0 ||
      got >= sizeof (tpl) - 1) {
    CloseHandle (h);
    return Fail ("cannot read the diskpart template");
  }
  CloseHandle (h);
  tpl[got] = 0;

  Zero (gDisks, sizeof (gDisks));
  for (i = 0; i < MAX_DISKS; i++) {
    wchar_t path[40];
    HANDLE dh;
    BuildDiskPath (path, i);
    dh = CreateFileW (path, GENERIC_READ | GENERIC_WRITE,
                      FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, OPEN_EXISTING,
                      FILE_ATTRIBUTE_NORMAL, NULL);
    if (dh == INVALID_HANDLE_VALUE) {
      continue;
    }
    Zero (&gDisks[0], sizeof (gDisks[0]));
    gDisks[0].handle = dh;
    QueryDisk (&gDisks[0]);
    CloseHandle (dh);
    if (gDisks[0].d.HaveBus && gDisks[0].d.BusType == A71G_BUS_UFS &&
        gDisks[0].d.HaveAddress && gDisks[0].d.PathId == 0 &&
        gDisks[0].d.TargetId == 0 && gDisks[0].d.Lun == 0 &&
        gDisks[0].d.HaveSize && gDisks[0].d.BlockSize == A71G_BLOCK &&
        gDisks[0].d.Blocks == A71G_DISK_BLOCKS) {
      if (lun0 >= 0) {
        return Fail ("more than one UFS LUN 0 candidate for diskpart");
      }
      lun0 = (int)i;
    }
  }
  if (lun0 < 0) {
    return Fail ("no UFS path0 target0 LUN0 for diskpart");
  }

  /* Replace the template's single "select disk 0" with the real UFS index. */
  for (i = 0; i + 14 <= got; i++) {
    if (tpl[i] == 's' && tpl[i + 1] == 'e' && tpl[i + 2] == 'l' &&
        tpl[i + 3] == 'e' && tpl[i + 4] == 'c' && tpl[i + 5] == 't' &&
        tpl[i + 6] == ' ' && tpl[i + 7] == 'd' && tpl[i + 8] == 'i' &&
        tpl[i + 9] == 's' && tpl[i + 10] == 'k' && tpl[i + 11] == ' ' &&
        tpl[i + 12] == '0' && (tpl[i + 13] == '\r' || tpl[i + 13] == '\n')) {
      if ((i == 0 || tpl[i - 1] == '\n' || tpl[i - 1] == '\r') && matches == 0) {
        first = (int)i;
      } else if (i == 0 || tpl[i - 1] == '\n' || tpl[i - 1] == '\r') {
        second = (int)i;
      }
      matches++;
    }
  }
  if (first < 0 || second >= 0) {
    return Fail ("diskpart template must contain one select disk 0 line");
  }
  tpl[first] = 0;
  Emit (tpl);
  Emit ("select disk ");
  EmitDec ((unsigned long long)(unsigned)lun0);
  Emit (tpl + first + 13); /* keep the CRLF after "select disk 0" */
  Flush ();
  return 0;
}

static void
BuildGptPath (wchar_t *dst, const char *name)
{
  const wchar_t *prefix = L"X:\\a71\\gpt\\";
  unsigned i = 0, n = 0;

  while (prefix[i] != 0) {
    dst[i] = prefix[i];
    i++;
  }
  while (name[n] != 0) {
    dst[i++] = (wchar_t)(unsigned char)name[n++];
  }
  dst[i] = 0;
}

static int
ReadGptBlock (const char *name, void *buf)
{
  wchar_t path[96];
  HANDLE h;
  LARGE_INTEGER size;
  DWORD got = 0;

  BuildGptPath (path, name);
  h = CreateFileW (path, GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING,
                   FILE_ATTRIBUTE_NORMAL, NULL);
  if (h == INVALID_HANDLE_VALUE) {
    return 0;
  }
  Zero (&size, sizeof (size));
  if (!GetFileSizeEx (h, &size) || size.QuadPart != A71G_BLOCK ||
      !ReadFile (h, buf, A71G_BLOCK, &got, NULL) || got != A71G_BLOCK) {
    CloseHandle (h);
    return 0;
  }
  CloseHandle (h);
  return 1;
}

static int
WriteGpt (void)
{
  static const char *names[6] = {
    "lba1-primary-header.bin",
    "lba2-primary-entries.bin",
    "lba3-primary-entries.bin",
    "lba31218655-backup-entries.bin",
    "lba31218656-backup-entries.bin",
    "lba31218687-backup-header.bin"
  };
  static const unsigned long long lbas[6] = {
    1ull, 2ull, 3ull, 31218655ull, 31218656ull, 31218687ull
  };
  static const unsigned order[6] = { 1, 2, 3, 4, 0, 5 };
  __declspec(align(4096)) static unsigned char first4[4 * A71G_BLOCK];
  __declspec(align(4096)) static unsigned char backup[2 * A71G_BLOCK];
  __declspec(align(4096)) static unsigned char header[A71G_BLOCK];
  __declspec(align(4096)) static unsigned char check[7 * A71G_BLOCK];
  unsigned i, count = 0;
  int lun0 = -1, plan = 0, rc;
  LARGE_INTEGER off;
  DWORD got = 0;

  Zero (gDisks, sizeof (gDisks));
  if (!OpenGuard()) {
    return Fail ("cannot open \\\\.\\A71Guard control device");
  }
  for (i = 0; i < MAX_DISKS; i++) {
    wchar_t path[40];
    HANDLE h;
    BuildDiskPath (path, i);
    h = CreateFileW (path, GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE,
                     NULL, OPEN_EXISTING, FILE_ATTRIBUTE_NORMAL, NULL);
    if (h == INVALID_HANDLE_VALUE) {
      continue;
    }
    gDisks[count].present = 1;
    gDisks[count].handle = h;
    QueryDisk (&gDisks[count]);
    count++;
  }
  if (count == 0) {
    return Fail ("no physical drives could be opened");
  }
  for (i = 0; i < count; i++) {
    A71L_DISK *d = &gDisks[i].d;
    if (d->HaveBus && d->BusType == A71G_BUS_UFS && d->HaveAddress &&
        d->PathId == 0 && d->TargetId == 0 && d->Lun == 0 &&
        d->HaveSize && d->BlockSize == A71G_BLOCK && d->Blocks == A71G_DISK_BLOCKS) {
      if (lun0 >= 0) {
        return Fail ("more than one UFS LUN 0 candidate");
      }
      lun0 = (int)i;
    }
  }
  if (lun0 < 0) {
    return Fail ("no UFS path0 target0 LUN0 of 31218688 blocks");
  }
  {
    A71L_DISK *d = &gDisks[lun0].d;
    if (!(d->HaveGuard && d->GuardMagic == A71G_MAGIC && d->GuardVersion >= A71G_VERSION &&
          d->GuardRole == A71G_ROLE_DISK && d->GuardMode == A71G_MODE_WINDOW &&
          d->GuardBus == A71G_BUS_UFS && d->GuardPath == 0 && d->GuardTarget == 0 &&
          d->GuardLun == 0 && d->GuardBlockSize == A71G_BLOCK &&
          d->GuardBlocks == A71G_DISK_BLOCKS &&
          d->GuardFirst == A71G_WINDOW_FIRST && d->GuardLast == A71G_WINDOW_LAST)) {
      return Fail ("LUN0 guard is not armed with the exact window");
    }
  }

  Zero (first4, sizeof (first4));
  Zero (backup, sizeof (backup));
  Zero (header, sizeof (header));
  off.QuadPart = 0;
  if (!SetFilePointerEx (gDisks[lun0].handle, off, NULL, FILE_BEGIN) ||
      !ReadFile (gDisks[lun0].handle, first4, A71G_BLOCK, &got, NULL) ||
      got != A71G_BLOCK) {
    return Fail ("could not read block 0 from LUN 0");
  }
  if (!ReadGptBlock (names[0], first4 + A71G_BLOCK) ||
      !ReadGptBlock (names[1], first4 + 2 * A71G_BLOCK) ||
      !ReadGptBlock (names[2], first4 + 3 * A71G_BLOCK) ||
      !ReadGptBlock (names[3], backup) ||
      !ReadGptBlock (names[4], backup + A71G_BLOCK) ||
      !ReadGptBlock (names[5], header)) {
    return Fail ("could not load the six pinned GPT blocks from X:\\a71\\gpt");
  }
  rc = A71Lun0CheckTable (first4, backup, header, 1, &plan);
  if (rc != A71L_OK || plan != 2) {
    Emit ("FAIL a71lun0: pinned GPT blocks refused: ");
    Emit (A71Lun0Reason (rc));
    Emit ("\r\n");
    Flush ();
    return 1;
  }

  for (i = 0; i < 6; i++) {
    unsigned k = order[i];
    const unsigned char *src;
    if (k == 0) {
      src = first4 + A71G_BLOCK;
    } else if (k == 1) {
      src = first4 + 2 * A71G_BLOCK;
    } else if (k == 2) {
      src = first4 + 3 * A71G_BLOCK;
    } else if (k == 3) {
      src = backup;
    } else if (k == 4) {
      src = backup + A71G_BLOCK;
    } else {
      src = header;
    }
    off.QuadPart = (LONGLONG)(lbas[k] * (unsigned long long)A71G_BLOCK);
    if (!SetFilePointerEx (gDisks[lun0].handle, off, NULL, FILE_BEGIN) ||
        !WriteFile (gDisks[lun0].handle, src, A71G_BLOCK, &got, NULL) ||
        got != A71G_BLOCK) {
      return Fail ("could not write a pinned GPT block to LUN 0");
    }
  }
  if (!FlushFileBuffers (gDisks[lun0].handle)) {
    return Fail ("could not flush the pinned GPT blocks");
  }

  Zero (check, sizeof (check));
  off.QuadPart = 0;
  if (!SetFilePointerEx (gDisks[lun0].handle, off, NULL, FILE_BEGIN) ||
      !ReadFile (gDisks[lun0].handle, check, 4 * A71G_BLOCK, &got, NULL) ||
      got != 4 * A71G_BLOCK) {
    return Fail ("could not read back the primary GPT blocks");
  }
  off.QuadPart = (LONGLONG)(A71G_TAIL_ENTRIES * (unsigned long long)A71G_BLOCK);
  if (!SetFilePointerEx (gDisks[lun0].handle, off, NULL, FILE_BEGIN) ||
      !ReadFile (gDisks[lun0].handle, check + 4 * A71G_BLOCK, 2 * A71G_BLOCK, &got, NULL) ||
      got != 2 * A71G_BLOCK) {
    return Fail ("could not read back the backup GPT entries");
  }
  off.QuadPart = (LONGLONG)(A71G_TAIL_HEADER * (unsigned long long)A71G_BLOCK);
  if (!SetFilePointerEx (gDisks[lun0].handle, off, NULL, FILE_BEGIN) ||
      !ReadFile (gDisks[lun0].handle, check + 6 * A71G_BLOCK, A71G_BLOCK, &got, NULL) ||
      got != A71G_BLOCK) {
    return Fail ("could not read back the backup GPT header");
  }
  rc = A71Lun0CheckTable (check, check + 4 * A71G_BLOCK, check + 6 * A71G_BLOCK, 1, &plan);
  if (rc != A71L_OK || plan != 2) {
    Emit ("FAIL a71lun0: read-back GPT refused: ");
    Emit (A71Lun0Reason (rc));
    Emit ("\r\n");
    Flush ();
    return 1;
  }
  Emit ("PASS a71lun0: pinned GPT blocks written and verified\r\n");
  Flush ();
  return 0;
}

static void
Cleanup (void)
{
  unsigned i;
  if (gGuard != INVALID_HANDLE_VALUE) {
    CloseHandle (gGuard);
    gGuard = INVALID_HANDLE_VALUE;
  }
  for (i = 0; i < MAX_DISKS; i++) {
    if (gDisks[i].present && gDisks[i].handle != INVALID_HANDLE_VALUE) {
      CloseHandle (gDisks[i].handle);
      gDisks[i].handle = INVALID_HANDLE_VALUE;
    }
  }
}

static SERVICE_STATUS_HANDLE gSvcHandle;
static SERVICE_STATUS gSvcStatus;

static DWORD WINAPI
ServiceCtrl (DWORD control, DWORD eventType, void *eventData, void *context)
{
  (void)control;
  (void)eventType;
  (void)eventData;
  (void)context;
  return NO_ERROR;
}

static void WINAPI
ServiceMain (DWORD argc, LPWSTR *argv)
{
  int rc;
  (void)argc;
  (void)argv;

  gSvcHandle = RegisterServiceCtrlHandlerExW (L"A71Lun0", ServiceCtrl, NULL);
  if (gSvcHandle == NULL) {
    return;
  }
  Zero (&gSvcStatus, sizeof (gSvcStatus));
  gSvcStatus.dwServiceType = SERVICE_WIN32_OWN_PROCESS;
  gSvcStatus.dwCurrentState = SERVICE_START_PENDING;
  gSvcStatus.dwCheckPoint = 1;
  SetServiceStatus (gSvcHandle, &gSvcStatus);

  rc = Run();
  Cleanup ();

  gSvcStatus.dwCheckPoint = 0;
  gSvcStatus.dwWin32ExitCode = (rc == 0) ? 0 : ERROR_SERVICE_SPECIFIC_ERROR;
  gSvcStatus.dwServiceSpecificExitCode = (DWORD)rc;
  gSvcStatus.dwCurrentState = SERVICE_STOPPED;
  SetServiceStatus (gSvcHandle, &gSvcStatus);
}

void
mainCRTStartup (void)
{
  SERVICE_TABLE_ENTRYW table[2];
  int rc;

  table[0].lpServiceName = L"A71Lun0";
  table[0].lpServiceProc = ServiceMain;
  table[1].lpServiceName = NULL;
  table[1].lpServiceProc = NULL;

  if (StartServiceCtrlDispatcherW (table)) {
    ExitProcess (0);
  }
  if (GetLastError () != ERROR_FAILED_SERVICE_CONTROLLER_CONNECT) {
    ExitProcess (1);
  }

  if (CommandHasSwitch ("--write-diskpart")) {
    rc = WriteDiskpartScript ();
    Cleanup ();
    ExitProcess ((UINT)rc);
  }

  if (CommandHasSwitch ("--write-gpt")) {
    rc = WriteGpt ();
    Cleanup ();
    ExitProcess ((UINT)rc);
  }

  rc = Run();
  Cleanup ();
  ExitProcess ((UINT)rc);
}
