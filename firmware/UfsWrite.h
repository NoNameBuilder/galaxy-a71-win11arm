/*++
  A71 UFS write path: the CDB, the gate and the UPIU descriptors, with no
  hardware access.

  The phone's firmware reads LUN 0 through a private SCSI path (UfsRead.c) and
  refuses every write (WinBoot.h BootWrite, PartitionRoDxe both return
  EFI_WRITE_PROTECTED). To install Windows, writes have to exist - but only
  inside the guard window, only in a build that asks for them, and only up to
  a budget. This file holds the pieces that can be proven on a host:

    A71Write10              builds a WRITE(10) CDB; the bytes are the SCSI ones,
                            big endian, and a count of zero or more than 0xFFFF
                            is refused instead of being truncated.
    A71WriteGate            decides whether one write may happen, and charges
                            the budget only when it may.
    A71BuildWriteUpiu       builds the 32-byte UTP COMMAND UPIU for a WRITE(10)
                            with ordered task attribute and data-out direction
                            (flags BIT0 | BIT5), expected transfer length big
                            endian, LUN 0.
    A71BuildWriteTrd        builds the 32-byte UTP Transfer Request Descriptor:
                            command type 1, data-out, OCS 0x0F, UCD address
                            shifted by 7 into DW4, response at 0x200 (RuL 14
                            words = 56 bytes), one PRDT at 0x400 (PrdtL 1).
    A71BuildWritePrdt       builds the single 16-byte UTP TR PRDT entry: data
                            address shifted by 2 into DW0, upper 32 bits in DW1,
                            byte count minus one in the 18-bit DbCount.
    A71CheckWriteResponse   checks the RESPONSE UPIU belongs to this command
                            (type 0x21, LUN 0, task tag, response code 0),
                            reports CHECK CONDITION status, and refuses a
                            non-zero residual count.

  The layout constants mirror the firmware's own UfsRead.c SendRead() command
  path and the UFS 2.0/3.0 HCI definitions in MdePkg. The UPIU transfer itself
  (the part that needs the controller) is not here; see
  docs/install/INSTALL-BLOCKER.md.

  SPDX-License-Identifier: BSD-2-Clause-Patent
--*/

#ifndef A71_UFS_WRITE_H
#define A71_UFS_WRITE_H

#include <stdint.h>

#define A71_CDB_WRITE10        0x2Au
#define A71_WRITE_BLOCKS       4096u
#define A71_WRITE_MAX_CDB      0xFFFFu
#define A71_WRITE_UPIU_BYTES   32u
#define A71_WRITE_TRD_BYTES    32u
#define A71_WRITE_PRD_BYTES    16u
#define A71_WRITE_RESP_BYTES   32u       /* fields through ResTranCount; sense follows */
#define A71_WRITE_PRD_MAX      0x40000u  /* 18-bit DbCount is byte count - 1 */

/*
 * The complete write allow-list on LUN 0, in inclusive 4096-byte blocks.
 * Block 0 (the protective MBR) and every block outside these four ranges
 * are refused. The guard window stays exactly the read window; the other
 * three ranges are the GPT metadata that repartitioning must update.
 */
#define A71_WRITE_META_FIRST          1u
#define A71_WRITE_META_LAST           3u
#define A71_WRITE_WINDOW_FIRST        20937474u
#define A71_WRITE_WINDOW_LAST         31218654u
#define A71_WRITE_BACKUP_ENTRIES_FIRST 31218655u
#define A71_WRITE_BACKUP_ENTRIES_LAST  31218656u
#define A71_WRITE_BACKUP_HEADER       31218687u

/* Total blocks in the four ranges: 3 + 10,281,181 + 2 + 1. */
#define A71_WRITE_BUDGET_BLOCKS       10281187u

typedef enum {
  A71W_OK = 0,
  A71W_DISABLED,        /* this build has no write path */
  A71W_CDB,             /* LBA or count cannot be expressed in a WRITE(10) */
  A71W_SIZE,            /* the byte count is not a whole number of blocks */
  A71W_RANGE,           /* outside the guard window */
  A71W_BUDGET           /* the write budget does not cover it */
} A71W_STATUS;

typedef enum {
  A71WR_OK = 0,
  A71WR_SHAPE,          /* not a response to this command */
  A71WR_STATUS,         /* CHECK CONDITION; *Status is the SCSI status */
  A71WR_RESIDUAL        /* the storage reports data not written */
} A71W_RESP;

/* Build a WRITE(10) CDB for Count blocks at Lba. Returns 1 on success. */
int A71Write10 (uint8_t *Cdb, uint32_t Lba, uint32_t Count);

/*
 * Return 1 only when every block of [Lba, Lba + Count) lies inside ONE of the
 * four ranges above. On success First/Last (if non-NULL) receive that range.
 * A write that straddles two ranges is refused.
 */
int A71WriteRange (uint32_t Lba, uint32_t Count, uint32_t *First, uint32_t *Last);

/* Decide one write. *Budget is charged only on A71W_OK. */
A71W_STATUS A71WriteGate (int       WriteEnabled,
                          uint32_t  Lba,
                          uint32_t  Count,
                          uint32_t  Bytes,
                          uint32_t  First,
                          uint32_t  Last,
                          uint64_t *Budget);

/* Build the UTP COMMAND UPIU for a WRITE(10) CDB and its byte length. */
int A71BuildWriteUpiu (uint8_t       *Upiu,
                       uint8_t        Tag,
                       const uint8_t *Cdb,
                       uint32_t       Bytes);

/* Build the UTP Transfer Request Descriptor for a data-out command UPIU. */
int A71BuildWriteTrd (uint8_t  *Trd,
                      uint64_t  UcdAddress,
                      uint32_t  Bytes);

/* Build the single PRDT entry for a data-out transfer. */
int A71BuildWritePrdt (uint8_t  *Prdt,
                       uint64_t  DataAddress,
                       uint32_t  Bytes);

/* Validate a RESPONSE UPIU; *Status is always written (0xFF on shape error). */
A71W_RESP A71CheckWriteResponse (const uint8_t *Resp,
                                 uint32_t       RespBytes,
                                 uint8_t        Tag,
                                 uint8_t       *Status);

#endif /* A71_UFS_WRITE_H */
