/*++
  A71Guard: disk lower filter enforcing the A71 write allow-list on Windows.

  The guard attaches below disk.sys and classpnp (LowerFilters on DiskDrive).
  In that position every SCSI CDB sent to a UFS LUN passes through
  DispatchScsi, including writes from the file systems, raw disk writes,
  diskpart's layout updates and user-mode SCSI pass-through.

  Every disk starts in DENY mode: write commands (and any other data-out
  command the core does not recognise as a range write) fail with
  STATUS_MEDIA_WRITE_PROTECTED. a71lun0.exe reads and verifies LUN 0's GPT
  table and arms WINDOW mode on LUN 0 only with the four inclusive ranges
  (primary GPT blocks 1..3, win+ESP, backup entries, backup header); block 0
  stays read-only.

  A lower filter cannot receive custom IOCTLs sent to PhysicalDriveN because
  the function driver above it rejects unknown requests. The driver therefore
  creates its own control device \\Device\\A71Guard (symbolic link
  \\DosDevices\\A71Guard). The tool selects a disk instance by the
  path/target/LUN identity observed on that instance's SCSI requests.

  SPDX-License-Identifier: BSD-2-Clause-Patent
--*/

#include <ntddk.h>
#include <storport.h>
#include <srbhelper.h>
#include <ntddstor.h>

#include "GuardCore.h"

#define A71G_POOL_TAG 'GA71'

typedef struct _A71G_DEVICE_EXTENSION {
  PDEVICE_OBJECT  Self;
  PDEVICE_OBJECT  Lower;
  A71G_REPORT     Report;
  KSPIN_LOCK      Lock;
  LIST_ENTRY      Link;
  ULONG           HaveSeen;
  ULONG           SeenPath;
  ULONG           SeenTarget;
  ULONG           SeenLun;
  ULONG           HaveBus;
  ULONG           SeenBus;
  ULONG           HaveCapacity;
  ULONG           SeenBlockSize;
  uint64_t        SeenBlocks;
} A71G_DEVICE_EXTENSION, *PA71G_DEVICE_EXTENSION;

static LIST_ENTRY     gDevices;
static KSPIN_LOCK     gDevicesLock;
static PDEVICE_OBJECT gControl;

static NTSTATUS
A71GComplete (
  IN PIRP     Irp,
  IN NTSTATUS Status,
  IN ULONG_PTR Information)
{
  Irp->IoStatus.Status = Status;
  Irp->IoStatus.Information = Information;
  IoCompleteRequest (Irp, IO_NO_INCREMENT);
  return Status;
}

static NTSTATUS
A71GPassThrough (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp)
{
  PA71G_DEVICE_EXTENSION ext = (PA71G_DEVICE_EXTENSION)DeviceObject->DeviceExtension;

  IoSkipCurrentIrpStackLocation (Irp);
  return IoCallDriver (ext->Lower, Irp);
}

static NTSTATUS
A71GDispatchDefault (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp)
{
  if (DeviceObject == gControl) {
    return A71GComplete (Irp, STATUS_INVALID_DEVICE_REQUEST, 0);
  }
  return A71GPassThrough (DeviceObject, Irp);
}

static NTSTATUS
A71GDispatchCreate (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp)
{
  if (DeviceObject == gControl) {
    return A71GComplete (Irp, STATUS_SUCCESS, 0);
  }
  return A71GPassThrough (DeviceObject, Irp);
}

static int
A71GIdentityMatchLocked (
  IN const PA71G_DEVICE_EXTENSION ext,
  IN const A71G_REQUEST      *Request)
{
  if (!ext->HaveSeen || ext->SeenPath != Request->PathId ||
      ext->SeenTarget != Request->TargetId || ext->SeenLun != Request->Lun) {
    return 0;
  }
  /* A selector only names a disk with at least one observed identity field.
     Once BusType or capacity has been observed it must also agree. */
  if (!ext->HaveBus && !ext->HaveCapacity) {
    return 0;
  }
  if (ext->HaveBus && ext->SeenBus != Request->BusType) {
    return 0;
  }
  if (ext->HaveCapacity &&
      (ext->SeenBlockSize != Request->BlockSize ||
       ext->SeenBlocks != Request->Blocks)) {
    return 0;
  }
  return 1;
}

static int
A71GObservedGeometryLocked (
  IN const PA71G_DEVICE_EXTENSION ext,
  IN const A71G_REQUEST      *Request)
{
  return ext->HaveBus && ext->HaveCapacity &&
         ext->SeenBus == Request->BusType &&
         ext->SeenBlockSize == Request->BlockSize &&
         ext->SeenBlocks == Request->Blocks;
}

static PA71G_DEVICE_EXTENSION
A71GFindLocked (
  IN const A71G_REQUEST *Request,
  OUT PNTSTATUS         Status)
{
  PLIST_ENTRY           entry;
  PA71G_DEVICE_EXTENSION found = NULL;

  for (entry = gDevices.Flink; entry != &gDevices; entry = entry->Flink) {
    PA71G_DEVICE_EXTENSION ext =
      CONTAINING_RECORD (entry, A71G_DEVICE_EXTENSION, Link);
    KIRQL    old;
    int      identity;

    KeAcquireSpinLock (&ext->Lock, &old);
    identity = A71GIdentityMatchLocked (ext, Request);
    KeReleaseSpinLock (&ext->Lock, old);

    if (identity) {
      if (found != NULL) {
        *Status = STATUS_OBJECT_NAME_COLLISION;
        return NULL;
      }
      found = ext;
    }
  }
  *Status = (found != NULL) ? STATUS_SUCCESS : STATUS_OBJECT_NAME_NOT_FOUND;
  return found;
}

static uint32_t
A71GReadBe32 (
  const UCHAR *p)
{
  return ((uint32_t)p[0] << 24) | ((uint32_t)p[1] << 16) |
         ((uint32_t)p[2] << 8) | (uint32_t)p[3];
}

static uint64_t
A71GReadBe64 (
  const UCHAR *p)
{
  return ((uint64_t)A71GReadBe32 (p) << 32) | (uint64_t)A71GReadBe32 (p + 4);
}

static int
A71GCapacityReplyShape (
  IN PSCSI_REQUEST_BLOCK srb)
{
  PUCHAR cdb;
  ULONG  flags;

  if (srb == NULL || SrbGetSrbFunction (srb) != SRB_FUNCTION_EXECUTE_SCSI) {
    return 0;
  }
  flags = SrbGetSrbFlags (srb);
  if ((flags & SRB_FLAGS_DATA_IN) == 0 || (flags & SRB_FLAGS_DATA_OUT) != 0) {
    return 0;
  }
  cdb = (PUCHAR)SrbGetCdb (srb);
  if (cdb == NULL) {
    return 0;
  }
  if (cdb[0] == 0x25) {
    return SrbGetCdbLength (srb) >= 10;
  }
  if (cdb[0] == 0x9E) {
    return SrbGetCdbLength (srb) >= 16 && (cdb[1] & 0x1F) == 0x10;
  }
  return 0;
}

static NTSTATUS
A71GCapacityComplete (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp,
  IN PVOID          Context)
{
  PA71G_DEVICE_EXTENSION ext = (PA71G_DEVICE_EXTENSION)Context;
  PIO_STACK_LOCATION     irpSp = IoGetCurrentIrpStackLocation (Irp);
  PSCSI_REQUEST_BLOCK    srb;

  UNREFERENCED_PARAMETER (DeviceObject);

  if (NT_SUCCESS (Irp->IoStatus.Status) &&
      irpSp->MajorFunction == IRP_MJ_SCSI) {
    srb = (PSCSI_REQUEST_BLOCK)irpSp->Parameters.Scsi.Srb;
    if (srb != NULL && SrbGetSrbStatus (srb) == SRB_STATUS_SUCCESS &&
        A71GCapacityReplyShape (srb)) {
      PUCHAR   cdb = (PUCHAR)SrbGetCdb (srb);
      PUCHAR   buf = (PUCHAR)SrbGetDataBuffer (srb);
      ULONG    len = SrbGetDataTransferLength (srb);
      uint64_t blocks = 0;
      uint64_t blockSize = 0;

      if (cdb != NULL && buf != NULL && cdb[0] == 0x25 && len >= 8) {
        blocks = (uint64_t)A71GReadBe32 (buf) + 1u;
        blockSize = (uint64_t)A71GReadBe32 (buf + 4);
      } else if (cdb != NULL && buf != NULL && cdb[0] == 0x9E &&
                 (cdb[1] & 0x1F) == 0x10 && len >= 32) {
        blocks = A71GReadBe64 (buf) + 1u;
        blockSize = (uint64_t)A71GReadBe32 (buf + 8);
      }
      if (blocks != 0 && blockSize != 0 && blockSize <= 0xFFFFFFFFull) {
        KIRQL old;
        KeAcquireSpinLock (&ext->Lock, &old);
        ext->SeenBlocks = blocks;
        ext->SeenBlockSize = (ULONG)blockSize;
        ext->HaveCapacity = 1;
        KeReleaseSpinLock (&ext->Lock, old);
      }
    }
  }
  if (Irp->PendingReturned) {
    IoMarkIrpPending (Irp);
  }
  return STATUS_SUCCESS;
}

static NTSTATUS
A71GDenySrb (
  IN PVOID Srb,
  IN int   rc)
{
  UCHAR *sense = (UCHAR *)SrbGetSenseInfoBuffer (Srb);
  UCHAR len = SrbGetSenseInfoBufferLength (Srb);
  int   haveSense = 0;

  if (sense != NULL && len >= 18) {
    ULONG i;
    for (i = 0; i < 18; i++) {
      sense[i] = 0;
    }
    sense[0] = 0x70;                  /* current error, fixed format */
    sense[2] = (rc == A71G_DENY_SHAPE) ? 0x05 : 0x07; /* ILLEGAL REQUEST / DATA PROTECT */
    sense[7] = 10;                    /* additional sense length */
    sense[12] = (rc == A71G_DENY_SHAPE) ? 0x24 : 0x27; /* invalid field in CDB / write protected */
    SrbSetSenseInfoBufferLength (Srb, 18);
    haveSense = 1;
  }
  SrbSetScsiStatus (Srb, SCSISTAT_CHECK_CONDITION);
  SrbSetSrbStatus (Srb, SRB_STATUS_ERROR |
                        (haveSense ? SRB_STATUS_AUTOSENSE_VALID : 0));
  SrbSetDataTransferLength (Srb, 0);
  return (rc == A71G_DENY_SHAPE) ? STATUS_INVALID_DEVICE_REQUEST
                                 : STATUS_MEDIA_WRITE_PROTECTED;
}

static NTSTATUS
A71GStorageQueryComplete (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp,
  IN PVOID          Context)
{
  PA71G_DEVICE_EXTENSION ext = (PA71G_DEVICE_EXTENSION)Context;
  ULONG                  needed =
    (ULONG)FIELD_OFFSET (STORAGE_DEVICE_DESCRIPTOR, BusType) + sizeof (UCHAR);

  UNREFERENCED_PARAMETER (DeviceObject);

  if (NT_SUCCESS (Irp->IoStatus.Status) &&
      Irp->AssociatedIrp.SystemBuffer != NULL &&
      Irp->IoStatus.Information >= needed) {
    PSTORAGE_DEVICE_DESCRIPTOR desc =
      (PSTORAGE_DEVICE_DESCRIPTOR)Irp->AssociatedIrp.SystemBuffer;
    if (desc->Size >= needed) {
      KIRQL old;
      KeAcquireSpinLock (&ext->Lock, &old);
      ext->SeenBus = desc->BusType;
      ext->HaveBus = 1;
      KeReleaseSpinLock (&ext->Lock, old);
    }
  }
  if (Irp->PendingReturned) {
    IoMarkIrpPending (Irp);
  }
  return STATUS_SUCCESS;
}

static NTSTATUS
A71GControlIoctl (
  IN PIRP Irp)
{
  PIO_STACK_LOCATION irpSp = IoGetCurrentIrpStackLocation (Irp);
  ULONG              code = irpSp->Parameters.DeviceIoControl.IoControlCode;
  ULONG              inLen = irpSp->Parameters.DeviceIoControl.InputBufferLength;
  ULONG              outLen = irpSp->Parameters.DeviceIoControl.OutputBufferLength;
  A71G_REQUEST       request;
  A71G_REPORT        out;
  KIRQL              oldDevices;
  KIRQL              old;
  NTSTATUS           status = STATUS_INVALID_DEVICE_REQUEST;

  if (code != IOCTL_A71GUARD_QUERY && code != IOCTL_A71GUARD_CONFIGURE &&
      code != IOCTL_A71GUARD_WINDOW && code != IOCTL_A71GUARD_DENY) {
    return A71GComplete (Irp, STATUS_INVALID_DEVICE_REQUEST, 0);
  }
  if (Irp->AssociatedIrp.SystemBuffer == NULL ||
      inLen < sizeof (request) || outLen < sizeof (out)) {
    return A71GComplete (Irp, STATUS_BUFFER_TOO_SMALL, 0);
  }
  RtlCopyMemory (&request, Irp->AssociatedIrp.SystemBuffer, sizeof (request));
  A71GDefault (&out);

  if (code == IOCTL_A71GUARD_DENY) {
    if (!A71GRequestOk (&request)) {
      return A71GComplete (Irp, STATUS_INVALID_PARAMETER, 0);
    }
  } else if (!A71GSelectorOk (&request)) {
    return A71GComplete (Irp, STATUS_INVALID_PARAMETER, 0);
  }

  KeAcquireSpinLock (&gDevicesLock, &oldDevices);
  if (code == IOCTL_A71GUARD_DENY && request.BusType == 0 &&
      request.PathId == 0 && request.TargetId == 0 && request.Lun == 0) {
    PLIST_ENTRY entry;
    for (entry = gDevices.Flink; entry != &gDevices; entry = entry->Flink) {
      PA71G_DEVICE_EXTENSION ext =
        CONTAINING_RECORD (entry, A71G_DEVICE_EXTENSION, Link);
      KeAcquireSpinLock (&ext->Lock, &old);
      A71GDeny (&ext->Report);
      KeReleaseSpinLock (&ext->Lock, old);
    }
    status = STATUS_SUCCESS;
  } else {
    NTSTATUS               findStatus = STATUS_SUCCESS;
    PA71G_DEVICE_EXTENSION ext = A71GFindLocked (&request, &findStatus);
    if (ext == NULL) {
      status = findStatus;
    } else {
      KeAcquireSpinLock (&ext->Lock, &old);
      if (!A71GIdentityMatchLocked (ext, &request)) {
        status = STATUS_OBJECT_NAME_NOT_FOUND;
      } else {
        switch (code) {
          case IOCTL_A71GUARD_QUERY:
            out = ext->Report;
            status = STATUS_SUCCESS;
            break;
          case IOCTL_A71GUARD_CONFIGURE:
            if (A71GObservedGeometryLocked (ext, &request)) {
              A71G_REQUEST observed = request;
              observed.BusType = ext->SeenBus;
              observed.BlockSize = (ULONG)ext->SeenBlockSize;
              observed.Blocks = ext->SeenBlocks;
              if (A71GConfigure (&ext->Report, &observed)) {
                out = ext->Report;
                status = STATUS_SUCCESS;
              } else {
                status = STATUS_INVALID_PARAMETER;
              }
            } else {
              status = STATUS_INVALID_PARAMETER;
            }
            break;
          case IOCTL_A71GUARD_WINDOW:
            if (A71GArmWindow (&ext->Report, &request)) {
              out = ext->Report;
              status = STATUS_SUCCESS;
            } else {
              status = STATUS_ACCESS_DENIED;
            }
            break;
          case IOCTL_A71GUARD_DENY:
            A71GDeny (&ext->Report);
            out = ext->Report;
            status = STATUS_SUCCESS;
            break;
        }
      }
      KeReleaseSpinLock (&ext->Lock, old);
    }
  }
  KeReleaseSpinLock (&gDevicesLock, oldDevices);

  if (NT_SUCCESS (status)) {
    RtlCopyMemory (Irp->AssociatedIrp.SystemBuffer, &out, sizeof (out));
    return A71GComplete (Irp, status, sizeof (out));
  }
  return A71GComplete (Irp, status, 0);
}

static NTSTATUS
A71GDispatchDeviceControl (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp)
{
  if (DeviceObject == gControl) {
    return A71GControlIoctl (Irp);
  }
  {
    PA71G_DEVICE_EXTENSION ext =
      (PA71G_DEVICE_EXTENSION)DeviceObject->DeviceExtension;
    PIO_STACK_LOCATION irpSp = IoGetCurrentIrpStackLocation (Irp);
    ULONG code = irpSp->Parameters.DeviceIoControl.IoControlCode;
    if (code == IOCTL_STORAGE_QUERY_PROPERTY &&
        irpSp->Parameters.DeviceIoControl.InputBufferLength >=
          sizeof (STORAGE_PROPERTY_QUERY) &&
        irpSp->Parameters.DeviceIoControl.OutputBufferLength >=
          sizeof (STORAGE_DEVICE_DESCRIPTOR) &&
        Irp->AssociatedIrp.SystemBuffer != NULL) {
      PSTORAGE_PROPERTY_QUERY query =
        (PSTORAGE_PROPERTY_QUERY)Irp->AssociatedIrp.SystemBuffer;
      if (query->PropertyId == StorageDeviceProperty &&
          query->QueryType == PropertyStandardQuery) {
        IoCopyCurrentIrpStackLocationToNext (Irp);
        IoSetCompletionRoutine (Irp, A71GStorageQueryComplete, ext,
                                TRUE, TRUE, TRUE);
        return IoCallDriver (ext->Lower, Irp);
      }
    }
  }
  return A71GPassThrough (DeviceObject, Irp);
}

static NTSTATUS
A71GDispatchScsi (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp)
{
  PA71G_DEVICE_EXTENSION ext;

  if (DeviceObject == gControl) {
    return A71GComplete (Irp, STATUS_INVALID_DEVICE_REQUEST, 0);
  }
  ext = (PA71G_DEVICE_EXTENSION)DeviceObject->DeviceExtension;

  {
    PIO_STACK_LOCATION  irpSp = IoGetCurrentIrpStackLocation (Irp);
    PSCSI_REQUEST_BLOCK srb = irpSp->Parameters.Scsi.Srb;

    if (srb != NULL && SrbGetSrbFunction (srb) == SRB_FUNCTION_IO_CONTROL) {
      /* Miniport pass-through could bypass the CDB allow-list. */
      SrbSetSrbStatus (srb, SRB_STATUS_ACCESS_DENIED);
      SrbSetDataTransferLength (srb, 0);
      return A71GComplete (Irp, STATUS_MEDIA_WRITE_PROTECTED, 0);
    }
    if (srb != NULL && SrbGetSrbFunction (srb) == SRB_FUNCTION_EXECUTE_SCSI) {
      KIRQL    old;
      int      rc;
      int      dataOut = ((SrbGetSrbFlags (srb) & SRB_FLAGS_DATA_OUT) != 0) ? 1 : 0;
      PUCHAR   cdb = (PUCHAR)SrbGetCdb (srb);
      uint32_t cdbLength = SrbGetCdbLength (srb);

      if (cdbLength > 16) {
        cdbLength = 16;
      }
      KeAcquireSpinLock (&ext->Lock, &old);
      ext->HaveSeen = 1;
      ext->SeenPath = SrbGetPathId (srb);
      ext->SeenTarget = SrbGetTargetId (srb);
      ext->SeenLun = SrbGetLun (srb);
      rc = A71GCheckCdb (&ext->Report, cdb, cdbLength, dataOut);
      KeReleaseSpinLock (&ext->Lock, old);

      if (rc != A71G_OK) {
        return A71GComplete (Irp, A71GDenySrb (srb, rc), 0);
      }
      if (A71GCapacityReplyShape (srb)) {
        IoCopyCurrentIrpStackLocationToNext (Irp);
        IoSetCompletionRoutine (Irp, A71GCapacityComplete, ext, TRUE, TRUE, TRUE);
        return IoCallDriver (ext->Lower, Irp);
      }
    }
  }

  IoSkipCurrentIrpStackLocation (Irp);
  return IoCallDriver (ext->Lower, Irp);
}

static NTSTATUS
A71GDispatchPnp (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp)
{
  PA71G_DEVICE_EXTENSION ext;
  PIO_STACK_LOCATION      irpSp;

  if (DeviceObject == gControl) {
    return A71GComplete (Irp, STATUS_INVALID_DEVICE_REQUEST, 0);
  }
  ext = (PA71G_DEVICE_EXTENSION)DeviceObject->DeviceExtension;
  irpSp = IoGetCurrentIrpStackLocation (Irp);

  if (irpSp->MinorFunction == IRP_MN_REMOVE_DEVICE) {
    NTSTATUS status;
    KIRQL    old;

    KeAcquireSpinLock (&gDevicesLock, &old);
    RemoveEntryList (&ext->Link);
    KeReleaseSpinLock (&gDevicesLock, old);
    IoSkipCurrentIrpStackLocation (Irp);
    status = IoCallDriver (ext->Lower, Irp);
    IoDetachDevice (ext->Lower);
    IoDeleteDevice (DeviceObject);
    return status;
  }
  return A71GPassThrough (DeviceObject, Irp);
}

static NTSTATUS
A71GDispatchPower (
  IN PDEVICE_OBJECT DeviceObject,
  IN PIRP           Irp)
{
  PA71G_DEVICE_EXTENSION ext;

  PoStartNextPowerIrp (Irp);
  if (DeviceObject == gControl) {
    return A71GComplete (Irp, STATUS_SUCCESS, 0);
  }
  ext = (PA71G_DEVICE_EXTENSION)DeviceObject->DeviceExtension;
  IoSkipCurrentIrpStackLocation (Irp);
  return PoCallDriver (ext->Lower, Irp);
}

static NTSTATUS
A71GAddDevice (
  IN PDRIVER_OBJECT DriverObject,
  IN PDEVICE_OBJECT PhysicalDeviceObject)
{
  PDEVICE_OBJECT          self;
  PA71G_DEVICE_EXTENSION  ext;
  NTSTATUS                status;
  KIRQL                   old;

  status = IoCreateDevice (DriverObject, sizeof (A71G_DEVICE_EXTENSION), NULL,
                           FILE_DEVICE_DISK, FILE_DEVICE_SECURE_OPEN, FALSE, &self);
  if (!NT_SUCCESS (status)) {
    return status;
  }
  ext = (PA71G_DEVICE_EXTENSION)self->DeviceExtension;
  RtlZeroMemory (ext, sizeof (*ext));
  ext->Self = self;
  A71GDefault (&ext->Report);
  KeInitializeSpinLock (&ext->Lock);
  InitializeListHead (&ext->Link);

  ext->Lower = IoAttachDeviceToDeviceStack (self, PhysicalDeviceObject);
  if (ext->Lower == NULL) {
    IoDeleteDevice (self);
    return STATUS_NO_SUCH_DEVICE;
  }

  self->DeviceType = ext->Lower->DeviceType;
  self->Characteristics = ext->Lower->Characteristics;
  self->Flags |= ext->Lower->Flags & (DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE);
  self->Flags &= ~DO_DEVICE_INITIALIZING;

  KeAcquireSpinLock (&gDevicesLock, &old);
  InsertTailList (&gDevices, &ext->Link);
  KeReleaseSpinLock (&gDevicesLock, old);
  return STATUS_SUCCESS;
}

NTSTATUS
DriverEntry (
  IN PDRIVER_OBJECT DriverObject,
  IN PUNICODE_STRING RegistryPath)
{
  UNICODE_STRING deviceName;
  UNICODE_STRING symbolicLink;
  NTSTATUS       status;
  ULONG          i;

  UNREFERENCED_PARAMETER (RegistryPath);

  InitializeListHead (&gDevices);
  KeInitializeSpinLock (&gDevicesLock);

  RtlInitUnicodeString (&deviceName, L"\\Device\\A71Guard");
  status = IoCreateDevice (DriverObject, 0, &deviceName, FILE_DEVICE_UNKNOWN,
                           FILE_DEVICE_SECURE_OPEN, FALSE, &gControl);
  if (!NT_SUCCESS (status)) {
    return status;
  }
  gControl->Flags |= DO_BUFFERED_IO;
  RtlInitUnicodeString (&symbolicLink, L"\\DosDevices\\A71Guard");
  status = IoCreateSymbolicLink (&symbolicLink, &deviceName);
  if (!NT_SUCCESS (status)) {
    IoDeleteDevice (gControl);
    gControl = NULL;
    return status;
  }
  gControl->Flags &= ~DO_DEVICE_INITIALIZING;

  for (i = 0; i <= IRP_MJ_MAXIMUM_FUNCTION; i++) {
    DriverObject->MajorFunction[i] = A71GDispatchDefault;
  }
  DriverObject->MajorFunction[IRP_MJ_CREATE] = A71GDispatchCreate;
  DriverObject->MajorFunction[IRP_MJ_CLOSE] = A71GDispatchCreate;
  DriverObject->MajorFunction[IRP_MJ_CLEANUP] = A71GDispatchCreate;
  DriverObject->MajorFunction[IRP_MJ_DEVICE_CONTROL] = A71GDispatchDeviceControl;
  DriverObject->MajorFunction[IRP_MJ_SCSI] = A71GDispatchScsi;
  DriverObject->MajorFunction[IRP_MJ_PNP] = A71GDispatchPnp;
  DriverObject->MajorFunction[IRP_MJ_POWER] = A71GDispatchPower;
  DriverObject->DriverExtension->AddDevice = A71GAddDevice;
  DriverObject->DriverUnload = NULL;
  return STATUS_SUCCESS;
}
