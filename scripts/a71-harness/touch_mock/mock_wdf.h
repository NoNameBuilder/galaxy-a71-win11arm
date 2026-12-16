/*
 * Host-side stand-in for the WDK/WDF headers used by A71Touch.c.
 *
 * H40 compiles the real windrv/A71Touch/A71Touch.c, Transport.c and Report.c
 * with the host compiler against this mock WDK. It drives DriverEntry,
 * EvtDriverDeviceAdd, the PnP power callbacks, the poll timer and the HID
 * IOCTL handler with a small KMDF shim and a simulated TLMM/I2C controller.
 * This is not a Windows kernel emulator: it only models the calls A71Touch.c
 * makes and the hardware effects they produce.
 */
#ifndef A71_TOUCH_MOCK_WDF_H
#define A71_TOUCH_MOCK_WDF_H

#include <stddef.h>
#include <stdint.h>
#include <string.h>

typedef uint8_t  UCHAR, BYTE, *PUCHAR;
typedef uint16_t USHORT, WORD, *PUSHORT;
typedef uint32_t ULONG, UINT, DWORD, *PULONG;
typedef uint8_t UINT8;
typedef uint16_t UINT16;
typedef uint32_t UINT32;
typedef uint64_t UINT64;
typedef uintptr_t ULONG_PTR;
typedef intptr_t LONG_PTR;
typedef int32_t  LONG, NTSTATUS;
typedef int64_t  LONGLONG;
typedef uint64_t ULONGLONG, DWORD64;
typedef uint8_t  BOOLEAN;
typedef void     VOID;
typedef void    *PVOID, *LPVOID;
typedef const void *PCVOID;
typedef const char *PCSTR;
typedef wchar_t  WCHAR;

typedef struct _UNICODE_STRING {
  USHORT Length;
  USHORT MaximumLength;
  WCHAR  *Buffer;
} UNICODE_STRING, *PUNICODE_STRING;

typedef struct _DRIVER_OBJECT { int Unused; } DRIVER_OBJECT, *PDRIVER_OBJECT;

#ifndef TRUE
#define TRUE 1
#endif
#ifndef FALSE
#define FALSE 0
#endif
#ifndef NULL
#define NULL ((void *)0)
#endif

#define NT_SUCCESS(Status) (((NTSTATUS)(Status)) >= 0)
#define UNREFERENCED_PARAMETER(Parameter) ((void)(Parameter))

#define STATUS_SUCCESS                      ((NTSTATUS)0x00000000)
#define STATUS_UNSUCCESSFUL                 ((NTSTATUS)0xC0000001)
#define STATUS_INVALID_DEVICE_REQUEST       ((NTSTATUS)0xC0000010)
#define STATUS_BUFFER_TOO_SMALL             ((NTSTATUS)0xC0000023)
#define STATUS_INSUFFICIENT_RESOURCES       ((NTSTATUS)0xC000009A)
#define STATUS_DEVICE_NOT_READY             ((NTSTATUS)0xC00000A3)
#define STATUS_NOT_SUPPORTED                ((NTSTATUS)0xC00000BB)
#define STATUS_DEVICE_CONFIGURATION_ERROR   ((NTSTATUS)0xC0000182)
#define STATUS_WDF_NO_DATA                  ((NTSTATUS)0xE0000001u)

typedef union _PHYSICAL_ADDRESS {
  LONGLONG QuadPart;
  struct {
    ULONG LowPart;
    LONG  HighPart;
  };
} PHYSICAL_ADDRESS, *PPHYSICAL_ADDRESS;

/* Cache type argument to MmMapIoSpace: the driver always passes MmNonCached. */
#define MmNonCached 0

#define CmResourceTypeNull       0
#define CmResourceTypePort       1
#define CmResourceTypeInterrupt  2
#define CmResourceTypeMemory     3

typedef struct _CM_PARTIAL_RESOURCE_DESCRIPTOR {
  UCHAR  Type;
  UCHAR  ShareDisposition;
  USHORT Flags;
  union {
    struct {
      PHYSICAL_ADDRESS Start;
      ULONG Length;
    } Memory;
    struct {
      ULONG Level;
      ULONG Vector;
    } Interrupt;
    struct {
      PHYSICAL_ADDRESS Start;
      ULONG Length;
    } Generic;
  } u;
} CM_PARTIAL_RESOURCE_DESCRIPTOR, *PCM_PARTIAL_RESOURCE_DESCRIPTOR;

#define HID_HID_DESCRIPTOR_TYPE       0x21
#define HID_REPORT_DESCRIPTOR_TYPE    0x22

#pragma pack(push, 1)
typedef struct _HID_DESCRIPTOR {
  UCHAR  bLength;
  UCHAR  bDescriptorType;
  USHORT bcdHID;
  UCHAR  bCountry;
  UCHAR  bNumDescriptors;
  struct _HID_DESCRIPTOR_DESC_LIST {
    UCHAR  bReportType;
    USHORT wReportLength;
  } DescriptorList[1];
} HID_DESCRIPTOR, *PHID_DESCRIPTOR;
#pragma pack(pop)

typedef struct _HID_DEVICE_ATTRIBUTES {
  ULONG  Size;
  USHORT VendorID;
  USHORT ProductID;
  USHORT VersionNumber;
  USHORT Reserved[11];
} HID_DEVICE_ATTRIBUTES, *PHID_DEVICE_ATTRIBUTES;

#define METHOD_BUFFERED   0
#define METHOD_IN_DIRECT  1
#define METHOD_OUT_DIRECT 2
#define METHOD_NEITHER    3
#define FILE_ANY_ACCESS   0
#define FILE_DEVICE_KEYBOARD 0x0000000BUL

#define CTL_CODE(DeviceType, Function, Method, Access) \
  (((DeviceType) << 16) | ((Access) << 14) | ((Function) << 2) | (Method))
#define HID_CTL_CODE(id)     CTL_CODE(FILE_DEVICE_KEYBOARD, (id), METHOD_NEITHER, FILE_ANY_ACCESS)
#define HID_IN_CTL_CODE(id)  CTL_CODE(FILE_DEVICE_KEYBOARD, (id), METHOD_IN_DIRECT, FILE_ANY_ACCESS)
#define HID_OUT_CTL_CODE(id) CTL_CODE(FILE_DEVICE_KEYBOARD, (id), METHOD_OUT_DIRECT, FILE_ANY_ACCESS)

#define IOCTL_HID_GET_DEVICE_DESCRIPTOR          HID_CTL_CODE(0)
#define IOCTL_HID_GET_REPORT_DESCRIPTOR          HID_CTL_CODE(1)
#define IOCTL_HID_READ_REPORT                    HID_CTL_CODE(2)
#define IOCTL_HID_WRITE_REPORT                   HID_CTL_CODE(3)
#define IOCTL_HID_GET_STRING                     HID_CTL_CODE(4)
#define IOCTL_HID_GET_INDEXED_STRING             HID_OUT_CTL_CODE(120)
#define IOCTL_HID_ACTIVATE_DEVICE                HID_CTL_CODE(7)
#define IOCTL_HID_DEACTIVATE_DEVICE              HID_CTL_CODE(8)
#define IOCTL_HID_GET_DEVICE_ATTRIBUTES          HID_CTL_CODE(9)
#define IOCTL_HID_SEND_IDLE_NOTIFICATION_REQUEST HID_CTL_CODE(10)
#define IOCTL_HID_GET_FEATURE                    HID_OUT_CTL_CODE(100)
#define IOCTL_GET_PHYSICAL_DESCRIPTOR            HID_OUT_CTL_CODE(102)
#define IOCTL_HID_GET_INPUT_REPORT               HID_OUT_CTL_CODE(104)
#define IOCTL_HID_SET_FEATURE                    HID_IN_CTL_CODE(100)
#define IOCTL_HID_SET_OUTPUT_REPORT              HID_IN_CTL_CODE(101)

/* ---- WDF handles and object state ---------------------------------------- */

struct MOCK_WDF_OBJECT;
typedef struct MOCK_WDF_OBJECT *WDFOBJECT;
typedef struct MOCK_WDF_OBJECT *WDFDEVICE;
typedef struct MOCK_WDF_OBJECT *WDFDRIVER;
typedef struct MOCK_WDF_OBJECT *WDFQUEUE;
typedef struct MOCK_WDF_OBJECT *WDFREQUEST;
typedef struct MOCK_WDF_OBJECT *WDFTIMER;
typedef struct MOCK_WDF_OBJECT *WDFCMRESLIST;
typedef struct MOCK_WDF_OBJECT *PWDFDEVICE_INIT;

#define WDF_NO_OBJECT_ATTRIBUTES ((PWDF_OBJECT_ATTRIBUTES)NULL)
#define WDF_NO_HANDLE            ((void *)NULL)
#define WDF_REL_TIMEOUT_IN_MS(ms) ((LONGLONG)(ms) * -10000LL)

typedef enum _WDF_POWER_DEVICE_STATE {
  WdfPowerDeviceInvalid = 0,
  WdfPowerDeviceD1 = 1,
  WdfPowerDeviceD2 = 2,
  WdfPowerDeviceD3 = 3,
  WdfPowerDeviceD3Final = 4
} WDF_POWER_DEVICE_STATE;

typedef enum _WDF_IO_QUEUE_DISPATCH_TYPE {
  WdfIoQueueDispatchInvalid = 0,
  WdfIoQueueDispatchSequential = 1,
  WdfIoQueueDispatchParallel = 2,
  WdfIoQueueDispatchManual = 3
} WDF_IO_QUEUE_DISPATCH_TYPE;

typedef enum _WDF_TRI_STATE {
  WdfFalse = 0,
  WdfTrue = 1,
  WdfUseDefault = 2
} WDF_TRI_STATE;

typedef VOID (*PFN_WDF_TIMER)(WDFTIMER Timer);
typedef VOID (*PFN_WDF_IO_QUEUE_IO_INTERNAL_DEVICE_CONTROL)(
  WDFQUEUE Queue, WDFREQUEST Request, size_t OutputBufferLength,
  size_t InputBufferLength, ULONG IoControlCode);
typedef NTSTATUS (*PFN_WDF_DEVICE_PREPARE_HARDWARE)(
  WDFDEVICE Device, WDFCMRESLIST ResourcesRaw, WDFCMRESLIST ResourcesTranslated);
typedef NTSTATUS (*PFN_WDF_DEVICE_RELEASE_HARDWARE)(
  WDFDEVICE Device, WDFCMRESLIST ResourcesTranslated);
typedef NTSTATUS (*PFN_WDF_DEVICE_D0_ENTRY)(
  WDFDEVICE Device, WDF_POWER_DEVICE_STATE PreviousState);
typedef NTSTATUS (*PFN_WDF_DEVICE_D0_EXIT)(
  WDFDEVICE Device, WDF_POWER_DEVICE_STATE TargetState);
typedef NTSTATUS (*PFN_WDF_DRIVER_DEVICE_ADD)(
  WDFDRIVER Driver, PWDFDEVICE_INIT DeviceInit);

typedef struct _WDF_OBJECT_ATTRIBUTES {
  ULONG   Size;
  WDFOBJECT ParentObject;
  size_t  ContextSize;
} WDF_OBJECT_ATTRIBUTES, *PWDF_OBJECT_ATTRIBUTES;

typedef struct _WDF_PNPPOWER_EVENT_CALLBACKS {
  ULONG Size;
  PFN_WDF_DEVICE_PREPARE_HARDWARE EvtDevicePrepareHardware;
  PFN_WDF_DEVICE_RELEASE_HARDWARE EvtDeviceReleaseHardware;
  PFN_WDF_DEVICE_D0_ENTRY       EvtDeviceD0Entry;
  PFN_WDF_DEVICE_D0_EXIT        EvtDeviceD0Exit;
} WDF_PNPPOWER_EVENT_CALLBACKS, *PWDF_PNPPOWER_EVENT_CALLBACKS;

typedef struct _WDF_IO_QUEUE_CONFIG {
  ULONG Size;
  WDF_IO_QUEUE_DISPATCH_TYPE DispatchType;
  WDF_TRI_STATE PowerManaged;
  PFN_WDF_IO_QUEUE_IO_INTERNAL_DEVICE_CONTROL EvtIoInternalDeviceControl;
} WDF_IO_QUEUE_CONFIG, *PWDF_IO_QUEUE_CONFIG;

typedef struct _WDF_TIMER_CONFIG {
  ULONG Size;
  PFN_WDF_TIMER EvtTimerFunc;
  ULONG Period;
} WDF_TIMER_CONFIG, *PWDF_TIMER_CONFIG;

typedef struct _WDF_DRIVER_CONFIG {
  ULONG Size;
  PFN_WDF_DRIVER_DEVICE_ADD EvtDriverDeviceAdd;
} WDF_DRIVER_CONFIG, *PWDF_DRIVER_CONFIG;

#define WDF_PNPPOWER_EVENT_CALLBACKS_INIT(Callbacks) \
  do { memset((Callbacks), 0, sizeof (*(Callbacks))); \
       (Callbacks)->Size = (ULONG)sizeof (*(Callbacks)); } while (0)

#define WDF_OBJECT_ATTRIBUTES_INIT(Attributes) \
  do { memset((Attributes), 0, sizeof (*(Attributes))); \
       (Attributes)->Size = (ULONG)sizeof (*(Attributes)); } while (0)

#define WDF_OBJECT_ATTRIBUTES_INIT_CONTEXT_TYPE(Attributes, Type) \
  do { memset((Attributes), 0, sizeof (*(Attributes))); \
       (Attributes)->Size = (ULONG)sizeof (*(Attributes)); \
       (Attributes)->ContextSize = sizeof (Type); } while (0)

#define WDF_IO_QUEUE_CONFIG_INIT_DEFAULT_QUEUE(_Config, _Dispatch) \
  do { memset((_Config), 0, sizeof (*(_Config))); \
       (_Config)->Size = (ULONG)sizeof (*(_Config)); \
       (_Config)->DispatchType = (_Dispatch); \
       (_Config)->PowerManaged = WdfTrue; } while (0)

#define WDF_IO_QUEUE_CONFIG_INIT(_Config, _Dispatch) \
  do { memset((_Config), 0, sizeof (*(_Config))); \
       (_Config)->Size = (ULONG)sizeof (*(_Config)); \
       (_Config)->DispatchType = (_Dispatch); } while (0)

#define WDF_TIMER_CONFIG_INIT_PERIODIC(Config, Callback, PeriodMs) \
  do { memset((Config), 0, sizeof (*(Config))); \
       (Config)->Size = (ULONG)sizeof (*(Config)); \
       (Config)->EvtTimerFunc = (Callback); \
       (Config)->Period = (PeriodMs); } while (0)

#define WDF_DRIVER_CONFIG_INIT(Config, AddCallback) \
  do { memset((Config), 0, sizeof (*(Config))); \
       (Config)->Size = (ULONG)sizeof (*(Config)); \
       (Config)->EvtDriverDeviceAdd = (AddCallback); } while (0)

/* ---- WDF calls implemented by the mock ----------------------------------- */

NTSTATUS WdfDriverCreate (PDRIVER_OBJECT DriverObject, PUNICODE_STRING RegistryPath,
                          PWDF_OBJECT_ATTRIBUTES DriverAttributes,
                          PWDF_DRIVER_CONFIG DriverConfig, WDFDRIVER *Driver);
VOID WdfFdoInitSetFilter (PWDFDEVICE_INIT DeviceInit);
VOID WdfDeviceInitSetPnpPowerEventCallbacks (PWDFDEVICE_INIT DeviceInit,
                                             PWDF_PNPPOWER_EVENT_CALLBACKS Callbacks);
NTSTATUS WdfDeviceCreate (PWDFDEVICE_INIT *DeviceInit,
                          PWDF_OBJECT_ATTRIBUTES DeviceAttributes,
                          WDFDEVICE *Device);
NTSTATUS WdfIoQueueCreate (WDFDEVICE Device, PWDF_IO_QUEUE_CONFIG Config,
                           PWDF_OBJECT_ATTRIBUTES QueueAttributes, WDFQUEUE *Queue);
NTSTATUS WdfTimerCreate (PWDF_TIMER_CONFIG Config, PWDF_OBJECT_ATTRIBUTES Attributes,
                         WDFTIMER *Timer);
VOID WdfTimerStart (WDFTIMER Timer, LONGLONG DueTime);
BOOLEAN WdfTimerStop (WDFTIMER Timer, BOOLEAN Wait);
WDFDEVICE WdfIoQueueGetDevice (WDFQUEUE Queue);
WDFOBJECT WdfTimerGetParentObject (WDFTIMER Timer);
NTSTATUS WdfIoQueueRetrieveNextRequest (WDFQUEUE Queue, WDFREQUEST *Request);
NTSTATUS WdfRequestRetrieveOutputBuffer (WDFREQUEST Request, size_t MinimumRequiredSize,
                                        PVOID *Buffer, size_t *Length);
VOID WdfRequestComplete (WDFREQUEST Request, NTSTATUS Status);
VOID WdfRequestCompleteWithInformation (WDFREQUEST Request, NTSTATUS Status,
                                        ULONG_PTR Information);
NTSTATUS WdfRequestForwardToIoQueue (WDFREQUEST Request, WDFQUEUE Queue);
ULONG WdfCmResourceListGetCount (WDFCMRESLIST List);
PCM_PARTIAL_RESOURCE_DESCRIPTOR WdfCmResourceListGetDescriptor (WDFCMRESLIST List,
                                                                ULONG Index);

/* Kernel support used by the driver. */
PVOID MmMapIoSpace (PHYSICAL_ADDRESS PhysicalAddress, size_t NumberOfBytes, ULONG CacheType);
VOID MmUnmapIoSpace (PVOID BaseAddress, size_t NumberOfBytes);
VOID KeStallExecutionProcessor (ULONG MicroSeconds);
VOID DbgPrint (const char *Format, ...);
ULONG mock_mmio_read (PVOID Address);
VOID mock_mmio_write (PVOID Address, ULONG Value);

void *mock_context (WDFOBJECT Object);

#define WDF_DECLARE_CONTEXT_TYPE_WITH_NAME(Type, Function) \
  static inline Type *Function (WDFOBJECT Object) { \
    return (Type *)mock_context (Object); \
  }

#define RtlZeroMemory(Destination, Length) memset ((Destination), 0, (Length))
#define RtlCopyMemory(Destination, Source, Length) memcpy ((Destination), (Source), (Length))
#define RtlEqualMemory(a, b, n) (memcmp ((a), (b), (n)) == 0)

#define READ_REGISTER_ULONG(Address) mock_mmio_read ((PVOID)(Address))
#define WRITE_REGISTER_ULONG(Address, Value) \
  mock_mmio_write ((PVOID)(Address), (ULONG)(Value))

/* ---- mock test controls (used by mock_main.c) ----------------------------- */

void mock_reset (void);
void mock_set_initial_avdd_on (int on);
void mock_set_hw_register (ULONG Address, ULONG Value);
void mock_set_slave_down (int down);
void mock_set_read_nack (int count);
void mock_set_attention_force_low (int low);
int  mock_push_event (const UCHAR Event[16]);
int  mock_events_pending (void);
int  mock_hw_cmd_count (UCHAR Command);
int  mock_hw_nacks (void);
uint32_t mock_hw_reg_read_raw (ULONG Address);
uint32_t mock_hw_last_write_value (ULONG Address);
int  mock_hw_write_count (ULONG Address);
int  mock_hw_clear_count (void);
int  mock_hw_sense_count (void);
uint64_t mock_delay_total_us (void);
uint64_t mock_delay_at_first_sense (void);
int  mock_mmio_writes (void);

void mock_fail_driver_create (int fail);
void mock_fail_device_create (int fail);
void mock_fail_queue_at (int call);
void mock_fail_timer_create (int fail);
void mock_fail_maps_at (int call);
void mock_fail_retrieve_next (int fail);
void mock_fail_forward (int fail);

int  mock_driver_create_calls (void);
int  mock_add_device_calls (void);
NTSTATUS mock_deliver_add_device (void);
int  mock_device_exists (void);
int  mock_device_is_filter (void);
int  mock_callbacks_present (void);
int  mock_context_size (void);
int  mock_queue_count (void);
int  mock_default_queue_parallel (void);
int  mock_pending_queue_manual (void);
int  mock_pending_queue_power_managed (void);
int  mock_timer_exists (void);
int  mock_timer_started (void);
LONGLONG mock_timer_due (void);
int  mock_timer_start_calls (void);
int  mock_timer_stop_calls (void);
int  mock_timer_stop_wait (void);
int  mock_timer_fire (void);

void mock_resources_clear (void);
void mock_resources_add_memory (uint64_t Address, size_t Length);
void mock_resources_add_other (ULONG Type);
NTSTATUS mock_prepare_hardware (void);
NTSTATUS mock_release_hardware (void);
NTSTATUS mock_d0_entry (void);
NTSTATUS mock_d0_exit (void);

int  mock_map_calls (void);
int  mock_unmap_calls (void);
int  mock_maps_active (void);
uint64_t mock_map_phys_at (int Index);
size_t mock_map_len_at (int Index);
int  mock_map_active_at (int Index);

WDFREQUEST mock_request_new (size_t OutputCapacity);
int  mock_dispatch_ioctl (WDFREQUEST Request, ULONG IoControlCode);
int  mock_request_completed (WDFREQUEST Request);
NTSTATUS mock_request_status (WDFREQUEST Request);
size_t mock_request_info (WDFREQUEST Request);
const UCHAR *mock_request_buffer (WDFREQUEST Request);
size_t mock_request_capacity (WDFREQUEST Request);
int  mock_request_complete_calls (WDFREQUEST Request);
int  mock_pending_count (void);
int  mock_pending_has (WDFREQUEST Request);
int  mock_retrieve_calls (void);

#endif /* A71_TOUCH_MOCK_WDF_H */
