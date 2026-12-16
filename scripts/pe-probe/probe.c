/* A71 disk probe: what Windows' own storage stack sees for each PhysicalDrive.
 *
 * No CRT and no windows.h (the fetched SDK slice has none): only the few
 * kernel32 imports below.  Prints one compact line per disk plus where the
 * GPT header ("EFI PART") was found and whether its CRC checks, so the final
 * screen answers the 4Kn question without a filesystem or a write.
 */


#define NULL ((void *)0)

typedef unsigned short wchar_t;
typedef void *HANDLE;
typedef void *PVOID;
typedef unsigned int DWORD;
typedef int BOOL;
typedef long LONG;
typedef long long LONGLONG;
typedef unsigned long long ULONGLONG;
typedef unsigned char BYTE;

typedef struct {
  LONGLONG QuadPart;
} LARGE_INTEGER;

#define GENERIC_READ            0x80000000u
#define FILE_SHARE_READ         0x00000001u
#define FILE_SHARE_WRITE        0x00000002u
#define OPEN_EXISTING           3u
#define FILE_ATTRIBUTE_NORMAL   0x00000080u
#define FILE_BEGIN              0u
#define STD_OUTPUT_HANDLE       ((DWORD)-11)
#define INVALID_HANDLE_VALUE    ((HANDLE)(LONGLONG)-1)

__declspec(dllimport) HANDLE CreateFileW(const wchar_t *, DWORD, DWORD, PVOID,
                                         DWORD, DWORD, HANDLE);
__declspec(dllimport) BOOL DeviceIoControl(HANDLE, DWORD, PVOID, DWORD, PVOID,
                                           DWORD, DWORD *, PVOID);
__declspec(dllimport) BOOL ReadFile(HANDLE, PVOID, DWORD, DWORD *, PVOID);
__declspec(dllimport) BOOL WriteFile(HANDLE, const void *, DWORD, DWORD *,
                                     PVOID);
__declspec(dllimport) DWORD SetFilePointer(HANDLE, LONG, LONG *, DWORD);
__declspec(dllimport) HANDLE GetStdHandle(DWORD);
__declspec(dllimport) BOOL CloseHandle(HANDLE);
__declspec(dllimport) void ExitProcess(unsigned int);

#define IOCTL_GET_GEOMETRY_EX 0x000700A0UL
#define IOCTL_IS_WRITABLE     0x00070024UL
#define IOCTL_GET_ATTRIBUTES  0x00070050UL

typedef struct {
  LARGE_INTEGER Cylinders;
  DWORD MediaType;
  DWORD TracksPerCylinder;
  DWORD SectorsPerTrack;
  DWORD BytesPerSector;
} Geometry;

typedef struct {
  Geometry Geometry;
  LARGE_INTEGER DiskSize;
  BYTE Layout[1];
} GeometryEx;

typedef struct {
  ULONGLONG Version;
  ULONGLONG Attributes;
} DiskAttributes;

static HANDLE StdOut;
static unsigned char Buffer[65536];
static unsigned char Header[128];

static void
out_bytes(const char *text, DWORD count)
{
  DWORD written;
  WriteFile(StdOut, text, count, &written, NULL);
}

static void
out(const char *text)
{
  DWORD count = 0;
  while (text[count] != 0) {
    count++;
  }
  out_bytes(text, count);
}

static void
num(ULONGLONG value)
{
  char digits[24];
  int pos = 23;

  digits[pos] = 0;
  if (value == 0) {
    out("0");
    return;
  }
  while (value != 0) {
    digits[--pos] = (char)('0' + (value % 10));
    value /= 10;
  }
  out(&digits[pos]);
}

static void
hex(ULONGLONG value, int digits)
{
  char text[24];
  int pos;

  for (pos = digits - 1; pos >= 0; pos--) {
    unsigned nib = (unsigned)(value & 0xF);
    text[pos] = (char)(nib < 10 ? '0' + nib : 'a' + nib - 10);
    value >>= 4;
  }
  out_bytes(text, digits);
}

static unsigned
crc32(const unsigned char *data, unsigned length)
{
  unsigned crc = 0xFFFFFFFFu;
  unsigned index;
  int bit;

  for (index = 0; index < length; index++) {
    crc ^= data[index];
    for (bit = 0; bit < 8; bit++) {
      crc = (crc >> 1) ^ (0xEDB88320u & (0u - (crc & 1u)));
    }
  }
  return ~crc;
}

static unsigned
le32(const unsigned char *p)
{
  return (unsigned)p[0] | ((unsigned)p[1] << 8) |
         ((unsigned)p[2] << 16) | ((unsigned)p[3] << 24);
}

static ULONGLONG
le64(const unsigned char *p)
{
  return (ULONGLONG)le32(p) | ((ULONGLONG)le32(p + 4) << 32);
}

static void
probe_disk(unsigned index)
{
  wchar_t path[64];
  wchar_t *name = L"\\\\.\\PhysicalDrive";
  HANDLE h;
  DWORD got;
  DWORD pos;
  GeometryEx geo;
  DiskAttributes attr;
  int found = -1;
  unsigned gpt_crc = 0;
  ULONGLONG first_lba = 0;
  ULONGLONG last_lba = 0;
  unsigned entries = 0;
  int mbr = 0;

  for (pos = 0; name[pos] != 0; pos++) {
    path[pos] = name[pos];
  }
  {
    wchar_t digits[4];
    int count = 0;
    int outpos = pos;

    if (index >= 10) {
      digits[count++] = (wchar_t)('0' + index / 10);
    }
    digits[count++] = (wchar_t)('0' + index % 10);
    for (int d = 0; d < count; d++) {
      path[outpos++] = digits[d];
    }
    path[outpos] = 0;
  }

  h = CreateFileW(path, GENERIC_READ,
                  FILE_SHARE_READ | FILE_SHARE_WRITE, NULL, OPEN_EXISTING,
                  FILE_ATTRIBUTE_NORMAL, NULL);
  if (h == INVALID_HANDLE_VALUE) {
    out("P");
    num(index);
    out(" fail\n");
    return;
  }

  out("P");
  num(index);
  out(" open");

  if (DeviceIoControl(h, IOCTL_GET_GEOMETRY_EX, NULL, 0, &geo, sizeof(geo),
                      &got, NULL)) {
    out(" bps=");
    num(geo.Geometry.BytesPerSector);
    out(" size=");
    num((ULONGLONG)geo.DiskSize.QuadPart);
  } else {
    out(" geom=ERR");
  }

  attr.Version = 0;
  attr.Attributes = 0;
  if (DeviceIoControl(h, IOCTL_GET_ATTRIBUTES, NULL, 0, &attr, sizeof(attr),
                      &got, NULL) && (attr.Attributes & 1)) {
    out(" diskro=1");
  } else {
    out(" diskro=0");
  }
  if (DeviceIoControl(h, IOCTL_IS_WRITABLE, NULL, 0, NULL, 0, &got, NULL)) {
    out(" wr=1");
  } else {
    out(" wr=0");
  }

  SetFilePointer(h, 0, NULL, FILE_BEGIN);
  if (ReadFile(h, Buffer, sizeof(Buffer), &got, NULL)) {
    out(" read=");
    num(got);
    mbr = (got >= 512 && Buffer[510] == 0x55 && Buffer[511] == 0xAA);
    for (pos = 0; pos + 8 <= got; pos++) {
      if (Buffer[pos] == 'E' && Buffer[pos + 1] == 'F' &&
          Buffer[pos + 2] == 'I' && Buffer[pos + 3] == ' ' &&
          Buffer[pos + 4] == 'P' && Buffer[pos + 5] == 'A' &&
          Buffer[pos + 6] == 'R' && Buffer[pos + 7] == 'T') {
        found = (int)pos;
        break;
      }
    }
    if (found >= 0) {
      unsigned header_size = le32(Buffer + found + 12);
      ULONGLONG my_lba = le64(Buffer + found + 24);
      ULONGLONG alt_lba = le64(Buffer + found + 32);
      ULONGLONG entries_lba = le64(Buffer + found + 72);
      unsigned num_entries = le32(Buffer + found + 80);
      unsigned entry_size = le32(Buffer + found + 84);
      unsigned stored = le32(Buffer + found + 16);
      unsigned computed;

      (void)my_lba;
      (void)alt_lba;
      (void)entries_lba;
      entries = num_entries;
      if (header_size >= 92 && header_size <= sizeof(Header)) {
        for (pos = 0; pos < header_size; pos++) {
          Header[pos] = Buffer[found + pos];
        }
        Header[16] = 0;
        Header[17] = 0;
        Header[18] = 0;
        Header[19] = 0;
        computed = crc32(Header, header_size);
        gpt_crc = (computed == stored);
      }
      if (num_entries > 0 && entry_size >= 128 &&
          (ULONGLONG)found + 92 + 0 <= got) {
        first_lba = le64(Buffer + found + 40);
        last_lba = le64(Buffer + found + 48);
      }
    }
  }

  out(" mbr=");
  num(mbr);
  out(" gpt=");
  if (found < 0) {
    out("-1");
  } else {
    num((unsigned)found);
  }
  out(" crc=");
  num(gpt_crc);
  out(" ent=");
  num(entries);
  if (found >= 0) {
    out(" usable=");
    num(first_lba);
    out("-");
    num(last_lba);
  }
  out("\n");

  if (found >= 0) {
    out("  gpt_lba1_first16=");
    for (pos = 0; pos < 16; pos++) {
      hex(Buffer[found + pos], 2);
    }
    out("\n");
  }

  CloseHandle(h);
}

void
probe_main(void)
{
  unsigned index;

  StdOut = GetStdHandle(STD_OUTPUT_HANDLE);
  out("PROBE START\n");
  for (index = 0; index < 8; index++) {
    probe_disk(index);
  }
  out("PROBE END\n");
  ExitProcess(0);
}
