/* H28: A71Touch.c on a real AArch64 CPU under qemu-aarch64.
 *
 * The source is included, not copied, so the static probe/poll/publish paths
 * are the same C the KMDF driver builds.  The WDF shim supplies just enough
 * object and request plumbing for those paths; Transport.c and Report.c are
 * linked separately.
 */
#include <stdio.h>
#include <string.h>

#include "shim/ntddk.h"
#include "shim/wdf.h"
#include "shim/hidport.h"
#include "model.h"

#include "../../../windrv/A71Touch/A71Touch.c"

static M_Model Model;
static unsigned char Arena[2 * 1024 * 1024];
static size_t ArenaUsed;
static int Failures;
static int Checks;

static void
check (
  int         Ok,
  const char *Name,
  const char *Detail)
{
  Checks++;
  if (Ok) {
    printf("CHECK %s PASS\n", Name);
  } else {
    Failures++;
    printf("CHECK %s FAIL %s\n", Name, Detail ? Detail : "");
  }
}

void *
A71TestAlloc (
  size_t Size)
{
  void *Result;

  Size = (Size + 15u) & ~((size_t)15u);
  if (ArenaUsed + Size > sizeof(Arena)) {
    return NULL;
  }
  Result = &Arena[ArenaUsed];
  ArenaUsed += Size;
  memset(Result, 0, Size);
  return Result;
}

void
A71TestFree (
  void *Pointer)
{
  (void)Pointer;
}

void
A71TestPrint (
  const char *Text)
{
  (void)Text;
}

void
A71TestDelayUs (
  uint32_t Us)
{
  (void)Us;
}

uint32_t
A71TestMmioRead (
  uintptr_t Address)
{
  return ModelRead(&Model, Address);
}

void
A71TestMmioWrite (
  uintptr_t Address,
  uint32_t  Value)
{
  ModelWrite(&Model, Address, Value);
}

static uint8_t
event_coord (
  uint8_t  Tid,
  uint8_t  Action,
  uint16_t X,
  uint16_t Y,
  uint8_t  Left,
  uint8_t *Event)
{
  memset(Event, 0, 16);
  Event[0] = (uint8_t)((Action << 6) | ((Tid & 0xF) << 2) | 0);
  Event[1] = (uint8_t)(X >> 4);
  Event[2] = (uint8_t)(Y >> 4);
  Event[3] = (uint8_t)(((X & 0xF) << 4) | (Y & 0xF));
  Event[6] = 0x20;
  Event[7] = Left & 0x1F;
  return 16;
}

static WDFREQUEST
new_request (
  uint8_t *Buffer,
  size_t   Length)
{
  WDFREQUEST Request = (WDFREQUEST)A71TestAlloc(sizeof(struct _WDFOBJECT));

  A71TestSetRequestBuffer(Request, Buffer, Length);
  return Request;
}

static int
pack_report (
  DEVICE_CONTEXT *Context,
  uint8_t        *Buffer,
  uint32_t        Size)
{
  return A71tReportPack(&Context->Report, Buffer, Size) == 32;
}

static void
expect_report (
  const char  *Name,
  const uint8_t *Got,
  const uint8_t *Want,
  size_t       Length)
{
  char Detail[256];
  size_t Index;

  for (Index = 0; Index < Length; Index++) {
    if (Got[Index] != Want[Index]) {
      snprintf(Detail, sizeof(Detail), "byte %zu is %02x, want %02x",
               Index, Got[Index], Want[Index]);
      check(0, Name, Detail);
      return;
    }
  }
  check(1, Name, "");
}

int
main (
  void)
{
  WDFDEVICE_INIT Init;
  WDFDEVICE Device = NULL;
  DEVICE_CONTEXT *Context;
  CM_PARTIAL_RESOURCE_DESCRIPTOR Resources[2];
  struct _WDFCMRESLIST ResourceList;
  WDF_PNPPOWER_EVENT_CALLBACKS *Callbacks;
  uint8_t Event[16];
  uint8_t Buffer[512];
  WDFREQUEST Request;
  uint8_t Expected[32];
  size_t Index;

  ModelInit(&Model, 0x48);
  Model.cfg[3] = 0x1;
  Model.io_extra[3] = 0x1;

  check(sizeof(void *) == 8, "arm64-pointer-size", "");
  check(sizeof(HID_DEVICE_ATTRIBUTES) == 32, "hid-attributes-size", "");

  memset(&Init, 0, sizeof(Init));
  check(NT_SUCCESS(A71tDeviceAdd(NULL, &Init)), "device-add", "");
  Device = A71TestLastDevice();
  check(Device != NULL, "device-created", "");
  Context = A71tContext(Device);
  check(Context->Device == Device, "device-context", "");

  memset(Resources, 0, sizeof(Resources));
  Resources[0].Type = CmResourceTypeMemory;
  Resources[0].u.Memory.Start.QuadPart = 0x03906000u;
  Resources[0].u.Memory.Length = 0x4000u;
  Resources[1].Type = CmResourceTypeMemory;
  Resources[1].u.Memory.Start.QuadPart = 0x03538000u;
  Resources[1].u.Memory.Length = 0x1000u;
  ResourceList.Count = 2;
  ResourceList.Descriptor = Resources;

  Callbacks = A71TestDeviceCallbacks(Device);
  check(Callbacks != NULL && Callbacks->EvtDevicePrepareHardware != NULL,
        "callback-list", "");
  check(NT_SUCCESS(Callbacks->EvtDevicePrepareHardware(Device, &ResourceList, &ResourceList)),
        "prepare-hardware", "");
  check(Context->WindowCount == 2, "two-mmio-windows", "");

  ModelQueueStatus(&Model, 2, 0, 0x20, 0);
  check(NT_SUCCESS(Callbacks->EvtDeviceD0Entry(Device, 0)), "d0-entry", "");
  check(Model.avdd_on == 1 && Context->PowerOwned == 1, "avdd-on", "");
  check(ModelCommandSeen(&Model, 0x10), "sense-on-command", "");
  check(Context->Powered == 1, "boot-status-seen", "");

  /* A boot event drains in A71tStart; send one coordinate and answer a pending
   * HID read through the real publish path. */
  event_coord(1, 1, 0x123, 0x456, 0, Event);
  ModelQueueEvent(&Model, Event);
  memset(Buffer, 0, sizeof(Buffer));
  Request = new_request(Buffer, 32);
  A71tEvtIoInternalDeviceControl(Context->DefaultQueue, Request, 32, 0, IOCTL_HID_READ_REPORT);
  check(A71TestRequestCompleted(Request) == 0, "read-queued", "");
  A71tPoll(Context);
  check(A71TestRequestCompleted(Request) == 1, "read-completed", "");
  check(A71TestRequestInformation(Request) == 32, "read-32-bytes", "");

  memset(Expected, 0, sizeof(Expected));
  Expected[0] = 0x54;
  Expected[1] = 0x01;
  Expected[2] = 0x07;
  Expected[4] = 0x23;
  Expected[5] = 0x01;
  Expected[6] = 0x56;
  Expected[7] = 0x04;
  for (Index = 1; Index < 5; Index++) {
    Expected[3 + Index * 6] = (uint8_t)Index;
  }
  expect_report("one-finger-report", Buffer, Expected, 32);

  /* Release keeps the last point and drops the tip bit. */
  event_coord(1, 3, 0x123, 0x456, 0, Event);
  ModelQueueEvent(&Model, Event);
  memset(Buffer, 0, sizeof(Buffer));
  Request = new_request(Buffer, 32);
  A71tEvtIoInternalDeviceControl(Context->DefaultQueue, Request, 32, 0, IOCTL_HID_READ_REPORT);
  A71tPoll(Context);
  check(A71TestRequestInformation(Request) == 32, "release-report", "");
  check(Buffer[1] == 0x00 && Buffer[2] == 0x04 &&
        Buffer[4] == 0x23 && Buffer[5] == 0x01 &&
        Buffer[6] == 0x56 && Buffer[7] == 0x04,
        "release-keeps-point", "");

  /* Five fingers, one event per poll loop iteration with the device's left count. */
  for (Index = 0; Index < 5; Index++) {
    event_coord((uint8_t)(Index + 1), 1, (uint16_t)(100 * (Index + 1)),
                (uint16_t)(200 * (Index + 1)), (uint8_t)(4 - Index), Event);
    ModelQueueEvent(&Model, Event);
  }
  memset(Buffer, 0, sizeof(Buffer));
  Request = new_request(Buffer, 32);
  A71tEvtIoInternalDeviceControl(Context->DefaultQueue, Request, 32, 0, IOCTL_HID_READ_REPORT);
  A71tPoll(Context);
  check(A71TestRequestInformation(Request) == 32 && Buffer[1] == 5,
        "five-fingers-count", "");
  check(Buffer[3] == 0 && Buffer[9] == 1 && Buffer[15] == 2 &&
        Buffer[21] == 3 && Buffer[27] == 4, "five-fingers-ids", "");
  check(Buffer[4] == 100 && Buffer[5] == 0 && Buffer[28] == 0xF4 &&
        Buffer[29] == 0x01 && Buffer[30] == 0xE8 && Buffer[31] == 0x03,
        "five-fingers-xy", "");

  /* An out-of-panel move must not change the report. */
  event_coord(2, 2, 1080, 100, 0, Event);
  ModelQueueEvent(&Model, Event);
  memset(Buffer, 0, sizeof(Buffer));
  Request = new_request(Buffer, 32);
  A71tEvtIoInternalDeviceControl(Context->DefaultQueue, Request, 32, 0, IOCTL_HID_READ_REPORT);
  A71tPoll(Context);
  check(A71TestRequestCompleted(Request) == 0, "off-panel-no-publish", "");

  /* Clear stack after a reset status event. */
  memset(Event, 0, sizeof(Event));
  Event[0] = (0 << 2) | 1;
  Event[1] = 1;
  Event[7] = 0;
  ModelClearCounters(&Model);
  ModelQueueEvent(&Model, Event);
  A71tPoll(Context);
  check(ModelCommandSeen(&Model, 0x62), "reset-clear-stack", "");

  /* Descriptor and attributes go through the real IOCTL switch. */
  memset(Buffer, 0, sizeof(Buffer));
  Request = new_request(Buffer, sizeof(Buffer));
  A71tEvtIoInternalDeviceControl(Context->DefaultQueue, Request, sizeof(Buffer), 0,
                                 IOCTL_HID_GET_REPORT_DESCRIPTOR);
  check(A71TestRequestCompleted(Request) == 1 &&
        A71TestRequestInformation(Request) == sizeof(gA71tReportDescriptor),
        "report-descriptor-ioctl", "");
  check(Buffer[0] == 0x05 && Buffer[1] == 0x0D && Buffer[7] == 0x54,
        "report-descriptor-bytes", "");

  memset(Buffer, 0, sizeof(Buffer));
  Request = new_request(Buffer, sizeof(Buffer));
  A71tEvtIoInternalDeviceControl(Context->DefaultQueue, Request, sizeof(Buffer), 0,
                                 IOCTL_HID_GET_DEVICE_ATTRIBUTES);
  check(A71TestRequestCompleted(Request) == 1 &&
        A71TestRequestInformation(Request) == sizeof(HID_DEVICE_ATTRIBUTES),
        "attributes-ioctl", "");
  check(Buffer[4] == 0xE8 && Buffer[5] == 0x04 &&
        Buffer[6] == 0x15 && Buffer[7] == 0xA7,
        "attributes-vid-pid", "");

  Request = new_request(Buffer, sizeof(Buffer));
  A71tEvtIoInternalDeviceControl(Context->DefaultQueue, Request, sizeof(Buffer), 0,
                                 IOCTL_HID_GET_FEATURE);
  check(A71TestRequestStatus(Request) == STATUS_NOT_SUPPORTED,
        "unsupported-feature", "");

  /* Power-down releases AVDD only because this driver switched it on. */
  check(NT_SUCCESS(Callbacks->EvtDeviceD0Exit(Device, 0)), "d0-exit", "");
  check(Model.avdd_on == 0 && Context->PowerOwned == 0, "avdd-off", "");
  check(NT_SUCCESS(Callbacks->EvtDeviceReleaseHardware(Device, &ResourceList)),
        "release-hardware", "");
  check(Context->WindowCount == 0, "windows-released", "");

  printf("summary: PASS %d, FAIL %d\n", Checks - Failures, Failures);
  return Failures == 0 ? 0 : 1;
}
