/*++
  A71 touch report state machine. See Report.h.

  SPDX-License-Identifier: BSD-2-Clause-Patent
--*/

#include "Report.h"

void
A71tReportReset (
  A71T_REPORT_STATE *State)
{
  uint32_t Index;

  for (Index = 0; Index < A71T_MAX_CONTACTS; Index++) {
    State->Slot[Index].Tip     = 0;
    State->Slot[Index].InRange = 0;
    State->Slot[Index].Seen    = 0;
    State->Slot[Index].X       = 0;
    State->Slot[Index].Y       = 0;
  }
}

uint32_t
A71tReportApply (
  A71T_REPORT_STATE *State,
  const A71T_FRAME  *Frame)
{
  uint32_t Index;

  for (Index = 0; Index < A71T_MAX_CONTACTS; Index++) {
    const A71T_CONTACT *Contact = &Frame->Contact[Index];
    A71T_SLOT          *Slot;

    if (Contact->Id != Index) {
      continue;
    }

    if (!Contact->Tip && Contact->Action != A71T_ACTION_RELEASE) {
      /* a move for a slot that is not down, or an unparsed slot: ignore */
      continue;
    }

    if (Contact->X > A71T_MAX_X || Contact->Y > A71T_MAX_Y) {
      /* outside the panel: a stray report must not move the cursor */
      continue;
    }

    Slot = &State->Slot[Index];
    Slot->Seen    = 1;
    Slot->X       = Contact->X;
    Slot->Y       = Contact->Y;
    Slot->Tip     = Contact->Tip ? 1u : 0u;
    Slot->InRange = Contact->Tip ? 1u : 0u;
  }

  return A71tReportCount (State);
}

uint32_t
A71tReportCount (
  const A71T_REPORT_STATE *State)
{
  uint32_t Index;
  uint32_t Count = 0;

  for (Index = 0; Index < A71T_MAX_CONTACTS; Index++) {
    if (State->Slot[Index].Tip) {
      Count++;
    }
  }

  return Count;
}

uint32_t
A71tReportPack (
  const A71T_REPORT_STATE *State,
  uint8_t                 *Buffer,
  uint32_t                 Size)
{
  uint32_t Index;
  uint8_t *Out = Buffer;

  if (Size < A71T_REPORT_SIZE) {
    return 0;
  }

  *Out++ = A71T_REPORT_ID;
  *Out++ = (uint8_t)A71tReportCount (State);

  for (Index = 0; Index < A71T_MAX_CONTACTS; Index++) {
    const A71T_SLOT *Slot = &State->Slot[Index];
    uint8_t          Flags = 0;

    if (Slot->Tip) {
      Flags |= 0x01u;                   /* tip switch */
    }

    if (Slot->InRange) {
      Flags |= 0x02u;                   /* in range */
    }

    if (Slot->Seen) {
      Flags |= 0x04u;                   /* confidence: a real coordinate */
    }

    *Out++ = Flags;
    *Out++ = (uint8_t)Index;
    *Out++ = (uint8_t)(Slot->X & 0xFFu);
    *Out++ = (uint8_t)(Slot->X >> 8);
    *Out++ = (uint8_t)(Slot->Y & 0xFFu);
    *Out++ = (uint8_t)(Slot->Y >> 8);
  }

  return (uint32_t)(Out - Buffer);
}
