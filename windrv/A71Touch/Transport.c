/*++
  A71 touch transport: bit-banged I2C and the sec_ts command set.
  See Transport.h for why the bus is bit-banged.

  SPDX-License-Identifier: BSD-2-Clause-Patent
--*/

#include "Transport.h"

static int
Line (
  const A71T_HW  *Hw,
  const A71T_PIN *Pin)
{
  return (Hw->MmioRead (Hw->Context, Pin->Cfg + 4u) & 1u) != 0;
}

static void
Set (
  const A71T_HW  *Hw,
  const A71T_PIN *Pin,
  int             High)
{
  Hw->MmioWrite (Hw->Context, Pin->Cfg, High ? Pin->Release : Pin->Low);
}

static A71T_STATUS
SclLow (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus)
{
  Set (Hw, &Bus->Scl, 0);
  Hw->DelayUs (Hw->Context, 1);
  return A71T_OK;
}

static A71T_STATUS
SclHigh (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus)
{
  uint32_t Us;

  Set (Hw, &Bus->Scl, 1);
  for (Us = 0; Us < A71T_BB_STRETCH_US; Us++) {
    if (Line (Hw, &Bus->Scl)) {
      Hw->DelayUs (Hw->Context, A71T_BB_HALF_US);
      return A71T_OK;
    }

    Hw->DelayUs (Hw->Context, 1);
  }

  return A71T_STRETCH;
}

static A71T_STATUS
WriteBit (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  int             Bit)
{
  A71T_STATUS Status;

  Set (Hw, &Bus->Sda, Bit);
  Hw->DelayUs (Hw->Context, A71T_BB_HALF_US);
  Status = SclHigh (Hw, Bus);
  if (Status != A71T_OK) {
    return Status;
  }

  if (Bit && !Line (Hw, &Bus->Sda)) {
    return A71T_BUS_ERROR;
  }

  return SclLow (Hw, Bus);
}

static A71T_STATUS
ReadBit (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  int            *Bit)
{
  A71T_STATUS Status;

  Set (Hw, &Bus->Sda, 1);
  Hw->DelayUs (Hw->Context, A71T_BB_HALF_US);
  Status = SclHigh (Hw, Bus);
  if (Status != A71T_OK) {
    return Status;
  }

  *Bit = Line (Hw, &Bus->Sda);
  return SclLow (Hw, Bus);
}

static A71T_STATUS
Start (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus)
{
  Set (Hw, &Bus->Sda, 1);
  Hw->DelayUs (Hw->Context, A71T_BB_HALF_US);
  if (SclHigh (Hw, Bus) != A71T_OK) {
    return A71T_BUS_ERROR;
  }

  if (!Line (Hw, &Bus->Sda)) {
    return A71T_BUS_ERROR;
  }

  Set (Hw, &Bus->Sda, 0);
  Hw->DelayUs (Hw->Context, A71T_BB_HALF_US);
  return SclLow (Hw, Bus);
}

static A71T_STATUS
Stop (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus)
{
  A71T_STATUS Status = A71T_OK;

  Set (Hw, &Bus->Sda, 0);
  Hw->DelayUs (Hw->Context, A71T_BB_HALF_US);
  if (SclHigh (Hw, Bus) != A71T_OK) {
    Status = A71T_BUS_ERROR;
  }

  Set (Hw, &Bus->Sda, 1);
  Set (Hw, &Bus->Scl, 1);
  Hw->DelayUs (Hw->Context, A71T_BB_HALF_US);
  if (!Line (Hw, &Bus->Sda) || !Line (Hw, &Bus->Scl)) {
    Status = A71T_BUS_ERROR;
  }

  return Status;
}

static A71T_STATUS
WriteByte (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  uint8_t         Byte,
  int            *Ack)
{
  A71T_STATUS Status;
  int         Bit;

  for (Bit = 7; Bit >= 0; Bit--) {
    Status = WriteBit (Hw, Bus, (Byte >> Bit) & 1u);
    if (Status != A71T_OK) {
      return Status;
    }
  }

  Status = ReadBit (Hw, Bus, Ack);
  if (Status != A71T_OK) {
    return Status;
  }

  /* the controller pulls SDA low for an acknowledge */
  *Ack = !*Ack;
  return A71T_OK;
}

static A71T_STATUS
ReadByte (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  uint8_t        *Byte,
  int             Last)
{
  A71T_STATUS Status;
  int         Bit;
  uint8_t     Value = 0;

  for (Bit = 0; Bit < 8; Bit++) {
    int Sample;

    Status = ReadBit (Hw, Bus, &Sample);
    if (Status != A71T_OK) {
      return Status;
    }

    Value = (uint8_t)((Value << 1) | (Sample ? 1u : 0u));
  }

  *Byte = Value;
  /* acknowledge every byte but the last: SDA low during the ninth clock */
  return WriteBit (Hw, Bus, Last ? 1 : 0);
}

void
A71tBusInit (
  A71T_BUS *Bus)
{
  Bus->Sda.Cfg     = A71T_GPIO6;
  Bus->Sda.Release = A71T_BB_RELEASE;
  Bus->Sda.Low     = A71T_BB_LOW;
  Bus->Scl.Cfg     = A71T_GPIO7;
  Bus->Scl.Release = A71T_BB_RELEASE;
  Bus->Scl.Low     = A71T_BB_LOW;
}

A71T_STATUS
A71tBusIdle (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  int            *Idle)
{
  Set (Hw, &Bus->Sda, 1);
  Set (Hw, &Bus->Scl, 1);
  Hw->DelayUs (Hw->Context, A71T_BB_HALF_US);
  *Idle = Line (Hw, &Bus->Sda) && Line (Hw, &Bus->Scl);
  return A71T_OK;
}

A71T_STATUS
A71tBusRead (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  uint8_t         Command,
  uint8_t        *Buffer,
  uint32_t        Length)
{
  A71T_STATUS Status;
  int         Ack;
  uint32_t    Index;

  if (Length == 0 || Length > 256) {
    return A71T_RANGE;
  }

  Status = Start (Hw, Bus);
  if (Status != A71T_OK) {
    return Status;
  }

  Status = WriteByte (Hw, Bus, (uint8_t)(A71T_ADDRESS << 1), &Ack);
  if (Status != A71T_OK) {
    return Status;
  }

  if (!Ack) {
    Stop (Hw, Bus);
    return A71T_NACK;
  }

  Status = WriteByte (Hw, Bus, Command, &Ack);
  if (Status != A71T_OK) {
    return Status;
  }

  if (!Ack) {
    Stop (Hw, Bus);
    return A71T_NACK;
  }

  Status = Start (Hw, Bus);
  if (Status != A71T_OK) {
    return Status;
  }

  Status = WriteByte (Hw, Bus, (uint8_t)((A71T_ADDRESS << 1) | 1u), &Ack);
  if (Status != A71T_OK) {
    return Status;
  }

  if (!Ack) {
    Stop (Hw, Bus);
    return A71T_NACK;
  }

  for (Index = 0; Index < Length; Index++) {
    Status = ReadByte (Hw, Bus, &Buffer[Index], Index + 1 == Length);
    if (Status != A71T_OK) {
      return Status;
    }
  }

  return Stop (Hw, Bus);
}

A71T_STATUS
A71tBusWrite (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  uint8_t         Command)
{
  A71T_STATUS Status;
  int         Ack;

  Status = Start (Hw, Bus);
  if (Status != A71T_OK) {
    return Status;
  }

  Status = WriteByte (Hw, Bus, (uint8_t)(A71T_ADDRESS << 1), &Ack);
  if (Status != A71T_OK) {
    return Status;
  }

  if (!Ack) {
    Stop (Hw, Bus);
    return A71T_NACK;
  }

  Status = WriteByte (Hw, Bus, Command, &Ack);
  if (Status != A71T_OK) {
    return Status;
  }

  Status = Stop (Hw, Bus);
  if (Status != A71T_OK) {
    return Status;
  }

  return Ack ? A71T_OK : A71T_NACK;
}

int
A71tAttention (
  const A71T_HW *Hw)
{
  return (Hw->MmioRead (Hw->Context, A71T_GPIO9 + 4u) & 1u) == 0;
}

A71T_STATUS
A71tSenseOn (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus)
{
  return A71tBusWrite (Hw, Bus, A71T_CMD_SENSE_ON);
}

A71T_STATUS
A71tClearStack (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus)
{
  return A71tBusWrite (Hw, Bus, A71T_CMD_CLEAR_STACK);
}

A71T_STATUS
A71tReadEvent (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  uint8_t        *Event)
{
  return A71tBusRead (Hw, Bus, A71T_CMD_READ_ONE, Event, A71T_EVENT_SIZE);
}

A71T_STATUS
A71tReadEvents (
  const A71T_HW  *Hw,
  const A71T_BUS *Bus,
  uint8_t        *Events,
  uint32_t        Count)
{
  if (Count == 0 || Count > A71T_MAX_EVENTS) {
    return A71T_RANGE;
  }

  return A71tBusRead (Hw, Bus, A71T_CMD_READ_ALL, Events, Count * A71T_EVENT_SIZE);
}

int
A71tParseEvent (
  const uint8_t *Event,
  A71T_FRAME    *Frame)
{
  uint8_t   Id = (uint8_t)(Event[0] & 0x3u);
  uint8_t   Left = (uint8_t)(Event[7] & 0x1Fu);
  A71T_CONTACT *Contact;

  Frame->Left = Left;

  if (Id == A71T_EVENT_STATUS) {
    /* stype 2 (info) or 7 (vendor info), status id 0, data 0x20: boot complete */
    uint8_t Stype = (uint8_t)((Event[0] >> 2) & 0xFu);

    if ((Stype == 2u || Stype == 7u) && Event[1] == 0x00u && Event[2] == A71T_STATUS_BOOT) {
      Frame->Boot = 1;
    }

    /* error status events carry stype 0 or 4 with a non-zero id in the same byte; a
       watchdog reset also arrives as a status event with data 0x00, which the caller
       treats as a re-init request when sensing stops answering */
    if (Event[1] != 0x00u && (Stype == 0u || Stype == 4u)) {
      Frame->Reset = 1;
    }

    return 0;
  }

  if (Id != A71T_EVENT_COORDINATE) {
    return 0;
  }

  /* struct sec_ts_event_coordinate, 16 bytes, little-endian bit fields */
  {
    uint8_t  Tid    = (uint8_t)((Event[0] >> 2) & 0xFu);
    uint8_t  Action = (uint8_t)((Event[0] >> 6) & 0x3u);
    uint16_t X      = (uint16_t)(((uint16_t)Event[1] << 4) | (Event[3] >> 4));
    uint16_t Y      = (uint16_t)(((uint16_t)Event[2] << 4) | (Event[3] & 0xFu));
    uint8_t  Z      = (uint8_t)(Event[6] & 0x3Fu);
    uint8_t  Type   = (uint8_t)(((Event[6] >> 6) << 2) | ((Event[7] >> 6) & 0x3u));

    if (Tid == 0u || Tid > A71T_MAX_CONTACTS) {
      return 0;
    }

    Contact = &Frame->Contact[Tid - 1u];
    Contact->Id       = (uint8_t)(Tid - 1u);
    Contact->Action   = Action;
    Contact->X        = X;
    Contact->Y        = Y;
    Contact->Pressure = Z;
    Contact->Type     = Type;
    Contact->Tip      = (Action == A71T_ACTION_PRESS || Action == A71T_ACTION_MOVE) ? 1u : 0u;
    return 1;
  }
}
