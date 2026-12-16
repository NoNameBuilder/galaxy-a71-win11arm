/*
 * GuardCore: the platform-independent policy of A71Guard.sys (no Windows
 * headers), so the write filter and the IOCTL ABI can be tested on the host.
 *
 * A71Guard is a disk lower filter on Windows. It sits below disk.sys and
 * classpnp, so it sees every SCSI CDB sent to a UFS LUN. It starts in DENY
 * mode for every disk: write commands fail with a write-protected status.
 * a71lun0.exe verifies LUN 0's GPT table and then arms WINDOW mode on that one
 * disk only, with the window 20937474..31218654 (win + ESP).
 *
 * In WINDOW mode the allowed write ranges are the same four inclusive ranges
 * the UEFI write path allows:
 *
 *     1 .. 3                       primary GPT header + entries
 *     20937474 .. 31218654         win + ESP
 *     31218655 .. 31218656         backup GPT entries
 *     31218687                     backup GPT header
 *
 * Block 0 (the protective MBR) is never writable. A write straddling a range
 * is refused. Any SCSI command carrying data-out that is not a recognised
 * write form is refused, so UNMAP, COMPARE AND WRITE, MODE SELECT, WRITE
 * BUFFER, SECURITY PROTOCOL OUT and vendor-specific data-out commands cannot
 * slip past the range check.
 *
 * SPDX-License-Identifier: BSD-2-Clause-Patent
 */
#ifndef A71_GUARD_CORE_H
#define A71_GUARD_CORE_H

#include <stdint.h>

#define A71G_MAGIC            0x47313741u   /* 'A71G' */
#define A71G_VERSION          3u
#define A71G_ROLE_DISK        0u

#define A71G_MODE_UNKNOWN     0u
#define A71G_MODE_DENY        1u
#define A71G_MODE_WINDOW      2u

#define A71G_BLOCK            4096u
#define A71G_DISK_BLOCKS      31218688ull
#define A71G_BUS_UFS          0x13u
#define A71G_WINDOW_FIRST     20937474ull
#define A71G_WINDOW_LAST      31218654ull
#define A71G_HEAD_FIRST       1ull
#define A71G_HEAD_LAST        3ull
#define A71G_TAIL_ENTRIES     31218655ull
#define A71G_TAIL_ENTRIES_END 31218656ull
#define A71G_TAIL_HEADER      31218687ull

#define A71G_IOCTL_TYPE       0x7u          /* FILE_DEVICE_DISK */
#define A71G_ACCESS_READ      0x1u
#define A71G_ACCESS_RW        0x3u
#define A71G_METHOD_BUFFERED  0u
#define A71G_IOCTL(fn, access) \
  (((A71G_IOCTL_TYPE) << 16) | ((access) << 14) | ((fn) << 2) | A71G_METHOD_BUFFERED)
#define IOCTL_A71GUARD_QUERY      A71G_IOCTL(0x8A0u, A71G_ACCESS_READ)
#define IOCTL_A71GUARD_CONFIGURE  A71G_IOCTL(0x8A1u, A71G_ACCESS_RW)
#define IOCTL_A71GUARD_WINDOW     A71G_IOCTL(0x8A2u, A71G_ACCESS_RW)
#define IOCTL_A71GUARD_DENY       A71G_IOCTL(0x8A3u, A71G_ACCESS_RW)

#define A71G_REPORT_SIZE      64u
#define A71G_REQUEST_SIZE     64u

/* One 64-byte report: what the guard knows about the disk it is attached to. */
typedef struct {
  uint32_t Size;
  uint32_t Magic;
  uint32_t Version;
  uint32_t Mode;
  uint32_t Role;
  uint32_t BusType;
  uint32_t PathId;
  uint32_t TargetId;
  uint32_t Lun;
  uint32_t BlockSize;
  uint64_t Blocks;
  uint64_t First;
  uint64_t Last;
} A71G_REPORT;

/* CONFIGURE/WINDOW/DENY request, and QUERY selector. Size, Magic and Version
   must be filled in. QUERY selects the disk by BusType/PathId/TargetId/Lun;
   CONFIGURE/WINDOW/DENY do the same and carry Mode/First/Last for the action. */
typedef struct {
  uint32_t Size;
  uint32_t Magic;
  uint32_t Version;
  uint32_t Mode;
  uint32_t Role;
  uint32_t BusType;
  uint32_t PathId;
  uint32_t TargetId;
  uint32_t Lun;
  uint32_t BlockSize;
  uint64_t Blocks;
  uint64_t First;
  uint64_t Last;
} A71G_REQUEST;

enum {
  A71G_OK = 0,
  A71G_DENY_MODE,       /* guard is not in WINDOW mode */
  A71G_DENY_CDB,        /* destructive SCSI command with no range form */
  A71G_DENY_RANGE,      /* write LBA range outside the allow-list or straddles */
  A71G_DENY_DATAOUT,    /* unrecognised data-out command */
  A71G_DENY_SHAPE       /* truncated CDB or zero block count */
};

void A71GDefault (A71G_REPORT *R);
int  A71GRequestOk (const A71G_REQUEST *Q);
int  A71GSelectorOk (const A71G_REQUEST *Q);
int  A71GConfigure (A71G_REPORT *R, const A71G_REQUEST *Q);
int  A71GArmWindow (A71G_REPORT *R, const A71G_REQUEST *Q);
void A71GDeny (A71G_REPORT *R);
int  A71GRangeAllowed (const A71G_REPORT *R, uint64_t Lba, uint64_t Count);
int  A71GCheckCdb (const A71G_REPORT *R, const uint8_t *Cdb, uint32_t CdbLength,
                   int DataOut);

#endif
