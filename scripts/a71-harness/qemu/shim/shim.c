/* Minimal WDF/HAL/WDM shim used only by the QEMU driver harnesses. */
#include "ntddk.h"
#include "wdf.h"
#include "hidport.h"

static WDFDEVICE gA71TestLastDevice;

enum {
  A71_OBJ_DEVICE = 1,
  A71_OBJ_QUEUE,
  A71_OBJ_TIMER,
  A71_OBJ_DRIVER,
  A71_OBJ_REQUEST
};

void
WdfFdoInitSetFilter (
  PWDFDEVICE_INIT DeviceInit)
{
  (void)DeviceInit;
}

void
WdfDeviceInitSetPnpPowerEventCallbacks (
  PWDFDEVICE_INIT DeviceInit,
  PWDF_PNPPOWER_EVENT_CALLBACKS Callbacks)
{
  if (DeviceInit != NULL && Callbacks != NULL) {
    DeviceInit->Callbacks = *Callbacks;
  }
}

NTSTATUS
WdfDeviceCreate (
  PWDFDEVICE_INIT *DeviceInit,
  PWDF_OBJECT_ATTRIBUTES Attributes,
  WDFDEVICE *Device)
{
  WDFOBJECT Object;
  size_t   Size = sizeof(struct _WDFOBJECT);

  if (Device == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }

  if (Attributes != NULL) {
    Size += Attributes->ContextSize;
  }

  Object = (WDFOBJECT)A71TestAlloc(Size);
  if (Object == NULL) {
    return STATUS_INSUFFICIENT_RESOURCES;
  }
  memset(Object, 0, Size);
  Object->Kind = A71_OBJ_DEVICE;
  Object->Context = (void *)(Object + 1);
  if (DeviceInit != NULL && *DeviceInit != NULL) {
    Object->Callbacks = (*DeviceInit)->Callbacks;
  }
  *Device = Object;
  gA71TestLastDevice = Object;
  return STATUS_SUCCESS;
}

NTSTATUS
WdfIoQueueCreate (
  WDFDEVICE Device,
  PWDF_IO_QUEUE_CONFIG Config,
  PWDF_OBJECT_ATTRIBUTES Attributes,
  WDFQUEUE *Queue)
{
  WDFOBJECT Object;

  (void)Attributes;
  if (Device == NULL || Config == NULL || Queue == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }

  Object = (WDFOBJECT)A71TestAlloc(sizeof(struct _WDFOBJECT));
  if (Object == NULL) {
    return STATUS_INSUFFICIENT_RESOURCES;
  }
  memset(Object, 0, sizeof(struct _WDFOBJECT));
  Object->Kind = A71_OBJ_QUEUE;
  Object->Device = Device;
  Object->QueueConfig = *Config;
  *Queue = Object;
  return STATUS_SUCCESS;
}

NTSTATUS
WdfTimerCreate (
  PWDF_TIMER_CONFIG Config,
  PWDF_OBJECT_ATTRIBUTES Attributes,
  WDFTIMER *Timer)
{
  WDFOBJECT Object;

  if (Config == NULL || Timer == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }

  Object = (WDFOBJECT)A71TestAlloc(sizeof(struct _WDFOBJECT));
  if (Object == NULL) {
    return STATUS_INSUFFICIENT_RESOURCES;
  }
  memset(Object, 0, sizeof(struct _WDFOBJECT));
  Object->Kind = A71_OBJ_TIMER;
  Object->TimerFunc = Config->EvtTimerFunc;
  Object->Parent = Attributes ? Attributes->ParentObject : NULL;
  *Timer = Object;
  return STATUS_SUCCESS;
}

WDFOBJECT
WdfTimerGetParentObject (
  WDFTIMER Timer)
{
  return Timer ? Timer->Parent : NULL;
}

void
WdfTimerStart (
  WDFTIMER Timer,
  ULONG Timeout)
{
  (void)Timer;
  (void)Timeout;
}

BOOLEAN
WdfTimerStop (
  WDFTIMER Timer,
  BOOLEAN Wait)
{
  (void)Timer;
  (void)Wait;
  return 1;
}

WDFDEVICE
WdfIoQueueGetDevice (
  WDFQUEUE Queue)
{
  return Queue ? Queue->Device : NULL;
}

NTSTATUS
WdfDriverCreate (
  PDRIVER_OBJECT DriverObject,
  PUNICODE_STRING RegistryPath,
  PWDF_OBJECT_ATTRIBUTES Attributes,
  PWDF_DRIVER_CONFIG Config,
  WDFDRIVER *Driver)
{
  (void)DriverObject;
  (void)RegistryPath;
  (void)Attributes;
  (void)Config;
  if (Driver != NULL) {
    *Driver = NULL;
  }
  return STATUS_SUCCESS;
}

NTSTATUS
WdfRequestRetrieveOutputBuffer (
  WDFREQUEST Request,
  size_t MinimumRequiredSize,
  PVOID *Buffer,
  size_t *BufferLength)
{
  if (Request == NULL || Request->OutBuffer == NULL || Request->OutLength < MinimumRequiredSize) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  if (Buffer != NULL) {
    *Buffer = Request->OutBuffer;
  }
  if (BufferLength != NULL) {
    *BufferLength = Request->OutLength;
  }
  return STATUS_SUCCESS;
}

void
WdfRequestCompleteWithInformation (
  WDFREQUEST Request,
  NTSTATUS Status,
  size_t Information)
{
  if (Request != NULL) {
    Request->Status = Status;
    Request->Information = Information;
    Request->Completed = 1;
  }
}

void
WdfRequestComplete (
  WDFREQUEST Request,
  NTSTATUS Status)
{
  WdfRequestCompleteWithInformation(Request, Status, 0);
}

NTSTATUS
WdfRequestForwardToIoQueue (
  WDFREQUEST Request,
  WDFQUEUE Queue)
{
  if (Request == NULL || Queue == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  Request->Next = NULL;
  if (Queue->PendingTail != NULL) {
    Queue->PendingTail->Next = Request;
  } else {
    Queue->PendingHead = Request;
  }
  Queue->PendingTail = Request;
  return STATUS_SUCCESS;
}

NTSTATUS
WdfIoQueueRetrieveNextRequest (
  WDFQUEUE Queue,
  WDFREQUEST *Request)
{
  WDFREQUEST Head;

  if (Queue == NULL || Request == NULL || Queue->PendingHead == NULL) {
    return STATUS_UNSUCCESSFUL;
  }
  Head = Queue->PendingHead;
  Queue->PendingHead = Head->Next;
  if (Queue->PendingHead == NULL) {
    Queue->PendingTail = NULL;
  }
  Head->Next = NULL;
  *Request = Head;
  return STATUS_SUCCESS;
}

ULONG
WdfCmResourceListGetCount (
  WDFCMRESLIST List)
{
  return List ? List->Count : 0;
}

PCM_PARTIAL_RESOURCE_DESCRIPTOR
WdfCmResourceListGetDescriptor (
  WDFCMRESLIST List,
  ULONG Index)
{
  if (List == NULL || Index >= List->Count) {
    return NULL;
  }
  return &List->Descriptor[Index];
}

PVOID
MmMapIoSpace (
  PHYSICAL_ADDRESS PhysicalAddress,
  size_t NumberOfBytes,
  ULONG CacheType)
{
  (void)NumberOfBytes;
  (void)CacheType;
  return (PVOID)(uintptr_t)PhysicalAddress.QuadPart;
}

void
MmUnmapIoSpace (
  PVOID BaseAddress,
  size_t NumberOfBytes)
{
  (void)BaseAddress;
  (void)NumberOfBytes;
}

/* Test-only accessors, not part of WDF. */
WDF_PNPPOWER_EVENT_CALLBACKS *
A71TestDeviceCallbacks (
  WDFDEVICE Device)
{
  return Device ? &Device->Callbacks : NULL;
}

WDF_IO_QUEUE_CONFIG *
A71TestQueueConfig (
  WDFQUEUE Queue)
{
  return Queue ? &Queue->QueueConfig : NULL;
}

void
A71TestSetRequestBuffer (
  WDFREQUEST Request,
  uint8_t *Buffer,
  size_t Length)
{
  if (Request != NULL) {
    Request->OutBuffer = Buffer;
    Request->OutLength = Length;
    Request->Completed = 0;
    Request->Information = 0;
    Request->Status = 0;
  }
}

size_t
A71TestRequestInformation (
  WDFREQUEST Request)
{
  return Request ? Request->Information : 0;
}

NTSTATUS
A71TestRequestStatus (
  WDFREQUEST Request)
{
  return Request ? Request->Status : STATUS_INVALID_DEVICE_REQUEST;
}

uint32_t
A71TestRequestCompleted (
  WDFREQUEST Request)
{
  return Request ? Request->Completed : 0;
}

void
A71TestSetTimerCallback (
  WDFTIMER Timer,
  void (*Callback)(WDFTIMER))
{
  if (Timer != NULL) {
    Timer->TimerFunc = Callback;
  }
}

WDFDEVICE
A71TestLastDevice (
  void)
{
  return gA71TestLastDevice;
}
