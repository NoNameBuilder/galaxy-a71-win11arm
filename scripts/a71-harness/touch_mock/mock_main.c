/*
 * Host-side test of the real A71Touch.c driver against a mock KMDF surface
 * and a simulated TLMM/I2C sec_ts controller.
 *
 * This is compiled together with windrv/A71Touch/A71Touch.c, Transport.c and
 * Report.c. It drives DriverEntry, EvtDriverDeviceAdd, Prepare/Release
 * Hardware, D0Entry/D0Exit, the poll timer and the HID IOCTL handler. The
 * mock models the calls A71Touch.c makes, not the Windows kernel ABI.
 */
#include <stdarg.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "mock_wdf.h"

/* ---- object table --------------------------------------------------------- */

enum {
  OBJ_FREE = 0,
  OBJ_DRIVER,
  OBJ_DEVICE,
  OBJ_INIT,
  OBJ_QUEUE,
  OBJ_TIMER,
  OBJ_REQUEST,
  OBJ_LIST
};

struct MOCK_WDF_OBJECT {
  int kind;
  int in_use;

  /* OBJ_INIT / OBJ_DEVICE */
  int is_filter;
  WDF_PNPPOWER_EVENT_CALLBACKS callbacks;

  /* OBJ_DEVICE */
  void *context;
  size_t context_size;
  WDFQUEUE default_queue;
  WDFQUEUE pending_queue;
  WDFTIMER timer;

  /* OBJ_DRIVER */
  WDF_DRIVER_CONFIG driver_cfg;

  /* OBJ_QUEUE */
  WDFDEVICE queue_device;
  WDF_IO_QUEUE_DISPATCH_TYPE dispatch_type;
  WDF_TRI_STATE power_managed;
  PFN_WDF_IO_QUEUE_IO_INTERNAL_DEVICE_CONTROL ioctl_cb;

  /* OBJ_TIMER */
  WDFOBJECT parent;
  PFN_WDF_TIMER timer_func;
  ULONG timer_period;
  int timer_started;
  LONGLONG timer_due;

  /* OBJ_REQUEST */
  UCHAR *buffer;
  size_t capacity;
  int completed;
  NTSTATUS status;
  ULONG_PTR info;
  int complete_calls;
  int queued;
  WDFQUEUE queued_on;

  /* OBJ_LIST */
  PCM_PARTIAL_RESOURCE_DESCRIPTOR desc;
  ULONG count;
};

#define MAX_OBJECTS 512
static struct MOCK_WDF_OBJECT g_objects[MAX_OBJECTS];
static int g_nobjects;

static WDFDRIVER g_driver;
static WDFDEVICE g_device;

static int g_driver_create_calls;
static int g_add_device_calls;
static int g_queue_calls;
static int g_timer_start_calls;
static int g_timer_stop_calls;
static int g_timer_stop_wait;
static int g_retrieve_calls;

static int g_fail_driver_create;
static int g_fail_device_create;
static int g_fail_queue_at;
static int g_fail_timer_create;
static int g_fail_retrieve_next;
static int g_fail_forward;

static WDFREQUEST g_pending[256];
static int g_pending_count;

/* ---- resources ------------------------------------------------------------ */

#define MAX_RESOURCES 16
static CM_PARTIAL_RESOURCE_DESCRIPTOR g_resources[MAX_RESOURCES];
static ULONG g_nresources;

/* ---- mapping table -------------------------------------------------------- */

#define MAX_MAPS 32
typedef struct {
  PVOID base;
  size_t size;
  uint64_t phys;
  int active;
} MOCK_MAP;

static MOCK_MAP g_maps[MAX_MAPS];
static int g_map_calls;
static int g_unmap_calls;
static int g_fail_maps_at;

/* ---- hardware model: TLMM, GPIO and bit-banged I2C ------------------------ */

#define GPIO6  0x03906000UL
#define GPIO7  0x03907000UL
#define GPIO9  0x03909000UL
#define GPIO56 0x03538000UL
#define MAX_REGS 64

typedef struct {
  ULONG addr;
  ULONG value;
  ULONG last_write;
  int   writes;
  int   used;
} MOCK_REG;

static MOCK_REG g_regs[MAX_REGS];

#define MAX_EVENTS 64
#define MAX_TX     512
#define MAX_CMDS   256

typedef struct {
  UCHAR events[MAX_EVENTS][16];
  int   nevents;
  UCHAR tx[MAX_TX];
  int   tx_len;
  int   tx_pos;
  int   bit;
  UCHAR byte;
  int   addressed;
  int   read_dir;
  int   first_data;
  int   pull_low;
  int   active;
  int   have_cmd;
  UCHAR cmd;
  int   nacks;
  int   sense_count;
  int   clear_count;
  int   cmd_counts[MAX_CMDS];
  int   read_nack_remaining;
  int   events_read;
} MOCK_SLAVE;

static MOCK_SLAVE g_slave;
static int g_prev_scl = 1;
static int g_prev_sda = 1;
static int g_force_attention_low;
static int g_slave_down;
static uint64_t g_delay_us;
static uint64_t g_delay_at_first_bus;
static int g_mmio_writes;

static MOCK_REG *
reg_slot (ULONG addr, int create)
{
  int i;
  for (i = 0; i < MAX_REGS; i++) {
    if (g_regs[i].used && g_regs[i].addr == addr) {
      return &g_regs[i];
    }
  }
  if (!create) {
    return NULL;
  }
  for (i = 0; i < MAX_REGS; i++) {
    if (!g_regs[i].used) {
      memset (&g_regs[i], 0, sizeof (g_regs[i]));
      g_regs[i].used = 1;
      g_regs[i].addr = addr;
      return &g_regs[i];
    }
  }
  return NULL;
}

static ULONG
reg_raw_get (ULONG addr)
{
  MOCK_REG *r = reg_slot (addr, 0);
  return r ? r->value : 0;
}

static void
reg_raw_set (ULONG addr, ULONG value)
{
  MOCK_REG *r = reg_slot (addr, 1);
  if (r) {
    r->value = value;
  }
}

static void
reg_record_write (ULONG addr, ULONG value)
{
  MOCK_REG *r = reg_slot (addr, 1);
  if (r) {
    r->value = value;
    r->last_write = value;
    r->writes++;
  }
}

static int
pin_master_low (ULONG cfg_addr)
{
  ULONG cfg = reg_raw_get (cfg_addr);
  ULONG io = reg_raw_get (cfg_addr + 4);
  int enabled = (cfg & 0x200u) != 0;
  int plain = ((cfg >> 2) & 0xFu) == 0;
  int out_high = (io & 2u) != 0;
  return enabled && plain && !out_high;
}

static int
sda_line_high (void)
{
  return !pin_master_low (GPIO6) && !g_slave.pull_low;
}

static int
scl_line_high (void)
{
  return !pin_master_low (GPIO7);
}

static int
avdd_level_high (void)
{
  ULONG cfg = reg_raw_get (GPIO56);
  ULONG io = reg_raw_get (GPIO56 + 4);
  return (cfg & 0x200u) != 0 && ((cfg >> 2) & 0xFu) == 0 && (io & 2u) != 0;
}

static void
slave_start (void)
{
  if (!g_slave.active) {
    g_slave.have_cmd = 0;
    g_slave.cmd = 0;
  }
  g_slave.active = 1;
  g_slave.addressed = 0;
  g_slave.read_dir = 0;
  g_slave.bit = 0;
  g_slave.byte = 0;
  g_slave.pull_low = 0;
  g_slave.tx_len = 0;
  g_slave.tx_pos = 0;
  g_slave.first_data = 0;
}

static void
slave_stop (void)
{
  g_slave.active = 0;
  g_slave.addressed = 0;
  g_slave.read_dir = 0;
  g_slave.bit = 0;
  g_slave.byte = 0;
  g_slave.pull_low = 0;
  g_slave.tx_len = 0;
  g_slave.tx_pos = 0;
  g_slave.first_data = 0;
  g_slave.have_cmd = 0;
  g_slave.cmd = 0;
}

static int
slave_cur_bit (void)
{
  if (g_slave.tx_pos >= g_slave.tx_len) {
    return 1;
  }
  return (g_slave.tx[g_slave.tx_pos] >> (7 - g_slave.bit)) & 1;
}

static void
slave_prepare_tx (void)
{
  int n;
  int i;

  g_slave.tx_len = 0;
  if (g_slave.cmd == 0x60u) {
    if (g_slave.nevents > 0) {
      memcpy (g_slave.tx, g_slave.events[0], 16);
      g_slave.tx_len = 16;
      for (i = 1; i < g_slave.nevents; i++) {
        memcpy (g_slave.events[i - 1], g_slave.events[i], 16);
      }
      g_slave.nevents--;
      g_slave.events_read++;
    }
  } else if (g_slave.cmd == 0x61u) {
    n = g_slave.nevents;
    if (n > 32) {
      n = 32;
    }
    for (i = 0; i < n; i++) {
      memcpy (g_slave.tx + i * 16, g_slave.events[i], 16);
    }
    g_slave.tx_len = n * 16;
    for (i = n; i < g_slave.nevents; i++) {
      memcpy (g_slave.events[i - n], g_slave.events[i], 16);
    }
    g_slave.nevents -= n;
    g_slave.events_read += n;
  }
}

static void
slave_handle_byte (void)
{
  UCHAR b = g_slave.byte;

  if (!g_slave.addressed) {
    int addr = b >> 1;
    if (addr != (int)0x48u || g_slave_down) {
      g_slave.nacks++;
      g_slave.pull_low = 0;
      return;
    }
    g_slave.addressed = 1;
    g_slave.read_dir = b & 1;
    g_slave.pull_low = 1;                         /* address ACK */
    if (g_slave.read_dir) {
      if (g_slave.read_nack_remaining > 0) {
        g_slave.read_nack_remaining--;
        g_slave.nacks++;
        g_slave.addressed = 0;
        g_slave.read_dir = 0;
        g_slave.pull_low = 0;
        return;
      }
      slave_prepare_tx ();
      g_slave.tx_pos = 0;
      g_slave.first_data = 1;
    }
    return;
  }

  if (!g_slave.read_dir) {
    if (!g_slave.have_cmd) {
      g_slave.cmd = b;
      g_slave.have_cmd = 1;
      g_slave.cmd_counts[b]++;
      if (b == 0x10u) {
        g_slave.sense_count++;
      } else if (b == 0x62u) {
        g_slave.clear_count++;
        g_slave.nevents = 0;
      }
    }
    g_slave.pull_low = 1;                         /* command/data ACK */
    return;
  }

  /* master owns the acknowledge clock after a read byte */
  g_slave.pull_low = 0;
}

static void
slave_step (int prev_scl, int prev_sda, int scl, int sda)
{
  if (prev_scl && scl) {
    if (prev_sda && !sda) {
      slave_start ();
      return;
    }
    if (!prev_sda && sda) {
      slave_stop ();
      return;
    }
  }

  if (!prev_scl && scl) {
    if (g_slave.bit < 8) {
      g_slave.byte = (UCHAR)((g_slave.byte << 1) | (sda ? 1 : 0));
      g_slave.bit++;
    }
    return;
  }

  if (prev_scl && !scl) {
    if (g_slave.bit == 8) {
      slave_handle_byte ();
      g_slave.byte = 0;
      g_slave.bit = 9;
    } else if (g_slave.bit == 9) {
      g_slave.bit = 0;
      if (g_slave.read_dir) {
        if (g_slave.first_data) {
          g_slave.first_data = 0;
        } else {
          g_slave.tx_pos++;
        }
        g_slave.pull_low = (slave_cur_bit () == 0);
      } else {
        g_slave.pull_low = 0;
      }
    } else if (g_slave.read_dir) {
      g_slave.pull_low = (slave_cur_bit () == 0);
    }
    return;
  }
}

static void
i2c_update_lines (void)
{
  int scl = scl_line_high ();
  int sda = sda_line_high ();

  slave_step (g_prev_scl, g_prev_sda, scl, sda);
  g_prev_scl = scl;
  g_prev_sda = sda;
}

static ULONG
hw_read_phys (ULONG addr)
{
  ULONG raw = reg_raw_get (addr);

  if (addr == GPIO56 + 4) {
    return (raw & ~1u) | (avdd_level_high () ? 1u : 0u);
  }
  if (addr == GPIO6 + 4) {
    return (raw & ~1u) | (sda_line_high () ? 1u : 0u);
  }
  if (addr == GPIO7 + 4) {
    return (raw & ~1u) | (scl_line_high () ? 1u : 0u);
  }
  if (addr == GPIO9 + 4) {
    int low = g_force_attention_low || g_slave.nevents > 0;
    return (raw & ~1u) | (low ? 0u : 1u);
  }
  return raw;
}

static void
hw_write_phys (ULONG addr, ULONG value)
{
  reg_record_write (addr, value);
  if (addr == GPIO6 || addr == GPIO7) {
    if (g_delay_at_first_bus == 0) {
      g_delay_at_first_bus = g_delay_us;
    }
    i2c_update_lines ();
  }
}

static void
hw_reset (void)
{
  memset (g_regs, 0, sizeof (g_regs));
  memset (&g_slave, 0, sizeof (g_slave));
  g_prev_scl = 1;
  g_prev_sda = 1;
  g_force_attention_low = 0;
  g_slave_down = 0;
  g_delay_us = 0;
  g_delay_at_first_bus = 0;
  g_mmio_writes = 0;
  /* pinctrl default for the AVDD pin: plain GPIO, pull bits, output off */
  reg_raw_set (GPIO56, 0x3);
  reg_raw_set (GPIO56 + 4, 0x0);
}

/* ---- mock WDF core -------------------------------------------------------- */

static struct MOCK_WDF_OBJECT *
alloc_obj (int kind)
{
  struct MOCK_WDF_OBJECT *o;

  if (g_nobjects >= MAX_OBJECTS) {
    fprintf (stderr, "mock object table exhausted\n");
    exit (2);
  }
  o = &g_objects[g_nobjects++];
  memset (o, 0, sizeof (*o));
  o->kind = kind;
  o->in_use = 1;
  return o;
}

void *
mock_context (WDFOBJECT Object)
{
  struct MOCK_WDF_OBJECT *o = (struct MOCK_WDF_OBJECT *)Object;
  if (o == NULL || o->kind != OBJ_DEVICE) {
    return NULL;
  }
  return o->context;
}

void
mock_reset (void)
{
  memset (g_objects, 0, sizeof (g_objects));
  g_nobjects = 0;
  g_driver = NULL;
  g_device = NULL;
  g_driver_create_calls = 0;
  g_add_device_calls = 0;
  g_queue_calls = 0;
  g_timer_start_calls = 0;
  g_timer_stop_calls = 0;
  g_timer_stop_wait = 0;
  g_retrieve_calls = 0;
  g_fail_driver_create = 0;
  g_fail_device_create = 0;
  g_fail_queue_at = 0;
  g_fail_timer_create = 0;
  g_fail_retrieve_next = 0;
  g_fail_forward = 0;
  memset (g_pending, 0, sizeof (g_pending));
  g_pending_count = 0;
  memset (g_resources, 0, sizeof (g_resources));
  g_nresources = 0;
  memset (g_maps, 0, sizeof (g_maps));
  g_map_calls = 0;
  g_unmap_calls = 0;
  g_fail_maps_at = 0;
  hw_reset ();
}

NTSTATUS
WdfDriverCreate (PDRIVER_OBJECT DriverObject, PUNICODE_STRING RegistryPath,
                 PWDF_OBJECT_ATTRIBUTES DriverAttributes,
                 PWDF_DRIVER_CONFIG DriverConfig, WDFDRIVER *Driver)
{
  struct MOCK_WDF_OBJECT *drv;

  UNREFERENCED_PARAMETER (DriverObject);
  UNREFERENCED_PARAMETER (RegistryPath);
  UNREFERENCED_PARAMETER (DriverAttributes);

  g_driver_create_calls++;
  if (g_fail_driver_create) {
    return STATUS_INSUFFICIENT_RESOURCES;
  }
  if (DriverConfig == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  drv = alloc_obj (OBJ_DRIVER);
  drv->driver_cfg = *DriverConfig;
  g_driver = drv;
  if (Driver != NULL) {
    *Driver = drv;
  }
  return STATUS_SUCCESS;
}

VOID
WdfFdoInitSetFilter (PWDFDEVICE_INIT DeviceInit)
{
  struct MOCK_WDF_OBJECT *init = (struct MOCK_WDF_OBJECT *)DeviceInit;
  if (init != NULL && init->kind == OBJ_INIT) {
    init->is_filter = 1;
  }
}

VOID
WdfDeviceInitSetPnpPowerEventCallbacks (PWDFDEVICE_INIT DeviceInit,
                                         PWDF_PNPPOWER_EVENT_CALLBACKS Callbacks)
{
  struct MOCK_WDF_OBJECT *init = (struct MOCK_WDF_OBJECT *)DeviceInit;
  if (init != NULL && init->kind == OBJ_INIT && Callbacks != NULL) {
    init->callbacks = *Callbacks;
  }
}

NTSTATUS
WdfDeviceCreate (PWDFDEVICE_INIT *DeviceInit,
                 PWDF_OBJECT_ATTRIBUTES DeviceAttributes,
                 WDFDEVICE *Device)
{
  struct MOCK_WDF_OBJECT *init;
  struct MOCK_WDF_OBJECT *dev;

  if (DeviceInit == NULL || *DeviceInit == NULL || Device == NULL ||
      DeviceAttributes == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  init = (struct MOCK_WDF_OBJECT *)*DeviceInit;
  if (g_fail_device_create) {
    return STATUS_INSUFFICIENT_RESOURCES;
  }
  dev = alloc_obj (OBJ_DEVICE);
  dev->is_filter = init->is_filter;
  dev->callbacks = init->callbacks;
  dev->context_size = DeviceAttributes->ContextSize;
  if (dev->context_size > 0) {
    dev->context = calloc (1, dev->context_size);
    if (dev->context == NULL) {
      return STATUS_INSUFFICIENT_RESOURCES;
    }
  }
  g_device = dev;
  *DeviceInit = NULL;
  *Device = dev;
  return STATUS_SUCCESS;
}

NTSTATUS
WdfIoQueueCreate (WDFDEVICE Device, PWDF_IO_QUEUE_CONFIG Config,
                  PWDF_OBJECT_ATTRIBUTES QueueAttributes, WDFQUEUE *Queue)
{
  struct MOCK_WDF_OBJECT *dev = (struct MOCK_WDF_OBJECT *)Device;
  struct MOCK_WDF_OBJECT *q;

  UNREFERENCED_PARAMETER (QueueAttributes);

  g_queue_calls++;
  if (g_fail_queue_at == g_queue_calls) {
    return STATUS_INSUFFICIENT_RESOURCES;
  }
  if (dev == NULL || dev->kind != OBJ_DEVICE || Config == NULL || Queue == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  q = alloc_obj (OBJ_QUEUE);
  q->queue_device = Device;
  q->dispatch_type = Config->DispatchType;
  q->power_managed = Config->PowerManaged;
  q->ioctl_cb = Config->EvtIoInternalDeviceControl;
  if (dev->default_queue == NULL) {
    dev->default_queue = q;
  } else if (dev->pending_queue == NULL) {
    dev->pending_queue = q;
  }
  *Queue = q;
  return STATUS_SUCCESS;
}

NTSTATUS
WdfTimerCreate (PWDF_TIMER_CONFIG Config, PWDF_OBJECT_ATTRIBUTES Attributes,
                WDFTIMER *Timer)
{
  struct MOCK_WDF_OBJECT *t;

  if (g_fail_timer_create) {
    return STATUS_INSUFFICIENT_RESOURCES;
  }
  if (Config == NULL || Timer == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  t = alloc_obj (OBJ_TIMER);
  t->timer_func = Config->EvtTimerFunc;
  t->timer_period = Config->Period;
  t->parent = Attributes ? Attributes->ParentObject : NULL;
  if (t->parent != NULL && ((struct MOCK_WDF_OBJECT *)t->parent)->kind == OBJ_DEVICE) {
    ((struct MOCK_WDF_OBJECT *)t->parent)->timer = t;
  }
  *Timer = t;
  return STATUS_SUCCESS;
}

VOID
WdfTimerStart (WDFTIMER Timer, LONGLONG DueTime)
{
  struct MOCK_WDF_OBJECT *t = (struct MOCK_WDF_OBJECT *)Timer;
  if (t == NULL || t->kind != OBJ_TIMER) {
    return;
  }
  t->timer_started = 1;
  t->timer_due = DueTime;
  g_timer_start_calls++;
}

BOOLEAN
WdfTimerStop (WDFTIMER Timer, BOOLEAN Wait)
{
  struct MOCK_WDF_OBJECT *t = (struct MOCK_WDF_OBJECT *)Timer;
  if (t == NULL || t->kind != OBJ_TIMER) {
    return FALSE;
  }
  g_timer_stop_calls++;
  g_timer_stop_wait = Wait ? 1 : 0;
  t->timer_started = 0;
  return TRUE;
}

WDFDEVICE
WdfIoQueueGetDevice (WDFQUEUE Queue)
{
  struct MOCK_WDF_OBJECT *q = (struct MOCK_WDF_OBJECT *)Queue;
  return q ? q->queue_device : NULL;
}

WDFOBJECT
WdfTimerGetParentObject (WDFTIMER Timer)
{
  struct MOCK_WDF_OBJECT *t = (struct MOCK_WDF_OBJECT *)Timer;
  return t ? t->parent : NULL;
}

NTSTATUS
WdfIoQueueRetrieveNextRequest (WDFQUEUE Queue, WDFREQUEST *Request)
{
  struct MOCK_WDF_OBJECT *q = (struct MOCK_WDF_OBJECT *)Queue;
  int i;

  g_retrieve_calls++;
  if (g_fail_retrieve_next) {
    return STATUS_WDF_NO_DATA;
  }
  if (q == NULL || Request == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  for (i = 0; i < g_pending_count; i++) {
    struct MOCK_WDF_OBJECT *req = (struct MOCK_WDF_OBJECT *)g_pending[i];
    if (req->queued_on == Queue) {
      *Request = g_pending[i];
      req->queued = 0;
      req->queued_on = NULL;
      for (; i + 1 < g_pending_count; i++) {
        g_pending[i] = g_pending[i + 1];
      }
      g_pending_count--;
      return STATUS_SUCCESS;
    }
  }
  return STATUS_WDF_NO_DATA;
}

NTSTATUS
WdfRequestRetrieveOutputBuffer (WDFREQUEST Request, size_t MinimumRequiredSize,
                                PVOID *Buffer, size_t *Length)
{
  struct MOCK_WDF_OBJECT *r = (struct MOCK_WDF_OBJECT *)Request;

  if (r == NULL || r->kind != OBJ_REQUEST || Buffer == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  if (r->capacity < MinimumRequiredSize) {
    *Buffer = NULL;
    if (Length != NULL) {
      *Length = r->capacity;
    }
    return STATUS_BUFFER_TOO_SMALL;
  }
  *Buffer = r->buffer;
  if (Length != NULL) {
    *Length = r->capacity;
  }
  return STATUS_SUCCESS;
}

VOID
WdfRequestComplete (WDFREQUEST Request, NTSTATUS Status)
{
  struct MOCK_WDF_OBJECT *r = (struct MOCK_WDF_OBJECT *)Request;
  if (r == NULL || r->kind != OBJ_REQUEST) {
    return;
  }
  r->completed = 1;
  r->status = Status;
  r->info = 0;
  r->complete_calls++;
}

VOID
WdfRequestCompleteWithInformation (WDFREQUEST Request, NTSTATUS Status,
                                   ULONG_PTR Information)
{
  struct MOCK_WDF_OBJECT *r = (struct MOCK_WDF_OBJECT *)Request;
  if (r == NULL || r->kind != OBJ_REQUEST) {
    return;
  }
  r->completed = 1;
  r->status = Status;
  r->info = Information;
  r->complete_calls++;
}

NTSTATUS
WdfRequestForwardToIoQueue (WDFREQUEST Request, WDFQUEUE Queue)
{
  struct MOCK_WDF_OBJECT *r = (struct MOCK_WDF_OBJECT *)Request;

  if (g_fail_forward) {
    return STATUS_UNSUCCESSFUL;
  }
  if (r == NULL || r->kind != OBJ_REQUEST || r->queued || g_pending_count >= 256) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  r->queued = 1;
  r->queued_on = Queue;
  g_pending[g_pending_count++] = Request;
  return STATUS_SUCCESS;
}

ULONG
WdfCmResourceListGetCount (WDFCMRESLIST List)
{
  struct MOCK_WDF_OBJECT *l = (struct MOCK_WDF_OBJECT *)List;
  return (l && l->kind == OBJ_LIST) ? l->count : 0;
}

PCM_PARTIAL_RESOURCE_DESCRIPTOR
WdfCmResourceListGetDescriptor (WDFCMRESLIST List, ULONG Index)
{
  struct MOCK_WDF_OBJECT *l = (struct MOCK_WDF_OBJECT *)List;
  if (l == NULL || l->kind != OBJ_LIST || Index >= l->count) {
    return NULL;
  }
  return &l->desc[Index];
}

/* ---- kernel support ------------------------------------------------------- */

PVOID
MmMapIoSpace (PHYSICAL_ADDRESS PhysicalAddress, size_t NumberOfBytes, ULONG CacheType)
{
  int i;

  UNREFERENCED_PARAMETER (CacheType);
  g_map_calls++;
  if (g_fail_maps_at == g_map_calls) {
    return NULL;
  }
  for (i = 0; i < MAX_MAPS; i++) {
    if (!g_maps[i].active) {
      void *base = calloc (1, NumberOfBytes ? NumberOfBytes : 1);
      if (base == NULL) {
        return NULL;
      }
      g_maps[i].active = 1;
      g_maps[i].base = base;
      g_maps[i].size = NumberOfBytes;
      g_maps[i].phys = (uint64_t)PhysicalAddress.QuadPart;
      return base;
    }
  }
  return NULL;
}

VOID
MmUnmapIoSpace (PVOID BaseAddress, size_t NumberOfBytes)
{
  int i;

  g_unmap_calls++;
  for (i = 0; i < MAX_MAPS; i++) {
    if (g_maps[i].active && g_maps[i].base == BaseAddress &&
        g_maps[i].size == NumberOfBytes) {
      g_maps[i].active = 0;
      free (g_maps[i].base);
      g_maps[i].base = NULL;
      return;
    }
  }
}

VOID
KeStallExecutionProcessor (ULONG MicroSeconds)
{
  g_delay_us += MicroSeconds;
}

VOID
DbgPrint (const char *Format, ...)
{
  va_list Args;
  UNREFERENCED_PARAMETER (Format);
  UNREFERENCED_PARAMETER (Args);
}

static MOCK_MAP *
map_for_address (PVOID Address)
{
  int i;
  for (i = 0; i < MAX_MAPS; i++) {
    char *p = (char *)Address;
    char *base = (char *)g_maps[i].base;
    if (g_maps[i].active && base != NULL &&
        p >= base && p < base + g_maps[i].size) {
      return &g_maps[i];
    }
  }
  return NULL;
}

ULONG
mock_mmio_read (PVOID Address)
{
  MOCK_MAP *m = map_for_address (Address);
  ULONG offset;
  if (m == NULL) {
    return 0;
  }
  offset = (ULONG)((char *)Address - (char *)m->base);
  return hw_read_phys ((ULONG)m->phys + offset);
}

VOID
mock_mmio_write (PVOID Address, ULONG Value)
{
  MOCK_MAP *m = map_for_address (Address);
  ULONG offset;
  if (m == NULL) {
    return;
  }
  offset = (ULONG)((char *)Address - (char *)m->base);
  g_mmio_writes++;
  hw_write_phys ((ULONG)m->phys + offset, Value);
}

/* ---- test controls -------------------------------------------------------- */

void
mock_set_initial_avdd_on (int on)
{
  int i;
  if (on) {
    reg_raw_set (GPIO56, 0x203);
    reg_raw_set (GPIO56 + 4, 0x2);
  } else {
    reg_raw_set (GPIO56, 0x3);
    reg_raw_set (GPIO56 + 4, 0);
  }
  for (i = 0; i < MAX_REGS; i++) {
    if (g_regs[i].used &&
        (g_regs[i].addr == GPIO56 || g_regs[i].addr == GPIO56 + 4)) {
      g_regs[i].writes = 0;
      g_regs[i].last_write = 0;
    }
  }
}

void
mock_set_hw_register (ULONG Address, ULONG Value)
{
  reg_raw_set (Address, Value);
}

void
mock_set_slave_down (int down)
{
  g_slave_down = down;
}

void
mock_set_read_nack (int count)
{
  g_slave.read_nack_remaining = count;
}

void
mock_set_attention_force_low (int low)
{
  g_force_attention_low = low;
}

int
mock_push_event (const UCHAR Event[16])
{
  if (g_slave.nevents >= MAX_EVENTS) {
    return 0;
  }
  memcpy (g_slave.events[g_slave.nevents], Event, 16);
  g_slave.nevents++;
  return 1;
}

int
mock_events_pending (void)
{
  return g_slave.nevents;
}

int
mock_hw_cmd_count (UCHAR Command)
{
  return g_slave.cmd_counts[Command];
}

int
mock_hw_nacks (void)
{
  return g_slave.nacks;
}

uint32_t
mock_hw_reg_read_raw (ULONG Address)
{
  return reg_raw_get (Address);
}

uint32_t
mock_hw_last_write_value (ULONG Address)
{
  MOCK_REG *r = reg_slot (Address, 0);
  return r ? r->last_write : 0;
}

int
mock_hw_write_count (ULONG Address)
{
  MOCK_REG *r = reg_slot (Address, 0);
  return r ? r->writes : 0;
}

int
mock_hw_clear_count (void)
{
  return g_slave.clear_count;
}

int
mock_hw_sense_count (void)
{
  return g_slave.sense_count;
}

uint64_t
mock_delay_total_us (void)
{
  return g_delay_us;
}

uint64_t
mock_delay_at_first_sense (void)
{
  return g_delay_at_first_bus;
}

int
mock_mmio_writes (void)
{
  return g_mmio_writes;
}

void mock_fail_driver_create (int fail) { g_fail_driver_create = fail; }
void mock_fail_device_create (int fail) { g_fail_device_create = fail; }
void mock_fail_queue_at (int call) { g_fail_queue_at = call; }
void mock_fail_timer_create (int fail) { g_fail_timer_create = fail; }
void mock_fail_maps_at (int call) { g_fail_maps_at = call; }
void mock_fail_retrieve_next (int fail) { g_fail_retrieve_next = fail; }
void mock_fail_forward (int fail) { g_fail_forward = fail; }

int mock_driver_create_calls (void) { return g_driver_create_calls; }
int mock_add_device_calls (void) { return g_add_device_calls; }
int mock_device_exists (void) { return g_device != NULL; }

int
mock_device_is_filter (void)
{
  return g_device ? g_device->is_filter : 0;
}

int
mock_callbacks_present (void)
{
  if (g_device == NULL) {
    return 0;
  }
  return g_device->callbacks.EvtDevicePrepareHardware != NULL &&
         g_device->callbacks.EvtDeviceReleaseHardware != NULL &&
         g_device->callbacks.EvtDeviceD0Entry != NULL &&
         g_device->callbacks.EvtDeviceD0Exit != NULL;
}

int
mock_context_size (void)
{
  return g_device ? (int)g_device->context_size : 0;
}

int
mock_queue_count (void)
{
  if (g_device == NULL) {
    return 0;
  }
  return (g_device->default_queue != NULL) + (g_device->pending_queue != NULL);
}

int
mock_default_queue_parallel (void)
{
  return g_device != NULL && g_device->default_queue != NULL &&
         g_device->default_queue->dispatch_type == WdfIoQueueDispatchParallel;
}

int
mock_pending_queue_manual (void)
{
  return g_device != NULL && g_device->pending_queue != NULL &&
         g_device->pending_queue->dispatch_type == WdfIoQueueDispatchManual;
}

int
mock_pending_queue_power_managed (void)
{
  return g_device != NULL && g_device->pending_queue != NULL &&
         g_device->pending_queue->power_managed == WdfFalse;
}

int
mock_timer_exists (void)
{
  return g_device != NULL && g_device->timer != NULL;
}

int
mock_timer_started (void)
{
  return g_device != NULL && g_device->timer != NULL &&
         g_device->timer->timer_started;
}

LONGLONG
mock_timer_due (void)
{
  return (g_device && g_device->timer) ? g_device->timer->timer_due : 0;
}

int mock_timer_start_calls (void) { return g_timer_start_calls; }
int mock_timer_stop_calls (void) { return g_timer_stop_calls; }
int mock_timer_stop_wait (void) { return g_timer_stop_wait; }

int
mock_timer_fire (void)
{
  if (g_device == NULL || g_device->timer == NULL ||
      !g_device->timer->timer_started || g_device->timer->timer_func == NULL) {
    return 0;
  }
  g_device->timer->timer_func (g_device->timer);
  return 1;
}

NTSTATUS
mock_deliver_add_device (void)
{
  struct MOCK_WDF_OBJECT init;

  g_add_device_calls++;
  if (g_driver == NULL || g_driver->driver_cfg.EvtDriverDeviceAdd == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  memset (&init, 0, sizeof (init));
  init.kind = OBJ_INIT;
  init.in_use = 1;
  return g_driver->driver_cfg.EvtDriverDeviceAdd (g_driver, &init);
}

void
mock_resources_clear (void)
{
  g_nresources = 0;
  memset (g_resources, 0, sizeof (g_resources));
}

void
mock_resources_add_memory (uint64_t Address, size_t Length)
{
  PCM_PARTIAL_RESOURCE_DESCRIPTOR d;
  if (g_nresources >= MAX_RESOURCES) {
    return;
  }
  d = &g_resources[g_nresources++];
  memset (d, 0, sizeof (*d));
  d->Type = CmResourceTypeMemory;
  d->u.Memory.Start.QuadPart = (LONGLONG)Address;
  d->u.Memory.Length = (ULONG)Length;
}

void
mock_resources_add_other (ULONG Type)
{
  PCM_PARTIAL_RESOURCE_DESCRIPTOR d;
  if (g_nresources >= MAX_RESOURCES) {
    return;
  }
  d = &g_resources[g_nresources++];
  memset (d, 0, sizeof (*d));
  d->Type = (UCHAR)Type;
}

static NTSTATUS
call_raw_pnp (int which)
{
  struct MOCK_WDF_OBJECT raw;
  struct MOCK_WDF_OBJECT trans;

  if (g_device == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  memset (&raw, 0, sizeof (raw));
  memset (&trans, 0, sizeof (trans));
  raw.kind = trans.kind = OBJ_LIST;
  raw.desc = trans.desc = g_resources;
  raw.count = trans.count = g_nresources;

  if (which == 0) {
    if (g_device->callbacks.EvtDevicePrepareHardware == NULL) {
      return STATUS_INVALID_DEVICE_REQUEST;
    }
    return g_device->callbacks.EvtDevicePrepareHardware (g_device, &raw, &trans);
  }
  if (which == 1) {
    if (g_device->callbacks.EvtDeviceReleaseHardware == NULL) {
      return STATUS_INVALID_DEVICE_REQUEST;
    }
    return g_device->callbacks.EvtDeviceReleaseHardware (g_device, &trans);
  }
  if (which == 2) {
    if (g_device->callbacks.EvtDeviceD0Entry == NULL) {
      return STATUS_INVALID_DEVICE_REQUEST;
    }
    return g_device->callbacks.EvtDeviceD0Entry (g_device, WdfPowerDeviceD3Final);
  }
  if (g_device->callbacks.EvtDeviceD0Exit == NULL) {
    return STATUS_INVALID_DEVICE_REQUEST;
  }
  return g_device->callbacks.EvtDeviceD0Exit (g_device, WdfPowerDeviceD3Final);
}

NTSTATUS mock_prepare_hardware (void) { return call_raw_pnp (0); }
NTSTATUS mock_release_hardware (void) { return call_raw_pnp (1); }
NTSTATUS mock_d0_entry (void) { return call_raw_pnp (2); }
NTSTATUS mock_d0_exit (void) { return call_raw_pnp (3); }

int mock_map_calls (void) { return g_map_calls; }
int mock_unmap_calls (void) { return g_unmap_calls; }

int
mock_maps_active (void)
{
  int i;
  int n = 0;
  for (i = 0; i < MAX_MAPS; i++) {
    if (g_maps[i].active) {
      n++;
    }
  }
  return n;
}

uint64_t
mock_map_phys_at (int Index)
{
  return (Index >= 0 && Index < MAX_MAPS) ? g_maps[Index].phys : 0;
}

size_t
mock_map_len_at (int Index)
{
  return (Index >= 0 && Index < MAX_MAPS) ? g_maps[Index].size : 0;
}

int
mock_map_active_at (int Index)
{
  return (Index >= 0 && Index < MAX_MAPS) ? g_maps[Index].active : 0;
}

WDFREQUEST
mock_request_new (size_t OutputCapacity)
{
  struct MOCK_WDF_OBJECT *r = alloc_obj (OBJ_REQUEST);
  r->capacity = OutputCapacity;
  r->buffer = calloc (1, OutputCapacity ? OutputCapacity : 1);
  return r;
}

int
mock_dispatch_ioctl (WDFREQUEST Request, ULONG IoControlCode)
{
  struct MOCK_WDF_OBJECT *r = (struct MOCK_WDF_OBJECT *)Request;
  if (g_device == NULL || g_device->default_queue == NULL ||
      g_device->default_queue->ioctl_cb == NULL || r == NULL) {
    return 0;
  }
  g_device->default_queue->ioctl_cb (g_device->default_queue, Request,
                                     r->capacity, 0, IoControlCode);
  return 1;
}

int mock_request_completed (WDFREQUEST Request) { return ((struct MOCK_WDF_OBJECT *)Request)->completed; }
NTSTATUS mock_request_status (WDFREQUEST Request) { return ((struct MOCK_WDF_OBJECT *)Request)->status; }
size_t mock_request_info (WDFREQUEST Request) { return (size_t)((struct MOCK_WDF_OBJECT *)Request)->info; }
const UCHAR *mock_request_buffer (WDFREQUEST Request) { return ((struct MOCK_WDF_OBJECT *)Request)->buffer; }
size_t mock_request_capacity (WDFREQUEST Request) { return ((struct MOCK_WDF_OBJECT *)Request)->capacity; }
int mock_request_complete_calls (WDFREQUEST Request) { return ((struct MOCK_WDF_OBJECT *)Request)->complete_calls; }

int
mock_pending_count (void)
{
  return g_pending_count;
}

int
mock_pending_has (WDFREQUEST Request)
{
  int i;
  for (i = 0; i < g_pending_count; i++) {
    if (g_pending[i] == Request) {
      return 1;
    }
  }
  return 0;
}

int
mock_retrieve_calls (void)
{
  return g_retrieve_calls;
}

/* ---- test driver ---------------------------------------------------------- */

extern NTSTATUS DriverEntry (PDRIVER_OBJECT DriverObject, PUNICODE_STRING RegistryPath);

static int t_pass;
static int t_fail;

static void
check (int ok, const char *name)
{
  if (ok) {
    t_pass++;
    printf ("ok %s\n", name);
  } else {
    t_fail++;
    printf ("FAIL %s\n", name);
  }
}

static UCHAR g_report[32];
static const UCHAR IDLE_REPORT[32] = {
  0x54, 0x00,
  0x00, 0, 0, 0, 0, 0,
  0x00, 1, 0, 0, 0, 0,
  0x00, 2, 0, 0, 0, 0,
  0x00, 3, 0, 0, 0, 0,
  0x00, 4, 0, 0, 0, 0
};

static void
event_coord (UCHAR *e, unsigned tid, unsigned action, unsigned x, unsigned y,
             unsigned left)
{
  memset (e, 0, 16);
  e[0] = (UCHAR)(((action & 3u) << 6) | ((tid & 0xFu) << 2));
  e[1] = (UCHAR)((x >> 4) & 0xFFu);
  e[2] = (UCHAR)((y >> 4) & 0xFFu);
  e[3] = (UCHAR)(((x & 0xFu) << 4) | (y & 0xFu));
  e[4] = 0x10;
  e[5] = 0x08;
  e[6] = 0x20;
  e[7] = (UCHAR)(left & 0x1Fu);
}

static void
event_boot (UCHAR *e)
{
  memset (e, 0, 16);
  e[0] = (UCHAR)((2u << 2) | 1u);                /* status, stype 2 */
  e[1] = 0x00;
  e[2] = 0x20;
}

static void
event_reset (UCHAR *e)
{
  memset (e, 0, 16);
  e[0] = (UCHAR)((0u << 2) | 1u);                /* status, stype 0, id byte nonzero */
  e[1] = 0x01;
  e[2] = 0x00;
}

static UCHAR *
report_out (WDFREQUEST r)
{
  const UCHAR *buf = mock_request_buffer (r);
  if (buf == NULL) {
    return g_report;
  }
  memcpy (g_report, buf, 32);
  return g_report;
}

static int
call_driver (void)
{
  DRIVER_OBJECT drv;
  UNICODE_STRING reg;
  memset (&drv, 0, sizeof (drv));
  memset (&reg, 0, sizeof (reg));
  return DriverEntry (&drv, &reg);
}

static int
setup_device (void)
{
  int rc;
  mock_reset ();
  rc = call_driver ();
  if (rc < 0) {
    return rc;
  }
  return mock_deliver_add_device ();
}

static int
setup_prepared (void)
{
  int rc = setup_device ();
  if (rc < 0) {
    return rc;
  }
  mock_resources_clear ();
  mock_resources_add_memory (0x03906000u, 0x4000u);
  mock_resources_add_memory (0x03538000u, 0x1000u);
  return mock_prepare_hardware ();
}

static int
setup_running (int boot_event)
{
  int rc = setup_prepared ();
  UCHAR e[16];
  if (rc < 0) {
    return rc;
  }
  if (boot_event) {
    event_boot (e);
    mock_push_event (e);
  }
  return mock_d0_entry ();
}

static void
send_read_request (WDFREQUEST r)
{
  if (!mock_request_completed (r)) {
    mock_dispatch_ioctl (r, IOCTL_HID_READ_REPORT);
  }
}

static int
buffer_eq (const UCHAR *a, const UCHAR *b, size_t n)
{
  return memcmp (a, b, n) == 0;
}

/* ---- tests ---------------------------------------------------------------- */

static void
test_driver_and_device_add (void)
{
  int rc;

  mock_reset ();
  rc = call_driver ();
  check (NT_SUCCESS (rc) && mock_driver_create_calls () == 1,
         "DriverEntry succeeds and creates the WDF driver once");
  check (mock_add_device_calls () == 0 && mock_driver_create_calls () == 1,
         "WdfDriverCreate does not call EvtDriverDeviceAdd itself");

  rc = mock_deliver_add_device ();
  check (NT_SUCCESS (rc) && mock_add_device_calls () == 1 &&
         mock_device_exists (),
         "EvtDriverDeviceAdd creates the device");
  check (mock_device_is_filter (),
         "device add registers an FDO filter");
  check (mock_callbacks_present (),
         "Prepare/Release/D0Entry/D0Exit callbacks are installed");
  check (mock_context_size () > 0,
         "device context is allocated for DEVICE_CONTEXT");
  check (mock_queue_count () == 2,
         "device add creates the default and pending queues");
  check (mock_default_queue_parallel (),
         "default IOCTL queue dispatches in parallel");
  check (mock_pending_queue_manual (),
         "pending read queue is manual");
  check (mock_pending_queue_power_managed (),
         "pending read queue is not power managed");
  check (mock_timer_exists () && mock_timer_started () == 0,
         "poll timer is created stopped");

  mock_reset ();
  mock_fail_driver_create (1);
  rc = call_driver ();
  check (rc == STATUS_INSUFFICIENT_RESOURCES && !mock_device_exists (),
         "DriverEntry returns WdfDriverCreate failure and creates no device");
  mock_fail_driver_create (0);

  mock_reset ();
  call_driver ();
  mock_fail_device_create (1);
  rc = mock_deliver_add_device ();
  check (rc == STATUS_INSUFFICIENT_RESOURCES && mock_queue_count () == 0 &&
         !mock_timer_exists (),
         "WdfDeviceCreate failure aborts device add before queues/timer");
  mock_fail_device_create (0);

  mock_reset ();
  call_driver ();
  mock_fail_queue_at (1);
  rc = mock_deliver_add_device ();
  check (rc == STATUS_INSUFFICIENT_RESOURCES && mock_queue_count () == 0 &&
         !mock_timer_exists (),
         "default queue failure aborts device add");
  mock_fail_queue_at (0);

  mock_reset ();
  call_driver ();
  mock_fail_queue_at (2);
  rc = mock_deliver_add_device ();
  check (rc == STATUS_INSUFFICIENT_RESOURCES && !mock_timer_exists (),
         "pending queue failure aborts before timer creation");
  mock_fail_queue_at (0);

  mock_reset ();
  call_driver ();
  mock_fail_timer_create (1);
  rc = mock_deliver_add_device ();
  check (rc == STATUS_INSUFFICIENT_RESOURCES,
         "timer creation failure is returned from device add");
  mock_fail_timer_create (0);
}

static void
test_prepare_release (void)
{
  int rc;

  rc = setup_device ();
  mock_resources_clear ();
  mock_resources_add_memory (0x03906000u, 0x4000u);
  mock_resources_add_other (CmResourceTypeInterrupt);
  mock_resources_add_memory (0x03538000u, 0x1000u);
  rc = mock_prepare_hardware ();
  check (NT_SUCCESS (rc) && mock_map_calls () == 2 && mock_maps_active () == 2,
         "PrepareHardware maps both memory windows and skips interrupt resources");
  check (mock_map_phys_at (0) == 0x03906000u && mock_map_len_at (0) == 0x4000u,
         "first window maps the gpio6/7/9 page at 0x03906000 + 0x4000");
  check (mock_map_phys_at (1) == 0x03538000u && mock_map_len_at (1) == 0x1000u,
         "second window maps the gpio56 page at 0x03538000 + 0x1000");

  rc = mock_release_hardware ();
  check (NT_SUCCESS (rc) && mock_unmap_calls () == 2 && mock_maps_active () == 0 &&
         !mock_map_active_at (0) && !mock_map_active_at (1),
         "ReleaseHardware unmaps both mapped windows");

  rc = mock_release_hardware ();
  check (NT_SUCCESS (rc) && mock_unmap_calls () == 2,
         "second ReleaseHardware has nothing left to unmap");

  rc = setup_device ();
  mock_resources_clear ();
  mock_resources_add_other (CmResourceTypeInterrupt);
  rc = mock_prepare_hardware ();
  check (rc == STATUS_DEVICE_CONFIGURATION_ERROR && mock_map_calls () == 0 &&
         mock_maps_active () == 0,
         "PrepareHardware rejects a resource list with no memory window");

  rc = setup_device ();
  rc = mock_prepare_hardware ();
  check (rc == STATUS_DEVICE_CONFIGURATION_ERROR && mock_map_calls () == 0,
         "PrepareHardware rejects an empty resource list");

  rc = setup_device ();
  mock_resources_clear ();
  mock_resources_add_memory (0x03906000u, 0x4000u);
  mock_resources_add_memory (0x03538000u, 0x1000u);
  mock_fail_maps_at (2);
  rc = mock_prepare_hardware ();
  check (rc == STATUS_INSUFFICIENT_RESOURCES && mock_maps_active () == 1,
         "MmMapIoSpace failure on the second window fails PrepareHardware");
  mock_fail_maps_at (0);
  mock_release_hardware ();
  check (mock_maps_active () == 0 && mock_unmap_calls () == 1,
         "ReleaseHardware cleans up a partially mapped resource list");

  rc = setup_device ();
  mock_resources_clear ();
  mock_resources_add_memory (0x03906000u, 0x4000u);
  mock_resources_add_memory (0x03910000u, 0x1000u);
  mock_resources_add_memory (0x03920000u, 0x1000u);
  mock_resources_add_memory (0x03930000u, 0x1000u);
  mock_resources_add_memory (0x03940000u, 0x1000u);
  rc = mock_prepare_hardware ();
  check (NT_SUCCESS (rc) && mock_map_calls () == 4 && mock_maps_active () == 4,
         "PrepareHardware stops mapping after four windows");
  mock_release_hardware ();
  check (mock_maps_active () == 0,
         "ReleaseHardware unmaps all four capped windows");
}

static void
test_d0entry_start (void)
{
  int rc;
  UCHAR e[16];

  rc = setup_prepared ();
  event_boot (e);
  mock_push_event (e);
  rc = mock_d0_entry ();
  check (rc == STATUS_SUCCESS,
         "D0Entry succeeds when AVDD can be switched and the controller boots");
  check (mock_hw_write_count (0x03538004u) == 1 &&
         mock_hw_last_write_value (0x03538004u) == 2u &&
         mock_hw_write_count (0x03538000u) == 1 &&
         mock_hw_last_write_value (0x03538000u) == 0x203u,
         "D0Entry switches AVDD on with IN_OUT=2 then CFG=0x203");
  check (mock_hw_sense_count () == 1 && mock_events_pending () == 0 &&
         mock_delay_at_first_sense () == 70000u &&
         mock_delay_total_us () < 110000u,
         "D0Entry settles AVDD for 70 ms and drains to the boot status event");
  check (mock_timer_started () && mock_timer_start_calls () == 1 &&
         mock_timer_due () == -80000LL,
         "D0Entry starts the 8 ms poll timer");
  check (mock_hw_reg_read_raw (0x03538004u) == 0x2u,
         "AVDD IN_OUT stores the output-high bit while the live input reads high");

  rc = setup_prepared ();
  mock_set_initial_avdd_on (1);
  rc = mock_d0_entry ();
  check (rc == STATUS_SUCCESS,
         "D0Entry accepts an AVDD already switched on before Windows");
  check (mock_hw_write_count (0x03538000u) == 0 &&
         mock_hw_write_count (0x03538004u) == 0,
         "already-on AVDD is not written by D0Entry");
  check (mock_hw_sense_count () == 5 &&
         mock_delay_at_first_sense () == 70000u &&
         mock_delay_total_us () > 110000u,
         "D0Entry falls back to SENSE_ON when no event waits");
  mock_d0_exit ();
  check (mock_hw_write_count (0x03538000u) == 0 &&
         mock_hw_reg_read_raw (0x03538000u) == 0x203u,
         "D0Exit leaves an externally powered AVDD on");

  rc = setup_prepared ();
  mock_set_hw_register (0x03538000u, 0x0);
  rc = mock_d0_entry ();
  check (rc == STATUS_DEVICE_NOT_READY && mock_timer_started () == 0 &&
         mock_hw_write_count (0x03538004u) == 0,
         "D0Entry rejects an unreadable AVDD pin (CFG zero) without writing");

  rc = setup_prepared ();
  mock_set_hw_register (0x03538000u, 0x4u);
  rc = mock_d0_entry ();
  check (rc == STATUS_DEVICE_NOT_READY && mock_timer_started () == 0 &&
         mock_hw_write_count (0x03538004u) == 0,
         "D0Entry rejects a non-plain-function AVDD pin");

  rc = setup_prepared ();
  mock_set_slave_down (1);
  rc = mock_d0_entry ();
  check (rc == STATUS_DEVICE_NOT_READY && mock_timer_started () == 0 &&
         mock_hw_sense_count () == 0 && mock_delay_total_us () > 110000u &&
         mock_hw_nacks () > 0,
         "D0Entry fails when the touch controller never acknowledges");

  rc = setup_device ();
  mock_resources_clear ();
  mock_resources_add_memory (0x03906000u, 0x4000u);
  mock_prepare_hardware ();
  rc = mock_d0_entry ();
  check (rc == STATUS_DEVICE_NOT_READY && mock_timer_started () == 0,
         "D0Entry fails when the gpio56 memory window is not mapped");

  rc = setup_running (1);
  check (mock_timer_started () == 1,
         "running setup leaves the poll timer armed");
  rc = mock_d0_exit ();
  check (rc == STATUS_SUCCESS && !mock_timer_started () &&
         mock_timer_stop_wait () == 1 && mock_hw_write_count (0x03538000u) == 2 &&
         mock_hw_last_write_value (0x03538000u) == 0u &&
         mock_hw_reg_read_raw (0x03538000u) == 0u,
         "D0Exit stops the timer and releases an owned AVDD switch");
  check (mock_timer_fire () == 0,
         "a stopped timer does not invoke the poll callback");
}

static void
test_ioctl_and_poll (void)
{
  int rc;
  UCHAR e[16];
  UCHAR e2[16];
  WDFREQUEST r;
  WDFREQUEST r2;
  const UCHAR *buf;
  UCHAR want[32];

  /* idle poll and queued read report */
  rc = setup_running (1);
  check (rc == STATUS_SUCCESS && mock_events_pending () == 0,
         "running setup completes the boot drain");
  {
    int reads_before = mock_hw_cmd_count (0x60u);
    check (mock_timer_fire () == 1 && mock_hw_cmd_count (0x60u) == reads_before &&
           mock_pending_count () == 0,
           "poll with no pending read and no event does nothing");
  }

  r = mock_request_new (32);
  check (mock_dispatch_ioctl (r, IOCTL_HID_READ_REPORT) &&
         !mock_request_completed (r) && mock_pending_count () == 1 &&
         mock_pending_has (r),
         "IOCTL_HID_READ_REPORT forwards the request to the manual pending queue");
  mock_timer_fire ();
  check (mock_request_completed (r) && mock_request_status (r) == STATUS_SUCCESS &&
         mock_request_info (r) == 32 && mock_pending_count () == 0,
         "poll completes a pending read report with 32 bytes");
  check (buffer_eq (report_out (r), IDLE_REPORT, 32),
         "idle read report is 0x54 0x00 plus five zeroed slots");

  r2 = mock_request_new (32);
  send_read_request (r2);
  mock_timer_fire ();
  check (mock_request_completed (r2) && buffer_eq (report_out (r2), IDLE_REPORT, 32),
         "a second pending read is answered with the same idle report");

  /* one finger press */
  r = mock_request_new (32);
  send_read_request (r);
  {
    int reads_before = mock_hw_cmd_count (0x60u);
    event_coord (e, 1, 1, 0x123, 0x456, 0);
    mock_push_event (e);
    mock_timer_fire ();
    check (mock_hw_cmd_count (0x60u) == reads_before + 1 && mock_events_pending () == 0,
           "one coordinate event is read with READ_ONE and consumed");
  }
  memset (want, 0, sizeof (want));
  want[0] = 0x54; want[1] = 1;
  want[2] = 0x07; want[3] = 0; want[4] = 0x23; want[5] = 0x01; want[6] = 0x56; want[7] = 0x04;
  want[9] = 1; want[15] = 2; want[21] = 3; want[27] = 4;
  check (mock_request_completed (r) && mock_request_status (r) == STATUS_SUCCESS &&
         buffer_eq (report_out (r), want, 32),
         "coordinate press publishes the exact 32-byte finger report");

  /* state retained while no read is pending, then Force publishes it */
  event_coord (e, 1, 2, 0x200, 0x300, 0);
  mock_push_event (e);
  mock_timer_fire ();
  check (mock_pending_count () == 0 && mock_events_pending () == 0,
         "coordinate event with no pending request updates state silently");
  r = mock_request_new (32);
  send_read_request (r);
  mock_timer_fire ();
  memset (want, 0, sizeof (want));
  want[0] = 0x54; want[1] = 1;
  want[2] = 0x07; want[3] = 0; want[4] = 0x00; want[5] = 0x02; want[6] = 0x00; want[7] = 0x03;
  want[9] = 1; want[15] = 2; want[21] = 3; want[27] = 4;
  check (mock_request_completed (r) && buffer_eq (report_out (r), want, 32),
         "queued read receives the latest state on a no-event force poll");

  /* two fingers in one poll */
  r = mock_request_new (32);
  send_read_request (r);
  event_coord (e, 1, 1, 10, 20, 1);
  event_coord (e2, 2, 1, 30, 40, 0);
  mock_push_event (e);
  mock_push_event (e2);
  mock_timer_fire ();
  memset (want, 0, sizeof (want));
  want[0] = 0x54; want[1] = 2;
  want[2] = 0x07; want[3] = 0; want[4] = 10; want[5] = 0; want[6] = 20; want[7] = 0;
  want[8] = 0x07; want[9] = 1; want[10] = 30; want[11] = 0; want[12] = 40; want[13] = 0;
  want[15] = 2; want[21] = 3; want[27] = 4;
  check (mock_request_completed (r) && buffer_eq (report_out (r), want, 32),
         "poll applies two queued finger events in order");

  /* release keeps the slot coordinates and Seen bit */
  r = mock_request_new (32);
  send_read_request (r);
  event_coord (e, 1, 3, 10, 20, 1);
  event_coord (e2, 2, 3, 30, 40, 0);
  mock_push_event (e);
  mock_push_event (e2);
  mock_timer_fire ();
  memset (want, 0, sizeof (want));
  want[0] = 0x54; want[1] = 0;
  want[2] = 0x04; want[3] = 0; want[4] = 10; want[5] = 0; want[6] = 20; want[7] = 0;
  want[8] = 0x04; want[9] = 1; want[10] = 30; want[11] = 0; want[12] = 40; want[13] = 0;
  want[15] = 2; want[21] = 3; want[27] = 4;
  check (mock_request_completed (r) && buffer_eq (report_out (r), want, 32),
         "release clears tip/in-range but retains the last point and confidence");

  /* unchanged report suppression */
  event_coord (e, 1, 1, 0x111, 0x222, 0);
  mock_push_event (e);
  mock_timer_fire ();
  r = mock_request_new (32);
  send_read_request (r);
  event_coord (e, 1, 1, 0x111, 0x222, 0);
  mock_push_event (e);
  mock_timer_fire ();
  check (!mock_request_completed (r) && mock_pending_has (r) && mock_pending_count () == 1,
         "unchanged report does not complete a pending read request");
  mock_timer_fire ();
  check (mock_request_completed (r) && mock_pending_count () == 0,
         "force poll answers the request left pending by an unchanged report");

  /* reset status clears the stack and invalidates cache */
  r = mock_request_new (32);
  send_read_request (r);
  event_reset (e);
  mock_push_event (e);
  mock_timer_fire ();
  check (mock_hw_clear_count () == 1 && mock_request_completed (r) &&
         mock_request_status (r) == STATUS_SUCCESS &&
         mock_request_info (r) == 32,
         "reset status clears the controller stack and republishes");

  /* poll drains at most eight events per tick */
  r = mock_request_new (32);
  send_read_request (r);
  {
    int i;
    for (i = 1; i <= 10; i++) {
      event_coord (e, 1, 1, (unsigned)i, (unsigned)i, i == 10 ? 0 : 1);
      mock_push_event (e);
    }
  }
  mock_timer_fire ();
  buf = report_out (r);
  check (mock_request_completed (r) && mock_events_pending () == 2 &&
         buf[4] == 8,
         "poll drains at most eight queued events per tick");
  r2 = mock_request_new (32);
  send_read_request (r2);
  mock_timer_fire ();
  check (mock_events_pending () == 0 && mock_request_completed (r2) &&
         report_out (r2)[4] == 10,
         "next poll drains the remaining events");

  /* Left == 0 stops the poll loop even with more events queued */
  r = mock_request_new (32);
  send_read_request (r);
  event_coord (e, 1, 1, 0x55, 0x66, 0);
  event_coord (e2, 1, 1, 0x77, 0x88, 0);
  mock_push_event (e);
  mock_push_event (e2);
  mock_timer_fire ();
  check (mock_request_completed (r) && mock_events_pending () == 1 &&
         report_out (r)[4] == 0x55,
         "event left count zero stops draining for that poll");

  /* buffer too small on a queued read */
  r = mock_request_new (16);
  send_read_request (r);
  check (mock_pending_has (r),
         "short-buffer read request is queued before polling");
  mock_timer_fire ();
  check (mock_request_completed (r) &&
         mock_request_status (r) == STATUS_BUFFER_TOO_SMALL &&
         mock_pending_count () == 0,
         "short-buffer pending read completes with BUFFER_TOO_SMALL");

  /* retrieve failure leaves the request queued */
  r = mock_request_new (32);
  send_read_request (r);
  mock_fail_retrieve_next (1);
  mock_timer_fire ();
  check (!mock_request_completed (r) && mock_pending_has (r),
         "retrieve-next failure leaves the pending read queued");
  mock_fail_retrieve_next (0);
  mock_timer_fire ();
  check (mock_request_completed (r) && mock_request_status (r) == STATUS_SUCCESS,
         "pending read completes once queue retrieval succeeds");

  /* only one request retrieved per publish */
  r = mock_request_new (32);
  r2 = mock_request_new (32);
  send_read_request (r);
  send_read_request (r2);
  mock_timer_fire ();
  check (mock_request_completed (r) && !mock_request_completed (r2) &&
         mock_pending_count () == 1,
         "one poll completes only one queued read request");
  mock_timer_fire ();
  check (mock_request_completed (r2) && mock_pending_count () == 0,
         "next poll answers the second queued read request");

  /* forward failure completes with the forward status */
  mock_fail_forward (1);
  r = mock_request_new (32);
  mock_dispatch_ioctl (r, IOCTL_HID_READ_REPORT);
  check (mock_request_completed (r) &&
         mock_request_status (r) == STATUS_UNSUCCESSFUL &&
         mock_pending_count () == 0,
         "pending-queue forwarding failure completes the read with an error");
  mock_fail_forward (0);

  /* read failure restarts the controller once */
  r = mock_request_new (32);
  send_read_request (r);
  event_coord (e, 1, 1, 0x111, 0x222, 0);
  mock_push_event (e);
  mock_timer_fire ();                          /* set LastValid cache */
  r = mock_request_new (32);
  send_read_request (r);
  event_coord (e, 1, 1, 0x111, 0x222, 0);
  mock_push_event (e);
  mock_set_read_nack (1);
  mock_timer_fire ();
  check (!mock_request_completed (r) && mock_events_pending () == 0 &&
         mock_hw_sense_count () > 5 && mock_hw_nacks () >= 1,
         "read failure restarts the controller and invalidates the report cache");
  mock_timer_fire ();
  r2 = mock_request_new (32);
  send_read_request (r2);
  mock_timer_fire ();
  check (mock_request_completed (r) && mock_request_completed (r2) &&
         mock_request_status (r2) == STATUS_SUCCESS,
         "controller remains usable after a one-shot read restart");

  /* controller down: poll stops until power re-entry */
  r = mock_request_new (32);
  send_read_request (r);
  event_coord (e, 1, 1, 9, 9, 0);
  mock_push_event (e);
  mock_set_slave_down (1);
  mock_timer_fire ();
  check (!mock_request_completed (r) && mock_events_pending () == 1,
         "poll stops without completing a read when the controller is down");
  mock_set_slave_down (0);
  {
    int before_sense = mock_hw_sense_count ();
    int before_read = mock_hw_cmd_count (0x60u);
    mock_timer_fire ();
    check (mock_hw_sense_count () == before_sense &&
           mock_hw_cmd_count (0x60u) == before_read &&
           !mock_request_completed (r),
           "a powered-off poll returns without touching the controller");
  }
}

static void
test_ioctls (void)
{
  int rc;
  WDFREQUEST r;
  const UCHAR *buf;
  UCHAR sentinel[64];
  int i;
  static const ULONG unsupported[] = {
    IOCTL_HID_GET_FEATURE,
    IOCTL_HID_GET_INPUT_REPORT,
    IOCTL_HID_GET_STRING,
    IOCTL_HID_GET_INDEXED_STRING,
    IOCTL_HID_ACTIVATE_DEVICE,
    IOCTL_HID_DEACTIVATE_DEVICE,
    IOCTL_GET_PHYSICAL_DESCRIPTOR,
    IOCTL_HID_SEND_IDLE_NOTIFICATION_REQUEST
  };
  static const ULONG accounted[] = {
    IOCTL_HID_WRITE_REPORT,
    IOCTL_HID_SET_FEATURE,
    IOCTL_HID_SET_OUTPUT_REPORT
  };

  rc = setup_running (1);
  check (rc == STATUS_SUCCESS, "setup running for IOCTL checks");

  r = mock_request_new (9);
  mock_dispatch_ioctl (r, IOCTL_HID_GET_DEVICE_DESCRIPTOR);
  buf = mock_request_buffer (r);
  check (mock_request_completed (r) && mock_request_status (r) == STATUS_SUCCESS &&
         mock_request_info (r) == 9,
         "GET_DEVICE_DESCRIPTOR returns the 9-byte HID descriptor");
  check (buf[0] == 9 && buf[1] == 0x21 &&
         buf[2] == 0x11 && buf[3] == 0x01 &&
         buf[4] == 0 && buf[5] == 1 && buf[6] == 0x22 &&
         buf[7] == (UCHAR)(306 & 0xFF) && buf[8] == (UCHAR)(306 >> 8),
         "HID descriptor advertises report descriptor length 306");

  r = mock_request_new (306);
  mock_dispatch_ioctl (r, IOCTL_HID_GET_REPORT_DESCRIPTOR);
  buf = mock_request_buffer (r);
  check (mock_request_completed (r) && mock_request_status (r) == STATUS_SUCCESS &&
         mock_request_info (r) == 306,
         "GET_REPORT_DESCRIPTOR returns all 306 descriptor bytes");
  check (buf[0] == 0x05 && buf[1] == 0x0D && buf[2] == 0x09 &&
         buf[3] == 0x04 && buf[4] == 0xA1 && buf[5] == 0x01 &&
         buf[6] == 0x85 && buf[7] == 0x54 && buf[305] == 0xC0,
         "report descriptor starts with digitizer/touch screen/id 0x54 and ends collection");
  {
    int has_x = 0, has_y = 0;
    for (i = 0; i + 2 < 306; i++) {
      if (buf[i] == 0x26 && buf[i + 1] == 0x37 && buf[i + 2] == 0x04) {
        has_x = 1;
      }
      if (buf[i] == 0x26 && buf[i + 1] == 0x5F && buf[i + 2] == 0x09) {
        has_y = 1;
      }
    }
    check (has_x && has_y,
           "report descriptor carries X max 1079 and Y max 2399");
  }

  r = mock_request_new (sizeof (HID_DEVICE_ATTRIBUTES));
  mock_dispatch_ioctl (r, IOCTL_HID_GET_DEVICE_ATTRIBUTES);
  buf = mock_request_buffer (r);
  {
    HID_DEVICE_ATTRIBUTES attr;
    memcpy (&attr, buf, sizeof (attr));
    check (mock_request_completed (r) && mock_request_status (r) == STATUS_SUCCESS &&
           mock_request_info (r) == sizeof (HID_DEVICE_ATTRIBUTES) &&
           attr.Size == sizeof (HID_DEVICE_ATTRIBUTES) &&
           attr.VendorID == 0x04E8 && attr.ProductID == 0xA715 &&
           attr.VersionNumber == 0x0100,
           "GET_DEVICE_ATTRIBUTES returns size 32, VID 04E8, PID A715, version 0100");
  }

  /* short buffers fail without touching the buffer */
  r = mock_request_new (8);
  memset ((UCHAR *)mock_request_buffer (r), 0xAA, 8);
  mock_dispatch_ioctl (r, IOCTL_HID_GET_DEVICE_DESCRIPTOR);
  check (mock_request_completed (r) &&
         mock_request_status (r) == STATUS_BUFFER_TOO_SMALL &&
         mock_request_buffer (r)[0] == 0xAA,
         "short GET_DEVICE_DESCRIPTOR buffer fails with BUFFER_TOO_SMALL");

  r = mock_request_new (305);
  memset ((UCHAR *)mock_request_buffer (r), 0xAA, 64);
  mock_dispatch_ioctl (r, IOCTL_HID_GET_REPORT_DESCRIPTOR);
  check (mock_request_completed (r) &&
         mock_request_status (r) == STATUS_BUFFER_TOO_SMALL &&
         mock_request_buffer (r)[0] == 0xAA,
         "short GET_REPORT_DESCRIPTOR buffer fails with BUFFER_TOO_SMALL");

  r = mock_request_new (31);
  memset ((UCHAR *)mock_request_buffer (r), 0xAA, 31);
  mock_dispatch_ioctl (r, IOCTL_HID_GET_DEVICE_ATTRIBUTES);
  check (mock_request_completed (r) &&
         mock_request_status (r) == STATUS_BUFFER_TOO_SMALL &&
         mock_request_buffer (r)[0] == 0xAA,
         "short GET_DEVICE_ATTRIBUTES buffer fails with BUFFER_TOO_SMALL");

  for (i = 0; i < (int)(sizeof (unsupported) / sizeof (unsupported[0])); i++) {
    char name[128];
    r = mock_request_new (64);
    mock_dispatch_ioctl (r, unsupported[i]);
    snprintf (name, sizeof (name), "IOCTL %-8s completes STATUS_NOT_SUPPORTED",
              i == 0 ? "GET_FEATURE" :
              i == 1 ? "GET_INPUT_REPORT" :
              i == 2 ? "GET_STRING" :
              i == 3 ? "GET_INDEXED_STRING" :
              i == 4 ? "ACTIVATE" :
              i == 5 ? "DEACTIVATE" :
              i == 6 ? "PHYSICAL_DESC" : "SEND_IDLE");
    check (mock_request_completed (r) && mock_request_status (r) == STATUS_NOT_SUPPORTED,
           name);
  }

  for (i = 0; i < (int)(sizeof (accounted) / sizeof (accounted[0])); i++) {
    char name[128];
    r = mock_request_new (0);
    mock_dispatch_ioctl (r, accounted[i]);
    snprintf (name, sizeof (name), "IOCTL %-8s completes SUCCESS with zero bytes",
              i == 0 ? "WRITE_REPORT" : i == 1 ? "SET_FEATURE" : "SET_OUTPUT");
    check (mock_request_completed (r) && mock_request_status (r) == STATUS_SUCCESS &&
           mock_request_info (r) == 0, name);
  }

  r = mock_request_new (16);
  mock_dispatch_ioctl (r, 0x00012345u);
  check (mock_request_completed (r) &&
         mock_request_status (r) == STATUS_INVALID_DEVICE_REQUEST,
         "unknown internal IOCTL completes STATUS_INVALID_DEVICE_REQUEST");

  (void)sentinel;
}

int
main (void)
{
  test_driver_and_device_add ();
  test_prepare_release ();
  test_d0entry_start ();
  test_ioctl_and_poll ();
  test_ioctls ();

  if (t_fail == 0) {
    printf ("PASS H40: %d checks on the real A71Touch.c driver\n", t_pass);
  }
  printf ("H40: %d checks passed, %d failed\n", t_pass, t_fail);
  return t_fail == 0 ? 0 : 1;
}
