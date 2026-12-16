/*++
  A71 touch report: contact tracking and the 31-byte HID input report.

  No Windows types and no bus access, so the host harness compiles the same
  file the driver uses (scripts/a71-harness/h21_report.py).

  Layout, matching the descriptor in A71Touch.c. A HID miniport supplies the
  report id itself, so byte 0 is 0x54 and the length is 32:

      byte 0        report id 0x54
      byte 1        contact count
      then, five times:
      byte +0       flags: bit0 tip switch, bit1 in range, bit2 confidence
      byte +1       contact identifier
      bytes +2..3   X, little-endian, 0..1079
      bytes +4..5   Y, little-endian, 0..2399

  SPDX-License-Identifier: BSD-2-Clause-Patent
--*/

#ifndef A71_TOUCH_REPORT_H
#define A71_TOUCH_REPORT_H

#include <stdint.h>
#include "Transport.h"

#define A71T_REPORT_ID        0x54u
#define A71T_REPORT_SIZE      32u
#define A71T_MAX_X            1079u
#define A71T_MAX_Y            2399u

typedef struct {
  uint8_t   Tip;
  uint8_t   InRange;
  uint8_t   Seen;                       /* the slot has been used at least once */
  uint16_t  X;
  uint16_t  Y;
} A71T_SLOT;

typedef struct {
  A71T_SLOT Slot[A71T_MAX_CONTACTS];
} A71T_REPORT_STATE;

void     A71tReportReset (A71T_REPORT_STATE *State);
/* Apply one parsed event frame. Returns the number of contacts now down. */
uint32_t A71tReportApply (A71T_REPORT_STATE *State, const A71T_FRAME *Frame);
/* Contacts with Tip = 1. */
uint32_t A71tReportCount (const A71T_REPORT_STATE *State);
/* Pack the report into Buffer. Returns bytes written, 0 if Buffer is too small. */
uint32_t A71tReportPack (const A71T_REPORT_STATE *State, uint8_t *Buffer, uint32_t Size);

#endif /* A71_TOUCH_REPORT_H */
