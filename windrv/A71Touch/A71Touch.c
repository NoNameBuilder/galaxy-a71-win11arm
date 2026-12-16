/*++
  A71Touch: HID miniport for the Galaxy A71's Samsung sec_ts (Y771) touch
  controller.

  The controller answers at I2C 0x48 on gpio6 (SDA) / gpio7 (SCL) and pulls
  gpio9 low while it has events. The phone's QUPv3 SE7 engine is GSI-only
  (fifo-off), so Transport.c bit-bangs the bus on the plain pins.

  Power: AVDD is the TLMM gpio56 switch, driven here. DVDD comes from PM6150
  GPIO 4 over SPMI, which this driver does not touch: the UEFI image switches
  it on before starting Windows (option touchbb, see TouchProbe.c). If AVDD
  was already on when we get here, nothing is written.

  SPDX-License-Identifier: BSD-2-Clause-Patent
--*/

#include <ntddk.h>
#include <wdf.h>
#include <hidport.h>

#include "Transport.h"
#include "Report.h"

#define A71T_POOL_TAG          'T71A'
#define A71T_POLL_MS           8
#define A71T_MAX_WINDOWS       4
#define A71T_EVENTS_PER_POLL   8
#define A71T_AVDD_SETTLE_US    70000
#define A71T_VID               0x04E8
#define A71T_PID               0xA715
#define A71T_VERSION           0x0100

typedef struct _A71T_WINDOW {
  PHYSICAL_ADDRESS  Physical;
  PVOID             Base;
  ULONG             Size;
} A71T_WINDOW;

typedef struct _DEVICE_CONTEXT {
  WDFDEVICE         Device;
  WDFQUEUE          DefaultQueue;
  WDFQUEUE          PendingQueue;
  WDFTIMER          Timer;
  A71T_WINDOW       Window[A71T_MAX_WINDOWS];
  ULONG             WindowCount;
  A71T_HW           Hw;
  A71T_BUS          Bus;
  A71T_REPORT_STATE Report;
  UCHAR             LastReport[A71T_REPORT_SIZE];
  BOOLEAN           LastValid;
  BOOLEAN           Powered;
  BOOLEAN           PowerOwned;         /* AVDD was switched by this driver */
} DEVICE_CONTEXT, *PDEVICE_CONTEXT;

WDF_DECLARE_CONTEXT_TYPE_WITH_NAME (DEVICE_CONTEXT, A71tContext)

/* ---- the report descriptor: report id 0x54, count, five fingers ------------- */

#define A71T_FINGER() \
  0x09, 0x22, 0xA1, 0x02,                                       /* finger, logical collection */ \
  0x09, 0x42, 0x15, 0x00, 0x25, 0x01, 0x75, 0x01, 0x95, 0x01, 0x81, 0x02, /* tip switch */ \
  0x09, 0x32, 0x81, 0x02,                                       /* in range */ \
  0x09, 0x47, 0x81, 0x02,                                       /* confidence */ \
  0x95, 0x05, 0x81, 0x03,                                       /* five bits of padding */ \
  0x09, 0x51, 0x75, 0x08, 0x95, 0x01, 0x81, 0x02,               /* contact identifier */ \
  0x05, 0x01,                                                   /* generic desktop */ \
  0x26, (A71T_MAX_X & 0xFF), (A71T_MAX_X >> 8), 0x75, 0x10, 0x09, 0x30, 0x81, 0x02, /* X */ \
  0x26, (A71T_MAX_Y & 0xFF), (A71T_MAX_Y >> 8), 0x09, 0x31, 0x81, 0x02,             /* Y */ \
  0x05, 0x0D, 0xC0                                              /* back to digitizer, end collection */

static const UCHAR gA71tReportDescriptor[] = {
  0x05, 0x0D,                                                   /* digitizer */
  0x09, 0x04,                                                   /* touch screen */
  0xA1, 0x01,                                                   /* application collection */
  0x85, A71T_REPORT_ID,                                         /* report id 0x54 */
  0x09, 0x54, 0x15, 0x00, 0x25, 0x05, 0x75, 0x08, 0x95, 0x01, 0x81, 0x02, /* contact count */
  A71T_FINGER (),
  A71T_FINGER (),
  A71T_FINGER (),
  A71T_FINGER (),
  A71T_FINGER (),
  0xC0
};

static const HID_DESCRIPTOR gA71tHidDescriptor = {
  sizeof (HID_DESCRIPTOR),
  HID_HID_DESCRIPTOR_TYPE,
  0x0111,
  0,
  1,
  { { HID_REPORT_DESCRIPTOR_TYPE, sizeof (gA71tReportDescriptor) } }
};

/* ---- hardware access -------------------------------------------------------- */

static PVOID
A71tMap (
  PDEVICE_CONTEXT Context,
  ULONG           Address)
{
  ULONG Index;

  for (Index = 0; Index < Context->WindowCount; Index++) {
    ULONG         Base = (ULONG)Context->Window[Index].Physical.QuadPart;
    if (Address >= Base && Address < Base + Context->Window[Index].Size) {
      return (PVOID)((ULONG_PTR)Context->Window[Index].Base + (Address - Base));
    }
  }

  return NULL;
}

static ULONG
A71tRead (
  PDEVICE_CONTEXT Context,
  ULONG           Address)
{
  PVOID Va = A71tMap (Context, Address);

  if (Va == NULL) {
    return 0;
  }

  return READ_REGISTER_ULONG ((PULONG)Va);
}

static VOID
A71tWrite (
  PDEVICE_CONTEXT Context,
  ULONG           Address,
  ULONG           Value)
{
  PVOID Va = A71tMap (Context, Address);

  if (Va == NULL) {
    return;
  }

  WRITE_REGISTER_ULONG ((PULONG)Va, Value);
}

static uint32_t
A71tMmioRead (
  void     *HwContext,
  uint32_t  Address)
{
  return A71tRead ((PDEVICE_CONTEXT)HwContext, Address);
}

static void
A71tMmioWrite (
  void     *HwContext,
  uint32_t  Address,
  uint32_t  Value)
{
  A71tWrite ((PDEVICE_CONTEXT)HwContext, Address, Value);
}

static void
A71tDelay (
  void     *HwContext,
  uint32_t  Us)
{
  UNREFERENCED_PARAMETER (HwContext);
  KeStallExecutionProcessor (Us);
}

/* ---- power ------------------------------------------------------------------ */

static BOOLEAN
A71tAvddOn (
  PDEVICE_CONTEXT Context)
{
  ULONG Cfg = A71tRead (Context, A71T_GPIO56);
  ULONG Io;

  if (Cfg == 0) {
    return FALSE;                               /* gpio56 window not mapped */
  }

  Io = A71tRead (Context, A71T_GPIO56 + 4);
  if ((Io & 1u) != 0 && (Cfg & (1u << 9)) != 0) {
    Context->PowerOwned = FALSE;
    return TRUE;                                /* already on */
  }

  if (((Cfg >> 2) & 0xFu) != 0) {
    return FALSE;                               /* not a plain 2 mA GPIO */
  }

  A71tWrite (Context, A71T_GPIO56 + 4, (Io & 3u) | 2u);
  A71tWrite (Context, A71T_GPIO56, (Cfg & 3u) | 0x200u);
  Context->PowerOwned = TRUE;

  if ((A71tRead (Context, A71T_GPIO56 + 4) & 1u) == 0) {
    return FALSE;
  }

  return TRUE;
}

static VOID
A71tAvddOff (
  PDEVICE_CONTEXT Context)
{
  if (Context->PowerOwned) {
    A71tWrite (Context, A71T_GPIO56, A71T_BB_RELEASE);
    Context->PowerOwned = FALSE;
  }
}

/* ---- init: sense on, drain until the boot status ---------------------------------- */

static BOOLEAN
A71tStart (
  PDEVICE_CONTEXT Context)
{
  UINT8       Event[A71T_EVENT_SIZE];
  A71T_FRAME  Frame;
  UINT32      Attempt;
  UINT32      Index;

  if (!A71tAvddOn (Context)) {
    return FALSE;
  }

  A71tDelay (Context, A71T_AVDD_SETTLE_US);

  A71tBusInit (&Context->Bus);
  A71tReportReset (&Context->Report);
  Context->LastValid = FALSE;

  for (Attempt = 0; Attempt < 4; Attempt++) {
    if (A71tSenseOn (&Context->Hw, &Context->Bus) != A71T_OK) {
      A71tDelay (Context, 10000);
      continue;
    }

    for (Index = 0; Index < A71T_MAX_EVENTS; Index++) {
      if (!A71tAttention (&Context->Hw)) {
        break;
      }

      if (A71tReadEvent (&Context->Hw, &Context->Bus, Event) != A71T_OK) {
        break;
      }

      RtlZeroMemory (&Frame, sizeof (Frame));
      (VOID) A71tParseEvent (Event, &Frame);
      if (Frame.Boot) {
        Context->Powered = TRUE;
        return TRUE;
      }
    }

    A71tDelay (Context, 10000);
  }

  /* the controller may already be in application mode (UEFI left it awake):
     a NACK-free SENSE_ON is enough to accept it */
  Context->Powered = (A71tSenseOn (&Context->Hw, &Context->Bus) == A71T_OK);
  return Context->Powered;
}

static VOID
A71tStop (
  PDEVICE_CONTEXT Context)
{
  Context->Powered = FALSE;
  A71tAvddOff (Context);
}

/* ---- report ------------------------------------------------------------------ */

static VOID
A71tPublish (
  PDEVICE_CONTEXT Context,
  BOOLEAN         Force)
{
  UINT8     Report[A71T_REPORT_SIZE];
  WDFREQUEST Request;
  NTSTATUS   Status;
  uint32_t   Length;

  Length = A71tReportPack (&Context->Report, Report, sizeof (Report));
  if (Length != A71T_REPORT_SIZE) {
    return;
  }

  if (!Force && Context->LastValid && RtlEqualMemory (Report, Context->LastReport, Length)) {
    return;
  }

  RtlCopyMemory (Context->LastReport, Report, Length);
  Context->LastValid = TRUE;

  Status = WdfIoQueueRetrieveNextRequest (Context->PendingQueue, &Request);
  if (!NT_SUCCESS (Status)) {
    return;                                     /* nobody is reading yet */
  }

  {
    PVOID Buffer = NULL;
    Status = WdfRequestRetrieveOutputBuffer (Request, Length, &Buffer, NULL);
    if (NT_SUCCESS (Status)) {
      RtlCopyMemory (Buffer, Report, Length);
      WdfRequestCompleteWithInformation (Request, STATUS_SUCCESS, Length);
    } else {
      WdfRequestComplete (Request, Status);
    }
  }
}

/* ---- poll -------------------------------------------------------------------- */

static VOID
A71tPoll (
  PDEVICE_CONTEXT Context)
{
  UINT8       Event[A71T_EVENT_SIZE];
  A71T_FRAME  Frame;
  UINT32      Index;
  BOOLEAN     Activity = FALSE;

  if (!Context->Powered) {
    return;
  }

  for (Index = 0; Index < A71T_EVENTS_PER_POLL; Index++) {
    if (!A71tAttention (&Context->Hw)) {
      break;
    }

    if (A71tReadEvent (&Context->Hw, &Context->Bus, Event) != A71T_OK) {
      /* the controller stopped answering: bring it back once */
      Context->Powered = FALSE;
      if (A71tStart (Context)) {
        Context->LastValid = FALSE;
      }
      return;
    }

    Activity = TRUE;
    RtlZeroMemory (&Frame, sizeof (Frame));
    if (A71tParseEvent (Event, &Frame)) {
      A71tReportApply (&Context->Report, &Frame);
    } else if (Frame.Reset) {
      Context->LastValid = FALSE;
      (VOID) A71tClearStack (&Context->Hw, &Context->Bus);
    }

    if (Frame.Left == 0) {
      break;
    }
  }

  /* A read request must never sit unanswered: with no new event, answer it
     with the current state, as the vhidmini sample does. */
  A71tPublish (Context, Activity ? FALSE : TRUE);
}

/* ---- WDF plumbing ------------------------------------------------------------- */

static VOID
A71tTimerFunc (
  WDFTIMER Timer)
{
  PDEVICE_CONTEXT Context = A71tContext (WdfTimerGetParentObject (Timer));

  A71tPoll (Context);
}

static VOID
A71tEvtIoInternalDeviceControl (
  WDFQUEUE   Queue,
  WDFREQUEST Request,
  size_t     OutputBufferLength,
  size_t     InputBufferLength,
  ULONG      IoControlCode)
{
  PDEVICE_CONTEXT Context = A71tContext (WdfIoQueueGetDevice (Queue));
  NTSTATUS        Status;
  BOOLEAN         Complete = TRUE;

  UNREFERENCED_PARAMETER (OutputBufferLength);
  UNREFERENCED_PARAMETER (InputBufferLength);

  switch (IoControlCode) {
  case IOCTL_HID_GET_DEVICE_DESCRIPTOR: {
    PVOID Buffer = NULL;
    Status = WdfRequestRetrieveOutputBuffer (Request, gA71tHidDescriptor.bLength, &Buffer, NULL);
    if (NT_SUCCESS (Status)) {
      RtlCopyMemory (Buffer, &gA71tHidDescriptor, gA71tHidDescriptor.bLength);
      WdfRequestCompleteWithInformation (Request, STATUS_SUCCESS, gA71tHidDescriptor.bLength);
    } else {
      WdfRequestComplete (Request, Status);
    }
    return;
  }

  case IOCTL_HID_GET_REPORT_DESCRIPTOR: {
    PVOID Buffer = NULL;
    Status = WdfRequestRetrieveOutputBuffer (Request, sizeof (gA71tReportDescriptor), &Buffer, NULL);
    if (NT_SUCCESS (Status)) {
      RtlCopyMemory (Buffer, gA71tReportDescriptor, sizeof (gA71tReportDescriptor));
      WdfRequestCompleteWithInformation (Request, STATUS_SUCCESS, sizeof (gA71tReportDescriptor));
    } else {
      WdfRequestComplete (Request, Status);
    }
    return;
  }

  case IOCTL_HID_GET_DEVICE_ATTRIBUTES: {
    HID_DEVICE_ATTRIBUTES Attributes;
    PVOID                 Buffer = NULL;

    RtlZeroMemory (&Attributes, sizeof (Attributes));
    Attributes.Size = sizeof (Attributes);
    Attributes.VendorID = A71T_VID;
    Attributes.ProductID = A71T_PID;
    Attributes.VersionNumber = A71T_VERSION;

    Status = WdfRequestRetrieveOutputBuffer (Request, sizeof (Attributes), &Buffer, NULL);
    if (NT_SUCCESS (Status)) {
      RtlCopyMemory (Buffer, &Attributes, sizeof (Attributes));
      WdfRequestCompleteWithInformation (Request, STATUS_SUCCESS, sizeof (Attributes));
    } else {
      WdfRequestComplete (Request, Status);
    }
    return;
  }

  case IOCTL_HID_READ_REPORT: {
    /* queue it: the poll timer answers it with a fresh report */
    Status = WdfRequestForwardToIoQueue (Request, Context->PendingQueue);
    if (!NT_SUCCESS (Status)) {
      WdfRequestComplete (Request, Status);
    }
    Complete = FALSE;
    break;
  }

  case IOCTL_HID_GET_FEATURE:
  case IOCTL_HID_GET_INPUT_REPORT:
  case IOCTL_HID_GET_STRING:
  case IOCTL_HID_GET_INDEXED_STRING:
  case IOCTL_HID_ACTIVATE_DEVICE:
  case IOCTL_HID_DEACTIVATE_DEVICE:
  case IOCTL_GET_PHYSICAL_DESCRIPTOR:
    /* a mouse with no feature reports: the class driver treats an
       unsupported feature as absent, not as an error */
    WdfRequestComplete (Request, STATUS_NOT_SUPPORTED);
    return;

  case IOCTL_HID_WRITE_REPORT:
  case IOCTL_HID_SET_FEATURE:
  case IOCTL_HID_SET_OUTPUT_REPORT:
    WdfRequestCompleteWithInformation (Request, STATUS_SUCCESS, 0);
    return;

  case IOCTL_HID_SEND_IDLE_NOTIFICATION_REQUEST:
    WdfRequestComplete (Request, STATUS_NOT_SUPPORTED);
    return;

  default:
    Status = STATUS_INVALID_DEVICE_REQUEST;
    WdfRequestComplete (Request, Status);
    return;
  }

  UNREFERENCED_PARAMETER (Complete);
}

static NTSTATUS
A71tPrepareHardware (
  WDFDEVICE     Device,
  WDFCMRESLIST  ResourcesRaw,
  WDFCMRESLIST  ResourcesTranslated)
{
  PDEVICE_CONTEXT Context = A71tContext (Device);
  ULONG           Count;
  ULONG           Index;

  UNREFERENCED_PARAMETER (ResourcesRaw);

  Count = WdfCmResourceListGetCount (ResourcesTranslated);
  for (Index = 0; Index < Count; Index++) {
    PCM_PARTIAL_RESOURCE_DESCRIPTOR Descriptor = WdfCmResourceListGetDescriptor (ResourcesTranslated, Index);

    if (Descriptor->Type != CmResourceTypeMemory || Context->WindowCount >= A71T_MAX_WINDOWS) {
      continue;
    }

    Context->Window[Context->WindowCount].Physical = Descriptor->u.Memory.Start;
    Context->Window[Context->WindowCount].Size     = Descriptor->u.Memory.Length;
    Context->Window[Context->WindowCount].Base     = MmMapIoSpace (Descriptor->u.Memory.Start,
                                                                   Descriptor->u.Memory.Length,
                                                                   MmNonCached);
    if (Context->Window[Context->WindowCount].Base == NULL) {
      return STATUS_INSUFFICIENT_RESOURCES;
    }

    Context->WindowCount++;
  }

  if (Context->WindowCount == 0) {
    return STATUS_DEVICE_CONFIGURATION_ERROR;
  }

  return STATUS_SUCCESS;
}

static NTSTATUS
A71tReleaseHardware (
  WDFDEVICE     Device,
  WDFCMRESLIST  ResourcesTranslated)
{
  PDEVICE_CONTEXT Context = A71tContext (Device);
  ULONG           Index;

  UNREFERENCED_PARAMETER (ResourcesTranslated);

  for (Index = 0; Index < Context->WindowCount; Index++) {
    if (Context->Window[Index].Base != NULL) {
      MmUnmapIoSpace (Context->Window[Index].Base, Context->Window[Index].Size);
      Context->Window[Index].Base = NULL;
    }
  }

  Context->WindowCount = 0;
  return STATUS_SUCCESS;
}

static NTSTATUS
A71tD0Entry (
  WDFDEVICE              Device,
  WDF_POWER_DEVICE_STATE PreviousState)
{
  PDEVICE_CONTEXT Context = A71tContext (Device);

  UNREFERENCED_PARAMETER (PreviousState);

  if (!A71tStart (Context)) {
    return STATUS_DEVICE_NOT_READY;
  }

  WdfTimerStart (Context->Timer, WDF_REL_TIMEOUT_IN_MS (A71T_POLL_MS));
  return STATUS_SUCCESS;
}

static NTSTATUS
A71tD0Exit (
  WDFDEVICE              Device,
  WDF_POWER_DEVICE_STATE TargetState)
{
  PDEVICE_CONTEXT Context = A71tContext (Device);

  UNREFERENCED_PARAMETER (TargetState);

  WdfTimerStop (Context->Timer, TRUE);
  A71tStop (Context);
  return STATUS_SUCCESS;
}

static NTSTATUS
A71tDeviceAdd (
  WDFDRIVER      Driver,
  PWDFDEVICE_INIT DeviceInit)
{
  PDEVICE_CONTEXT        Context;
  WDFDEVICE              Device;
  WDF_OBJECT_ATTRIBUTES  Attributes;
  WDF_IO_QUEUE_CONFIG    QueueConfig;
  WDF_TIMER_CONFIG       TimerConfig;
  WDF_PNPPOWER_EVENT_CALLBACKS Callbacks;
  NTSTATUS               Status;

  UNREFERENCED_PARAMETER (Driver);

  WdfFdoInitSetFilter (DeviceInit);

  WDF_PNPPOWER_EVENT_CALLBACKS_INIT (&Callbacks);
  Callbacks.EvtDevicePrepareHardware = A71tPrepareHardware;
  Callbacks.EvtDeviceReleaseHardware = A71tReleaseHardware;
  Callbacks.EvtDeviceD0Entry = A71tD0Entry;
  Callbacks.EvtDeviceD0Exit = A71tD0Exit;
  WdfDeviceInitSetPnpPowerEventCallbacks (DeviceInit, &Callbacks);

  WDF_OBJECT_ATTRIBUTES_INIT_CONTEXT_TYPE (&Attributes, DEVICE_CONTEXT);
  Status = WdfDeviceCreate (&DeviceInit, &Attributes, &Device);
  if (!NT_SUCCESS (Status)) {
    return Status;
  }

  Context = A71tContext (Device);
  Context->Device = Device;
  Context->Hw.MmioRead  = A71tMmioRead;
  Context->Hw.MmioWrite = A71tMmioWrite;
  Context->Hw.DelayUs   = A71tDelay;
  Context->Hw.Context   = Context;

  WDF_IO_QUEUE_CONFIG_INIT_DEFAULT_QUEUE (&QueueConfig, WdfIoQueueDispatchParallel);
  QueueConfig.EvtIoInternalDeviceControl = A71tEvtIoInternalDeviceControl;
  Status = WdfIoQueueCreate (Device, &QueueConfig, WDF_NO_OBJECT_ATTRIBUTES, &Context->DefaultQueue);
  if (!NT_SUCCESS (Status)) {
    return Status;
  }

  WDF_IO_QUEUE_CONFIG_INIT (&QueueConfig, WdfIoQueueDispatchManual);
  QueueConfig.PowerManaged = WdfFalse;
  Status = WdfIoQueueCreate (Device, &QueueConfig, WDF_NO_OBJECT_ATTRIBUTES, &Context->PendingQueue);
  if (!NT_SUCCESS (Status)) {
    return Status;
  }

  WDF_TIMER_CONFIG_INIT_PERIODIC (&TimerConfig, A71tTimerFunc, A71T_POLL_MS);
  WDF_OBJECT_ATTRIBUTES_INIT (&Attributes);
  Attributes.ParentObject = Device;
  Status = WdfTimerCreate (&TimerConfig, &Attributes, &Context->Timer);
  if (!NT_SUCCESS (Status)) {
    return Status;
  }

  return STATUS_SUCCESS;
}

NTSTATUS
DriverEntry (
  PDRIVER_OBJECT  DriverObject,
  PUNICODE_STRING RegistryPath)
{
  WDF_DRIVER_CONFIG Config;
  NTSTATUS          Status;

  WDF_DRIVER_CONFIG_INIT (&Config, A71tDeviceAdd);

  Status = WdfDriverCreate (DriverObject, RegistryPath, WDF_NO_OBJECT_ATTRIBUTES, &Config, WDF_NO_HANDLE);
  if (!NT_SUCCESS (Status)) {
    DbgPrint ("A71Touch: WdfDriverCreate failed 0x%08x\n", Status);
  }

  return Status;
}
