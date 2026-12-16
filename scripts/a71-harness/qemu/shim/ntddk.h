#ifndef A71TEST_NTDDK_H
#define A71TEST_NTDDK_H

#include "a71test.h"

typedef struct _DRIVER_OBJECT {
  uint32_t unused;
} DRIVER_OBJECT, *PDRIVER_OBJECT;

typedef struct _DEVICE_OBJECT {
  uint32_t unused;
} DEVICE_OBJECT, *PDEVICE_OBJECT;

typedef struct _CM_PARTIAL_RESOURCE_DESCRIPTOR {
  UCHAR Type;
  UCHAR ShareDisposition;
  USHORT Flags;
  union {
    struct {
      PHYSICAL_ADDRESS Start;
      ULONG Length;
    } Memory;
    struct {
      ULONG Level;
      ULONG Vector;
      ULONG Affinity;
    } Interrupt;
    struct {
      ULONG Data[3];
    } Generic;
  } u;
} CM_PARTIAL_RESOURCE_DESCRIPTOR, *PCM_PARTIAL_RESOURCE_DESCRIPTOR;

#define CmResourceTypeNull 0
#define CmResourceTypePort 1
#define CmResourceTypeInterrupt 2
#define CmResourceTypeMemory 3
#define CmResourceTypeDma 4
#define CmResourceTypeDeviceSpecific 5

typedef struct _CM_RESOURCE_LIST {
  ULONG Count;
  CM_PARTIAL_RESOURCE_DESCRIPTOR List[1];
} CM_RESOURCE_LIST, *PCM_RESOURCE_LIST;

PVOID MmMapIoSpace(PHYSICAL_ADDRESS PhysicalAddress, size_t NumberOfBytes, ULONG CacheType);
void  MmUnmapIoSpace(PVOID BaseAddress, size_t NumberOfBytes);

#define MmNonCached 0

#define DbgPrint(...) A71TestPrint("")

#endif
