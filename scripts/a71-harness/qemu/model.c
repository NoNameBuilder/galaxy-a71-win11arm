#include "model.h"

#include <string.h>

static const uintptr_t PinBase[4] = { M_GPIO6, M_GPIO7, M_GPIO9, M_GPIO56 };

static int
PinIndex (
  uintptr_t Address)
{
  uint32_t Index;

  for (Index = 0; Index < 4; Index++) {
    if (Address == PinBase[Index] || Address == PinBase[Index] + 4) {
      return (int)Index;
    }
  }
  return -1;
}

static M_Pin *
Pin (
  M_Model *M,
  int      Index)
{
  switch (Index) {
  case 0: return &M->sda;
  case 1: return &M->scl;
  case 2: return &M->attention;
  default: return &M->avdd;
  }
}

static int
OutLow (
  uint32_t Cfg)
{
  return (Cfg & 0x200u) != 0 && (Cfg & 2u) == 0;
}

static int
SlaveBit (
  M_Model *M)
{
  if (M->tx_pos >= M->tx_len) {
    return 1;
  }
  return (M->tx[M->tx_pos] >> (7 - M->bit)) & 1;
}

static void
SlaveStart (
  M_Model *M)
{
  M->addressed = 0;
  M->read_dir = 0;
  M->rx_len = 0;
  M->bit = 0;
  M->byte = 0;
  M->pull_low = 0;
  M->starts++;
}

static void
SlaveStop (
  M_Model *M)
{
  M->addressed = 0;
  M->read_dir = 0;
  M->bit = 0;
  M->pull_low = 0;
  M->stops++;
}

static uint32_t
SlaveEventsFor (
  M_Model *M,
  uint8_t  Command)
{
  uint32_t Count = 0;

  if (Command == 0x60u && M->event_count != 0) {
    Count = 1;
  } else if (Command == 0x61u) {
    Count = M->event_count > M_MAX_EVENTS ? M_MAX_EVENTS : M->event_count;
  }

  if (Count == 0) {
    return 0;
  }

  memcpy(M->tx, M->events, Count * M_EVENT_SIZE);
  M->tx_len = Count * M_EVENT_SIZE;
  M->tx_pos = 0;

  if (Count < M->event_count) {
    memmove(M->events, M->events[Count], (M->event_count - Count) * M_EVENT_SIZE);
  }
  M->event_count -= Count;
  M->attention_low = M->event_count != 0;
  return M->tx_len;
}

static void
SlaveHandleByte (
  M_Model *M)
{
  uint8_t Byte = (uint8_t)M->byte;

  if (!M->addressed) {
    uint8_t Address = (uint8_t)(Byte >> 1);

    if (Address != M->address) {
      M->nacks++;
      M->pull_low = 0;
      return;
    }

    M->addressed = 1;
    M->read_dir = (Byte & 1u) != 0;
    M->pull_low = 1;

    if (M->read_dir) {
      M->tx_len = SlaveEventsFor(M, M->commands[M->command_count ? M->command_count - 1 : 0]);
      M->tx_pos = 0;
      M->first_data = 1;
    }
    M->bytes_in++;
    return;
  }

  if (!M->read_dir) {
    if (M->rx_len < sizeof(M->rx)) {
      M->rx[M->rx_len++] = Byte;
    }
    if (M->command_count < sizeof(M->commands)) {
      M->commands[M->command_count++] = Byte;
    }
    M->pull_low = 1;
    M->bytes_in++;
  } else {
    M->pull_low = 0;
    M->bytes_out++;
  }
}

static void
SlaveStep (
  M_Model *M,
  int      PrevScl,
  int      PrevSda,
  int      Scl,
  int      Sda)
{
  if (PrevScl && Scl) {
    if (PrevSda && !Sda) {
      SlaveStart(M);
      return;
    }
    if (!PrevSda && Sda) {
      SlaveStop(M);
      return;
    }
  }

  if (!PrevScl && Scl) {
    if (M->bit < 8) {
      M->byte = (M->byte << 1) | (Sda ? 1 : 0);
      M->bit++;
    }
    return;
  }

  if (PrevScl && !Scl) {
    if (M->bit == 8) {
      SlaveHandleByte(M);
      M->byte = 0;
      M->bit = 9;
    } else if (M->bit == 9) {
      M->bit = 0;
      if (M->read_dir) {
        if (M->first_data) {
          M->first_data = 0;
        } else {
          M->tx_pos++;
        }
        M->pull_low = SlaveBit(M) == 0;
      } else {
        M->pull_low = 0;
      }
    } else if (M->read_dir) {
      M->pull_low = SlaveBit(M) == 0;
    }
  }
}

static int
LineSda (
  M_Model *M)
{
  int Low = OutLow(M->cfg[0]) || M->pull_low || M->sda_held_low;
  return Low ? 0 : 1;
}

static int
LineScl (
  M_Model *M)
{
  int Low = OutLow(M->cfg[1]) || M->stall_reads > 0;
  return Low ? 0 : 1;
}

static void
Recompute (
  M_Model *M,
  int     *PrevScl,
  int     *PrevSda)
{
  int Scl = LineScl(M);
  int Sda = LineSda(M);

  SlaveStep(M, *PrevScl, *PrevSda, Scl, Sda);
  *PrevScl = Scl;
  *PrevSda = Sda;
}

void
ModelInit (
  M_Model *M,
  uint8_t  Address)
{
  memset(M, 0, sizeof(*M));
  M->address = Address;
  M->sda.Cfg = M_GPIO6;
  M->sda.Release = 0;
  M->sda.Low = 0x200;
  M->scl.Cfg = M_GPIO7;
  M->scl.Release = 0;
  M->scl.Low = 0x200;
  M->attention.Cfg = M_GPIO9;
  M->attention.Release = 0;
  M->attention.Low = 0x200;
  M->avdd.Cfg = M_GPIO56;
  M->avdd.Release = 0;
  M->avdd.Low = 0x200;
  M->addressed = 0;
  M->read_dir = 0;
  M->pull_low = 0;
  M->attention_low = 0;
  M->avdd_on = 0;
  M->prev_scl = 1;
  M->prev_sda = 1;
}

void
ModelQueueEvent (
  M_Model     *M,
  const uint8_t *Event)
{
  if (M->event_count >= M_MAX_EVENTS) {
    M->errors++;
    return;
  }
  memcpy(M->events[M->event_count++], Event, M_EVENT_SIZE);
  M->attention_low = 1;
}

void
ModelQueueStatus (
  M_Model *M,
  uint8_t  Stype,
  uint8_t  Id,
  uint8_t  Data,
  uint8_t  Left)
{
  uint8_t Event[M_EVENT_SIZE] = { 0 };

  Event[0] = (uint8_t)((Stype << 2) | 1u);
  Event[1] = Id;
  Event[2] = Data;
  Event[7] = Left & 0x1Fu;
  ModelQueueEvent(M, Event);
}

void
ModelResetPins (
  M_Model *M)
{
  uint32_t Index;

  for (Index = 0; Index < 4; Index++) {
    M->cfg[Index] = 0;
    M->io_extra[Index] = 0;
  }
  M->avdd_on = 0;
}

uint32_t
ModelRead (
  M_Model *M,
  uintptr_t Address)
{
  int Index = PinIndex(Address);

  if (Index >= 0 && (Address & 4u) != 0) {
    if (Index == 0) {
      return M->cfg[Index] | (LineSda(M) ? 1u : 0u);
    }
    if (Index == 1) {
      int High = LineScl(M);
      if (M->stall_reads > 0) {
        if (M->stall_after > 0) {
          M->stall_after--;
        } else {
          M->stall_reads--;
        }
      }
      return M->cfg[Index] | (High ? 1u : 0u);
    }
    if (Index == 2) {
      return M->cfg[Index] | (M->attention_low ? 0u : 1u);
    }
    return M->cfg[Index] | (M->avdd_on ? 1u : 0u);
  }

  if (Index >= 0) {
    return M->cfg[Index];
  }

  M->errors++;
  return 0;
}

void
ModelWrite (
  M_Model *M,
  uintptr_t Address,
  uint32_t Value)
{
  int Index = PinIndex(Address);

  if (Index < 0) {
    M->errors++;
    return;
  }

  if ((Address & 4u) != 0) {
    M->io_extra[Index] = Value;
  } else {
    M->cfg[Index] = Value;
  }

  if (Index == 3) {
    /* The driver writes IN_OUT bit 1, then CFG output enable bit 9. */
    M->avdd_on = (M->cfg[3] & 0x200u) != 0 && (M->io_extra[3] & 2u) != 0;
  }

  Recompute(M, &M->prev_scl, &M->prev_sda);
}

int
ModelCommandSeen (
  const M_Model *M,
  uint8_t        Command)
{
  uint32_t Index;

  for (Index = 0; Index < M->command_count; Index++) {
    if (M->commands[Index] == Command) {
      return 1;
    }
  }
  return 0;
}

void
ModelClearCounters (
  M_Model *M)
{
  M->command_count = 0;
  M->rx_len = 0;
  M->tx_len = 0;
  M->tx_pos = 0;
  M->starts = 0;
  M->stops = 0;
  M->nacks = 0;
  M->bytes_in = 0;
  M->bytes_out = 0;
  M->errors = 0;
}
