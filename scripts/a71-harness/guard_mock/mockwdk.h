/*
 * Minimal host-side stand-in for the WDK kernel headers used by A71Guard.c.
 *
 * H38 compiles the real windrv/A71Guard/A71Guard.c (and GuardCore.c) with the
 * host compiler against these declarations, then drives DriverEntry,
 * AddDevice and the dispatch functions with fake IRPs/SRBs. The point is to
 * exercise the driver's actual dispatch and completion code on the host, not
 * to reproduce the Windows kernel ABI. Constants that the driver embeds or
 * compares (statuses, SRB flags/status, storage IOCTL) use their real WDK
 * values so the mock agrees with A71Guard.sys.
 *
 * Compiled with -fshort-wchar so L"..." is a 16-bit UNICODE_STRING buffer.
 */
#ifndef A71_GUARD_MOCKWDK_H
#define A71_GUARD_MOCKWDK_H

#include <stdint.h>
#include <stddef.h>
#include <string.h>

typedef uint8_t  UCHAR;
typedef uint16_t USHORT;
typedef uint8_t *PUCHAR;
typedef uint32_t ULONG;
typedef uintptr_t ULONG_PTR;
typedef int32_t  NTSTATUS;
typedef uint8_t  KIRQL;
typedef void VOID, *PVOID, *HANDLE;
typedef NTSTATUS *PNTSTATUS;
#define IN
#define OUT
typedef uintptr_t KSPIN_LOCK;
typedef KSPIN_LOCK *PKSPIN_LOCK;
typedef KIRQL *PKIRQL;
typedef uint8_t  BOOLEAN;
typedef BOOLEAN *PBOOLEAN;
typedef wchar_t  WCHAR;
typedef WCHAR   *PWSTR;
typedef const WCHAR *PCWSTR;

#ifndef TRUE
#define TRUE 1
#endif
#ifndef FALSE
#define FALSE 0
#endif

typedef struct _UNICODE_STRING {
  USHORT Length;
  USHORT MaximumLength;
  PWSTR  Buffer;
} UNICODE_STRING, *PUNICODE_STRING;

typedef struct _LIST_ENTRY {
  struct _LIST_ENTRY *Flink;
  struct _LIST_ENTRY *Blink;
} LIST_ENTRY, *PLIST_ENTRY;

typedef struct _DEVICE_OBJECT DEVICE_OBJECT, *PDEVICE_OBJECT;
typedef struct _DRIVER_OBJECT DRIVER_OBJECT, *PDRIVER_OBJECT;
typedef struct _IRP IRP, *PIRP;
typedef struct _IO_STACK_LOCATION IO_STACK_LOCATION, *PIO_STACK_LOCATION;
typedef struct _SCSI_REQUEST_BLOCK SCSI_REQUEST_BLOCK, *PSCSI_REQUEST_BLOCK;
typedef struct _DRIVER_EXTENSION DRIVER_EXTENSION, *PDRIVER_EXTENSION;

typedef NTSTATUS (*PDRIVER_DISPATCH)(PDEVICE_OBJECT, PIRP);
typedef NTSTATUS (*PDRIVER_ADD_DEVICE)(PDRIVER_OBJECT, PDEVICE_OBJECT);
typedef void (*PDRIVER_UNLOAD)(PDRIVER_OBJECT);
typedef NTSTATUS (*PIO_COMPLETION_ROUTINE)(PDEVICE_OBJECT, PIRP, void *);

#define NT_SUCCESS(Status) (((NTSTATUS)(Status)) >= 0)
#define UNREFERENCED_PARAMETER(P) ((void)(P))

#define STATUS_SUCCESS                   ((NTSTATUS)0x00000000L)
#define STATUS_INVALID_DEVICE_REQUEST    ((NTSTATUS)0xC0000010L)
#define STATUS_INVALID_PARAMETER         ((NTSTATUS)0xC000000DL)
#define STATUS_NO_SUCH_DEVICE            ((NTSTATUS)0xC000000EL)
#define STATUS_ACCESS_DENIED             ((NTSTATUS)0xC0000022L)
#define STATUS_BUFFER_TOO_SMALL          ((NTSTATUS)0xC0000023L)
#define STATUS_OBJECT_NAME_NOT_FOUND     ((NTSTATUS)0xC0000034L)
#define STATUS_OBJECT_NAME_COLLISION     ((NTSTATUS)0xC0000035L)
#define STATUS_MEDIA_WRITE_PROTECTED     ((NTSTATUS)0xC00000A2L)

#define FILE_DEVICE_DISK                  0x00000007UL
#define FILE_DEVICE_UNKNOWN               0x00000022UL
#define FILE_DEVICE_SECURE_OPEN           0x00000100UL
#define DO_BUFFERED_IO                    0x00000004UL
#define DO_DIRECT_IO                      0x00000010UL
#define DO_DEVICE_INITIALIZING            0x00000080UL
#define DO_POWER_PAGABLE                  0x00002000UL

#define IRP_MJ_CREATE                     0x00
#define IRP_MJ_CLOSE                      0x02
#define IRP_MJ_FLUSH_BUFFERS              0x09
#define IRP_MJ_DEVICE_CONTROL             0x0E
#define IRP_MJ_SCSI                       0x0F
#define IRP_MJ_CLEANUP                    0x12
#define IRP_MJ_POWER                      0x16
#define IRP_MJ_PNP                        0x1B
#define IRP_MJ_MAXIMUM_FUNCTION           0x1B

#define IRP_MN_START_DEVICE               0x00
#define IRP_MN_REMOVE_DEVICE              0x02

#define IO_NO_INCREMENT                   0

#define SRB_FUNCTION_EXECUTE_SCSI         0x00
#define SRB_FUNCTION_IO_CONTROL           0x02
#define SRB_FUNCTION_FLUSH                0x08

#define SRB_STATUS_SUCCESS                0x01
#define SRB_STATUS_ERROR                  0x04
#define SRB_STATUS_ACCESS_DENIED          0x17
#define SRB_STATUS_AUTOSENSE_VALID        0x80

#define SRB_FLAGS_DATA_OUT                0x00000080UL
#define SRB_FLAGS_DATA_IN                 0x00000040UL

#define SCSISTAT_CHECK_CONDITION          0x02

#define IOCTL_STORAGE_QUERY_PROPERTY      0x002D1400UL
#define StorageDeviceProperty             0
#define StorageAdapterProperty            1
#define PropertyStandardQuery             0
#define PropertyExistsQuery               1

struct _SCSI_REQUEST_BLOCK {
  USHORT Length;
  UCHAR  Function;
  UCHAR  SrbStatus;
  UCHAR  ScsiStatus;
  UCHAR  PathId;
  UCHAR  TargetId;
  UCHAR  Lun;
  UCHAR  QueueTag;
  UCHAR  QueueAction;
  UCHAR  CdbLength;
  UCHAR  SenseInfoBufferLength;
  ULONG  SrbFlags;
  ULONG  DataTransferLength;
  ULONG  TimeOutValue;
  void  *DataBuffer;
  void  *SenseInfoBuffer;
  void  *NextSrb;
  void  *OriginalRequest;
  void  *SrbExtension;
  ULONG  InternalStatus;
  ULONG  Reserved;
  UCHAR  Cdb[16];
};

static inline UCHAR SrbGetSrbFunction(PSCSI_REQUEST_BLOCK Srb) { return Srb->Function; }
static inline UCHAR SrbGetSrbStatus(PSCSI_REQUEST_BLOCK Srb) { return Srb->SrbStatus; }
static inline void  SrbSetSrbStatus(PSCSI_REQUEST_BLOCK Srb, UCHAR Status) { Srb->SrbStatus = Status; }
static inline UCHAR SrbGetScsiStatus(PSCSI_REQUEST_BLOCK Srb) { return Srb->ScsiStatus; }
static inline void  SrbSetScsiStatus(PSCSI_REQUEST_BLOCK Srb, UCHAR Status) { Srb->ScsiStatus = Status; }
static inline UCHAR SrbGetPathId(PSCSI_REQUEST_BLOCK Srb) { return Srb->PathId; }
static inline UCHAR SrbGetTargetId(PSCSI_REQUEST_BLOCK Srb) { return Srb->TargetId; }
static inline UCHAR SrbGetLun(PSCSI_REQUEST_BLOCK Srb) { return Srb->Lun; }
static inline UCHAR SrbGetCdbLength(PSCSI_REQUEST_BLOCK Srb) { return Srb->CdbLength; }
static inline void *SrbGetCdb(PSCSI_REQUEST_BLOCK Srb) { return Srb->Cdb; }
static inline ULONG SrbGetSrbFlags(PSCSI_REQUEST_BLOCK Srb) { return Srb->SrbFlags; }
static inline ULONG SrbGetDataTransferLength(PSCSI_REQUEST_BLOCK Srb) { return Srb->DataTransferLength; }
static inline void  SrbSetDataTransferLength(PSCSI_REQUEST_BLOCK Srb, ULONG Len) { Srb->DataTransferLength = Len; }
static inline void *SrbGetDataBuffer(PSCSI_REQUEST_BLOCK Srb) { return Srb->DataBuffer; }
static inline void *SrbGetSenseInfoBuffer(PSCSI_REQUEST_BLOCK Srb) { return Srb->SenseInfoBuffer; }
static inline UCHAR SrbGetSenseInfoBufferLength(PSCSI_REQUEST_BLOCK Srb) { return Srb->SenseInfoBufferLength; }
static inline void  SrbSetSenseInfoBufferLength(PSCSI_REQUEST_BLOCK Srb, UCHAR Len) { Srb->SenseInfoBufferLength = Len; }

typedef struct _STORAGE_PROPERTY_QUERY {
  ULONG PropertyId;
  ULONG QueryType;
  UCHAR AdditionalParameters[1];
} STORAGE_PROPERTY_QUERY, *PSTORAGE_PROPERTY_QUERY;

typedef struct _STORAGE_DEVICE_DESCRIPTOR {
  ULONG Version;
  ULONG Size;
  UCHAR DeviceType;
  UCHAR DeviceTypeModifier;
  BOOLEAN RemovableMedia;
  BOOLEAN CommandQueueing;
  ULONG VendorIdOffset;
  ULONG ProductIdOffset;
  ULONG ProductRevisionOffset;
  ULONG SerialNumberOffset;
  UCHAR BusType;
  UCHAR RawPropertiesLength[1];
} STORAGE_DEVICE_DESCRIPTOR, *PSTORAGE_DEVICE_DESCRIPTOR;

#define FIELD_OFFSET(Type, Field) ((size_t)offsetof(Type, Field))

struct _DEVICE_OBJECT {
  ULONG DeviceType;
  ULONG Characteristics;
  ULONG Flags;
  void *DeviceExtension;
  int MockDeleted;
};

struct _IO_STACK_LOCATION {
  UCHAR MajorFunction;
  UCHAR MinorFunction;
  union {
    struct {
      ULONG IoControlCode;
      ULONG InputBufferLength;
      ULONG OutputBufferLength;
    } DeviceIoControl;
    struct {
      PSCSI_REQUEST_BLOCK Srb;
    } Scsi;
  } Parameters;
};

struct _IRP {
  struct {
    NTSTATUS   Status;
    ULONG_PTR  Information;
  } IoStatus;
  struct {
    void *SystemBuffer;
  } AssociatedIrp;
  BOOLEAN PendingReturned;
  IO_STACK_LOCATION *CurrentStack;
  PIO_COMPLETION_ROUTINE CompletionRoutine;
  void *CompletionContext;
  int HasCompletion;
  int Completed;
  int PendingMarked;
};

struct _DRIVER_EXTENSION {
  PDRIVER_ADD_DEVICE AddDevice;
};

struct _DRIVER_OBJECT {
  PDRIVER_EXTENSION DriverExtension;
  PDRIVER_DISPATCH MajorFunction[IRP_MJ_MAXIMUM_FUNCTION + 1];
  PDRIVER_UNLOAD DriverUnload;
};

#define CONTAINING_RECORD(Address, Type, Field) \
  ((Type *)((char *)(Address) - FIELD_OFFSET(Type, Field)))

static inline void InitializeListHead(PLIST_ENTRY Entry) {
  Entry->Flink = Entry;
  Entry->Blink = Entry;
}

static inline void InsertTailList(PLIST_ENTRY Head, PLIST_ENTRY Entry) {
  PLIST_ENTRY Blink = Head->Blink;
  Entry->Flink = Head;
  Entry->Blink = Blink;
  Blink->Flink = Entry;
  Head->Blink = Entry;
}

static inline int RemoveEntryList(PLIST_ENTRY Entry) {
  PLIST_ENTRY Blink = Entry->Blink;
  PLIST_ENTRY Flink = Entry->Flink;
  Flink->Blink = Blink;
  Blink->Flink = Flink;
  return 1;
}

/* Kernel services called by A71Guard.c; implemented in mock_main.c. */
void RtlZeroMemory(void *Destination, size_t Length);
void RtlCopyMemory(void *Destination, const void *Source, size_t Length);
void RtlInitUnicodeString(PUNICODE_STRING DestinationString, PCWSTR SourceString);

void KeInitializeSpinLock(PKSPIN_LOCK SpinLock);
void KeAcquireSpinLock(PKSPIN_LOCK SpinLock, PKIRQL OldIrql);
void KeReleaseSpinLock(PKSPIN_LOCK SpinLock, KIRQL OldIrql);

NTSTATUS IoCreateDevice(PDRIVER_OBJECT DriverObject, ULONG DeviceExtensionSize,
                        PUNICODE_STRING DeviceName, ULONG DeviceType,
                        ULONG DeviceCharacteristics, BOOLEAN Exclusive,
                        PDEVICE_OBJECT *DeviceObject);
NTSTATUS IoCreateSymbolicLink(PUNICODE_STRING SymbolicLinkName,
                              PUNICODE_STRING DeviceName);
PDEVICE_OBJECT IoAttachDeviceToDeviceStack(PDEVICE_OBJECT SourceDevice,
                                           PDEVICE_OBJECT TargetDevice);
void IoDetachDevice(PDEVICE_OBJECT TargetDevice);
void IoDeleteDevice(PDEVICE_OBJECT DeviceObject);

PIO_STACK_LOCATION IoGetCurrentIrpStackLocation(PIRP Irp);
void IoSkipCurrentIrpStackLocation(PIRP Irp);
void IoCopyCurrentIrpStackLocationToNext(PIRP Irp);
void IoSetCompletionRoutine(PIRP Irp, PIO_COMPLETION_ROUTINE CompletionRoutine,
                            void *Context, BOOLEAN InvokeOnSuccess,
                            BOOLEAN InvokeOnError, BOOLEAN InvokeOnCancel);
NTSTATUS IoCallDriver(PDEVICE_OBJECT DeviceObject, PIRP Irp);
void IoCompleteRequest(PIRP Irp, UCHAR PriorityBoost);
void IoMarkIrpPending(PIRP Irp);

void PoStartNextPowerIrp(PIRP Irp);
NTSTATUS PoCallDriver(PDEVICE_OBJECT DeviceObject, PIRP Irp);

#endif
