#ifndef A71TEST_WDF_H
#define A71TEST_WDF_H

#include "a71test.h"

typedef uint32_t WDF_POWER_DEVICE_STATE;

#define WdfFalse 0
#define WdfTrue 1

typedef struct _WDF_OBJECT_ATTRIBUTES {
  WDFOBJECT ParentObject;
  size_t    ContextSize;
} WDF_OBJECT_ATTRIBUTES, *PWDF_OBJECT_ATTRIBUTES;

typedef struct _WDFCMRESLIST {
  ULONG Count;
  PCM_PARTIAL_RESOURCE_DESCRIPTOR Descriptor;
} *WDFCMRESLIST;

typedef struct _WDF_DRIVER_CONFIG {
  NTSTATUS (*EvtDriverDeviceAdd)(WDFDRIVER Driver, PWDFDEVICE_INIT DeviceInit);
} WDF_DRIVER_CONFIG, *PWDF_DRIVER_CONFIG;

typedef struct _WDF_PNPPOWER_EVENT_CALLBACKS {
  NTSTATUS (*EvtDevicePrepareHardware)(WDFDEVICE Device, WDFCMRESLIST ResourcesRaw, WDFCMRESLIST ResourcesTranslated);
  NTSTATUS (*EvtDeviceReleaseHardware)(WDFDEVICE Device, WDFCMRESLIST ResourcesTranslated);
  NTSTATUS (*EvtDeviceD0Entry)(WDFDEVICE Device, uint32_t PreviousState);
  NTSTATUS (*EvtDeviceD0Exit)(WDFDEVICE Device, uint32_t TargetState);
} WDF_PNPPOWER_EVENT_CALLBACKS, *PWDF_PNPPOWER_EVENT_CALLBACKS;

struct _WDFDEVICE_INIT {
  WDF_PNPPOWER_EVENT_CALLBACKS Callbacks;
};
typedef struct _WDFDEVICE_INIT WDFDEVICE_INIT;

typedef enum _WDF_IO_QUEUE_DISPATCH_TYPE {
  WdfIoQueueDispatchInvalid = 0,
  WdfIoQueueDispatchSequential,
  WdfIoQueueDispatchParallel,
  WdfIoQueueDispatchManual
} WDF_IO_QUEUE_DISPATCH_TYPE;

typedef struct _WDF_IO_QUEUE_CONFIG {
  WDF_IO_QUEUE_DISPATCH_TYPE DispatchType;
  BOOLEAN PowerManaged;
  void (*EvtIoInternalDeviceControl)(WDFQUEUE Queue, WDFREQUEST Request,
                                     size_t OutputBufferLength, size_t InputBufferLength,
                                     ULONG IoControlCode);
} WDF_IO_QUEUE_CONFIG, *PWDF_IO_QUEUE_CONFIG;

typedef struct _WDF_TIMER_CONFIG {
  void (*EvtTimerFunc)(WDFTIMER Timer);
  ULONG Period;
} WDF_TIMER_CONFIG, *PWDF_TIMER_CONFIG;

struct _WDFOBJECT {
  void       *Context;
  WDFOBJECT   Parent;
  uint32_t    Kind;
  void       *Data;

  WDF_PNPPOWER_EVENT_CALLBACKS Callbacks;
  WDF_IO_QUEUE_CONFIG          QueueConfig;
  void                       (*TimerFunc)(WDFTIMER);
  WDFDEVICE                   Device;
  WDFREQUEST                  PendingHead;
  WDFREQUEST                  PendingTail;

  uint8_t                    *OutBuffer;
  size_t                      OutLength;
  size_t                      Information;
  NTSTATUS                    Status;
  uint32_t                    Completed;
  WDFREQUEST                  Next;
};

#define WDF_OBJECT_ATTRIBUTES_INIT(Attributes) \
  do { memset((Attributes), 0, sizeof(*(Attributes))); } while (0)

#define WDF_OBJECT_ATTRIBUTES_INIT_CONTEXT_TYPE(Attributes, Type) \
  do { memset((Attributes), 0, sizeof(*(Attributes))); (Attributes)->ContextSize = sizeof(Type); } while (0)

#define WDF_DRIVER_CONFIG_INIT(Config, EvtDeviceAdd) \
  do { memset((Config), 0, sizeof(*(Config))); (Config)->EvtDriverDeviceAdd = (EvtDeviceAdd); } while (0)

#define WDF_PNPPOWER_EVENT_CALLBACKS_INIT(Callbacks) \
  do { memset((Callbacks), 0, sizeof(*(Callbacks))); } while (0)

#define WDF_IO_QUEUE_CONFIG_INIT_DEFAULT_QUEUE(Config, Type) \
  do { memset((Config), 0, sizeof(*(Config))); (Config)->DispatchType = (Type); } while (0)

#define WDF_IO_QUEUE_CONFIG_INIT(Config, Type) \
  do { memset((Config), 0, sizeof(*(Config))); (Config)->DispatchType = (Type); } while (0)

#define WDF_TIMER_CONFIG_INIT_PERIODIC(Config, Callback, PeriodMs) \
  do { memset((Config), 0, sizeof(*(Config))); (Config)->EvtTimerFunc = (Callback); (Config)->Period = (PeriodMs); } while (0)

#define WDF_REL_TIMEOUT_IN_MS(ms) ((ms))

#define WDF_DECLARE_CONTEXT_TYPE_WITH_NAME(Type, Name) \
  Type *Name(WDFOBJECT Object) { return (Type *)Object->Context; }

void WdfFdoInitSetFilter(PWDFDEVICE_INIT DeviceInit);
void WdfDeviceInitSetPnpPowerEventCallbacks(PWDFDEVICE_INIT DeviceInit,
                                            PWDF_PNPPOWER_EVENT_CALLBACKS Callbacks);
NTSTATUS WdfDeviceCreate(PWDFDEVICE_INIT *DeviceInit,
                         PWDF_OBJECT_ATTRIBUTES Attributes, WDFDEVICE *Device);
NTSTATUS WdfIoQueueCreate(WDFDEVICE Device, PWDF_IO_QUEUE_CONFIG Config,
                          PWDF_OBJECT_ATTRIBUTES Attributes, WDFQUEUE *Queue);
NTSTATUS WdfTimerCreate(PWDF_TIMER_CONFIG Config, PWDF_OBJECT_ATTRIBUTES Attributes,
                        WDFTIMER *Timer);
WDFOBJECT WdfTimerGetParentObject(WDFTIMER Timer);
void WdfTimerStart(WDFTIMER Timer, ULONG Timeout);
BOOLEAN WdfTimerStop(WDFTIMER Timer, BOOLEAN Wait);
WDFDEVICE WdfIoQueueGetDevice(WDFQUEUE Queue);
NTSTATUS WdfDriverCreate(PDRIVER_OBJECT DriverObject, PUNICODE_STRING RegistryPath,
                         PWDF_OBJECT_ATTRIBUTES Attributes, PWDF_DRIVER_CONFIG Config,
                         WDFDRIVER *Driver);
NTSTATUS WdfRequestRetrieveOutputBuffer(WDFREQUEST Request, size_t MinimumRequiredSize,
                                        PVOID *Buffer, size_t *BufferLength);
void WdfRequestCompleteWithInformation(WDFREQUEST Request, NTSTATUS Status, size_t Information);
void WdfRequestComplete(WDFREQUEST Request, NTSTATUS Status);
NTSTATUS WdfRequestForwardToIoQueue(WDFREQUEST Request, WDFQUEUE Queue);
NTSTATUS WdfIoQueueRetrieveNextRequest(WDFQUEUE Queue, WDFREQUEST *Request);
ULONG WdfCmResourceListGetCount(WDFCMRESLIST List);
PCM_PARTIAL_RESOURCE_DESCRIPTOR WdfCmResourceListGetDescriptor(WDFCMRESLIST List, ULONG Index);

WDF_PNPPOWER_EVENT_CALLBACKS *A71TestDeviceCallbacks(WDFDEVICE Device);
WDF_IO_QUEUE_CONFIG *A71TestQueueConfig(WDFQUEUE Queue);
void A71TestSetRequestBuffer(WDFREQUEST Request, uint8_t *Buffer, size_t Length);
size_t A71TestRequestInformation(WDFREQUEST Request);
NTSTATUS A71TestRequestStatus(WDFREQUEST Request);
uint32_t A71TestRequestCompleted(WDFREQUEST Request);
void A71TestSetTimerCallback(WDFTIMER Timer, void (*Callback)(WDFTIMER));
WDFDEVICE A71TestLastDevice(void);

#endif
