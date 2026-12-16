/*++
  A71 UFS write path: see UfsWrite.h.

  SPDX-License-Identifier: BSD-2-Clause-Patent
--*/

#include "UfsWrite.h"

static void
A71WPut16 (
  uint8_t  *Out,
  uint16_t  Value)
{
  Out[0] = (uint8_t)Value;
  Out[1] = (uint8_t)(Value >> 8);
}

static void
A71WPut32 (
  uint8_t  *Out,
  uint32_t  Value)
{
  Out[0] = (uint8_t)Value;
  Out[1] = (uint8_t)(Value >> 8);
  Out[2] = (uint8_t)(Value >> 16);
  Out[3] = (uint8_t)(Value >> 24);
}

static uint32_t
A71WGet32Be (
  const uint8_t  *In)
{
  return ((uint32_t)In[0] << 24) | ((uint32_t)In[1] << 16) |
         ((uint32_t)In[2] << 8) | (uint32_t)In[3];
}

int
A71Write10 (
  uint8_t  *Cdb,
  uint32_t  Lba,
  uint32_t  Count)
{
  uint32_t Index;

  if (Cdb == 0 || Count == 0 || Count > A71_WRITE_MAX_CDB) {
    return 0;
  }

  for (Index = 0; Index < 16; Index++) {
    Cdb[Index] = 0;
  }

  Cdb[0] = A71_CDB_WRITE10;

  /* bytes 1: flags (0), 2..5: LBA big endian, 6: group (0),
     bytes 7..8: transfer length big endian, 9: control (0) */
  Cdb[2] = (uint8_t)(Lba >> 24);
  Cdb[3] = (uint8_t)(Lba >> 16);
  Cdb[4] = (uint8_t)(Lba >> 8);
  Cdb[5] = (uint8_t)Lba;
  Cdb[7] = (uint8_t)(Count >> 8);
  Cdb[8] = (uint8_t)Count;

  return 1;
}

int
A71WriteRange (
  uint32_t  Lba,
  uint32_t  Count,
  uint32_t *First,
  uint32_t *Last)
{
  static const uint32_t Ranges[4][2] = {
    { A71_WRITE_META_FIRST,           A71_WRITE_META_LAST           },
    { A71_WRITE_WINDOW_FIRST,         A71_WRITE_WINDOW_LAST         },
    { A71_WRITE_BACKUP_ENTRIES_FIRST, A71_WRITE_BACKUP_ENTRIES_LAST },
    { A71_WRITE_BACKUP_HEADER,        A71_WRITE_BACKUP_HEADER       },
  };
  uint32_t  Index;
  uint32_t  End;

  if (Count == 0 || Count - 1u > 0xFFFFFFFFu - Lba) {
    return 0;
  }

  End = Lba + Count - 1u;
  for (Index = 0; Index < 4u; Index++) {
    if (Lba >= Ranges[Index][0] && End <= Ranges[Index][1]) {
      if (First != 0) {
        *First = Ranges[Index][0];
      }

      if (Last != 0) {
        *Last = Ranges[Index][1];
      }

      return 1;
    }
  }

  return 0;
}

A71W_STATUS
A71WriteGate (
  int       WriteEnabled,
  uint32_t  Lba,
  uint32_t  Count,
  uint32_t  Bytes,
  uint32_t  First,
  uint32_t  Last,
  uint64_t *Budget)
{
  uint64_t Blocks;
  uint64_t Need;
  uint32_t RangeFirst;
  uint32_t RangeLast;

  if (!WriteEnabled) {
    return A71W_DISABLED;
  }

  if (Count == 0 || Count > A71_WRITE_MAX_CDB || Lba > 0xFFFFFFFFu - Count) {
    return A71W_CDB;
  }

  if (Bytes == 0 || (Bytes % A71_WRITE_BLOCKS) != 0 || Bytes / A71_WRITE_BLOCKS != Count) {
    return A71W_SIZE;
  }

  /* Re-derive the canonical allow-list range here; never trust caller bounds. */
  if (!A71WriteRange (Lba, Count, &RangeFirst, &RangeLast) ||
      First != RangeFirst || Last != RangeLast) {
    return A71W_RANGE;
  }

  /* First .. Last is inclusive; both ends are inside one allow-list range. */
  if (Last < First || Lba < First || Lba > Last || Count > Last - Lba + 1) {
    return A71W_RANGE;
  }

  Blocks = Count;
  Need   = Blocks;

  if (Budget == 0) {
    return A71W_BUDGET;
  }

  if (*Budget < Need) {
    return A71W_BUDGET;
  }

  *Budget -= Need;
  return A71W_OK;
}

int
A71BuildWriteUpiu (
  uint8_t        *Upiu,
  uint8_t         Tag,
  const uint8_t  *Cdb,
  uint32_t        Bytes)
{
  uint32_t Count;
  uint32_t Index;

  if (Upiu == 0 || Cdb == 0 || Tag > 0x1F || Cdb[0] != A71_CDB_WRITE10 ||
      Cdb[1] != 0 || Cdb[6] != 0 || Cdb[9] != 0) {
    return 0;
  }

  for (Index = 10; Index < 16; Index++) {
    if (Cdb[Index] != 0) {
      return 0;
    }
  }

  Count = ((uint32_t)Cdb[7] << 8) | Cdb[8];
  if (Count == 0 || Bytes == 0 || (Bytes % A71_WRITE_BLOCKS) != 0 ||
      Bytes / A71_WRITE_BLOCKS != Count) {
    return 0;
  }

  for (Index = 0; Index < A71_WRITE_UPIU_BYTES; Index++) {
    Upiu[Index] = 0;
  }

  Upiu[0]  = 0x01;                    /* COMMAND UPIU */
  Upiu[1]  = 0x21;                    /* ordered | data-out (BIT0 | BIT5) */
  Upiu[2]  = 0x00;                    /* LUN 0 */
  Upiu[3]  = Tag;
  Upiu[4]  = 0x00;                    /* CmdSet 0, Iid 0 */
  Upiu[10] = 0x00;                    /* DataSegLen = 0, big endian */
  Upiu[11] = 0x00;
  Upiu[12] = (uint8_t)(Bytes >> 24);  /* ExpDataTranLen, big endian */
  Upiu[13] = (uint8_t)(Bytes >> 16);
  Upiu[14] = (uint8_t)(Bytes >> 8);
  Upiu[15] = (uint8_t)Bytes;

  for (Index = 0; Index < 16; Index++) {
    Upiu[16 + Index] = Cdb[Index];
  }

  return 1;
}

int
A71BuildWriteTrd (
  uint8_t  *Trd,
  uint64_t  UcdAddress,
  uint32_t  Bytes)
{
  uint32_t Index;

  if (Trd == 0 || UcdAddress == 0 || (UcdAddress & 0x7Fu) != 0 ||
      UcdAddress >= (1ULL << 57) || Bytes == 0 || Bytes > A71_WRITE_PRD_MAX) {
    return 0;
  }

  for (Index = 0; Index < A71_WRITE_TRD_BYTES; Index++) {
    Trd[Index] = 0;
  }

  /* DW0: Ct = 1 (UFS_STORAGE_COMMAND_TYPE), Dd = 1 (UfsDataOut), Int = 0 */
  A71WPut32 (Trd + 0, 0x12000000u);
  /* DW1: reserved */
  /* DW2: Ocs = 0x0F (UFS_HC_TRD_OCS_INIT_VALUE) */
  A71WPut32 (Trd + 8, 0x0000000Fu);
  /* DW4: UcdBa = UcdAddress >> 7 in bits 7..31; DW5: UcdBaU */
  A71WPut32 (Trd + 16, (uint32_t)(UcdAddress & 0xFFFFFF80u));
  A71WPut32 (Trd + 20, (uint32_t)(UcdAddress >> 32));
  /* DW6: RuL = ROUNDUP8(52) / 4 = 14, RuO = 0x200 / 4 = 128 */
  A71WPut16 (Trd + 24, 14);
  A71WPut16 (Trd + 26, 128);
  /* DW7: PrdtL = 1, PrdtO = 0x400 / 4 = 256 */
  A71WPut16 (Trd + 28, 1);
  A71WPut16 (Trd + 30, 256);

  return 1;
}

int
A71BuildWritePrdt (
  uint8_t  *Prdt,
  uint64_t  DataAddress,
  uint32_t  Bytes)
{
  if (Prdt == 0 || DataAddress == 0 || (DataAddress & 3u) != 0 ||
      DataAddress >= (1ULL << 62) || Bytes == 0 || Bytes > A71_WRITE_PRD_MAX) {
    return 0;
  }

  A71WPut32 (Prdt + 0, (uint32_t)(DataAddress & 0xFFFFFFFCu));
  A71WPut32 (Prdt + 4, (uint32_t)(DataAddress >> 32));
  A71WPut32 (Prdt + 8, 0);
  A71WPut32 (Prdt + 12, Bytes - 1);

  return 1;
}

A71W_RESP
A71CheckWriteResponse (
  const uint8_t  *Resp,
  uint32_t        RespBytes,
  uint8_t         Tag,
  uint8_t        *Status)
{
  if (Status == 0) {
    return A71WR_SHAPE;
  }

  *Status = 0xFF;
  if (Resp == 0 || RespBytes < A71_WRITE_RESP_BYTES || (Resp[0] & 0x3Fu) != 0x21 ||
      Resp[2] != 0 || Resp[3] != Tag || Resp[6] != 0) {
    return A71WR_SHAPE;
  }

  *Status = Resp[7];
  if (*Status != 0) {
    return A71WR_STATUS;
  }

  if (A71WGet32Be (Resp + 12) != 0) {
    return A71WR_RESIDUAL;
  }

  return A71WR_OK;
}
