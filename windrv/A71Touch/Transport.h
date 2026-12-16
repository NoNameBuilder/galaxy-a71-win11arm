/*++
  A71 touch transport: bit-banged I2C on the phone's TLMM pins, the Samsung
  sec_ts (Y771) command set, and the 16-byte event parser.

  Why bit-banged: the phone's QUPv3 serial engine SE7 is built GSI-only
  (fifo-off, see docs/touch/TOUCH-PLAN.md), so the FIFO I2C path that
  Windows' QUP drivers use does not exist on this phone. Plain GPIO
  toggling on gpio6 (SDA) and gpio7 (SCL) is the path the same hardware
  family uses elsewhere (Scion y2sios, Exynos 990, sec_ts y79a).

  The register accesses and the microsecond delay are injected so the same
  code runs in the kernel driver and in the host harness.

  SPDX-License-Identifier: BSD-2-Clause-Patent
--*/

#ifndef A71_TOUCH_TRANSPORT_H
#define A71_TOUCH_TRANSPORT_H

#include <stdint.h>

/* TLMM: gpio N has CFG at tile_base + N * 0x1000, IN_OUT at +4. The pins below
   live in two tiles: 6, 7 and 9 in NORTH (0x03900000), 56 in WEST (0x03538000). */
#define A71T_GPIO6            0x03906000u   /* SDA */
#define A71T_GPIO7            0x03907000u   /* SCL */
#define A71T_GPIO9            0x03909000u   /* attention, level low */
#define A71T_GPIO56           0x03538000u   /* AVDD switch */

#define A71T_BB_RELEASE       0x000u        /* plain GPIO, output disabled: line floats high on its pull-up */
#define A71T_BB_LOW           0x200u        /* output enabled, output value 0 */
#define A71T_BB_HALF_US       5u            /* about 90 kHz with the register accesses */
#define A71T_BB_STRETCH_US    2000u         /* longest clock stretching accepted */

#define A71T_ADDRESS          0x48u
#define A71T_EVENT_SIZE       16u
#define A71T_MAX_EVENTS       32u
#define A71T_MAX_CONTACTS     5u            /* the HID report carries five */

/* sec_ts commands */
#define A71T_CMD_SENSE_ON     0x10u
#define A71T_CMD_READ_ONE     0x60u
#define A71T_CMD_READ_ALL     0x61u
#define A71T_CMD_CLEAR_STACK  0x62u

/* event[0] & 3 */
#define A71T_EVENT_COORDINATE 0u
#define A71T_EVENT_STATUS     1u
#define A71T_EVENT_GESTURE    2u
#define A71T_EVENT_EMPTY      3u

/* coordinate actions (event[0] bits 6-7) */
#define A71T_ACTION_NONE      0u
#define A71T_ACTION_PRESS     1u
#define A71T_ACTION_MOVE      2u
#define A71T_ACTION_RELEASE   3u

/* status: boot complete, application mode */
#define A71T_STATUS_BOOT      0x20u

typedef struct {
  uint32_t  Cfg;                        /* CFG register of the pin */
  uint32_t  Release;                    /* value written for a released line */
  uint32_t  Low;                        /* value written for a pulled-low line */
} A71T_PIN;

typedef struct {
  A71T_PIN  Sda;
  A71T_PIN  Scl;
} A71T_BUS;

/* The three accessors take the caller's Context, so a kernel driver can pass
   its device object without a global. */
typedef struct {
  uint32_t  (*MmioRead) (void *Context, uint32_t Address);
  void      (*MmioWrite) (void *Context, uint32_t Address, uint32_t Value);
  void      (*DelayUs) (void *Context, uint32_t Us);
  void      *Context;
} A71T_HW;

typedef enum {
  A71T_OK = 0,
  A71T_NACK,                            /* a byte was not acknowledged */
  A71T_BUS_ERROR,                           /* a line did not read as expected (not ours, or stuck) */
  A71T_STRETCH,                         /* SCL stayed low past the limit */
  A71T_RANGE,                           /* caller asked for more than the buffer */
  A71T_STATE                            /* called out of order */
} A71T_STATUS;

typedef struct {
  uint8_t   Tip;
  uint8_t   Id;
  uint16_t  X;
  uint16_t  Y;
  uint8_t   Pressure;
  uint8_t   Type;
  uint8_t   Action;
} A71T_CONTACT;

typedef struct {
  A71T_CONTACT  Contact[A71T_MAX_CONTACTS];
  uint8_t       Count;                  /* contacts with Tip = 1, capped at A71T_MAX_CONTACTS */
  uint8_t       Left;                   /* events left in the controller after this one */
  uint8_t       Boot;                   /* the boot-complete status event was seen */
  uint8_t       Reset;                  /* a watchdog/ESD status arrived: the caller should re-init */
} A71T_FRAME;

/* Bus level */
void     A71tBusInit (A71T_BUS *Bus);
A71T_STATUS A71tBusIdle (const A71T_HW *Hw, const A71T_BUS *Bus, int *Idle);
A71T_STATUS A71tBusRead (const A71T_HW *Hw, const A71T_BUS *Bus, uint8_t Command, uint8_t *Buffer, uint32_t Length);
A71T_STATUS A71tBusWrite (const A71T_HW *Hw, const A71T_BUS *Bus, uint8_t Command);
int      A71tAttention (const A71T_HW *Hw);

/* Protocol */
A71T_STATUS A71tSenseOn (const A71T_HW *Hw, const A71T_BUS *Bus);
A71T_STATUS A71tClearStack (const A71T_HW *Hw, const A71T_BUS *Bus);
A71T_STATUS A71tReadEvent (const A71T_HW *Hw, const A71T_BUS *Bus, uint8_t *Event);
A71T_STATUS A71tReadEvents (const A71T_HW *Hw, const A71T_BUS *Bus, uint8_t *Events, uint32_t Count);

/* Parser: one 16-byte event into a frame. Returns 1 when the event was a
   coordinate event (the frame then holds that contact), 0 for any other
   event; a status event sets Frame->Boot or Frame->Reset. */
int      A71tParseEvent (const uint8_t *Event, A71T_FRAME *Frame);

#endif /* A71_TOUCH_TRANSPORT_H */
