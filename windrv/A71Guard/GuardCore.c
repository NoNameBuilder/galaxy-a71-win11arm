/* GuardCore.c: see GuardCore.h. Plain C, no library calls, no Windows headers. */
#include "GuardCore.h"

static void
Zero (void *P, uint32_t N)
{
  uint8_t *p = (uint8_t *)P;
  while (N-- != 0) {
    *p++ = 0;
  }
}

static uint32_t
Be32 (const uint8_t *p)
{
  return ((uint32_t)p[0] << 24) | ((uint32_t)p[1] << 16) |
         ((uint32_t)p[2] << 8) | (uint32_t)p[3];
}

static uint64_t
Be64 (const uint8_t *p)
{
  return ((uint64_t)Be32 (p) << 32) | (uint64_t)Be32 (p + 4);
}

void
A71GDefault (
  A71G_REPORT *R)
{
  if (R == 0) {
    return;
  }
  Zero (R, sizeof (*R));
  R->Size    = A71G_REPORT_SIZE;
  R->Magic   = A71G_MAGIC;
  R->Version = A71G_VERSION;
  R->Mode    = A71G_MODE_DENY;
  R->Role    = A71G_ROLE_DISK;
}

int
A71GRequestOk (
  const A71G_REQUEST *Q)
{
  return Q != 0 && Q->Size == A71G_REQUEST_SIZE && Q->Magic == A71G_MAGIC &&
         Q->Version == A71G_VERSION && Q->Role == A71G_ROLE_DISK;
}

int
A71GSelectorOk (
  const A71G_REQUEST *Q)
{
  return A71GRequestOk (Q) && Q->BusType != 0 &&
         Q->PathId <= 0xFF && Q->TargetId <= 0xFF && Q->Lun <= 0xFF;
}

int
A71GConfigure (
  A71G_REPORT         *R,
  const A71G_REQUEST *Q)
{
  if (R == 0 || !A71GRequestOk (Q)) {
    return 0;
  }
  if (Q->BlockSize != A71G_BLOCK || Q->Blocks == 0 || Q->Blocks > A71G_DISK_BLOCKS) {
    return 0;
  }
  if (Q->BusType == 0 || Q->PathId > 0xFF || Q->TargetId > 0xFF || Q->Lun > 0xFF) {
    return 0;
  }

  R->Size      = A71G_REPORT_SIZE;
  R->Magic     = A71G_MAGIC;
  R->Version   = A71G_VERSION;
  R->Mode      = A71G_MODE_DENY;
  R->Role      = A71G_ROLE_DISK;
  R->BusType   = Q->BusType;
  R->PathId    = Q->PathId;
  R->TargetId  = Q->TargetId;
  R->Lun       = Q->Lun;
  R->BlockSize = Q->BlockSize;
  R->Blocks    = Q->Blocks;
  R->First     = 0;
  R->Last      = 0;
  return 1;
}

int
A71GArmWindow (
  A71G_REPORT         *R,
  const A71G_REQUEST *Q)
{
  if (R == 0 || !A71GRequestOk (Q)) {
    return 0;
  }
  if (R->Magic != A71G_MAGIC || R->Version != A71G_VERSION || R->Role != A71G_ROLE_DISK) {
    return 0;
  }
  if (R->BusType != A71G_BUS_UFS || R->PathId != 0 || R->TargetId != 0 || R->Lun != 0 ||
      R->BlockSize != A71G_BLOCK || R->Blocks != A71G_DISK_BLOCKS) {
    return 0;
  }
  if (Q->BusType != R->BusType || Q->PathId != R->PathId || Q->TargetId != R->TargetId ||
      Q->Lun != R->Lun || Q->BlockSize != R->BlockSize || Q->Blocks != R->Blocks) {
    return 0;
  }
  if (Q->First != A71G_WINDOW_FIRST || Q->Last != A71G_WINDOW_LAST) {
    return 0;
  }

  R->First = Q->First;
  R->Last  = Q->Last;
  R->Mode  = A71G_MODE_WINDOW;
  return 1;
}

void
A71GDeny (
  A71G_REPORT *R)
{
  if (R == 0) {
    return;
  }
  R->Mode  = A71G_MODE_DENY;
  R->First = 0;
  R->Last  = 0;
}

int
A71GRangeAllowed (
  const A71G_REPORT *R,
  uint64_t           Lba,
  uint64_t           Count)
{
  struct {
    uint64_t First;
    uint64_t Last;
  } Ranges[4];
  uint32_t i;

  if (R == 0 || R->Mode != A71G_MODE_WINDOW) {
    return 0;
  }
  if (R->BusType != A71G_BUS_UFS || R->PathId != 0 || R->TargetId != 0 || R->Lun != 0 ||
      R->BlockSize != A71G_BLOCK || R->Blocks != A71G_DISK_BLOCKS) {
    return 0;
  }
  if (Count == 0 || Lba >= A71G_DISK_BLOCKS || Count > A71G_DISK_BLOCKS - Lba) {
    return 0;
  }

  Ranges[0].First = A71G_HEAD_FIRST;
  Ranges[0].Last  = A71G_HEAD_LAST;
  Ranges[1].First = R->First;
  Ranges[1].Last  = R->Last;
  Ranges[2].First = A71G_TAIL_ENTRIES;
  Ranges[2].Last  = A71G_TAIL_ENTRIES_END;
  Ranges[3].First = A71G_TAIL_HEADER;
  Ranges[3].Last  = A71G_TAIL_HEADER;

  for (i = 0; i < 4; i++) {
    if (Lba >= Ranges[i].First && Lba <= Ranges[i].Last &&
        Count <= Ranges[i].Last - Lba + 1) {
      return 1;
    }
  }
  return 0;
}

int
A71GCheckCdb (
  const A71G_REPORT *R,
  const uint8_t     *Cdb,
  uint32_t           CdbLength,
  int                DataOut)
{
  uint8_t            Opcode;
  uint64_t           Lba;
  uint64_t           Count;
  int                IsWrite = 0;

  if (Cdb == 0 || CdbLength < 6) {
    return A71G_DENY_SHAPE;
  }
  Opcode = Cdb[0];

  switch (Opcode) {
    /* Commands that change device state or storage and are never allowed. */
    case 0x04:                           /* FORMAT UNIT */
    case 0x15:                           /* MODE SELECT(6) */
    case 0x3B:                           /* WRITE BUFFER */
    case 0x7F:                           /* VARIABLE LENGTH / OPERATION(32) */
    case 0x33:                           /* SET LIMITS */
    case 0x3F:                           /* WRITE LONG */
    case 0x42:                           /* UNMAP */
    case 0x48:                           /* SANITIZE */
    case 0x55:                           /* MODE SELECT(10) */
    case 0x89:                           /* COMPARE AND WRITE */
    case 0xB5:                           /* SECURITY PROTOCOL OUT */
    case 0x85:                           /* ATA PASS-THROUGH(16) */
    case 0xA1:                           /* ATA PASS-THROUGH(12) */
      return A71G_DENY_CDB;

    /* Write commands that name an LBA range in the CDB. */
    case 0x0A:                           /* WRITE(6) */
    case 0x0E:                           /* WRITE AND VERIFY(6) */
      Lba   = ((uint64_t)(Cdb[1] & 0x1Fu) << 16) | ((uint64_t)Cdb[2] << 8) | Cdb[3];
      Count = Cdb[4];
      IsWrite = 1;
      break;

    case 0x2A:                           /* WRITE(10) */
    case 0x2E:                           /* WRITE AND VERIFY(10) */
      if (CdbLength < 10) {
        return A71G_DENY_SHAPE;
      }
      Lba   = Be32 (Cdb + 2);
      Count = ((uint64_t)Cdb[7] << 8) | Cdb[8];
      IsWrite = 1;
      break;

    case 0x41:                           /* WRITE SAME(10) */
      if (CdbLength < 10) {
        return A71G_DENY_SHAPE;
      }
      Lba   = Be32 (Cdb + 2);
      Count = ((uint64_t)Cdb[7] << 8) | Cdb[8];
      IsWrite = 1;
      break;

    case 0xAA:                           /* WRITE(12) */
    case 0xAE:                           /* WRITE AND VERIFY(12) */
      if (CdbLength < 12) {
        return A71G_DENY_SHAPE;
      }
      Lba   = Be32 (Cdb + 2);
      Count = Be32 (Cdb + 6);
      IsWrite = 1;
      break;

    case 0x8A:                           /* WRITE(16) */
    case 0x8E:                           /* WRITE AND VERIFY(16) */
      if (CdbLength < 16) {
        return A71G_DENY_SHAPE;
      }
      Lba   = Be64 (Cdb + 2);
      Count = Be32 (Cdb + 10);
      IsWrite = 1;
      break;

    case 0x93:                           /* WRITE SAME(16) */
      if (CdbLength < 16) {
        return A71G_DENY_SHAPE;
      }
      Lba   = Be64 (Cdb + 2);
      Count = Be32 (Cdb + 10);
      IsWrite = 1;
      break;

    default:
      if (DataOut) {
        return A71G_DENY_DATAOUT;
      }
      return A71G_OK;
  }

  if (!IsWrite) {
    return A71G_DENY_CDB;
  }
  if (R == 0 || R->Mode != A71G_MODE_WINDOW) {
    return A71G_DENY_MODE;
  }
  if (Count == 0) {
    return A71G_DENY_SHAPE;
  }
  if (!A71GRangeAllowed (R, Lba, Count)) {
    return A71G_DENY_RANGE;
  }
  return A71G_OK;
}
