/* Test-only shim for the A71Touch KMDF source.
 *
 * This is not a Windows ABI.  It lets the same A71Touch.c / Transport.c /
 * Report.c source run on an AArch64 test CPU under QEMU, while the real
 * A71Touch.sys is still checked separately by H22.
 */
#ifndef A71TEST_H
#define A71TEST_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef uint8_t   UCHAR;
typedef uint8_t   BOOLEAN;
typedef uint8_t   UINT8;
typedef uint16_t  USHORT;
typedef uint16_t  UINT16;
typedef uint32_t  ULONG;
typedef uint32_t  UINT32;
typedef uint64_t  ULONG_PTR;
typedef uint64_t  UINT64;
typedef int32_t   LONG;
typedef uint32_t  NTSTATUS;
typedef uint32_t  ACCESS_MASK;

typedef void      VOID;
typedef void     *PVOID;
typedef ULONG    *PULONG;
typedef UCHAR    *PUCHAR;
typedef USHORT   *PUSHORT;
typedef uint32_t *PUINT32;

#ifndef TRUE
#define TRUE 1
#endif
#ifndef FALSE
#define FALSE 0
#endif

typedef struct _PHYSICAL_ADDRESS {
  uint64_t QuadPart;
} PHYSICAL_ADDRESS, *PPHYSICAL_ADDRESS;

typedef struct _UNICODE_STRING {
  USHORT Length;
  USHORT MaximumLength;
  uint16_t *Buffer;
} UNICODE_STRING, *PUNICODE_STRING;

typedef struct _WDFOBJECT *WDFOBJECT;
typedef WDFOBJECT WDFDEVICE;
typedef WDFOBJECT WDFQUEUE;
typedef WDFOBJECT WDFTIMER;
typedef WDFOBJECT WDFDRIVER;
typedef WDFOBJECT WDFREQUEST;
typedef struct _WDFDEVICE_INIT *PWDFDEVICE_INIT;

#define WDF_NO_HANDLE ((WDFDRIVER *)0)
#define WDF_NO_OBJECT_ATTRIBUTES ((PWDF_OBJECT_ATTRIBUTES)0)

#define NT_SUCCESS(Status) (((int32_t)(Status)) >= 0)
#define STATUS_SUCCESS ((NTSTATUS)0x00000000u)
#define STATUS_UNSUCCESSFUL ((NTSTATUS)0xC0000001u)
#define STATUS_INVALID_DEVICE_REQUEST ((NTSTATUS)0xC0000010u)
#define STATUS_DEVICE_NOT_READY ((NTSTATUS)0xC00000A3u)
#define STATUS_INSUFFICIENT_RESOURCES ((NTSTATUS)0xC000009Au)
#define STATUS_DEVICE_CONFIGURATION_ERROR ((NTSTATUS)0xC0000182u)
#define STATUS_NOT_SUPPORTED ((NTSTATUS)0xC00000BBu)

#define UNREFERENCED_PARAMETER(x) ((void)(x))
#define RtlZeroMemory(Destination, Length) memset((Destination), 0, (Length))
#define RtlCopyMemory(Destination, Source, Length) memcpy((Destination), (Source), (Length))
#define RtlEqualMemory(Source1, Source2, Length) (memcmp((Source1), (Source2), (Length)) == 0)

void *memset(void *, int, size_t);
void *memcpy(void *, const void *, size_t);
int   memcmp(const void *, const void *, size_t);

/* Runtime hooks.  The user-mode harness points these at the software model;
 * the system harness lets the load/store execute at the A71 physical address
 * so QEMU raises a data abort and the guest exception vector emulates TLMM.
 */
uint32_t A71TestMmioRead(uintptr_t Address);
void     A71TestMmioWrite(uintptr_t Address, uint32_t Value);
void     A71TestDelayUs(uint32_t Us);
void    *A71TestAlloc(size_t Size);
void     A71TestFree(void *Pointer);
void     A71TestPrint(const char *Text);

#define READ_REGISTER_ULONG(p)  (A71TestMmioRead((uintptr_t)(p)))
#define WRITE_REGISTER_ULONG(p, v) A71TestMmioWrite((uintptr_t)(p), (uint32_t)(v))

#define KeStallExecutionProcessor(Us) A71TestDelayUs((uint32_t)(Us))

#ifdef __cplusplus
}
#endif

/* WDF types and functions live in wdf.h; this file is the common base. */
#endif
