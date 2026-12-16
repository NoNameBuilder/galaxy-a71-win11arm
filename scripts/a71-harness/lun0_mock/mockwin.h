/*
 * Minimal mock Win32/IOCTL surface for compiling the real windrv/a71lun0
 * tool on the host. Only the calls and structures used by a71lun0.c exist.
 */
#ifndef A71_LUN0_MOCKWIN_H
#define A71_LUN0_MOCKWIN_H

#include <stddef.h>
#include <stdint.h>
#include "GuardCore.h"

#ifndef __declspec
#define __declspec(x)
#endif

typedef uint8_t  BYTE, UCHAR, BOOLEAN;
typedef uint16_t WORD, USHORT;
typedef uint32_t DWORD, UINT, ULONG;
typedef int32_t  LONG, LONG32;
typedef int64_t  LONGLONG;
typedef uint64_t DWORD64, ULONGLONG;
typedef int      BOOL;
typedef void     VOID;
typedef void    *PVOID, *LPVOID;
typedef void    *HANDLE;
typedef uintptr_t ULONG_PTR;
typedef const wchar_t *LPCWSTR;
typedef wchar_t       *LPWSTR;

typedef union _LARGE_INTEGER {
  LONGLONG QuadPart;
} LARGE_INTEGER, *PLARGE_INTEGER;

typedef struct _OVERLAPPED {
  ULONG_PTR Internal;
} OVERLAPPED, *LPOVERLAPPED;

#define TRUE  1
#define FALSE 0
#define WINAPI
#define INVALID_HANDLE_VALUE ((HANDLE)(intptr_t)-1)
#define NULL ((void *)0)

#define GENERIC_READ     0x80000000u
#define GENERIC_WRITE    0x40000000u
#define FILE_SHARE_READ  0x00000001u
#define FILE_SHARE_WRITE 0x00000002u
#define OPEN_EXISTING    3u
#define FILE_ATTRIBUTE_NORMAL 0x80u
#define FILE_BEGIN       0u

#define NO_ERROR 0u
#define ERROR_ACCESS_DENIED 5u
#define ERROR_FAILED_SERVICE_CONTROLLER_CONNECT 1063u
#define ERROR_SERVICE_SPECIFIC_ERROR 1066u

#define SERVICE_WIN32_OWN_PROCESS 0x10u
#define SERVICE_START_PENDING     2u
#define SERVICE_STOPPED           1u

typedef struct _SERVICE_STATUS {
  DWORD dwServiceType;
  DWORD dwCurrentState;
  DWORD dwControlsAccepted;
  DWORD dwWin32ExitCode;
  DWORD dwServiceSpecificExitCode;
  DWORD dwCheckPoint;
  DWORD dwWaitHint;
} SERVICE_STATUS, *LPSERVICE_STATUS;

typedef DWORD (WINAPI *LPHANDLER_FUNCTION_EX)(DWORD, DWORD, LPVOID, LPVOID);
typedef void (WINAPI *LPSERVICE_MAIN_FUNCTIONW)(DWORD, LPWSTR *);
typedef struct _SERVICE_TABLE_ENTRYW {
  LPWSTR lpServiceName;
  LPSERVICE_MAIN_FUNCTIONW lpServiceProc;
} SERVICE_TABLE_ENTRYW;
typedef HANDLE SERVICE_STATUS_HANDLE;

/* winioctl / ntddscsi surface */
#define IOCTL_STORAGE_QUERY_PROPERTY       0x002D1400u
#define IOCTL_SCSI_GET_ADDRESS             0x00041018u
#define IOCTL_DISK_GET_DRIVE_GEOMETRY_EX   0x000700A0u
#define IOCTL_DISK_GET_DISK_ATTRIBUTES     0x00070050u
#define IOCTL_DISK_SET_DISK_ATTRIBUTES     0x0007C058u

typedef struct _STORAGE_PROPERTY_QUERY {
  DWORD PropertyId;
  DWORD QueryType;
  BYTE  AdditionalParameters[1];
} STORAGE_PROPERTY_QUERY;

typedef struct _STORAGE_DEVICE_DESCRIPTOR {
  DWORD Version;
  DWORD Size;
  BYTE  DeviceType;
  BYTE  DeviceTypeModifier;
  BOOLEAN RemovableMedia;
  BOOLEAN CommandQueueing;
  DWORD VendorIdOffset;
  DWORD ProductIdOffset;
  DWORD ProductRevisionOffset;
  DWORD SerialNumberOffset;
  DWORD BusType;
  DWORD RawPropertiesLength;
  BYTE  RawDeviceProperties[1];
} STORAGE_DEVICE_DESCRIPTOR;

#define StorageDeviceProperty 0u
#define PropertyStandardQuery 0u

typedef struct _SCSI_ADDRESS {
  ULONG Length;
  UCHAR PortNumber;
  UCHAR PathId;
  UCHAR TargetId;
  UCHAR Lun;
} SCSI_ADDRESS;

typedef struct _DISK_GEOMETRY {
  LARGE_INTEGER Cylinders;
  DWORD MediaType;
  DWORD TracksPerCylinder;
  DWORD SectorsPerTrack;
  DWORD BytesPerSector;
} DISK_GEOMETRY;

typedef struct _DISK_GEOMETRY_EX {
  DISK_GEOMETRY Geometry;
  LARGE_INTEGER DiskSize;
} DISK_GEOMETRY_EX;

typedef struct _GET_DISK_ATTRIBUTES {
  DWORD Version;
  DWORD Attributes;
} GET_DISK_ATTRIBUTES;

typedef struct _SET_DISK_ATTRIBUTES {
  ULONG Version;
  BOOLEAN Persist;
  UCHAR Pad[3];
  DWORD Attributes;
  DWORD AttributesMask;
  DWORD Reserved;
} SET_DISK_ATTRIBUTES;

#define DISK_ATTRIBUTE_OFFLINE   0x1u
#define DISK_ATTRIBUTE_READ_ONLY 0x2u

/* ---- mock state visible to the test driver ---------------------------- */

#define MOCK_MAX_DISKS 16
#define MOCK_MAX_BLOCKS 32
#define MOCK_MAX_GCALLS 512
#define MOCK_MAX_STATUS 32
#define MOCK_MAX_OUTPUT 8192

typedef struct {
  unsigned long long Lba;
  unsigned char Data[4096];
} MOCK_BLOCK;

typedef struct {
  int present;
  int open_fail;
  int guard_present;
  A71G_REPORT guard;
  unsigned BusType;
  unsigned PathId;
  unsigned TargetId;
  unsigned Lun;
  unsigned PortNumber;
  unsigned long long Blocks;
  unsigned BlockSize;
  int offline;
  int readonly;
  int fail_query_property;
  int fail_scsi_address;
  int fail_geometry;
  int fail_get_attributes;
  int fail_set_attributes;
  int ignore_set_attributes;
  int fail_read;
  int read_fail_lba;           /* -1 = none */
  int fail_write_after;        /* -1 = none; fail when write_count >= this */
  int ignore_writes;           /* WriteFile succeeds but leaves blocks unchanged */
  int fail_flush;
  MOCK_BLOCK BlocksData[MOCK_MAX_BLOCKS];
  int nblocks;
  unsigned write_count;
  unsigned long long written_lbas[32];
  unsigned flush_count;
  unsigned set_attrs_calls;
  unsigned last_set_attributes;
  unsigned last_set_mask;
} MOCK_DISK;

typedef struct {
  unsigned Code;
  A71G_REQUEST Request;
  int Ok;
} MOCK_GCALL;

typedef struct {
  DWORD State;
  DWORD CheckPoint;
  DWORD Win32ExitCode;
  DWORD SpecificExitCode;
} MOCK_STATUS_EVENT;

extern MOCK_DISK mock_disks[MOCK_MAX_DISKS];
extern MOCK_GCALL mock_gcalls[MOCK_MAX_GCALLS];
extern int mock_ngcalls;
extern unsigned char mock_output[MOCK_MAX_OUTPUT];
extern unsigned mock_output_len;
extern int mock_created_handles_open;
extern int mock_guard_opened;
extern int mock_disk_opened[MOCK_MAX_DISKS];
extern int mock_template_opened;
extern int mock_gpt_opened;
extern int mock_gpt_open_missing;
extern unsigned char mock_diskpart[4096];
extern unsigned mock_diskpart_len;
extern int mock_template_exists;
extern unsigned char mock_gpt[6][4096];
extern unsigned mock_gpt_size[6];
extern int mock_gpt_present[6];
extern int mock_guard_open_fail;
extern unsigned mock_guard_fail_code;
extern int mock_guard_bad_report;
extern int mock_service_mode;       /* 0 console(1063), 1 dispatch, 2 other error */
extern int mock_dispatcher_calls;
extern int mock_service_main_calls;
extern int mock_register_fail;
extern int mock_register_calls;
extern MOCK_STATUS_EVENT mock_status[MOCK_MAX_STATUS];
extern int mock_nstatus;
extern int mock_exited;
extern UINT mock_exit_code;

void mock_reset(void);
void mock_set_cmdline(const char *ascii);
int  mock_run_tool(void (*entry)(void), UINT *exit_code);
void mock_disk_add(int index, unsigned bus, unsigned path, unsigned target,
                   unsigned lun, unsigned long long blocks, unsigned bs,
                   unsigned port, int guard_present);
void mock_disk_set_guard(int index, A71G_REPORT rep);
void mock_disk_set_block(int index, unsigned long long lba,
                         const unsigned char *data);
const unsigned char *mock_disk_get_block(int index, unsigned long long lba);
void mock_disk_guard_default(int index);
int  mock_disk_guard_window(int index);

/* Win32 API surface used by a71lun0.c */
HANDLE WINAPI CreateFileW(LPCWSTR name, DWORD access, DWORD share, LPVOID sec,
                          DWORD disp, DWORD flags, HANDLE tmpl);
BOOL WINAPI DeviceIoControl(HANDLE h, DWORD code, LPVOID in, DWORD inSize,
                            LPVOID out, DWORD outSize, DWORD *ret, LPOVERLAPPED ov);
BOOL WINAPI ReadFile(HANDLE h, LPVOID buf, DWORD n, DWORD *got, LPOVERLAPPED ov);
BOOL WINAPI WriteFile(HANDLE h, const void *buf, DWORD n, DWORD *written, LPOVERLAPPED ov);
BOOL WINAPI GetFileSizeEx(HANDLE h, PLARGE_INTEGER size);
BOOL WINAPI SetFilePointerEx(HANDLE h, LARGE_INTEGER off, PLARGE_INTEGER newp,
                             DWORD method);
BOOL WINAPI FlushFileBuffers(HANDLE h);
BOOL WINAPI CloseHandle(HANDLE h);
HANDLE WINAPI GetStdHandle(DWORD which);
LPWSTR WINAPI GetCommandLineW(void);
BOOL WINAPI StartServiceCtrlDispatcherW(const SERVICE_TABLE_ENTRYW *table);
SERVICE_STATUS_HANDLE WINAPI RegisterServiceCtrlHandlerExW(LPCWSTR name,
                                                    LPHANDLER_FUNCTION_EX handler,
                                                    LPVOID context);
BOOL WINAPI SetServiceStatus(SERVICE_STATUS_HANDLE h, LPSERVICE_STATUS status);
DWORD WINAPI GetLastError(void);
void WINAPI ExitProcess(UINT code);

#endif
