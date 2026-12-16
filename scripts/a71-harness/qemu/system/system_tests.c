/* H29: the A71 ACPI windows and bit-banged TLMM are exercised on a QEMU
 * AArch64 virt machine.  QEMU supplies the ACPI table through fw_cfg; the
 * guest data-abort vector supplies the MMIO side for the two real windows.
 */
#include <stddef.h>
#include <stdint.h>

#include "../model.h"
#include "../../../../windrv/A71Touch/Transport.h"
#include "../../../../windrv/A71Touch/Report.h"

extern void out(const char *);
extern void out_hex(uint64_t);
extern void out_dec(uint64_t);

typedef struct {
  uint64_t x[31];
  uint64_t elr;
  uint64_t spsr;
} TRAP_FRAME;

static M_Model Model;
static uint32_t AbortCount;
static uint32_t BadAborts;
static int Checks;
static int Failures;

static void
check (
  int         Ok,
  const char *Name,
  const char *Detail)
{
  Checks++;
  if (Ok) {
    out("CHECK ");
    out(Name);
    out(" PASS\n");
  } else {
    Failures++;
    out("CHECK ");
    out(Name);
    out(" FAIL ");
    if (Detail != NULL) {
      out(Detail);
    }
    out("\n");
  }
}

/* ---- fw_cfg ----------------------------------------------------------------- */

#define FW_CFG_BASE 0x09020000u

static uint16_t
be16 (
  const uint8_t *Bytes)
{
  return (uint16_t)(((uint16_t)Bytes[0] << 8) | Bytes[1]);
}

static uint32_t
be32 (
  const uint8_t *Bytes)
{
  return ((uint32_t)Bytes[0] << 24) | ((uint32_t)Bytes[1] << 16) |
         ((uint32_t)Bytes[2] << 8) | Bytes[3];
}

static void
fw_select (
  uint16_t Selector)
{
  /* QEMU's MMIO selector is big-endian on the wire. */
  *(volatile uint16_t *)(FW_CFG_BASE + 8) = (uint16_t)((Selector << 8) | (Selector >> 8));
}

static uint8_t
fw_read8 (
  void)
{
  return *(volatile uint8_t *)FW_CFG_BASE;
}

static int
fw_find (
  const char *Name,
  uint32_t   *Size,
  uint16_t   *Selector)
{
  uint8_t  Header[4];
  uint8_t  Entry[64];
  uint32_t Count;
  uint32_t Index;

  fw_select(0x19);
  for (Index = 0; Index < sizeof(Header); Index++) {
    Header[Index] = fw_read8();
  }
  Count = be32(Header);
  out("FWCFG count=");
  out_dec(Count);
  out("\n");
  for (Index = 0; Index < Count; Index++) {
    uint32_t NameIndex;

    for (NameIndex = 0; NameIndex < sizeof(Entry); NameIndex++) {
      Entry[NameIndex] = fw_read8();
    }
    if (be32(Entry) == 0) {
      continue;
    }
    if (be16(&Entry[8]) != 0 || be16(&Entry[10]) != 0) {
      continue;
    }
    {
      uint32_t Pos = 0;
      while (Pos < 56 && Entry[8 + Pos] != 0 && Name[Pos] == Entry[8 + Pos]) {
        Pos++;
      }
      if (Name[Pos] == '\0' && Entry[8 + Pos] == '\0') {
        *Size = be32(Entry);
        *Selector = be16(&Entry[4]);
        return 1;
      }
    }
  }
  return 0;
}

static uint8_t AcpiBlob[262144];

/* ---- ACPI TCH0 -------------------------------------------------------------- */

static uint8_t *
find_bytes (
  uint8_t       *Start,
  uint32_t       Length,
  const uint8_t *Needle,
  uint32_t       NeedleLength)
{
  uint32_t Index;

  if (NeedleLength == 0 || Length < NeedleLength) {
    return NULL;
  }
  for (Index = 0; Index + NeedleLength <= Length; Index++) {
    uint32_t Pos;

    for (Pos = 0; Pos < NeedleLength; Pos++) {
      if (Start[Index + Pos] != Needle[Pos]) {
        break;
      }
    }
    if (Pos == NeedleLength) {
      return Start + Index;
    }
  }
  return NULL;
}

static int
acpi_test (
  uint32_t *Base0,
  uint32_t *Size0,
  uint32_t *Base1,
  uint32_t *Size1)
{
  static const uint8_t Hid[] = { 'A', '7', '1', 'T', '0', '0', '0', '1' };
  static const uint8_t Crs[] = { '_', 'C', 'R', 'S' };
  static const uint8_t Memory[] = { 0x86, 0x09, 0x00 };
  uint8_t  *Hit;
  uint8_t  *CrsHit;
  uint8_t  *MemoryHit;
  uint32_t Size = 0;
  uint16_t Selector = 0;

  if (!fw_find("opt/a71/tch0.aml", &Size, &Selector) || Size > sizeof(AcpiBlob)) {
    return 0;
  }
  out("ACPI tables size=");
  out_dec(Size);
  out("\n");
  fw_select(Selector);
  for (uint32_t Index = 0; Index < Size; Index++) {
    AcpiBlob[Index] = fw_read8();
  }

  Hit = find_bytes(AcpiBlob, Size, Hid, sizeof(Hid));
  check(Hit != NULL, "acpi-tch0-hid", "");
  if (Hit == NULL) {
    return 0;
  }
  CrsHit = find_bytes(Hit, (uint32_t)(AcpiBlob + Size - Hit), Crs, sizeof(Crs));
  check(CrsHit != NULL, "acpi-tch0-crs", "");
  if (CrsHit == NULL) {
    return 0;
  }
  MemoryHit = find_bytes(CrsHit, 256, Memory, sizeof(Memory));
  check(MemoryHit != NULL, "acpi-tch0-first-window", "");
  if (MemoryHit == NULL) {
    return 0;
  }
  *Base0 = ((uint32_t)MemoryHit[4]) | ((uint32_t)MemoryHit[5] << 8) |
           ((uint32_t)MemoryHit[6] << 16) | ((uint32_t)MemoryHit[7] << 24);
  *Size0 = ((uint32_t)MemoryHit[8]) | ((uint32_t)MemoryHit[9] << 8) |
           ((uint32_t)MemoryHit[10] << 16) | ((uint32_t)MemoryHit[11] << 24);
  MemoryHit = find_bytes(MemoryHit + 12, 256, Memory, sizeof(Memory));
  check(MemoryHit != NULL, "acpi-tch0-second-window", "");
  if (MemoryHit == NULL) {
    return 0;
  }
  *Base1 = ((uint32_t)MemoryHit[4]) | ((uint32_t)MemoryHit[5] << 8) |
           ((uint32_t)MemoryHit[6] << 16) | ((uint32_t)MemoryHit[7] << 24);
  *Size1 = ((uint32_t)MemoryHit[8]) | ((uint32_t)MemoryHit[9] << 8) |
           ((uint32_t)MemoryHit[10] << 16) | ((uint32_t)MemoryHit[11] << 24);
  return 1;
}

/* ---- data-abort MMIO stub --------------------------------------------------- */

static void
fatal_abort (
  uint64_t Far,
  uint64_t Esr,
  uint64_t Elr)
{
  BadAborts++;
  out("BAD ABORT far=");
  out_hex(Far);
  out(" esr=");
  out_hex(Esr);
  out(" elr=");
  out_hex(Elr);
  out("\n");
  for (;;) {
    __asm__ volatile ("wfi");
  }
}

void
a71_handle_sync (
  TRAP_FRAME *Frame)
{
  uint64_t Esr;
  uint64_t Far;
  uint32_t Insn;
  uint32_t Rt;
  uint32_t Rn;
  uint32_t Imm;
  uint32_t Size;
  int      Load;
  int      Wide;
  uintptr_t Address;
  uint32_t Value;

  __asm__ volatile ("mrs %0, esr_el1" : "=r"(Esr));
  __asm__ volatile ("mrs %0, far_el1" : "=r"(Far));

  if (((Esr >> 26) & 0x3Fu) != 0x25u) {
    fatal_abort(Far, Esr, Frame->elr);
  }

  Address = (uintptr_t)Far;
  if (!((Address >= 0x03906000u && Address < 0x0390A000u) ||
        (Address >= 0x03538000u && Address < 0x03539000u))) {
    fatal_abort(Far, Esr, Frame->elr);
  }

  Insn = *(volatile uint32_t *)(uintptr_t)Frame->elr;
  Load = 0;
  Wide = 0;
  Size = 2;
  if ((Insn & 0xFFC00000u) == 0xB9400000u) {
    Load = 1;
  } else if ((Insn & 0xFFC00000u) == 0xB9000000u) {
    Load = 0;
  } else if ((Insn & 0xFFC00000u) == 0xF9400000u) {
    Load = 1;
    Wide = 1;
    Size = 3;
  } else if ((Insn & 0xFFC00000u) == 0xF9000000u) {
    Load = 0;
    Wide = 1;
    Size = 3;
  } else {
    fatal_abort(Far, Esr, Frame->elr);
  }

  Rt = Insn & 0x1Fu;
  Rn = (Insn >> 5) & 0x1Fu;
  Imm = (Insn >> 10) & 0xFFFu;
  if (Frame->x[Rn] + ((uint64_t)Imm << Size) != Far) {
    /* FAR is authoritative; the decoded address only catches a bad test. */
    fatal_abort(Far, Esr, Frame->elr);
  }

  if (Load) {
    Value = ModelRead(&Model, Address);
    if (Wide) {
      Frame->x[Rt] = Value;
    } else {
      Frame->x[Rt] = (uint32_t)Value;
    }
  } else {
    ModelWrite(&Model, Address, (uint32_t)Frame->x[Rt]);
  }

  AbortCount++;
  Frame->elr += 4;
}

/* ---- transport callbacks ---------------------------------------------------- */

static uint32_t
HwRead (
  void     *Context,
  uint32_t  Address)
{
  (void)Context;
  return *(volatile uint32_t *)(uintptr_t)Address;
}

static void
HwWrite (
  void     *Context,
  uint32_t  Address,
  uint32_t  Value)
{
  (void)Context;
  *(volatile uint32_t *)(uintptr_t)Address = Value;
}

static void
HwDelay (
  void     *Context,
  uint32_t  Us)
{
  (void)Context;
  (void)Us;
}

static void
coord_event (
  uint8_t  Tid,
  uint8_t  Action,
  uint16_t X,
  uint16_t Y,
  uint8_t  Left,
  uint8_t *Event)
{
  for (int Index = 0; Index < 16; Index++) {
    Event[Index] = 0;
  }
  Event[0] = (uint8_t)((Action << 6) | ((Tid & 0xF) << 2));
  Event[1] = (uint8_t)(X >> 4);
  Event[2] = (uint8_t)(Y >> 4);
  Event[3] = (uint8_t)(((X & 0xF) << 4) | (Y & 0xF));
  Event[6] = 0x20;
  Event[7] = Left & 0x1F;
}

void
a71_main (
  void)
{
  A71T_HW Hw;
  A71T_BUS Bus;
  A71T_FRAME Frame;
  A71T_REPORT_STATE State;
  uint8_t Event[16];
  uint8_t Buffer[32];
  uint32_t Base0 = 0;
  uint32_t Size0 = 0;
  uint32_t Base1 = 0;
  uint32_t Size1 = 0;
  uint64_t CurrentEl;

  __asm__ volatile ("mrs %0, CurrentEL" : "=r"(CurrentEl));
  out("A71QEMU system currentel=");
  out_hex(CurrentEl);
  out("\n");

  check(acpi_test(&Base0, &Size0, &Base1, &Size1), "qemu-fwcfg-tch0", "");
  check(Base0 == 0x03906000u && Size0 == 0x00004000u,
        "acpi-gpio6-window", Base0 == 0 ? "no window" : "");
  check(Base1 == 0x03538000u && Size1 == 0x00001000u,
        "acpi-gpio56-window", Base1 == 0 ? "no window" : "");

  ModelInit(&Model, 0x48);
  Model.cfg[3] = 0x1;
  Model.io_extra[3] = 0x1;
  Hw.MmioRead = HwRead;
  Hw.MmioWrite = HwWrite;
  Hw.DelayUs = HwDelay;
  Hw.Context = NULL;
  A71tBusInit(&Bus);

  {
    int Idle = 0;
    check(A71tBusIdle(&Hw, &Bus, &Idle) == A71T_OK && Idle == 1,
          "mmio-idle", "");
    check(AbortCount >= 2, "mmio-abort-vector", "");
  }

  /* SENSE_ON followed by the boot-status event. */
  ModelQueueStatus(&Model, 2, 0, 0x20, 0);
  check(A71tAttention(&Hw) == 1, "attention-low", "");
  check(A71tSenseOn(&Hw, &Bus) == A71T_OK, "sense-on-mmio", "");
  check(A71tReadEvent(&Hw, &Bus, Event) == A71T_OK, "read-boot-one", "");
  Frame.Boot = 0;
  Frame.Reset = 0;
  check(A71tParseEvent(Event, &Frame) == 0 && Frame.Boot == 1,
        "boot-status-parse", "");
  check(ModelCommandSeen(&Model, 0x10), "sense-on-command", "");
  check(ModelCommandSeen(&Model, 0x60), "read-one-command", "");

  /* Coordinate event, parser, report bytes. */
  ModelInit(&Model, 0x48);
  coord_event(1, 1, 0x123, 0x456, 0, Event);
  ModelQueueEvent(&Model, Event);
  check(A71tReadEvent(&Hw, &Bus, Event) == A71T_OK, "read-coordinate", "");
  Frame.Boot = 0;
  Frame.Reset = 0;
  for (int Index = 0; Index < 32; Index++) {
    ((uint8_t *)&Frame)[Index] = 0;
  }
  for (int Index = 0; Index < 5; Index++) {
    Frame.Contact[Index].Id = 0xFF;
  }
  check(A71tParseEvent(Event, &Frame) == 1, "parse-coordinate", "");
  check(Frame.Contact[0].X == 0x123 && Frame.Contact[0].Y == 0x456 &&
        Frame.Contact[0].Tip == 1 && Frame.Contact[0].Action == 1,
        "coordinate-fields", "");
  A71tReportReset(&State);
  A71tReportApply(&State, &Frame);
  check(A71tReportPack(&State, Buffer, sizeof(Buffer)) == 32, "report-pack", "");
  check(Buffer[0] == 0x54 && Buffer[1] == 1 && Buffer[2] == 0x07 &&
        Buffer[4] == 0x23 && Buffer[5] == 0x01 && Buffer[6] == 0x56 &&
        Buffer[7] == 0x04, "report-bytes", "");

  /* Bounds, NACK and a bounded clock stretch. */
  check(A71tReadEvents(&Hw, &Bus, Buffer, 0) == A71T_RANGE,
        "range-zero", "");
  check(A71tReadEvents(&Hw, &Bus, Buffer, A71T_MAX_EVENTS + 1) == A71T_RANGE,
        "range-too-many", "");
  Model.address = 0x49;
  check(A71tBusWrite(&Hw, &Bus, 0x10) == A71T_NACK, "nack-wrong-address", "");
  Model.address = 0x48;
  Model.stall_reads = 3000;
  Model.stall_after = 1;
  check(A71tBusWrite(&Hw, &Bus, 0x10) == A71T_STRETCH, "bounded-stretch", "");
  Model.stall_reads = 0;
  Model.stall_after = 0;

  check(BadAborts == 0, "no-bad-aborts", "");

  out("summary: PASS ");
  out_dec((uint64_t)(Checks - Failures));
  out(", FAIL ");
  out_dec((uint64_t)Failures);
  out("\n");
}
