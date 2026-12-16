/* Mock Win32/IOCTL implementation for the host test of a71lun0.c. */
#include "mockwin.h"

#include <setjmp.h>
#include <stdlib.h>
#include <string.h>

MOCK_DISK mock_disks[MOCK_MAX_DISKS];
MOCK_GCALL mock_gcalls[MOCK_MAX_GCALLS];
int mock_ngcalls;
unsigned char mock_output[MOCK_MAX_OUTPUT];
unsigned mock_output_len;
int mock_created_handles_open;
int mock_guard_opened;
int mock_disk_opened[MOCK_MAX_DISKS];
int mock_template_opened;
int mock_gpt_opened;
int mock_gpt_open_missing;
unsigned char mock_diskpart[4096];
unsigned mock_diskpart_len;
int mock_template_exists;
unsigned char mock_gpt[6][4096];
unsigned mock_gpt_size[6];
int mock_gpt_present[6];
int mock_guard_open_fail;
unsigned mock_guard_fail_code;
int mock_guard_bad_report;
int mock_service_mode;
int mock_dispatcher_calls;
int mock_service_main_calls;
int mock_register_fail;
int mock_register_calls;
MOCK_STATUS_EVENT mock_status[MOCK_MAX_STATUS];
int mock_nstatus;
int mock_exited;
UINT mock_exit_code;

static DWORD mock_last_error;
static wchar_t mock_cmdline[512];
static int mock_jump_active;
static jmp_buf mock_jump_buf;

#define MOCK_MAX_HANDLES 128
#define MOCK_STDOUT_HANDLE ((HANDLE)(intptr_t)0x7001)

enum { HK_FREE = 0, HK_GUARD, HK_DISK, HK_TEMPLATE, HK_GPT, HK_STDOUT };

typedef struct {
  int kind;
  int disk;
  int gpt_index;
  size_t pos;
} MOCK_HANDLE_ENTRY;

static MOCK_HANDLE_ENTRY mock_handles[MOCK_MAX_HANDLES];

static void
WideToAscii(LPCWSTR w, char *out, size_t cap)
{
  size_t n = 0;
  if (w == NULL || out == NULL || cap == 0) {
    return;
  }
  while (*w != 0 && n + 1 < cap) {
    unsigned c = (unsigned)(*w++);
    out[n++] = (c < 0x80) ? (char)c : '?';
  }
  out[n] = 0;
}

static HANDLE
NewHandle(int kind, int disk, int gpt)
{
  int i;
  for (i = 0; i < MOCK_MAX_HANDLES; i++) {
    if (mock_handles[i].kind == HK_FREE) {
      mock_handles[i].kind = kind;
      mock_handles[i].disk = disk;
      mock_handles[i].gpt_index = gpt;
      mock_handles[i].pos = 0;
      if (kind != HK_STDOUT) {
        mock_created_handles_open++;
      }
      return (HANDLE)(intptr_t)(i + 1);
    }
  }
  return INVALID_HANDLE_VALUE;
}

static MOCK_HANDLE_ENTRY *
GetHandle(HANDLE h)
{
  uintptr_t v;
  if (h == NULL || h == INVALID_HANDLE_VALUE) {
    return NULL;
  }
  v = (uintptr_t)h;
  if (v < 1 || v > MOCK_MAX_HANDLES) {
    return NULL;
  }
  if (mock_handles[v - 1].kind == HK_FREE) {
    return NULL;
  }
  return &mock_handles[v - 1];
}

static void
LogGuardCall(unsigned code, const A71G_REQUEST *q, int ok)
{
  if (mock_ngcalls < MOCK_MAX_GCALLS) {
    mock_gcalls[mock_ngcalls].Code = code;
    mock_gcalls[mock_ngcalls].Request = *q;
    mock_gcalls[mock_ngcalls].Ok = ok;
    mock_ngcalls++;
  }
}

void
mock_reset(void)
{
  memset(mock_disks, 0, sizeof(mock_disks));
  memset(mock_gcalls, 0, sizeof(mock_gcalls));
  mock_ngcalls = 0;
  memset(mock_output, 0, sizeof(mock_output));
  mock_output_len = 0;
  mock_created_handles_open = 0;
  mock_guard_opened = 0;
  memset(mock_disk_opened, 0, sizeof(mock_disk_opened));
  mock_template_opened = 0;
  mock_gpt_opened = 0;
  mock_gpt_open_missing = 0;
  memset(mock_diskpart, 0, sizeof(mock_diskpart));
  mock_diskpart_len = 0;
  mock_template_exists = 0;
  memset(mock_gpt, 0, sizeof(mock_gpt));
  memset(mock_gpt_size, 0, sizeof(mock_gpt_size));
  memset(mock_gpt_present, 0, sizeof(mock_gpt_present));
  mock_guard_open_fail = 0;
  mock_guard_fail_code = 0;
  mock_guard_bad_report = 0;
  mock_service_mode = 0;
  mock_dispatcher_calls = 0;
  mock_service_main_calls = 0;
  mock_register_fail = 0;
  mock_register_calls = 0;
  memset(mock_status, 0, sizeof(mock_status));
  mock_nstatus = 0;
  mock_exited = 0;
  mock_exit_code = 0;
  mock_last_error = 0;
  memset(mock_cmdline, 0, sizeof(mock_cmdline));
  memset(mock_handles, 0, sizeof(mock_handles));
  mock_jump_active = 0;
  {
    int i;
    for (i = 0; i < MOCK_MAX_DISKS; i++) {
      mock_disks[i].read_fail_lba = -1;
      mock_disks[i].fail_write_after = -1;
    }
  }
}

void
mock_set_cmdline(const char *ascii)
{
  size_t i = 0;
  while (*ascii != 0 && i + 1 < sizeof(mock_cmdline) / sizeof(mock_cmdline[0])) {
    mock_cmdline[i++] = (wchar_t)(unsigned char)*ascii++;
  }
  mock_cmdline[i] = 0;
}

int
mock_run_tool(void (*entry)(void), UINT *exit_code)
{
  mock_exited = 0;
  mock_exit_code = 0;
  if (setjmp(mock_jump_buf) == 0) {
    mock_jump_active = 1;
    entry();
    mock_jump_active = 0;
    if (exit_code != NULL) {
      *exit_code = mock_exit_code;
    }
    return 0;
  }
  mock_jump_active = 0;
  if (exit_code != NULL) {
    *exit_code = mock_exit_code;
  }
  return 1;
}

void
mock_disk_add(int index, unsigned bus, unsigned path, unsigned target,
              unsigned lun, unsigned long long blocks, unsigned bs,
              unsigned port, int guard_present)
{
  MOCK_DISK *d;
  if (index < 0 || index >= MOCK_MAX_DISKS) {
    return;
  }
  d = &mock_disks[index];
  memset(d, 0, sizeof(*d));
  d->present = 1;
  d->BusType = bus;
  d->PathId = path;
  d->TargetId = target;
  d->Lun = lun;
  d->Blocks = blocks;
  d->BlockSize = bs;
  d->PortNumber = port;
  d->guard_present = guard_present;
  d->read_fail_lba = -1;
  d->fail_write_after = -1;
  if (guard_present) {
    mock_disk_guard_default(index);
  }
}

void
mock_disk_guard_default(int index)
{
  MOCK_DISK *d;
  if (index < 0 || index >= MOCK_MAX_DISKS) {
    return;
  }
  d = &mock_disks[index];
  A71GDefault(&d->guard);
  d->guard.BusType = d->BusType;
  d->guard.PathId = d->PathId;
  d->guard.TargetId = d->TargetId;
  d->guard.Lun = d->Lun;
  d->guard.BlockSize = d->BlockSize;
  d->guard.Blocks = d->Blocks;
  d->guard.First = 0;
  d->guard.Last = 0;
}

int
mock_disk_guard_window(int index)
{
  A71G_REQUEST q;
  MOCK_DISK *d;
  if (index < 0 || index >= MOCK_MAX_DISKS) {
    return 0;
  }
  d = &mock_disks[index];
  if (!d->guard_present) {
    return 0;
  }
  memset(&q, 0, sizeof(q));
  q.Size = A71G_REQUEST_SIZE;
  q.Magic = A71G_MAGIC;
  q.Version = A71G_VERSION;
  q.Mode = A71G_MODE_WINDOW;
  q.Role = A71G_ROLE_DISK;
  q.BusType = d->guard.BusType;
  q.PathId = d->guard.PathId;
  q.TargetId = d->guard.TargetId;
  q.Lun = d->guard.Lun;
  q.BlockSize = d->guard.BlockSize;
  q.Blocks = d->guard.Blocks;
  q.First = A71G_WINDOW_FIRST;
  q.Last = A71G_WINDOW_LAST;
  return A71GArmWindow(&d->guard, &q);
}

void
mock_disk_set_block(int index, unsigned long long lba,
                    const unsigned char *data)
{
  MOCK_DISK *d;
  int i;
  if (index < 0 || index >= MOCK_MAX_DISKS) {
    return;
  }
  d = &mock_disks[index];
  for (i = 0; i < d->nblocks; i++) {
    if (d->BlocksData[i].Lba == lba) {
      memcpy(d->BlocksData[i].Data, data, 4096);
      return;
    }
  }
  if (d->nblocks >= MOCK_MAX_BLOCKS) {
    return;
  }
  d->BlocksData[d->nblocks].Lba = lba;
  memcpy(d->BlocksData[d->nblocks].Data, data, 4096);
  d->nblocks++;
}

const unsigned char *
mock_disk_get_block(int index, unsigned long long lba)
{
  MOCK_DISK *d;
  int i;
  if (index < 0 || index >= MOCK_MAX_DISKS) {
    return NULL;
  }
  d = &mock_disks[index];
  for (i = 0; i < d->nblocks; i++) {
    if (d->BlocksData[i].Lba == lba) {
      return d->BlocksData[i].Data;
    }
  }
  return NULL;
}

/* ---- handle-using Win32 calls ----------------------------------------- */

HANDLE WINAPI
CreateFileW(LPCWSTR name, DWORD access, DWORD share, LPVOID sec,
            DWORD disp, DWORD flags, HANDLE tmpl)
{
  char path[160];
  static const char *const gpt_names[6] = {
    "lba1-primary-header.bin",
    "lba2-primary-entries.bin",
    "lba3-primary-entries.bin",
    "lba31218655-backup-entries.bin",
    "lba31218656-backup-entries.bin",
    "lba31218687-backup-header.bin"
  };
  (void)access; (void)share; (void)sec; (void)disp; (void)flags; (void)tmpl;
  WideToAscii(name, path, sizeof(path));

  if (strcmp(path, "\\\\.\\A71Guard") == 0) {
    if (mock_guard_open_fail) {
      mock_last_error = 2;
      return INVALID_HANDLE_VALUE;
    }
    mock_guard_opened++;
    return NewHandle(HK_GUARD, -1, -1);
  }
  if (strncmp(path, "\\\\.\\PhysicalDrive", 17) == 0) {
    const char *p = path + 17;
    unsigned idx = 0;
    if (*p == 0) {
      mock_last_error = 2;
      return INVALID_HANDLE_VALUE;
    }
    while (*p != 0) {
      if (*p < '0' || *p > '9') {
        mock_last_error = 2;
        return INVALID_HANDLE_VALUE;
      }
      idx = idx * 10u + (unsigned)(*p - '0');
      if (idx >= MOCK_MAX_DISKS) {
        mock_last_error = 2;
        return INVALID_HANDLE_VALUE;
      }
      p++;
    }
    if (!mock_disks[idx].present || mock_disks[idx].open_fail) {
      mock_last_error = 2;
      return INVALID_HANDLE_VALUE;
    }
    mock_disk_opened[idx]++;
    return NewHandle(HK_DISK, (int)idx, -1);
  }
  if (strcmp(path, "X:\\a71\\diskpart.txt") == 0) {
    if (!mock_template_exists) {
      mock_last_error = 2;
      return INVALID_HANDLE_VALUE;
    }
    mock_template_opened++;
    return NewHandle(HK_TEMPLATE, -1, -1);
  }
  if (strncmp(path, "X:\\a71\\gpt\\", 11) == 0) {
    const char *base = path + 11;
    int i;
    for (i = 0; i < 6; i++) {
      if (strcmp(base, gpt_names[i]) == 0) {
        if (!mock_gpt_present[i]) {
          mock_gpt_open_missing++;
          mock_last_error = 2;
          return INVALID_HANDLE_VALUE;
        }
        mock_gpt_opened++;
        return NewHandle(HK_GPT, -1, i);
      }
    }
  }
  mock_last_error = 2;
  return INVALID_HANDLE_VALUE;
}

static BOOL
DiskIoctl(MOCK_DISK *d, DWORD code, LPVOID in, DWORD inSize,
          LPVOID out, DWORD outSize, DWORD *ret)
{
  if (code == IOCTL_STORAGE_QUERY_PROPERTY) {
    STORAGE_DEVICE_DESCRIPTOR desc;
    STORAGE_PROPERTY_QUERY *q = (STORAGE_PROPERTY_QUERY *)in;
    if (d->fail_query_property || in == NULL || inSize < sizeof(*q) ||
        out == NULL || outSize < sizeof(desc) ||
        q->PropertyId != StorageDeviceProperty ||
        q->QueryType != PropertyStandardQuery) {
      mock_last_error = 87;
      return FALSE;
    }
    memset(&desc, 0, sizeof(desc));
    desc.Version = 1;
    desc.Size = (DWORD)sizeof(desc);
    desc.BusType = d->BusType;
    memcpy(out, &desc, sizeof(desc));
    *ret = (DWORD)sizeof(desc);
    return TRUE;
  }
  if (code == IOCTL_SCSI_GET_ADDRESS) {
    SCSI_ADDRESS sa;
    if (d->fail_scsi_address || out == NULL || outSize < sizeof(sa)) {
      mock_last_error = 87;
      return FALSE;
    }
    memset(&sa, 0, sizeof(sa));
    sa.Length = (ULONG)sizeof(sa);
    sa.PortNumber = (UCHAR)d->PortNumber;
    sa.PathId = (UCHAR)d->PathId;
    sa.TargetId = (UCHAR)d->TargetId;
    sa.Lun = (UCHAR)d->Lun;
    memcpy(out, &sa, sizeof(sa));
    *ret = (DWORD)sizeof(sa);
    return TRUE;
  }
  if (code == IOCTL_DISK_GET_DRIVE_GEOMETRY_EX) {
    DISK_GEOMETRY_EX geo;
    if (d->fail_geometry || out == NULL || outSize < sizeof(geo)) {
      mock_last_error = 87;
      return FALSE;
    }
    memset(&geo, 0, sizeof(geo));
    geo.Geometry.BytesPerSector = d->BlockSize;
    geo.DiskSize.QuadPart = (LONGLONG)(d->Blocks * (unsigned long long)d->BlockSize);
    memcpy(out, &geo, sizeof(geo));
    *ret = (DWORD)sizeof(geo);
    return TRUE;
  }
  if (code == IOCTL_DISK_GET_DISK_ATTRIBUTES) {
    GET_DISK_ATTRIBUTES ga;
    if (d->fail_get_attributes || out == NULL || outSize < sizeof(ga)) {
      mock_last_error = 87;
      return FALSE;
    }
    memset(&ga, 0, sizeof(ga));
    ga.Version = (DWORD)sizeof(ga);
    ga.Attributes = (d->offline ? DISK_ATTRIBUTE_OFFLINE : 0u) |
                    (d->readonly ? DISK_ATTRIBUTE_READ_ONLY : 0u);
    memcpy(out, &ga, sizeof(ga));
    *ret = (DWORD)sizeof(ga);
    return TRUE;
  }
  if (code == IOCTL_DISK_SET_DISK_ATTRIBUTES) {
    SET_DISK_ATTRIBUTES *sa = (SET_DISK_ATTRIBUTES *)in;
    if (d->fail_set_attributes || in == NULL || inSize < sizeof(*sa)) {
      mock_last_error = 87;
      return FALSE;
    }
    d->set_attrs_calls++;
    d->last_set_attributes = sa->Attributes;
    d->last_set_mask = sa->AttributesMask;
    if (!d->ignore_set_attributes) {
      if (sa->AttributesMask & DISK_ATTRIBUTE_OFFLINE) {
        d->offline = (sa->Attributes & DISK_ATTRIBUTE_OFFLINE) ? 1 : 0;
      }
      if (sa->AttributesMask & DISK_ATTRIBUTE_READ_ONLY) {
        d->readonly = (sa->Attributes & DISK_ATTRIBUTE_READ_ONLY) ? 1 : 0;
      }
    }
    if (ret != NULL) {
      *ret = 0;
    }
    return TRUE;
  }
  mock_last_error = 87;
  return FALSE;
}

static BOOL
GuardIoctl(DWORD code, const A71G_REQUEST *q, LPVOID out, DWORD *ret)
{
  int i, found = -1, matches = 0;
  int broadcast = (code == IOCTL_A71GUARD_DENY && q->BusType == 0 &&
                   q->PathId == 0 && q->TargetId == 0 && q->Lun == 0);
  A71G_REPORT rep;

  if (code != IOCTL_A71GUARD_QUERY && code != IOCTL_A71GUARD_CONFIGURE &&
      code != IOCTL_A71GUARD_WINDOW && code != IOCTL_A71GUARD_DENY) {
    LogGuardCall(code, q, 0);
    return FALSE;
  }
  if (!A71GRequestOk(q)) {
    LogGuardCall(code, q, 0);
    return FALSE;
  }
  if (broadcast) {
    if (mock_guard_fail_code == code) {
      LogGuardCall(code, q, 0);
      return FALSE;
    }
    for (i = 0; i < MOCK_MAX_DISKS; i++) {
      if (mock_disks[i].present && mock_disks[i].guard_present) {
        A71GDeny(&mock_disks[i].guard);
      }
    }
    A71GDefault(&rep);
    memcpy(out, &rep, sizeof(rep));
    *ret = (DWORD)sizeof(rep);
    LogGuardCall(code, q, 1);
    return TRUE;
  }
  if (q->BusType == 0) {
    LogGuardCall(code, q, 0);
    return FALSE;
  }
  for (i = 0; i < MOCK_MAX_DISKS; i++) {
    A71G_REPORT *g = &mock_disks[i].guard;
    if (!mock_disks[i].present || !mock_disks[i].guard_present) {
      continue;
    }
    if (q->BusType == g->BusType && q->PathId == g->PathId &&
        q->TargetId == g->TargetId && q->Lun == g->Lun &&
        q->BlockSize == g->BlockSize && q->Blocks == g->Blocks) {
      found = i;
      matches++;
    }
  }
  if (matches != 1) {
    LogGuardCall(code, q, 0);
    return FALSE;
  }
  if (mock_guard_fail_code == code) {
    LogGuardCall(code, q, 0);
    return FALSE;
  }
  if (code == IOCTL_A71GUARD_QUERY) {
    rep = mock_disks[found].guard;
    if (mock_guard_bad_report) {
      rep.Magic = 0;
    }
    memcpy(out, &rep, sizeof(rep));
    *ret = (DWORD)sizeof(rep);
    LogGuardCall(code, q, 1);
    return TRUE;
  }
  if (code == IOCTL_A71GUARD_CONFIGURE) {
    A71G_REPORT r;
    memset(&r, 0, sizeof(r));
    if (!A71GConfigure(&r, q)) {
      LogGuardCall(code, q, 0);
      return FALSE;
    }
    mock_disks[found].guard = r;
    memcpy(out, &r, sizeof(r));
    *ret = (DWORD)sizeof(r);
    LogGuardCall(code, q, 1);
    return TRUE;
  }
  if (code == IOCTL_A71GUARD_WINDOW) {
    if (!A71GArmWindow(&mock_disks[found].guard, q)) {
      LogGuardCall(code, q, 0);
      return FALSE;
    }
    rep = mock_disks[found].guard;
    memcpy(out, &rep, sizeof(rep));
    *ret = (DWORD)sizeof(rep);
    LogGuardCall(code, q, 1);
    return TRUE;
  }
  /* specific DENY */
  A71GDeny(&mock_disks[found].guard);
  rep = mock_disks[found].guard;
  memcpy(out, &rep, sizeof(rep));
  *ret = (DWORD)sizeof(rep);
  LogGuardCall(code, q, 1);
  return TRUE;
}

BOOL WINAPI
DeviceIoControl(HANDLE h, DWORD code, LPVOID in, DWORD inSize,
                LPVOID out, DWORD outSize, DWORD *ret, LPOVERLAPPED ov)
{
  MOCK_HANDLE_ENTRY *e = GetHandle(h);
  (void)ov;
  if (ret != NULL) {
    *ret = 0;
  }
  if (e == NULL) {
    mock_last_error = 6;
    return FALSE;
  }
  if (e->kind == HK_GUARD) {
    A71G_REQUEST q;
    if (in == NULL || inSize < sizeof(q) || out == NULL ||
        outSize < sizeof(A71G_REPORT) || ret == NULL) {
      mock_last_error = 87;
      return FALSE;
    }
    memcpy(&q, in, sizeof(q));
    return GuardIoctl(code, &q, out, ret);
  }
  if (e->kind == HK_DISK) {
    return DiskIoctl(&mock_disks[e->disk], code, in, inSize, out, outSize, ret);
  }
  mock_last_error = 87;
  return FALSE;
}

BOOL WINAPI
ReadFile(HANDLE h, LPVOID buf, DWORD n, DWORD *got, LPOVERLAPPED ov)
{
  MOCK_HANDLE_ENTRY *e = GetHandle(h);
  (void)ov;
  if (got != NULL) {
    *got = 0;
  }
  if (e == NULL || buf == NULL || got == NULL) {
    mock_last_error = 6;
    return FALSE;
  }
  if (e->kind == HK_DISK) {
    MOCK_DISK *d = &mock_disks[e->disk];
    unsigned long long pos = (unsigned long long)e->pos;
    unsigned done = 0;
    if (d->fail_read) {
      mock_last_error = 1117;
      return FALSE;
    }
    if (d->read_fail_lba >= 0) {
      unsigned long long fb = (unsigned long long)d->read_fail_lba * 4096ull;
      if (pos < fb + 4096ull && pos + n > fb) {
        mock_last_error = 1117;
        return FALSE;
      }
    }
    memset(buf, 0, n);
    while (done < n) {
      unsigned long long cur = pos + done;
      unsigned long long lba = cur / 4096ull;
      unsigned off = (unsigned)(cur % 4096ull);
      const unsigned char *blk = mock_disk_get_block(e->disk, lba);
      unsigned chunk = 4096u - off;
      if (chunk > n - done) {
        chunk = n - done;
      }
      if (blk != NULL) {
        memcpy((unsigned char *)buf + done, blk + off, chunk);
      }
      done += chunk;
    }
    e->pos += done;
    *got = done;
    return TRUE;
  }
  if (e->kind == HK_TEMPLATE) {
    size_t remain = (e->pos < mock_diskpart_len) ? (mock_diskpart_len - e->pos) : 0;
    unsigned take = (unsigned)((remain < n) ? remain : n);
    if (take != 0) {
      memcpy(buf, mock_diskpart + e->pos, take);
    }
    e->pos += take;
    *got = take;
    return TRUE;
  }
  if (e->kind == HK_GPT) {
    int i = e->gpt_index;
    size_t remain = (e->pos < mock_gpt_size[i]) ? (mock_gpt_size[i] - e->pos) : 0;
    unsigned take = (unsigned)((remain < n) ? remain : n);
    if (take != 0) {
      memcpy(buf, mock_gpt[i] + e->pos, take);
    }
    e->pos += take;
    *got = take;
    return TRUE;
  }
  mock_last_error = 6;
  return FALSE;
}

BOOL WINAPI
WriteFile(HANDLE h, const void *buf, DWORD n, DWORD *written, LPOVERLAPPED ov)
{
  MOCK_HANDLE_ENTRY *e;
  (void)ov;
  if (written != NULL) {
    *written = 0;
  }
  if (h == MOCK_STDOUT_HANDLE) {
    unsigned take = n;
    if (mock_output_len + take > MOCK_MAX_OUTPUT) {
      take = MOCK_MAX_OUTPUT - mock_output_len;
    }
    if (take != 0) {
      memcpy(mock_output + mock_output_len, buf, take);
      mock_output_len += take;
    }
    if (written != NULL) {
      *written = n;
    }
    return TRUE;
  }
  e = GetHandle(h);
  if (e == NULL || e->kind != HK_DISK || buf == NULL || written == NULL) {
    mock_last_error = 6;
    return FALSE;
  }
  {
    MOCK_DISK *d = &mock_disks[e->disk];
    unsigned long long lba = (unsigned long long)e->pos / 4096ull;
    if (d->fail_write_after >= 0 &&
        d->write_count >= (unsigned)d->fail_write_after) {
      mock_last_error = 1117;
      return FALSE;
    }
    if (d->write_count < 32) {
      d->written_lbas[d->write_count] = lba;
    }
    d->write_count++;
    if (!d->ignore_writes && n == 4096 && ((unsigned long long)e->pos % 4096ull) == 0) {
      mock_disk_set_block(e->disk, lba, (const unsigned char *)buf);
    }
    e->pos += n;
    *written = n;
    return TRUE;
  }
}

BOOL WINAPI
GetFileSizeEx(HANDLE h, PLARGE_INTEGER size)
{
  MOCK_HANDLE_ENTRY *e = GetHandle(h);
  if (e == NULL || size == NULL) {
    mock_last_error = 6;
    return FALSE;
  }
  if (e->kind == HK_GPT) {
    size->QuadPart = (LONGLONG)mock_gpt_size[e->gpt_index];
    return TRUE;
  }
  if (e->kind == HK_TEMPLATE) {
    size->QuadPart = (LONGLONG)mock_diskpart_len;
    return TRUE;
  }
  mock_last_error = 6;
  return FALSE;
}

BOOL WINAPI
SetFilePointerEx(HANDLE h, LARGE_INTEGER off, PLARGE_INTEGER newp, DWORD method)
{
  MOCK_HANDLE_ENTRY *e = GetHandle(h);
  (void)method;
  if (e == NULL || off.QuadPart < 0) {
    mock_last_error = 6;
    return FALSE;
  }
  e->pos = (size_t)off.QuadPart;
  if (newp != NULL) {
    newp->QuadPart = (LONGLONG)e->pos;
  }
  return TRUE;
}

BOOL WINAPI
FlushFileBuffers(HANDLE h)
{
  MOCK_HANDLE_ENTRY *e = GetHandle(h);
  if (e == NULL) {
    mock_last_error = 6;
    return FALSE;
  }
  if (e->kind == HK_DISK) {
    MOCK_DISK *d = &mock_disks[e->disk];
    if (d->fail_flush) {
      mock_last_error = 1117;
      return FALSE;
    }
    d->flush_count++;
    return TRUE;
  }
  return TRUE;
}

BOOL WINAPI
CloseHandle(HANDLE h)
{
  MOCK_HANDLE_ENTRY *e = GetHandle(h);
  if (e == NULL) {
    mock_last_error = 6;
    return FALSE;
  }
  if (e->kind != HK_STDOUT) {
    mock_created_handles_open--;
  }
  memset(e, 0, sizeof(*e));
  return TRUE;
}

HANDLE WINAPI
GetStdHandle(DWORD which)
{
  if (which == (DWORD)-10 || which == (DWORD)-11 || which == (DWORD)-12) {
    return MOCK_STDOUT_HANDLE;
  }
  return INVALID_HANDLE_VALUE;
}

LPWSTR WINAPI
GetCommandLineW(void)
{
  return mock_cmdline;
}

BOOL WINAPI
StartServiceCtrlDispatcherW(const SERVICE_TABLE_ENTRYW *table)
{
  mock_dispatcher_calls++;
  if (mock_service_mode == 1) {
    if (table != NULL && table[0].lpServiceProc != NULL) {
      mock_service_main_calls++;
      table[0].lpServiceProc(0, NULL);
    }
    return TRUE;
  }
  if (mock_service_mode == 2) {
    mock_last_error = ERROR_ACCESS_DENIED;
    return FALSE;
  }
  mock_last_error = ERROR_FAILED_SERVICE_CONTROLLER_CONNECT;
  return FALSE;
}

SERVICE_STATUS_HANDLE WINAPI
RegisterServiceCtrlHandlerExW(LPCWSTR name, LPHANDLER_FUNCTION_EX handler,
                              LPVOID context)
{
  (void)name; (void)handler; (void)context;
  mock_register_calls++;
  if (mock_register_fail) {
    mock_last_error = 1063;
    return NULL;
  }
  return (SERVICE_STATUS_HANDLE)(intptr_t)0x1234;
}

BOOL WINAPI
SetServiceStatus(SERVICE_STATUS_HANDLE h, LPSERVICE_STATUS status)
{
  (void)h;
  if (status == NULL) {
    return FALSE;
  }
  if (mock_nstatus < MOCK_MAX_STATUS) {
    mock_status[mock_nstatus].State = status->dwCurrentState;
    mock_status[mock_nstatus].CheckPoint = status->dwCheckPoint;
    mock_status[mock_nstatus].Win32ExitCode = status->dwWin32ExitCode;
    mock_status[mock_nstatus].SpecificExitCode = status->dwServiceSpecificExitCode;
    mock_nstatus++;
  }
  return TRUE;
}

DWORD WINAPI
GetLastError(void)
{
  return mock_last_error;
}

void WINAPI
ExitProcess(UINT code)
{
  mock_exited = 1;
  mock_exit_code = code;
  if (mock_jump_active) {
    longjmp(mock_jump_buf, 1);
  }
  exit((int)code);
}
