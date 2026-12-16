/*
 * Host-side test of the real A71Guard.c dispatch and completion code.
 *
 * This is not a Windows ABI emulator. It supplies the small set of WDK calls
 * A71Guard.c makes, then calls DriverEntry, AddDevice and the driver's own
 * dispatch functions with fake IRPs and SRBs. H38 compiles this file together
 * with windrv/A71Guard/A71Guard.c and GuardCore.c using the headers in this
 * directory.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "mockwdk.h"
#include "GuardCore.h"

#define STATUS_INSUFFICIENT_RESOURCES_MOCK ((NTSTATUS)0xC000009AL)
#define STATUS_UNSUCCESSFUL_MOCK         ((NTSTATUS)0xC0000001L)

extern NTSTATUS DriverEntry(PDRIVER_OBJECT DriverObject, PUNICODE_STRING RegistryPath);

/* ---- mock kernel state -------------------------------------------------- */

PDEVICE_OBJECT mock_control;
PDEVICE_OBJECT mock_created[64];
int            mock_created_count;
int            mock_symlink_count;
WCHAR          mock_device_name[64];
WCHAR          mock_symlink_name[64];
ULONG          mock_control_type;
ULONG          mock_control_characteristics;
ULONG          mock_filter_characteristics;

int            mock_detach_calls;
PDEVICE_OBJECT mock_detached_device;
int            mock_delete_calls;
PDEVICE_OBJECT mock_deleted_device;
int            mock_po_start_calls;
int            mock_po_call_calls;
PDEVICE_OBJECT mock_po_lower;

int            mock_lower_calls;
PDEVICE_OBJECT mock_lower_last;
PIRP           mock_lower_last_irp;

/* 0 success, 1 SCSI failure, 2 READ CAPACITY(10), 3 READ CAPACITY(16), 4 storage query */
int            mock_lower_mode;
NTSTATUS       mock_lower_status;
ULONG          mock_lower_information;
ULONG          mock_desc_size = 29;
UCHAR          mock_desc_bus = 0x13;
int            mock_completion_pending_return;
int            mock_lower_alter_capacity;

static size_t
mock_wlen(PCWSTR S)
{
  size_t N = 0;
  while (S[N] != 0) {
    N++;
  }
  return N;
}

static void
wr_be32(unsigned char *P, uint32_t V)
{
  P[0] = (unsigned char)(V >> 24);
  P[1] = (unsigned char)(V >> 16);
  P[2] = (unsigned char)(V >> 8);
  P[3] = (unsigned char)V;
}

static void
wr_be64(unsigned char *P, uint64_t V)
{
  wr_be32(P, (uint32_t)(V >> 32));
  wr_be32(P + 4, (uint32_t)V);
}

void
RtlZeroMemory(void *Destination, size_t Length)
{
  memset(Destination, 0, Length);
}

void
RtlCopyMemory(void *Destination, const void *Source, size_t Length)
{
  memcpy(Destination, Source, Length);
}

void
RtlInitUnicodeString(PUNICODE_STRING DestinationString, PCWSTR SourceString)
{
  size_t N = mock_wlen(SourceString);
  DestinationString->Buffer = (PWSTR)SourceString;
  DestinationString->Length = (USHORT)(N * sizeof(WCHAR));
  DestinationString->MaximumLength = (USHORT)((N + 1) * sizeof(WCHAR));
}

void
KeInitializeSpinLock(PKSPIN_LOCK SpinLock)
{
  *SpinLock = 0;
}

void
KeAcquireSpinLock(PKSPIN_LOCK SpinLock, PKIRQL OldIrql)
{
  (void)SpinLock;
  *OldIrql = 2;
}

void
KeReleaseSpinLock(PKSPIN_LOCK SpinLock, KIRQL OldIrql)
{
  (void)SpinLock;
  (void)OldIrql;
}

NTSTATUS
IoCreateDevice(PDRIVER_OBJECT DriverObject, ULONG DeviceExtensionSize,
               PUNICODE_STRING DeviceName, ULONG DeviceType,
               ULONG DeviceCharacteristics, BOOLEAN Exclusive,
               PDEVICE_OBJECT *DeviceObject)
{
  PDEVICE_OBJECT Obj;
  (void)DriverObject;
  (void)Exclusive;
  Obj = (PDEVICE_OBJECT)calloc(1, sizeof(DEVICE_OBJECT) + DeviceExtensionSize);
  if (Obj == NULL) {
    return STATUS_INSUFFICIENT_RESOURCES_MOCK;
  }
  Obj->DeviceType = DeviceType;
  Obj->Characteristics = DeviceCharacteristics;
  Obj->Flags = DO_DEVICE_INITIALIZING;
  Obj->DeviceExtension = DeviceExtensionSize ? (void *)(Obj + 1) : NULL;
  if (DeviceName != NULL) {
    mock_control = Obj;
    mock_control_type = DeviceType;
    mock_control_characteristics = DeviceCharacteristics;
    {
      size_t N = DeviceName->Length / sizeof(WCHAR);
      size_t I;
      for (I = 0; I < N && I + 1 < sizeof(mock_device_name) / sizeof(WCHAR); I++) {
        mock_device_name[I] = DeviceName->Buffer[I];
      }
      mock_device_name[I] = 0;
    }
  } else {
    mock_filter_characteristics = DeviceCharacteristics;
  }
  if (mock_created_count < (int)(sizeof(mock_created) / sizeof(mock_created[0]))) {
    mock_created[mock_created_count++] = Obj;
  }
  *DeviceObject = Obj;
  return STATUS_SUCCESS;
}

NTSTATUS
IoCreateSymbolicLink(PUNICODE_STRING SymbolicLinkName, PUNICODE_STRING DeviceName)
{
  (void)DeviceName;
  mock_symlink_count++;
  {
    size_t N = SymbolicLinkName->Length / sizeof(WCHAR);
    size_t I;
    for (I = 0; I < N && I + 1 < sizeof(mock_symlink_name) / sizeof(WCHAR); I++) {
      mock_symlink_name[I] = SymbolicLinkName->Buffer[I];
    }
    mock_symlink_name[I] = 0;
  }
  return STATUS_SUCCESS;
}

PDEVICE_OBJECT
IoAttachDeviceToDeviceStack(PDEVICE_OBJECT SourceDevice, PDEVICE_OBJECT TargetDevice)
{
  (void)SourceDevice;
  return TargetDevice;
}

void
IoDetachDevice(PDEVICE_OBJECT TargetDevice)
{
  mock_detach_calls++;
  mock_detached_device = TargetDevice;
}

void
IoDeleteDevice(PDEVICE_OBJECT DeviceObject)
{
  mock_delete_calls++;
  mock_deleted_device = DeviceObject;
  DeviceObject->MockDeleted = 1;
}

PIO_STACK_LOCATION
IoGetCurrentIrpStackLocation(PIRP Irp)
{
  return Irp->CurrentStack;
}

void
IoSkipCurrentIrpStackLocation(PIRP Irp)
{
  (void)Irp;
}

void
IoCopyCurrentIrpStackLocationToNext(PIRP Irp)
{
  (void)Irp;
}

void
IoSetCompletionRoutine(PIRP Irp, PIO_COMPLETION_ROUTINE CompletionRoutine,
                       void *Context, BOOLEAN InvokeOnSuccess,
                       BOOLEAN InvokeOnError, BOOLEAN InvokeOnCancel)
{
  (void)InvokeOnSuccess;
  (void)InvokeOnError;
  (void)InvokeOnCancel;
  Irp->CompletionRoutine = CompletionRoutine;
  Irp->CompletionContext = Context;
  Irp->HasCompletion = 1;
}

NTSTATUS
IoCallDriver(PDEVICE_OBJECT DeviceObject, PIRP Irp)
{
  NTSTATUS Status = STATUS_SUCCESS;
  ULONG Information = 0;
  PIO_STACK_LOCATION IrpSp = IoGetCurrentIrpStackLocation(Irp);

  mock_lower_calls++;
  mock_lower_last = DeviceObject;
  mock_lower_last_irp = Irp;

  if (mock_lower_mode == 1) {
    Status = mock_lower_status;
    Information = 0;
    if (IrpSp->MajorFunction == IRP_MJ_SCSI && IrpSp->Parameters.Scsi.Srb != NULL) {
      SrbSetSrbStatus(IrpSp->Parameters.Scsi.Srb, SRB_STATUS_ERROR);
    }
  } else if (mock_lower_mode == 2 || mock_lower_mode == 3) {
    PSCSI_REQUEST_BLOCK Srb = IrpSp->Parameters.Scsi.Srb;
    if (Srb != NULL && Srb->DataBuffer != NULL) {
      unsigned char *Buf = (unsigned char *)Srb->DataBuffer;
      if (mock_lower_mode == 2) {
        wr_be32(Buf, A71G_DISK_BLOCKS - 1);
        wr_be32(Buf + 4, A71G_BLOCK);
      } else {
        wr_be64(Buf, A71G_DISK_BLOCKS - 1);
        wr_be32(Buf + 8, A71G_BLOCK);
      }
    }
    if (Srb != NULL) {
      if (mock_lower_alter_capacity == 1) {
        Srb->Function = SRB_FUNCTION_IO_CONTROL;
      } else if (mock_lower_alter_capacity == 2) {
        Srb->CdbLength = 6;
      } else if (mock_lower_alter_capacity == 3) {
        Srb->SrbFlags &= ~SRB_FLAGS_DATA_IN;
      } else if (mock_lower_alter_capacity == 4) {
        Srb->SrbFlags |= SRB_FLAGS_DATA_OUT;
      } else if (mock_lower_alter_capacity == 5) {
        Srb->DataBuffer = NULL;
      }
      SrbSetSrbStatus(Srb, SRB_STATUS_SUCCESS);
    }
    Status = STATUS_SUCCESS;
    Information = 0;
  } else if (mock_lower_mode == 4) {
    void *Buf = Irp->AssociatedIrp.SystemBuffer;
    if (Buf != NULL) {
      PSTORAGE_DEVICE_DESCRIPTOR Desc = (PSTORAGE_DEVICE_DESCRIPTOR)Buf;
      RtlZeroMemory(Buf, 128);
      Desc->Version = 1;
      Desc->Size = mock_desc_size;
      Desc->BusType = mock_desc_bus;
    }
    Status = mock_lower_status;
    Information = mock_lower_information;
  } else {
    Status = STATUS_SUCCESS;
    Information = 0;
    if (IrpSp->MajorFunction == IRP_MJ_SCSI && IrpSp->Parameters.Scsi.Srb != NULL) {
      SrbSetSrbStatus(IrpSp->Parameters.Scsi.Srb, SRB_STATUS_SUCCESS);
    }
  }

  Irp->IoStatus.Status = Status;
  Irp->IoStatus.Information = Information;
  if (Irp->HasCompletion) {
    if (mock_completion_pending_return) {
      Irp->PendingReturned = TRUE;
    }
    Irp->CompletionRoutine(NULL, Irp, Irp->CompletionContext);
  }
  return Status;
}

void
IoCompleteRequest(PIRP Irp, UCHAR PriorityBoost)
{
  (void)PriorityBoost;
  Irp->Completed = 1;
}

void
IoMarkIrpPending(PIRP Irp)
{
  Irp->PendingMarked = 1;
}

void
PoStartNextPowerIrp(PIRP Irp)
{
  (void)Irp;
  mock_po_start_calls++;
}

NTSTATUS
PoCallDriver(PDEVICE_OBJECT DeviceObject, PIRP Irp)
{
  mock_po_call_calls++;
  mock_po_lower = DeviceObject;
  Irp->IoStatus.Status = STATUS_SUCCESS;
  return STATUS_SUCCESS;
}

/* ---- test helpers ------------------------------------------------------- */

static DRIVER_OBJECT drv;
static DRIVER_EXTENSION drv_ext;
static int passed;
static int failed;

static void
check(int Ok, const char *Name)
{
  if (Ok) {
    printf("ok %s\n", Name);
    passed++;
  } else {
    printf("FAIL %s\n", Name);
    failed++;
  }
}

static PDEVICE_OBJECT
new_pdo(ULONG Type, ULONG Characteristics, ULONG Flags)
{
  PDEVICE_OBJECT Pdo = (PDEVICE_OBJECT)calloc(1, sizeof(DEVICE_OBJECT));
  Pdo->DeviceType = Type;
  Pdo->Characteristics = Characteristics;
  Pdo->Flags = Flags;
  return Pdo;
}

static A71G_REQUEST
make_req(uint32_t Bus, uint32_t Path, uint32_t Target, uint32_t Lun,
         uint64_t Blocks, uint32_t BlockSize, uint32_t Mode,
         uint64_t First, uint64_t Last)
{
  A71G_REQUEST Q;
  RtlZeroMemory(&Q, sizeof(Q));
  Q.Size = A71G_REQUEST_SIZE;
  Q.Magic = A71G_MAGIC;
  Q.Version = A71G_VERSION;
  Q.Mode = Mode;
  Q.Role = A71G_ROLE_DISK;
  Q.BusType = Bus;
  Q.PathId = Path;
  Q.TargetId = Target;
  Q.Lun = Lun;
  Q.BlockSize = BlockSize;
  Q.Blocks = Blocks;
  Q.First = First;
  Q.Last = Last;
  return Q;
}

static NTSTATUS
ctl_call(ULONG Code, const void *In, ULONG InLen, void *Out, ULONG OutLen,
         int NullBuffer, ULONG_PTR *InfoOut)
{
  unsigned char Buf[128];
  IO_STACK_LOCATION Sp;
  IRP Irp;
  NTSTATUS Status;

  RtlZeroMemory(Buf, sizeof(Buf));
  if (In != NULL && InLen != 0 && InLen <= sizeof(Buf)) {
    memcpy(Buf, In, InLen);
  }
  RtlZeroMemory(&Sp, sizeof(Sp));
  Sp.MajorFunction = IRP_MJ_DEVICE_CONTROL;
  Sp.Parameters.DeviceIoControl.IoControlCode = Code;
  Sp.Parameters.DeviceIoControl.InputBufferLength = InLen;
  Sp.Parameters.DeviceIoControl.OutputBufferLength = OutLen;
  RtlZeroMemory(&Irp, sizeof(Irp));
  Irp.CurrentStack = &Sp;
  Irp.AssociatedIrp.SystemBuffer = NullBuffer ? NULL : Buf;
  mock_lower_calls = 0;
  Status = drv.MajorFunction[IRP_MJ_DEVICE_CONTROL](mock_control, &Irp);
  if (InfoOut != NULL) {
    *InfoOut = Irp.IoStatus.Information;
  }
  if (Out != NULL && OutLen != 0 && OutLen <= sizeof(Buf)) {
    memcpy(Out, Buf, OutLen);
  }
  return Status;
}

static NTSTATUS
send_scsi(PDEVICE_OBJECT Dev, PSCSI_REQUEST_BLOCK Srb, PIRP OutIrp)
{
  IO_STACK_LOCATION Sp;
  IRP Irp;
  NTSTATUS Status;

  RtlZeroMemory(&Sp, sizeof(Sp));
  Sp.MajorFunction = IRP_MJ_SCSI;
  Sp.Parameters.Scsi.Srb = Srb;
  RtlZeroMemory(&Irp, sizeof(Irp));
  Irp.CurrentStack = &Sp;
  mock_lower_calls = 0;
  mock_lower_last = NULL;
  mock_lower_last_irp = NULL;
  Status = drv.MajorFunction[IRP_MJ_SCSI](Dev, &Irp);
  if (OutIrp != NULL) {
    *OutIrp = Irp;
  }
  return Status;
}

static void
init_srb(PSCSI_REQUEST_BLOCK Srb, UCHAR Function, ULONG Flags,
         UCHAR Path, UCHAR Target, UCHAR Lun,
         const unsigned char *Cdb, UCHAR CdbLen,
         void *Data, ULONG DataLen, void *Sense, UCHAR SenseLen)
{
  RtlZeroMemory(Srb, sizeof(*Srb));
  Srb->Length = (USHORT)sizeof(*Srb);
  Srb->Function = Function;
  Srb->PathId = Path;
  Srb->TargetId = Target;
  Srb->Lun = Lun;
  Srb->CdbLength = CdbLen;
  Srb->SrbFlags = Flags;
  Srb->DataTransferLength = DataLen;
  Srb->DataBuffer = Data;
  Srb->SenseInfoBuffer = Sense;
  Srb->SenseInfoBufferLength = SenseLen;
  if (Cdb != NULL && CdbLen != 0) {
    UCHAR N = CdbLen > 16 ? 16 : CdbLen;
    UCHAR I;
    for (I = 0; I < N; I++) {
      Srb->Cdb[I] = Cdb[I];
    }
  }
}

static NTSTATUS
send_storage_query(PDEVICE_OBJECT Dev, ULONG PropertyId, ULONG QueryType,
                   ULONG BufferLen, int NullBuffer, PIRP OutIrp)
{
  STORAGE_PROPERTY_QUERY Q;
  unsigned char Buf[128];
  IO_STACK_LOCATION Sp;
  IRP Irp;
  NTSTATUS Status;

  RtlZeroMemory(&Q, sizeof(Q));
  Q.PropertyId = PropertyId;
  Q.QueryType = QueryType;
  RtlZeroMemory(Buf, sizeof(Buf));
  memcpy(Buf, &Q, sizeof(Q));
  RtlZeroMemory(&Sp, sizeof(Sp));
  Sp.MajorFunction = IRP_MJ_DEVICE_CONTROL;
  Sp.Parameters.DeviceIoControl.IoControlCode = IOCTL_STORAGE_QUERY_PROPERTY;
  Sp.Parameters.DeviceIoControl.InputBufferLength = sizeof(STORAGE_PROPERTY_QUERY);
  Sp.Parameters.DeviceIoControl.OutputBufferLength = BufferLen;
  RtlZeroMemory(&Irp, sizeof(Irp));
  Irp.CurrentStack = &Sp;
  Irp.AssociatedIrp.SystemBuffer = NullBuffer ? NULL : Buf;
  mock_lower_calls = 0;
  Status = drv.MajorFunction[IRP_MJ_DEVICE_CONTROL](Dev, &Irp);
  if (OutIrp != NULL) {
    *OutIrp = Irp;
  }
  return Status;
}

static NTSTATUS
send_plain(PDEVICE_OBJECT Dev, UCHAR Major, UCHAR Minor, PIRP OutIrp)
{
  IO_STACK_LOCATION Sp;
  IRP Irp;
  NTSTATUS Status;

  RtlZeroMemory(&Sp, sizeof(Sp));
  Sp.MajorFunction = Major;
  Sp.MinorFunction = Minor;
  RtlZeroMemory(&Irp, sizeof(Irp));
  Irp.CurrentStack = &Sp;
  mock_lower_calls = 0;
  Status = drv.MajorFunction[Major](Dev, &Irp);
  if (OutIrp != NULL) {
    *OutIrp = Irp;
  }
  return Status;
}

static NTSTATUS
query_report(PDEVICE_OBJECT Unused, const A71G_REQUEST *Q, A71G_REPORT *Out,
             ULONG_PTR *Info)
{
  (void)Unused;
  RtlZeroMemory(Out, sizeof(*Out));
  return ctl_call(IOCTL_A71GUARD_QUERY, Q, sizeof(*Q), Out, sizeof(*Out), 0, Info);
}

static int
send_read10(PDEVICE_OBJECT Dev, UCHAR Path, UCHAR Target, UCHAR Lun)
{
  SCSI_REQUEST_BLOCK Srb;
  unsigned char Cdb[10];
  unsigned char Data[8];
  IRP Irp;
  NTSTATUS Status;
  RtlZeroMemory(Cdb, sizeof(Cdb));
  Cdb[0] = 0x28;
  RtlZeroMemory(Data, sizeof(Data));
  init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
           Path, Target, Lun, Cdb, 10, Data, sizeof(Data), NULL, 0);
  mock_lower_mode = 0;
  Status = send_scsi(Dev, &Srb, &Irp);
  return NT_SUCCESS(Status) && mock_lower_calls == 1;
}

static int
do_configure(PDEVICE_OBJECT Unused, const A71G_REQUEST *Q, A71G_REPORT *Out)
{
  (void)Unused;
  RtlZeroMemory(Out, sizeof(*Out));
  return ctl_call(IOCTL_A71GUARD_CONFIGURE, Q, sizeof(*Q), Out, sizeof(*Out), 0, NULL);
}

static int
do_window(PDEVICE_OBJECT Unused, const A71G_REQUEST *Q, A71G_REPORT *Out)
{
  (void)Unused;
  RtlZeroMemory(Out, sizeof(*Out));
  return ctl_call(IOCTL_A71GUARD_WINDOW, Q, sizeof(*Q), Out, sizeof(*Out), 0, NULL);
}

static int
observe_bus(PDEVICE_OBJECT Dev, UCHAR Bus)
{
  mock_lower_mode = 0;
  mock_lower_status = STATUS_SUCCESS;
  mock_lower_information = 128;
  mock_desc_size = 29;
  mock_desc_bus = Bus;
  mock_lower_mode = 4;
  return NT_SUCCESS(send_storage_query(Dev, StorageDeviceProperty,
                                       PropertyStandardQuery, 128, 0, NULL));
}

static int
observe_capacity(PDEVICE_OBJECT Dev, UCHAR Path, UCHAR Target, UCHAR Lun)
{
  SCSI_REQUEST_BLOCK Srb;
  unsigned char Cdb[10];
  unsigned char Data[8];
  IRP Irp;

  RtlZeroMemory(Cdb, sizeof(Cdb));
  RtlZeroMemory(Data, sizeof(Data));
  Cdb[0] = 0x25;
  init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
           Path, Target, Lun, Cdb, 10, Data, sizeof(Data), NULL, 0);
  mock_lower_mode = 2;
  mock_lower_alter_capacity = 0;
  return NT_SUCCESS(send_scsi(Dev, &Srb, &Irp));
}

/* Helper for deny checks: send a WRITE(10) with a full sense buffer and check. */
static int
expect_deny_write(PDEVICE_OBJECT Dev, uint64_t Lba, uint32_t Count,
                  NTSTATUS WantStatus, UCHAR WantSenseByte2, UCHAR WantSenseByte12,
                  UCHAR WantSrbStatus, const char *Name)
{
  SCSI_REQUEST_BLOCK Srb;
  unsigned char Cdb[10];
  unsigned char Data[4096];
  unsigned char Sense[32];
  IRP Irp;
  NTSTATUS St;

  RtlZeroMemory(Cdb, sizeof(Cdb));
  RtlZeroMemory(Data, sizeof(Data));
  memset(Sense, 0xAA, sizeof(Sense));
  Cdb[0] = 0x2A;
  Cdb[2] = (UCHAR)(Lba >> 24);
  Cdb[3] = (UCHAR)(Lba >> 16);
  Cdb[4] = (UCHAR)(Lba >> 8);
  Cdb[5] = (UCHAR)Lba;
  Cdb[7] = (UCHAR)(Count >> 8);
  Cdb[8] = (UCHAR)Count;
  init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_OUT,
           0, 0, 0, Cdb, 10, Data, sizeof(Data), Sense, sizeof(Sense));
  mock_lower_mode = 0;
  St = send_scsi(Dev, &Srb, &Irp);
  {
    int Ok = (St == WantStatus && mock_lower_calls == 0 &&
              Irp.Completed && Irp.IoStatus.Information == 0 &&
              Srb.SrbStatus == WantSrbStatus &&
              Srb.ScsiStatus == SCSISTAT_CHECK_CONDITION &&
              Srb.DataTransferLength == 0 &&
              Sense[0] == 0x70 &&
              Sense[2] == WantSenseByte2 &&
              Sense[7] == 10 &&
              Sense[12] == WantSenseByte12 &&
              Srb.SenseInfoBufferLength == 18);
    check(Ok, Name);
    return Ok;
  }
}

static int
expect_allowed_write(PDEVICE_OBJECT Dev, UCHAR Op, uint64_t Lba, uint32_t Count,
                     UCHAR Path, UCHAR Target, UCHAR Lun, const char *Name)
{
  SCSI_REQUEST_BLOCK Srb;
  unsigned char Cdb[16];
  unsigned char Data[4096];
  IRP Irp;
  NTSTATUS St;
  UCHAR CdbLen = 10;

  RtlZeroMemory(Cdb, sizeof(Cdb));
  RtlZeroMemory(Data, sizeof(Data));
  Cdb[0] = Op;
  if (Op == 0x0A || Op == 0x0E) {
    Cdb[1] = (UCHAR)((Lba >> 16) & 0x1F);
    Cdb[2] = (UCHAR)(Lba >> 8);
    Cdb[3] = (UCHAR)Lba;
    Cdb[4] = (UCHAR)Count;
    CdbLen = 6;
  } else if (Op == 0x2A || Op == 0x2E || Op == 0x41) {
    Cdb[2] = (UCHAR)(Lba >> 24);
    Cdb[3] = (UCHAR)(Lba >> 16);
    Cdb[4] = (UCHAR)(Lba >> 8);
    Cdb[5] = (UCHAR)Lba;
    Cdb[7] = (UCHAR)(Count >> 8);
    Cdb[8] = (UCHAR)Count;
    CdbLen = 10;
  } else if (Op == 0xAA || Op == 0xAE) {
    Cdb[2] = (UCHAR)(Lba >> 24);
    Cdb[3] = (UCHAR)(Lba >> 16);
    Cdb[4] = (UCHAR)(Lba >> 8);
    Cdb[5] = (UCHAR)Lba;
    Cdb[6] = (UCHAR)(Count >> 24);
    Cdb[7] = (UCHAR)(Count >> 16);
    Cdb[8] = (UCHAR)(Count >> 8);
    Cdb[9] = (UCHAR)Count;
    CdbLen = 12;
  } else {
    Cdb[2] = (UCHAR)(Lba >> 56);
    Cdb[3] = (UCHAR)(Lba >> 48);
    Cdb[4] = (UCHAR)(Lba >> 40);
    Cdb[5] = (UCHAR)(Lba >> 32);
    Cdb[6] = (UCHAR)(Lba >> 24);
    Cdb[7] = (UCHAR)(Lba >> 16);
    Cdb[8] = (UCHAR)(Lba >> 8);
    Cdb[9] = (UCHAR)Lba;
    Cdb[10] = (UCHAR)(Count >> 24);
    Cdb[11] = (UCHAR)(Count >> 16);
    Cdb[12] = (UCHAR)(Count >> 8);
    Cdb[13] = (UCHAR)Count;
    CdbLen = 16;
  }
  init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_OUT,
           Path, Target, Lun, Cdb, CdbLen, Data, sizeof(Data), NULL, 0);
  mock_lower_mode = 0;
  St = send_scsi(Dev, &Srb, &Irp);
  {
    int Ok = NT_SUCCESS(St) && mock_lower_calls == 1 &&
              Srb.SrbStatus == SRB_STATUS_SUCCESS &&
              !Irp.Completed;
    check(Ok, Name);
    return Ok;
  }
}

/* ---- test scenarios ----------------------------------------------------- */

int
main(void)
{
  PDEVICE_OBJECT pdoA, pdoB, pdoC, pdoD, pdoE, pdoF, pdoG;
  PDEVICE_OBJECT diskA, diskB, diskC, diskD, diskE, diskF, diskG;
  UNICODE_STRING RegPath;
  A71G_REQUEST Q;
  A71G_REPORT Rep;
  ULONG_PTR Info;
  NTSTATUS St;
  int BaseCreated;

  RtlZeroMemory(&drv, sizeof(drv));
  RtlZeroMemory(&drv_ext, sizeof(drv_ext));
  drv.DriverExtension = &drv_ext;
  RtlInitUnicodeString(&RegPath, L"\\Registry\\Machine\\System\\CurrentControlSet\\Services\\A71Guard");

  St = DriverEntry(&drv, &RegPath);
  check(NT_SUCCESS(St), "DriverEntry returns success");
  check(mock_created_count == 1 && mock_control != NULL,
        "DriverEntry creates one control device");
  check(mock_wlen(mock_device_name) == 16 &&
        memcmp(mock_device_name, L"\\Device\\A71Guard", 16 * sizeof(WCHAR)) == 0,
        "control device name is \\Device\\A71Guard");
  check(mock_symlink_count == 1 && mock_wlen(mock_symlink_name) == 20 &&
        memcmp(mock_symlink_name, L"\\DosDevices\\A71Guard", 20 * sizeof(WCHAR)) == 0,
        "symbolic link is \\DosDevices\\A71Guard");
  check(mock_control_type == FILE_DEVICE_UNKNOWN &&
        mock_control_characteristics == FILE_DEVICE_SECURE_OPEN,
        "control device type/characteristics are UNKNOWN/SECURE_OPEN");
  check((mock_control->Flags & (DO_BUFFERED_IO | DO_DEVICE_INITIALIZING)) ==
        DO_BUFFERED_IO,
        "control device is buffered I/O and no longer initializing");
  check(drv.DriverExtension->AddDevice != NULL, "AddDevice registered");
  check(drv.DriverUnload == NULL, "no DriverUnload (non-unloadable boot filter)");
  {
    int I, All = 1;
    for (I = 0; I <= IRP_MJ_MAXIMUM_FUNCTION; I++) {
      if (drv.MajorFunction[I] == NULL) {
        All = 0;
      }
    }
    check(All &&
          drv.MajorFunction[IRP_MJ_CREATE] != drv.MajorFunction[IRP_MJ_DEVICE_CONTROL] &&
          drv.MajorFunction[IRP_MJ_SCSI] != NULL &&
          drv.MajorFunction[IRP_MJ_PNP] != NULL &&
          drv.MajorFunction[IRP_MJ_POWER] != NULL,
          "all major functions filled with specific device/SCSI/PNP/power dispatch");
  }

  /* Add six disks with distinct PDOs. */
  pdoA = new_pdo(0x07, 0x100, DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE);
  pdoB = new_pdo(0x07, 0x100, DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE);
  pdoC = new_pdo(0x07, 0x100, DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE);
  pdoD = new_pdo(0x07, 0x100, DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE);
  pdoE = new_pdo(0x07, 0x100, DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE);
  pdoF = new_pdo(0x07, 0x100, DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE);
  pdoG = new_pdo(0x07, 0x100, DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE);
  BaseCreated = mock_created_count;
  St = drv.DriverExtension->AddDevice(&drv, pdoA); diskA = mock_created[BaseCreated + 0];
  check(NT_SUCCESS(St), "AddDevice A returns success");
  St = drv.DriverExtension->AddDevice(&drv, pdoB); diskB = mock_created[BaseCreated + 1];
  check(NT_SUCCESS(St), "AddDevice B returns success");
  St = drv.DriverExtension->AddDevice(&drv, pdoC); diskC = mock_created[BaseCreated + 2];
  check(NT_SUCCESS(St), "AddDevice C returns success");
  St = drv.DriverExtension->AddDevice(&drv, pdoD); diskD = mock_created[BaseCreated + 3];
  check(NT_SUCCESS(St), "AddDevice D returns success");
  St = drv.DriverExtension->AddDevice(&drv, pdoE); diskE = mock_created[BaseCreated + 4];
  check(NT_SUCCESS(St), "AddDevice E returns success");
  St = drv.DriverExtension->AddDevice(&drv, pdoF); diskF = mock_created[BaseCreated + 5];
  check(NT_SUCCESS(St), "AddDevice F returns success");
  St = drv.DriverExtension->AddDevice(&drv, pdoG); diskG = mock_created[BaseCreated + 6];
  check(NT_SUCCESS(St), "AddDevice G returns success");
  check(mock_created_count == 8 &&
        mock_filter_characteristics == FILE_DEVICE_SECURE_OPEN &&
        diskA->DeviceType == pdoA->DeviceType &&
        diskA->Characteristics == pdoA->Characteristics &&
        (diskA->Flags & (DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE |
                         DO_DEVICE_INITIALIZING)) ==
          (DO_BUFFERED_IO | DO_DIRECT_IO | DO_POWER_PAGABLE),
        "filter devices inherit lower type/characteristics/flags, clear initializing");

  /* Control dispatch and request validation. */
  check(NT_SUCCESS(send_plain(mock_control, IRP_MJ_CREATE, 0, NULL)),
        "control CREATE succeeds");
  check(NT_SUCCESS(send_plain(mock_control, IRP_MJ_CLOSE, 0, NULL)),
        "control CLOSE succeeds");
  check(NT_SUCCESS(send_plain(mock_control, IRP_MJ_CLEANUP, 0, NULL)),
        "control CLEANUP succeeds");
  check(send_plain(mock_control, 0x0B, 0, NULL) == STATUS_INVALID_DEVICE_REQUEST,
        "control default major returns INVALID_DEVICE_REQUEST");
  check(send_plain(mock_control, IRP_MJ_SCSI, 0, NULL) == STATUS_INVALID_DEVICE_REQUEST,
        "control SCSI returns INVALID_DEVICE_REQUEST");
  check(send_plain(mock_control, IRP_MJ_PNP, 0, NULL) == STATUS_INVALID_DEVICE_REQUEST,
        "control PNP returns INVALID_DEVICE_REQUEST");

  {
    unsigned char Out[64];
    memset(Out, 0xCC, sizeof(Out));
    check(ctl_call(0x123456, &Q, sizeof(Q), Out, sizeof(Out), 0, &Info) ==
          STATUS_INVALID_DEVICE_REQUEST,
          "unknown control IOCTL code is rejected");
    check(ctl_call(IOCTL_A71GUARD_QUERY, &Q, sizeof(Q), Out, sizeof(Out), 1, &Info) ==
          STATUS_BUFFER_TOO_SMALL,
          "NULL system buffer returns BUFFER_TOO_SMALL");
    Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
    check(ctl_call(IOCTL_A71GUARD_QUERY, &Q, 63, Out, 64, 0, &Info) ==
          STATUS_BUFFER_TOO_SMALL,
          "short input length returns BUFFER_TOO_SMALL");
    check(ctl_call(IOCTL_A71GUARD_QUERY, &Q, 64, Out, 63, 0, &Info) ==
          STATUS_BUFFER_TOO_SMALL,
          "short output length returns BUFFER_TOO_SMALL");
    Q.Magic = 0x12345678;
    check(ctl_call(IOCTL_A71GUARD_QUERY, &Q, 64, Out, 64, 0, &Info) ==
          STATUS_INVALID_PARAMETER,
          "bad request magic returns INVALID_PARAMETER");
    RtlZeroMemory(&Q, sizeof(Q));
    check(ctl_call(IOCTL_A71GUARD_DENY, &Q, 64, Out, 64, 0, &Info) ==
          STATUS_INVALID_PARAMETER,
          "all-zero DENY request fails header validation");
    Q = make_req(0, 0, 0, 0, 0, 0, A71G_MODE_DENY, 0, 0);
    check(ctl_call(IOCTL_A71GUARD_CONFIGURE, &Q, 64, Out, 64, 0, &Info) ==
          STATUS_INVALID_PARAMETER,
          "zero BusType selector rejected by CONFIGURE");
    Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
    RtlZeroMemory(&Rep, sizeof(Rep));
    check(ctl_call(IOCTL_A71GUARD_QUERY, &Q, 64, &Rep, 64, 0, &Info) ==
          STATUS_OBJECT_NAME_NOT_FOUND && Info == 0,
          "QUERY before any observed disk traffic returns NOT_FOUND");
  }

  /* BusType capture through IOCTL_STORAGE_QUERY_PROPERTY on disk D (path1). */
  check(send_read10(diskD, 1, 0, 0), "disk D READ(10) passes through and records identity");
  mock_lower_status = STATUS_SUCCESS;
  mock_lower_information = 128;
  mock_desc_size = 29;
  mock_desc_bus = 0x13;
  mock_lower_mode = 4;
  St = send_storage_query(diskD, StorageAdapterProperty, PropertyStandardQuery, 128, 0, NULL);
  Q = make_req(A71G_BUS_UFS, 1, 0, 0, 0, 0, A71G_MODE_DENY, 0, 0);
  check(NT_SUCCESS(St) &&
        query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "wrong STORAGE_QUERY_PROPERTY id does not record BusType");
  St = send_storage_query(diskD, StorageDeviceProperty, PropertyExistsQuery, 128, 0, NULL);
  check(NT_SUCCESS(St) &&
        query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "wrong STORAGE_QUERY_PROPERTY query type does not record BusType");
  St = send_storage_query(diskD, StorageDeviceProperty, PropertyStandardQuery, 28, 0, NULL);
  check(NT_SUCCESS(St) &&
        query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "short STORAGE_QUERY_PROPERTY output buffer does not record BusType");
  St = send_storage_query(diskD, StorageDeviceProperty, PropertyStandardQuery, 128, 1, NULL);
  check(NT_SUCCESS(St) &&
        query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "NULL system buffer does not record BusType");
  mock_desc_size = 28;
  mock_lower_information = 128;
  St = send_storage_query(diskD, StorageDeviceProperty, PropertyStandardQuery, 128, 0, NULL);
  check(NT_SUCCESS(St) &&
        query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "descriptor Size below BusType offset does not record BusType");
  mock_desc_size = 29;
  mock_lower_information = 28;
  St = send_storage_query(diskD, StorageDeviceProperty, PropertyStandardQuery, 128, 0, NULL);
  check(NT_SUCCESS(St) &&
        query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "IRP Information below BusType offset does not record BusType");
  mock_lower_information = 29;
  mock_lower_status = STATUS_UNSUCCESSFUL_MOCK;
  St = send_storage_query(diskD, StorageDeviceProperty, PropertyStandardQuery, 128, 0, NULL);
  check(!NT_SUCCESS(St) &&
        query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "failed STORAGE_QUERY_PROPERTY does not record BusType");
  mock_lower_status = STATUS_SUCCESS;
  St = send_storage_query(diskD, StorageDeviceProperty, PropertyStandardQuery, 128, 0, NULL);
  check(NT_SUCCESS(St) && query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS &&
        Rep.Mode == A71G_MODE_DENY && Info == 64,
        "valid STORAGE_QUERY_PROPERTY completion records BusType for BusType fallback");
  Q = make_req(0x12, 1, 0, 0, 0, 0, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "bus fallback rejects a different BusType");
  Q = make_req(A71G_BUS_UFS, 2, 0, 0, 0, 0, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "bus fallback rejects a different PathId");
  Q = make_req(A71G_BUS_UFS, 1, 0, 1, 0, 0, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "bus fallback rejects a different Lun");

  /* SCSI denial paths and sense bytes on disk A (path0 target0 lun0). */
  check(send_read10(diskA, 0, 0, 0), "disk A READ(10) passes through in DENY mode");
  check(mock_lower_last == pdoA, "filter sends SCSI to the attached lower device");
  expect_deny_write(diskA, A71G_WINDOW_FIRST, 1,
                    STATUS_MEDIA_WRITE_PROTECTED, 0x07, 0x27,
                    SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID,
                    "DENY write returns CHECK CONDITION DATA PROTECT sense");
  expect_deny_write(diskA, 0, 1,
                    STATUS_MEDIA_WRITE_PROTECTED, 0x07, 0x27,
                    SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID,
                    "DENY write at block 0 is refused");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[16];
    unsigned char Data[16];
    unsigned char Sense[10];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    memset(Sense, 0xAA, sizeof(Sense));
    Cdb[0] = 0x1B;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_OUT,
             0, 0, 0, Cdb, 6, Data, sizeof(Data), Sense, sizeof(Sense));
    mock_lower_mode = 0;
    St = send_scsi(diskA, &Srb, &Irp);
    check(St == STATUS_MEDIA_WRITE_PROTECTED && mock_lower_calls == 0 &&
          Srb.SrbStatus == SRB_STATUS_ERROR && Srb.ScsiStatus == SCSISTAT_CHECK_CONDITION &&
          Sense[0] == 0xAA,
          "unknown data-out command denied without autosense when sense buffer short");
  }
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[16];
    unsigned char Data[16];
    unsigned char Sense[32];
    IRP Irp;
    int I, Zero = 1;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    memset(Sense, 0xAA, sizeof(Sense));
    Cdb[0] = 0x2A;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_OUT,
             0, 0, 0, Cdb, 5, Data, sizeof(Data), Sense, sizeof(Sense));
    mock_lower_mode = 0;
    St = send_scsi(diskA, &Srb, &Irp);
    for (I = 0; I < 18; I++) {
      if (I != 0 && I != 2 && I != 7 && I != 12 && Sense[I] != 0) {
        Zero = 0;
      }
    }
    check(St == STATUS_INVALID_DEVICE_REQUEST && mock_lower_calls == 0 &&
          Srb.SrbStatus == (SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID) &&
          Srb.ScsiStatus == SCSISTAT_CHECK_CONDITION &&
          Sense[0] == 0x70 && Sense[2] == 0x05 && Sense[7] == 10 &&
          Sense[12] == 0x24 && Srb.SenseInfoBufferLength == 18 && Zero,
          "truncated CDB returns INVALID_DEVICE_REQUEST ILLEGAL REQUEST sense");
  }
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[16];
    unsigned char Sense[32];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    memset(Sense, 0xAA, sizeof(Sense));
    Cdb[0] = 0x2A;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_OUT,
             0, 0, 0, Cdb, 9, NULL, 0, Sense, sizeof(Sense));
    mock_lower_mode = 0;
    St = send_scsi(diskA, &Srb, &Irp);
    check(St == STATUS_INVALID_DEVICE_REQUEST && mock_lower_calls == 0 &&
          Srb.SrbStatus == (SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID) &&
          Sense[2] == 0x05 && Sense[12] == 0x24,
          "short WRITE(10) CDB is refused as malformed shape");
  }
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Data[16];
    IRP Irp;
    init_srb(&Srb, SRB_FUNCTION_IO_CONTROL, 0, 0, 0, 0, NULL, 0,
             Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 0;
    St = send_scsi(diskA, &Srb, &Irp);
    check(St == STATUS_MEDIA_WRITE_PROTECTED && mock_lower_calls == 0 &&
          Srb.SrbStatus == SRB_STATUS_ACCESS_DENIED &&
          Irp.Completed && Irp.IoStatus.Information == 0,
          "SRB_FUNCTION_IO_CONTROL is denied and never reaches the lower driver");
  }
  {
    SCSI_REQUEST_BLOCK Srb;
    IRP Irp;
    init_srb(&Srb, SRB_FUNCTION_FLUSH, 0, 0, 0, 0, NULL, 0,
             NULL, 0, NULL, 0);
    mock_lower_mode = 0;
    St = send_scsi(diskA, &Srb, &Irp);
    check(NT_SUCCESS(St) && mock_lower_calls == 1 && !Irp.Completed,
          "other SRB functions (FLUSH) pass through");
  }

  /* Capacity(10) capture on A and capacity(16) capture on C. */
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x25;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             0, 0, 0, Cdb, 10, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 2;
    mock_completion_pending_return = 0;
    St = send_scsi(diskA, &Srb, &Irp);
    check(NT_SUCCESS(St) && mock_lower_calls == 1 && !Irp.PendingMarked,
          "READ CAPACITY(10) passes down and runs the completion routine");
  }
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS &&
        Rep.Size == A71G_REPORT_SIZE && Rep.Magic == A71G_MAGIC &&
        Rep.Mode == A71G_MODE_DENY && Info == 64,
        "CAPACITY(10) completion records Blocks/BlockSize for QUERY");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS - 1, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "capacity selector rejects wrong Blocks");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, 512, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "capacity selector rejects wrong BlockSize");
  Q = make_req(A71G_BUS_UFS, 0, 0, 1, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "capacity selector rejects wrong Lun");

  check(send_read10(diskC, 0, 0, 3), "disk C (LUN 3) observes identity");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[16];
    unsigned char Data[32];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x9E;
    Cdb[1] = 0x10;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             0, 0, 3, Cdb, 16, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 3;
    mock_completion_pending_return = 1;
    St = send_scsi(diskC, &Srb, &Irp);
    check(NT_SUCCESS(St) && mock_lower_calls == 1 && Irp.PendingMarked,
          "READ CAPACITY(16) completion propagates PendingReturned");
    mock_completion_pending_return = 0;
  }
  Q = make_req(A71G_BUS_UFS, 0, 0, 3, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS,
        "CAPACITY(16) completion records 64-bit Blocks/BlockSize");

  /* Disk F: bad service action, DATA_OUT capacity, short reply, failure, valid. */
  check(send_read10(diskF, 3, 0, 0), "disk F observes identity");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[16];
    unsigned char Data[32];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x9E;
    Cdb[1] = 0x11;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             3, 0, 0, Cdb, 16, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 3;
    St = send_scsi(diskF, &Srb, &Irp);
    check(NT_SUCCESS(St), "READ CAPACITY(16) with wrong service action passes through");
  }
  Q = make_req(A71G_BUS_UFS, 3, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "wrong READ CAPACITY(16) service action does not record capacity");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    unsigned char Sense[32];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    memset(Sense, 0xAA, sizeof(Sense));
    Cdb[0] = 0x25;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_OUT,
             3, 0, 0, Cdb, 10, Data, sizeof(Data), Sense, sizeof(Sense));
    mock_lower_mode = 2;
    St = send_scsi(diskF, &Srb, &Irp);
    check(St == STATUS_MEDIA_WRITE_PROTECTED && mock_lower_calls == 0 &&
          Sense[2] == 0x07 && Sense[12] == 0x27,
          "READ CAPACITY with DATA_OUT flag is denied as unknown data-out");
  }
  Q = make_req(A71G_BUS_UFS, 3, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "denied DATA_OUT capacity request records no capacity");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x25;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             3, 0, 0, Cdb, 10, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 2;
    Srb.DataTransferLength = 4;
    St = send_scsi(diskF, &Srb, &Irp);
    check(NT_SUCCESS(St), "short READ CAPACITY(10) reply passes through");
  }
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "short READ CAPACITY(10) reply (len 4) does not record capacity");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x25;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             3, 0, 0, Cdb, 10, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 1;
    mock_lower_status = STATUS_UNSUCCESSFUL_MOCK;
    St = send_scsi(diskF, &Srb, &Irp);
    check(!NT_SUCCESS(St), "failed READ CAPACITY(10) returns lower failure");
  }
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "failed READ CAPACITY(10) does not record capacity");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x25;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             3, 0, 0, Cdb, 10, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 2;
    St = send_scsi(diskF, &Srb, &Irp);
    check(NT_SUCCESS(St) && !Irp.PendingMarked,
          "valid READ CAPACITY(10) on F completes without pending return");
  }
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS,
        "valid READ CAPACITY(10) on F records capacity");
  check(send_read10(diskG, 4, 0, 0), "disk G observes identity");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x25;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             4, 0, 0, Cdb, 10, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 1;
    mock_lower_status = STATUS_UNSUCCESSFUL_MOCK;
    St = send_scsi(diskG, &Srb, &Irp);
    check(!NT_SUCCESS(St), "disk G failed capacity reaches caller");
  }
  Q = make_req(A71G_BUS_UFS, 4, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "failed capacity completion does not record disk G");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x25;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, 0,
             4, 0, 0, Cdb, 10, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 2;
    mock_lower_alter_capacity = 0;
    St = send_scsi(diskG, &Srb, &Irp);
    check(NT_SUCCESS(St) && !Irp.HasCompletion,
          "READ CAPACITY(10) without DATA_IN passes through without a completion hook");
    check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
          "READ CAPACITY(10) without DATA_IN does not record capacity");
  }
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x25;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             4, 0, 0, Cdb, 6, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 2;
    mock_lower_alter_capacity = 0;
    St = send_scsi(diskG, &Srb, &Irp);
    check(NT_SUCCESS(St) && !Irp.HasCompletion,
          "short READ CAPACITY(10) CDB passes through without a completion hook");
    check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
          "short READ CAPACITY(10) CDB does not record capacity");
  }
  {
    int Alter;
    for (Alter = 1; Alter <= 5; Alter++) {
      SCSI_REQUEST_BLOCK Srb;
      unsigned char Cdb[10];
      unsigned char Data[8];
      IRP Irp;
      RtlZeroMemory(Cdb, sizeof(Cdb));
      RtlZeroMemory(Data, sizeof(Data));
      Cdb[0] = 0x25;
      init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
               4, 0, 0, Cdb, 10, Data, sizeof(Data), NULL, 0);
      mock_lower_mode = 2;
      mock_lower_alter_capacity = Alter;
      St = send_scsi(diskG, &Srb, &Irp);
      mock_lower_alter_capacity = 0;
      check(NT_SUCCESS(St) &&
            query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
            Alter == 1 ? "capacity completion rejects an altered SRB function" :
            Alter == 2 ? "capacity completion rejects a shortened completion CDB" :
            Alter == 3 ? "capacity completion rejects a cleared DATA_IN completion" :
            Alter == 4 ? "capacity completion rejects a DATA_OUT completion" :
                         "capacity completion rejects a NULL completion buffer");
    }
  }

  /* Collision: two disk instances with the same selector identity. */
  check(send_read10(diskB, 0, 0, 0), "disk B (LUN 1) observes identity");
  mock_lower_mode = 0;
  mock_lower_status = STATUS_SUCCESS;
  mock_lower_information = 128;
  mock_desc_size = 29;
  mock_desc_bus = A71G_BUS_UFS;
  mock_lower_mode = 4;
  St = send_storage_query(diskB, StorageDeviceProperty, PropertyStandardQuery, 128, 0, NULL);
  check(NT_SUCCESS(St), "disk B storage query completes");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[8];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    Cdb[0] = 0x25;
    /* Make disk B the same capacity identity as A (same path/target specifically 0/0). */
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_IN,
             0, 0, 0, Cdb, 10, Data, sizeof(Data), NULL, 0);
    mock_lower_mode = 2;
    St = send_scsi(diskB, &Srb, &Irp);
    check(NT_SUCCESS(St), "disk B capacity reply completes");
  }
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_COLLISION,
        "duplicate matching disk instances return OBJECT_NAME_COLLISION");
  /* Change B identity to LUN 1 so it no longer collides with A on path/target/lun. */
  check(send_read10(diskB, 0, 0, 1), "disk B re-observed at LUN 1");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS,
        "unique LUN 0 selector resolves after collision removed");

  /* CONFIGURE requires both observed BusType and observed capacity. */
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_INVALID_PARAMETER,
        "CONFIGURE refuses capacity-only disk A before BusType is observed");
  Q = make_req(A71G_BUS_UFS, 1, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_INVALID_PARAMETER,
        "CONFIGURE refuses bus-only disk D before capacity is observed");
  check(observe_bus(diskA, A71G_BUS_UFS), "disk A records observed BusType");
  check(observe_capacity(diskD, 1, 0, 0), "disk D records observed capacity");
  Q = make_req(0x12, 1, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_OBJECT_NAME_NOT_FOUND,
        "CONFIGURE refuses a selector with wrong observed BusType");
  Q = make_req(A71G_BUS_UFS, 1, 0, 0, 0, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_OBJECT_NAME_NOT_FOUND,
        "CONFIGURE rejects zero Blocks");
  Q = make_req(A71G_BUS_UFS, 1, 0, 0, A71G_DISK_BLOCKS + 1, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_OBJECT_NAME_NOT_FOUND,
        "CONFIGURE rejects Blocks larger than the phone disk");
  Q = make_req(A71G_BUS_UFS, 1, 0, 0, A71G_DISK_BLOCKS - 1, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_OBJECT_NAME_NOT_FOUND,
        "CONFIGURE rejects Blocks smaller than observed capacity");
  Q = make_req(A71G_BUS_UFS, 1, 0, 0, A71G_DISK_BLOCKS, 512, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_OBJECT_NAME_NOT_FOUND,
        "CONFIGURE rejects wrong BlockSize");
  Q = make_req(A71G_BUS_UFS, 1, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_SUCCESS &&
        Rep.Mode == A71G_MODE_DENY && Rep.BusType == A71G_BUS_UFS &&
        Rep.PathId == 1 && Rep.TargetId == 0 && Rep.Lun == 0 &&
        Rep.BlockSize == A71G_BLOCK && Rep.Blocks == A71G_DISK_BLOCKS &&
        Rep.First == 0 && Rep.Last == 0,
        "CONFIGURE stores full disk identity report and leaves it in DENY");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_SUCCESS &&
        Rep.PathId == 0 && Rep.Lun == 0,
        "CONFIGURE succeeds for LUN 0");
  check(observe_bus(diskC, A71G_BUS_UFS), "disk C records observed BusType");
  Q = make_req(A71G_BUS_UFS, 0, 0, 3, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_SUCCESS && Rep.Lun == 3,
        "CONFIGURE succeeds for LUN 3");
  check(observe_bus(diskF, A71G_BUS_UFS), "disk F records observed BusType");
  Q = make_req(A71G_BUS_UFS, 3, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_SUCCESS && Rep.PathId == 3,
        "CONFIGURE succeeds for path 3");
  Q = make_req(A71G_BUS_UFS, 0, 0, 1, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_configure(NULL, &Q, &Rep) == STATUS_SUCCESS && Rep.Lun == 1,
        "CONFIGURE succeeds for LUN 1");

  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK,
               A71G_MODE_WINDOW, A71G_WINDOW_FIRST, A71G_WINDOW_LAST);
  check(do_window(NULL, &Q, &Rep) == STATUS_SUCCESS &&
        Rep.Mode == A71G_MODE_WINDOW &&
        Rep.First == A71G_WINDOW_FIRST && Rep.Last == A71G_WINDOW_LAST,
        "WINDOW arms exact window on configured UFS path0 target0 LUN0");
  Q = make_req(A71G_BUS_UFS, 0, 0, 1, A71G_DISK_BLOCKS, A71G_BLOCK,
               A71G_MODE_WINDOW, A71G_WINDOW_FIRST, A71G_WINDOW_LAST);
  check(do_window(NULL, &Q, &Rep) == STATUS_ACCESS_DENIED,
        "WINDOW refuses LUN 1");
  Q = make_req(A71G_BUS_UFS, 0, 0, 3, A71G_DISK_BLOCKS, A71G_BLOCK,
               A71G_MODE_WINDOW, A71G_WINDOW_FIRST, A71G_WINDOW_LAST);
  check(do_window(NULL, &Q, &Rep) == STATUS_ACCESS_DENIED,
        "WINDOW refuses LUN 3");
  Q = make_req(A71G_BUS_UFS, 1, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK,
               A71G_MODE_WINDOW, A71G_WINDOW_FIRST, A71G_WINDOW_LAST);
  check(do_window(NULL, &Q, &Rep) == STATUS_ACCESS_DENIED,
        "WINDOW refuses path 1");
  Q = make_req(A71G_BUS_UFS, 3, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK,
               A71G_MODE_WINDOW, A71G_WINDOW_FIRST, A71G_WINDOW_LAST);
  check(do_window(NULL, &Q, &Rep) == STATUS_ACCESS_DENIED,
        "WINDOW refuses path 3");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(do_window(NULL, &Q, &Rep) == STATUS_ACCESS_DENIED,
        "WINDOW refuses a non-window request range");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK,
               A71G_MODE_WINDOW, A71G_WINDOW_FIRST - 1, A71G_WINDOW_LAST);
  check(do_window(NULL, &Q, &Rep) == STATUS_ACCESS_DENIED,
        "WINDOW refuses off-by-one window start");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS &&
        Rep.Mode == A71G_MODE_WINDOW, "LUN 0 report shows armed WINDOW mode");
  Q = make_req(A71G_BUS_UFS, 0, 0, 1, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS &&
        Rep.Mode == A71G_MODE_DENY, "other LUN reports stay DENY");

  /* Allowed and refused writes with LUN 0 armed. */
  expect_allowed_write(diskA, 0x2A, A71G_WINDOW_FIRST, 1, 0, 0, 0,
                             "WRITE(10) at window start is passed to lower");
  expect_allowed_write(diskA, 0x8A, A71G_TAIL_HEADER, 1, 0, 0, 0,
                             "WRITE(16) at backup GPT header is passed");
  expect_allowed_write(diskA, 0x0A, 2, 2, 0, 0, 0,
                             "WRITE(6) inside primary GPT entries is passed");
  expect_allowed_write(diskA, 0xAA, A71G_WINDOW_LAST, 1, 0, 0, 0,
                             "WRITE(12) at window end is passed");
  expect_allowed_write(diskA, 0x2E, A71G_WINDOW_FIRST, 1, 0, 0, 0,
                             "WRITE AND VERIFY(10) in window is passed");
  expect_allowed_write(diskA, 0x93, A71G_TAIL_ENTRIES, 2, 0, 0, 0,
                             "WRITE SAME(16) over backup GPT entries is passed");
  expect_deny_write(diskA, 0, 1, STATUS_MEDIA_WRITE_PROTECTED, 0x07, 0x27,
                    SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID,
                    "WRITE(10) at block 0 is still refused in WINDOW mode");
  expect_deny_write(diskA, A71G_WINDOW_LAST, 2, STATUS_MEDIA_WRITE_PROTECTED,
                    0x07, 0x27, SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID,
                    "WRITE(10) straddling window end is refused");
  expect_deny_write(diskA, 1, 4, STATUS_MEDIA_WRITE_PROTECTED,
                    0x07, 0x27, SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID,
                    "WRITE(10) straddling primary GPT range is refused");
  expect_deny_write(diskA, A71G_WINDOW_FIRST, 0, STATUS_INVALID_DEVICE_REQUEST,
                    0x05, 0x24, SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID,
                    "zero-block WRITE(10) in WINDOW mode is malformed shape");
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[4096];
    unsigned char Sense[32];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    memset(Sense, 0xAA, sizeof(Sense));
    Cdb[0] = 0x2A;
    Cdb[2] = (UCHAR)(A71G_WINDOW_FIRST >> 24);
    Cdb[3] = (UCHAR)(A71G_WINDOW_FIRST >> 16);
    Cdb[4] = (UCHAR)(A71G_WINDOW_FIRST >> 8);
    Cdb[5] = (UCHAR)A71G_WINDOW_FIRST;
    Cdb[8] = 1;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_OUT,
             0, 0, 1, Cdb, 10, Data, sizeof(Data), Sense, sizeof(Sense));
    mock_lower_mode = 0;
    St = send_scsi(diskB, &Srb, &Irp);
    check(St == STATUS_MEDIA_WRITE_PROTECTED && mock_lower_calls == 0 &&
          Sense[2] == 0x07 && Sense[12] == 0x27 &&
          Srb.SrbStatus == (SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID),
          "LUN 1 write remains denied (guard mode DENY)");
  }
  {
    SCSI_REQUEST_BLOCK Srb;
    unsigned char Cdb[10];
    unsigned char Data[4096];
    unsigned char Sense[32];
    IRP Irp;
    RtlZeroMemory(Cdb, sizeof(Cdb));
    RtlZeroMemory(Data, sizeof(Data));
    memset(Sense, 0xAA, sizeof(Sense));
    Cdb[0] = 0x2A;
    Cdb[2] = (UCHAR)(A71G_WINDOW_FIRST >> 24);
    Cdb[3] = (UCHAR)(A71G_WINDOW_FIRST >> 16);
    Cdb[4] = (UCHAR)(A71G_WINDOW_FIRST >> 8);
    Cdb[5] = (UCHAR)A71G_WINDOW_FIRST;
    Cdb[8] = 1;
    init_srb(&Srb, SRB_FUNCTION_EXECUTE_SCSI, SRB_FLAGS_DATA_OUT,
             3, 0, 0, Cdb, 10, Data, sizeof(Data), Sense, sizeof(Sense));
    mock_lower_mode = 0;
    St = send_scsi(diskF, &Srb, &Irp);
    check(St == STATUS_MEDIA_WRITE_PROTECTED && mock_lower_calls == 0 &&
          Sense[2] == 0x07 && Sense[12] == 0x27,
          "disk F write remains denied in DENY mode");
  }

  /* Specific and broadcast DENY. */
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(ctl_call(IOCTL_A71GUARD_DENY, &Q, sizeof(Q), &Rep, sizeof(Rep), 0, &Info) ==
        STATUS_SUCCESS && Rep.Mode == A71G_MODE_DENY &&
        Rep.First == 0 && Rep.Last == 0 && Info == 64,
        "DENY on LUN 0 selector clears WINDOW report");
  expect_deny_write(diskA, A71G_WINDOW_FIRST, 1, STATUS_MEDIA_WRITE_PROTECTED,
                    0x07, 0x27, SRB_STATUS_ERROR | SRB_STATUS_AUTOSENSE_VALID,
                    "write after DENY is refused again");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK,
               A71G_MODE_WINDOW, A71G_WINDOW_FIRST, A71G_WINDOW_LAST);
  check(do_window(NULL, &Q, &Rep) == STATUS_SUCCESS, "re-arm LUN 0 window");
  Q = make_req(0, 0, 0, 0, 0, 0, 0, 0, 0);
  /* valid header for broadcast DENY */
  Q.Size = A71G_REQUEST_SIZE;
  Q.Magic = A71G_MAGIC;
  Q.Version = A71G_VERSION;
  Q.Role = A71G_ROLE_DISK;
  check(ctl_call(IOCTL_A71GUARD_DENY, &Q, sizeof(Q), &Rep, sizeof(Rep), 0, &Info) ==
        STATUS_SUCCESS && Rep.Mode == A71G_MODE_DENY && Info == 64,
        "all-zero-selector DENY broadcast returns default DENY report");
  Q = make_req(A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS &&
        Rep.Mode == A71G_MODE_DENY,
        "broadcast DENY clears LUN 0 WINDOW mode");
  Q = make_req(A71G_BUS_UFS, 0, 0, 1, A71G_DISK_BLOCKS, A71G_BLOCK, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS &&
        Rep.Mode == A71G_MODE_DENY,
        "broadcast DENY leaves LUN 1 DENY");

  /* PnP remove and other dispatch. */
  mock_lower_mode = 0;
  mock_lower_status = STATUS_SUCCESS;
  mock_lower_information = 128;
  mock_desc_size = 29;
  mock_desc_bus = A71G_BUS_UFS;
  check(send_read10(diskE, 2, 0, 0), "disk E observes identity");
  mock_lower_mode = 4;
  St = send_storage_query(diskE, StorageDeviceProperty, PropertyStandardQuery, 128, 0, NULL);
  Q = make_req(A71G_BUS_UFS, 2, 0, 0, 0, 0, A71G_MODE_DENY, 0, 0);
  check(NT_SUCCESS(St) && query_report(NULL, &Q, &Rep, &Info) == STATUS_SUCCESS,
        "disk E present before IRP_MN_REMOVE_DEVICE");
  check(NT_SUCCESS(send_plain(diskE, IRP_MJ_PNP, IRP_MN_START_DEVICE, NULL)) &&
        mock_detach_calls == 0 && mock_delete_calls == 0,
        "non-remove PNP IRP passes through without detaching");
  St = send_plain(diskE, IRP_MJ_PNP, IRP_MN_REMOVE_DEVICE, NULL);
  check(NT_SUCCESS(St) && mock_detach_calls == 1 && mock_detached_device == pdoE &&
        mock_delete_calls == 1 && mock_deleted_device == diskE &&
        diskE->MockDeleted,
        "IRP_MN_REMOVE_DEVICE detaches and deletes the filter device");
  Q = make_req(A71G_BUS_UFS, 2, 0, 0, 0, 0, A71G_MODE_DENY, 0, 0);
  check(query_report(NULL, &Q, &Rep, &Info) == STATUS_OBJECT_NAME_NOT_FOUND,
        "removed disk E no longer matches control selectors");

  {
    IRP Irp;
    mock_po_start_calls = 0;
    mock_po_call_calls = 0;
    mock_po_lower = NULL;
    St = send_plain(mock_control, IRP_MJ_POWER, 0, &Irp);
    check(NT_SUCCESS(St) && Irp.Completed &&
          mock_po_start_calls == 1 && mock_po_call_calls == 0,
          "control POWER completes without a lower device");
    mock_po_start_calls = 0;
    mock_po_call_calls = 0;
    St = send_plain(diskA, IRP_MJ_POWER, 0, &Irp);
    check(NT_SUCCESS(St) && !Irp.Completed &&
          mock_po_start_calls == 1 && mock_po_call_calls == 1 &&
          mock_po_lower == pdoA,
          "disk POWER calls PoStartNextPowerIrp then lower PoCallDriver");
  }
  {
    IRP Irp;
    mock_lower_mode = 0;
    St = send_plain(diskA, IRP_MJ_CREATE, 0, &Irp);
    check(NT_SUCCESS(St) && mock_lower_calls == 1 && !Irp.Completed,
          "disk CREATE passes through to lower");
    St = send_plain(diskA, IRP_MJ_FLUSH_BUFFERS, 0, &Irp);
    check(NT_SUCCESS(St) && mock_lower_calls == 1 && !Irp.Completed,
          "disk default major function passes through to lower");
  }

  printf("H38: %d checks passed, %d failed\n", passed, failed);
  return failed ? 1 : 0;
}
