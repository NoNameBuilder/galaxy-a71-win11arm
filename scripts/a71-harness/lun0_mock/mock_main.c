/* Host test driver for the real windrv/a71lun0/a71lun0.c program. */
#include "mockwin.h"

#include <stdio.h>
#include <string.h>

#include "a71lun0.c"

static unsigned char base_blk[7][4096];
static const unsigned long long base_lba[7] = {
  0ull, 1ull, 2ull, 3ull, 31218655ull, 31218656ull, 31218687ull
};
static const char *const base_files[7] = {
  "lba0-mbr.bin",
  "lba1-primary-header.bin",
  "lba2-primary-entries.bin",
  "lba3-primary-entries.bin",
  "lba31218655-backup-entries.bin",
  "lba31218656-backup-entries.bin",
  "lba31218687-backup-header.bin"
};
static char tpl_host[4096];
static unsigned tpl_len;
static int t_pass;
static int t_fail;

static void
check(int ok, const char *name)
{
  if (ok) {
    t_pass++;
    printf("ok %s\n", name);
  } else {
    t_fail++;
    printf("FAIL %s\n", name);
  }
}

static void
reset_tool(void)
{
  gGuard = INVALID_HANDLE_VALUE;
  gOutLen = 0;
  memset(gOut, 0, sizeof(gOut));
  memset(gDisks, 0, sizeof(gDisks));
  gSvcHandle = NULL;
  memset(&gSvcStatus, 0, sizeof(gSvcStatus));
}

static int
load_file(const char *path, unsigned char *buf, unsigned cap, unsigned *len)
{
  FILE *f = fopen(path, "rb");
  size_t n;
  if (f == NULL) {
    return 0;
  }
  n = fread(buf, 1, cap, f);
  fclose(f);
  *len = (unsigned)n;
  return 1;
}

static void
set_template_bytes(const char *s, unsigned n)
{
  mock_template_exists = 1;
  if (n > sizeof(mock_diskpart)) {
    n = (unsigned)sizeof(mock_diskpart);
  }
  memcpy(mock_diskpart, s, n);
  mock_diskpart_len = n;
}

static void
load_gpt_into_disk(int index)
{
  int i;
  for (i = 0; i < 7; i++) {
    mock_disk_set_block(index, base_lba[i], base_blk[i]);
  }
}

static void
setup_base(void)
{
  int i;
  mock_reset();
  reset_tool();
  /* index 0: a non-UFS disk; indexes 2/4/5/15: UFS LUNs 0..3 (15 tests 2 digits) */
  mock_disk_add(0, 0x0B, 0, 0, 0, 1000, 512, 1, 0);
  mock_disk_add(2, A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, 4096, 0, 1);
  mock_disk_add(4, A71G_BUS_UFS, 0, 0, 1, 2048, 4096, 0, 1);
  mock_disk_add(5, A71G_BUS_UFS, 0, 0, 2, 2048, 4096, 0, 1);
  mock_disk_add(15, A71G_BUS_UFS, 0, 0, 3, 15360, 4096, 0, 1);
  set_template_bytes(tpl_host, tpl_len);
  for (i = 0; i < 6; i++) {
    mock_gpt_present[i] = 1;
    mock_gpt_size[i] = 4096;
    memcpy(mock_gpt[i], base_blk[i + 1], 4096);
  }
  load_gpt_into_disk(2);
}

static int
call_tool(const char *cmd, int service_mode, UINT *code)
{
  reset_tool();
  mock_set_cmdline(cmd);
  mock_service_mode = service_mode;
  *code = 0xFFFFFFFFu;
  return mock_run_tool(mainCRTStartup, code);
}

static int
out_has(const char *s)
{
  char copy[MOCK_MAX_OUTPUT + 1];
  memcpy(copy, mock_output, mock_output_len);
  copy[mock_output_len] = 0;
  return strstr(copy, s) != NULL;
}

static int
out_equals_rewrite(unsigned idx)
{
  char repl[48];
  char expected[MOCK_MAX_OUTPUT + 1];
  const char *needle = "select disk 0\r\n";
  const char *p = strstr(tpl_host, needle);
  size_t pre, nl, post, rl, elen;
  if (p == NULL) {
    return 0;
  }
  snprintf(repl, sizeof(repl), "select disk %u\r\n", idx);
  pre = (size_t)(p - tpl_host);
  nl = strlen(needle);
  post = (size_t)tpl_len - pre - nl;
  rl = strlen(repl);
  elen = pre + rl + post;
  if (elen > sizeof(expected) || elen != mock_output_len) {
    return 0;
  }
  memcpy(expected, tpl_host, pre);
  memcpy(expected + pre, repl, rl);
  memcpy(expected + pre + rl, p + nl, post);
  return memcmp(expected, mock_output, elen) == 0;
}

static int
count_gcalls(unsigned code, int want_ok)
{
  int i, n = 0;
  for (i = 0; i < mock_ngcalls; i++) {
    if (mock_gcalls[i].Code != code) {
      continue;
    }
    if (want_ok >= 0 && mock_gcalls[i].Ok != want_ok) {
      continue;
    }
    n++;
  }
  return n;
}

static const MOCK_GCALL *
first_gcall(unsigned code)
{
  int i;
  for (i = 0; i < mock_ngcalls; i++) {
    if (mock_gcalls[i].Code == code) {
      return &mock_gcalls[i];
    }
  }
  return NULL;
}

static int
all_ufs_guard_mode(int mode)
{
  static const int ufs[4] = { 2, 4, 5, 15 };
  int i;
  for (i = 0; i < 4; i++) {
    if (!mock_disks[ufs[i]].guard_present ||
        (int)mock_disks[ufs[i]].guard.Mode != mode ||
        mock_disks[ufs[i]].guard.First != 0 ||
        mock_disks[ufs[i]].guard.Last != 0) {
      return 0;
    }
  }
  return 1;
}

static int
blocks_equal(int disk, unsigned long long lba, const unsigned char *want)
{
  const unsigned char *got = mock_disk_get_block(disk, lba);
  return got != NULL && memcmp(got, want, 4096) == 0;
}

static int
base_table_unchanged(void)
{
  int i;
  for (i = 0; i < 7; i++) {
    if (!blocks_equal(2, base_lba[i], base_blk[i])) {
      return 0;
    }
  }
  return 1;
}

static void
zero_disk_gpt_but_mbr(int disk)
{
  unsigned char z[4096];
  int i;
  memset(z, 0, sizeof(z));
  for (i = 1; i < 7; i++) {
    mock_disk_set_block(disk, base_lba[i], z);
  }
}

/* ---------------------------------------------------------------------- */

static void
test_console_run(void)
{
  UINT code = 0;
  int ex;
  const MOCK_GCALL *w;

  setup_base();
  ex = call_tool("X:\\a71\\a71lun0.exe", 0, &code);
  check(ex && code == 0, "console Run exits 0 with PASS");
  check(mock_dispatcher_calls == 1 && mock_service_main_calls == 0,
        "console Run goes through the dispatcher connect failure");
  check(mock_guard_opened == 1, "console Run opens the guard device once");
  check(mock_created_handles_open == 0, "console Run closes every opened handle");
  check(out_has("PASS a71lun0: LUN0 window armed, boot LUNs offline+RO, plan 2\r\n"),
        "console Run prints the PASS line");
  check(out_has("a71lun0: disk 2 bus=13 path=0 target=0 lun=0 blocks=31218688 guard=yes\r\n"),
        "console Run reports the UFS LUN0 disk");
  check(out_has("a71lun0: disk 15 bus=13 path=0 target=0 lun=3 blocks=15360 guard=yes\r\n"),
        "console Run scans up to PhysicalDrive15");
  check(out_has("a71lun0: disk 0 bus=b path=0 target=0 lun=0 blocks=1000 guard=no\r\n"),
        "console Run reports the non-UFS disk without a guard");
  check(count_gcalls(IOCTL_A71GUARD_QUERY, 1) == 8 &&
        count_gcalls(IOCTL_A71GUARD_QUERY, 0) == 2,
        "Run queries present disks before and after arming");
  check(count_gcalls(IOCTL_A71GUARD_CONFIGURE, 1) == 4,
        "Run configures all four UFS disks");
  check(count_gcalls(IOCTL_A71GUARD_WINDOW, 1) == 1,
        "Run arms the window once");
  check(count_gcalls(IOCTL_A71GUARD_DENY, -1) == 0,
        "successful Run never broadcasts DENY");
  w = first_gcall(IOCTL_A71GUARD_WINDOW);
  check(w != NULL && w->Ok && w->Request.BusType == A71G_BUS_UFS &&
        w->Request.PathId == 0 && w->Request.TargetId == 0 && w->Request.Lun == 0 &&
        w->Request.BlockSize == 4096 && w->Request.Blocks == A71G_DISK_BLOCKS &&
        w->Request.First == A71G_WINDOW_FIRST && w->Request.Last == A71G_WINDOW_LAST &&
        w->Request.Mode == A71G_MODE_WINDOW && w->Request.Role == A71G_ROLE_DISK,
        "WINDOW request carries exact LUN0 identity and window");
  check(mock_disks[2].guard.Mode == A71G_MODE_WINDOW &&
        mock_disks[2].guard.First == A71G_WINDOW_FIRST &&
        mock_disks[2].guard.Last == A71G_WINDOW_LAST,
        "LUN0 guard ends in WINDOW mode with the exact window");
  check(mock_disks[4].guard.Mode == A71G_MODE_DENY &&
        mock_disks[5].guard.Mode == A71G_MODE_DENY &&
        mock_disks[15].guard.Mode == A71G_MODE_DENY,
        "LUN1-3 guards stay in DENY mode");
  check(mock_disks[2].set_attrs_calls == 0,
        "LUN0 attributes are not changed by Run");
  check(mock_disks[4].set_attrs_calls == 1 && mock_disks[4].offline &&
        mock_disks[4].readonly && mock_disks[4].last_set_attributes ==
        (DISK_ATTRIBUTE_OFFLINE | DISK_ATTRIBUTE_READ_ONLY) &&
        mock_disks[4].last_set_mask ==
        (DISK_ATTRIBUTE_OFFLINE | DISK_ATTRIBUTE_READ_ONLY),
        "LUN1 is marked offline and read-only");
  check(mock_disks[5].set_attrs_calls == 1 && mock_disks[5].offline &&
        mock_disks[5].readonly && mock_disks[15].set_attrs_calls == 1 &&
        mock_disks[15].offline && mock_disks[15].readonly,
        "LUN2 and LUN3 are marked offline and read-only");
  check(mock_disks[0].set_attrs_calls == 0,
        "non-UFS disk attributes are untouched");
  check(mock_disks[2].write_count == 0 && mock_gpt_opened == 0 &&
        mock_template_opened == 0,
        "Run reads no host GPT files and writes no disk blocks");
}

static void
test_service(void)
{
  UINT code = 0;
  int ex;

  setup_base();
  ex = call_tool("X:\\Windows\\System32\\a71lun0.exe", 1, &code);
  check(ex && code == 0, "service dispatch exits 0 after a successful Run");
  check(mock_dispatcher_calls == 1 && mock_service_main_calls == 1 &&
        mock_register_calls == 1,
        "service dispatcher invokes ServiceMain and registers the handler");
  check(mock_nstatus == 2 &&
        mock_status[0].State == SERVICE_START_PENDING &&
        mock_status[0].CheckPoint == 1 &&
        mock_status[1].State == SERVICE_STOPPED &&
        mock_status[1].CheckPoint == 0 &&
        mock_status[1].Win32ExitCode == 0 &&
        mock_status[1].SpecificExitCode == 0,
        "ServiceMain reports START_PENDING then STOPPED success");
  check(mock_disks[2].guard.Mode == A71G_MODE_WINDOW &&
        mock_created_handles_open == 0,
        "service Run arms LUN0 and cleans up handles");

  setup_base();
  mock_register_fail = 1;
  ex = call_tool("X:\\Windows\\System32\\a71lun0.exe", 1, &code);
  check(ex && code == 0 &&
        mock_register_calls == 1 && mock_nstatus == 0 &&
        mock_guard_opened == 0,
        "failed service handler registration returns before touching disks");

  setup_base();
  mock_disks[4].guard_present = 0;
  ex = call_tool("X:\\Windows\\System32\\a71lun0.exe", 1, &code);
  check(ex && code == 0, "service failure still exits through the dispatcher");
  check(mock_nstatus == 2 &&
        mock_status[1].State == SERVICE_STOPPED &&
        mock_status[1].Win32ExitCode == ERROR_SERVICE_SPECIFIC_ERROR &&
        mock_status[1].SpecificExitCode == 1,
        "ServiceMain reports a failed Run in SERVICE_STATUS");
  check(out_has("FAIL a71lun0: a UFS disk has no A71Guard below it"),
        "service Run prints the failure reason");

  setup_base();
  ex = call_tool("X:\\Windows\\System32\\a71lun0.exe", 2, &code);
  check(ex && code == 1 && mock_guard_opened == 0 &&
        mock_created_handles_open == 0,
        "a non-1063 dispatcher error exits 1 without touching the driver");
}

static void
test_diskpart(void)
{
  UINT code = 0;
  int ex;

  setup_base();
  ex = call_tool("X:\\a71\\a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 0, "write-diskpart exits 0");
  check(out_equals_rewrite(2),
        "write-diskpart rewrites select disk 0 to the UFS disk index 2");
  check(mock_guard_opened == 0, "write-diskpart does not open the guard device");
  check(mock_template_opened == 1 && mock_created_handles_open == 0,
        "write-diskpart opens the template and closes every handle");
  check(mock_gpt_opened == 0 && mock_disks[2].write_count == 0,
        "write-diskpart reads no GPT files and writes no disk blocks");

  mock_reset();
  reset_tool();
  mock_disk_add(15, A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, 4096, 0, 1);
  set_template_bytes(tpl_host, tpl_len);
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 0 && out_equals_rewrite(15),
        "write-diskpart emits a two-digit UFS disk index 15");
  check(mock_disk_opened[15] == 1 && mock_disk_opened[0] == 0,
        "write-diskpart enumerates through PhysicalDrive15");

  setup_base();
  mock_template_exists = 0;
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: cannot open X:\\a71\\diskpart.txt template"),
        "write-diskpart reports a missing template");
  check(mock_disk_opened[2] == 0 && mock_created_handles_open == 0,
        "missing template stops before opening disks");

  setup_base();
  mock_template_exists = 1;
  mock_diskpart_len = 0;
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: cannot read the diskpart template"),
        "write-diskpart rejects an empty template");

  setup_base();
  memset(mock_diskpart, 0, sizeof(mock_diskpart));
  mock_diskpart_len = 4095;
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: cannot read the diskpart template"),
        "write-diskpart rejects a full-size template");

  setup_base();
  set_template_bytes("select disk 1\r\nexit\r\n", 21);
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: diskpart template must contain one select disk 0 line"),
        "write-diskpart rejects a template without select disk 0");

  setup_base();
  {
    const char *two = "select disk 0\r\nselect disk 0\r\nexit\r\n";
    set_template_bytes(two, (unsigned)strlen(two));
  }
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: diskpart template must contain one select disk 0 line"),
        "write-diskpart rejects two select disk 0 lines");

  setup_base();
  {
    const char *noeol = "select disk 0";
    set_template_bytes(noeol, (unsigned)strlen(noeol));
  }
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: diskpart template must contain one select disk 0 line"),
        "write-diskpart requires a line end after select disk 0");

  mock_reset();
  reset_tool();
  mock_disk_add(0, 0x0B, 0, 0, 0, 1000, 512, 1, 0);
  mock_disk_add(4, A71G_BUS_UFS, 0, 0, 1, 2048, 4096, 0, 1);
  set_template_bytes(tpl_host, tpl_len);
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: no UFS path0 target0 LUN0 for diskpart"),
        "write-diskpart fails when no UFS LUN0 exists");
  check(!out_has("select disk"),
        "failed diskpart rewrite emits no script line");

  setup_base();
  mock_disk_add(3, A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, 4096, 0, 1);
  ex = call_tool("a71lun0.exe --write-diskpart", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: more than one UFS LUN 0 candidate for diskpart"),
        "write-diskpart rejects two UFS LUN0 candidates");
}

static void
test_write_gpt(void)
{
  UINT code = 0;
  int ex;
  static const unsigned long long want_order[6] = {
    2ull, 3ull, 31218655ull, 31218656ull, 1ull, 31218687ull
  };
  int i, order_ok;

  setup_base();
  check(mock_disk_guard_window(2),
        "test setup arms LUN0 guard window for write-gpt");
  ex = call_tool("X:\\a71\\a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 0, "write-gpt exits 0 with PASS");
  check(out_has("PASS a71lun0: pinned GPT blocks written and verified\r\n"),
        "write-gpt prints the PASS line");
  check(mock_guard_opened == 1 && mock_created_handles_open == 0,
        "write-gpt opens the guard device and closes every handle");
  check(mock_gpt_opened == 6 && mock_gpt_open_missing == 0,
        "write-gpt reads all six pinned GPT files");
  check(mock_template_opened == 0,
        "write-gpt does not open the diskpart template");
  check(count_gcalls(IOCTL_A71GUARD_QUERY, 1) == 4 &&
        count_gcalls(IOCTL_A71GUARD_CONFIGURE, -1) == 0 &&
        count_gcalls(IOCTL_A71GUARD_WINDOW, -1) == 0 &&
        count_gcalls(IOCTL_A71GUARD_DENY, -1) == 0,
        "write-gpt only queries disks and changes no guard state");
  check(mock_disks[2].guard.Mode == A71G_MODE_WINDOW &&
        mock_disks[4].guard.Mode == A71G_MODE_DENY,
        "write-gpt leaves LUN0 guarded and LUN1 in DENY");
  order_ok = mock_disks[2].write_count == 6;
  for (i = 0; order_ok && i < 6; i++) {
    if (mock_disks[2].written_lbas[i] != want_order[i]) {
      order_ok = 0;
    }
  }
  check(order_ok,
        "write-gpt writes exactly the six blocks in header-last order");
  check(mock_disks[2].flush_count == 1,
        "write-gpt flushes the target disk once");
  check(mock_disks[0].write_count == 0 && mock_disks[4].write_count == 0 &&
        mock_disks[5].write_count == 0 && mock_disks[15].write_count == 0,
        "write-gpt writes only the UFS LUN0 disk");
  check(base_table_unchanged(),
        "write-gpt leaves all seven pinned blocks on LUN0");

  setup_base();
  mock_disk_guard_window(2);
  mock_guard_open_fail = 1;
  ex = call_tool("X:\\a71\\a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: cannot open \\\\.\\A71Guard control device"),
        "write-gpt fails when the guard device is missing");
  check(mock_disk_opened[2] == 0 && mock_gpt_opened == 0 &&
        mock_created_handles_open == 0,
        "write-gpt guard-open failure touches no disks");

  mock_reset();
  reset_tool();
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: no physical drives could be opened"),
        "write-gpt fails when no disks exist");
  check(mock_guard_opened == 1 && mock_created_handles_open == 0,
        "write-gpt closes the guard handle when no disks exist");

  setup_base();
  mock_disk_add(3, A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, 4096, 0, 1);
  mock_disk_guard_window(2);
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: more than one UFS LUN 0 candidate"),
        "write-gpt rejects two UFS LUN0 candidates");
  check(mock_gpt_opened == 0 && mock_disks[2].write_count == 0,
        "write-gpt candidate ambiguity stops before reading GPT files");

  setup_base();
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: LUN0 guard is not armed with the exact window"),
        "write-gpt refuses a DENY-mode LUN0 guard");
  check(mock_gpt_opened == 0 && mock_disks[2].write_count == 0 &&
        mock_disks[2].flush_count == 0,
        "write-gpt with unarmed guard writes nothing");

  setup_base();
  mock_disk_guard_window(2);
  mock_disks[2].guard.Last = A71G_WINDOW_LAST - 1;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: LUN0 guard is not armed with the exact window"),
        "write-gpt refuses a one-block-short guard window");
  check(mock_gpt_opened == 0 && mock_disks[2].write_count == 0,
        "write-gpt with a short window writes nothing");

  setup_base();
  mock_disk_guard_window(2);
  mock_disks[2].guard.Role = 1;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: LUN0 guard is not armed with the exact window"),
        "write-gpt refuses a guard report with the wrong role");

  setup_base();
  mock_disk_guard_window(2);
  mock_disks[2].read_fail_lba = 0;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: could not read block 0 from LUN 0"),
        "write-gpt fails when MBR block 0 cannot be read");
  check(mock_gpt_opened == 0 && mock_disks[2].write_count == 0,
        "block 0 read failure stops before GPT file reads and writes");

  setup_base();
  mock_disk_guard_window(2);
  mock_gpt_present[3] = 0;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: could not load the six pinned GPT blocks from X:\\a71\\gpt"),
        "write-gpt reports a missing GPT block file");
  check(mock_disks[2].write_count == 0,
        "missing GPT file stops before any disk write");

  setup_base();
  mock_disk_guard_window(2);
  mock_gpt_size[2] = 2048;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: could not load the six pinned GPT blocks from X:\\a71\\gpt"),
        "write-gpt rejects a GPT file that is not 4096 bytes");
  check(mock_disks[2].write_count == 0,
        "wrong-size GPT file stops before any disk write");

  setup_base();
  mock_disk_guard_window(2);
  mock_gpt[0][0] ^= 0xFF;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: pinned GPT blocks refused: "),
        "write-gpt refuses a corrupt pinned GPT block");
  check(mock_disks[2].write_count == 0 && mock_disks[2].flush_count == 0,
        "refused GPT blocks are never written");

  setup_base();
  mock_disk_guard_window(2);
  mock_disks[2].fail_write_after = 2;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: could not write a pinned GPT block to LUN 0"),
        "write-gpt reports a failed pinned block write");
  check(mock_disks[2].write_count == 2 && mock_disks[2].flush_count == 0,
        "write failure stops further writes and does not flush");

  setup_base();
  mock_disk_guard_window(2);
  mock_disks[2].fail_flush = 1;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: could not flush the pinned GPT blocks"),
        "write-gpt reports a flush failure");
  check(mock_disks[2].write_count == 6 && mock_disks[2].flush_count == 0,
        "flush failure happens after all six writes");

  setup_base();
  mock_disk_guard_window(2);
  mock_disks[2].read_fail_lba = 1;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: could not read back the primary GPT blocks"),
        "write-gpt reports a read-back failure");
  check(mock_disks[2].write_count == 6 && mock_disks[2].flush_count == 1,
        "read-back failure happens after writes and flush");

  setup_base();
  mock_disk_guard_window(2);
  zero_disk_gpt_but_mbr(2);
  mock_disks[2].ignore_writes = 1;
  ex = call_tool("a71lun0.exe --write-gpt", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: read-back GPT refused: "),
        "write-gpt refuses a read-back table that does not match");
  check(mock_disks[2].write_count == 6 && mock_disks[2].flush_count == 1,
        "read-back table check runs after all writes and flush");
}

static void
test_run_failures(void)
{
  UINT code = 0;
  int ex;
  unsigned char tmp[4096];

  setup_base();
  mock_guard_open_fail = 1;
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: cannot open \\\\.\\A71Guard control device"),
        "Run fails when the guard control device cannot open");
  check(mock_guard_opened == 0 && mock_disk_opened[2] == 0,
        "guard open failure stops before physical drive enumeration");

  mock_reset();
  reset_tool();
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: no physical drives could be opened"),
        "Run fails when no physical drives open");
  check(mock_guard_opened == 1 && mock_created_handles_open == 0,
        "Run closes the guard handle when no drives exist");

  setup_base();
  mock_disk_add(3, A71G_BUS_UFS, 0, 0, 0, A71G_DISK_BLOCKS, 4096, 0, 1);
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: more than one UFS LUN 0 candidate"),
        "Run rejects two UFS LUN0 candidates");
  check(count_gcalls(IOCTL_A71GUARD_CONFIGURE, -1) == 0 &&
        mock_disks[2].guard.Mode == A71G_MODE_DENY,
        "ambiguous LUN0 leaves every guard in DENY");

  setup_base();
  mock_disks[2].Blocks = A71G_DISK_BLOCKS - 1;
  mock_disk_guard_default(2);
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: no UFS path0 target0 LUN0 of 31218688 blocks"),
        "Run rejects a UFS LUN0 with the wrong capacity");
  check(count_gcalls(IOCTL_A71GUARD_CONFIGURE, -1) == 0 &&
        mock_disks[2].guard.Mode == A71G_MODE_DENY,
        "wrong-size LUN0 is not configured or armed");

  setup_base();
  mock_disks[2].read_fail_lba = 0;
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: could not read the seven GPT blocks from LUN 0"),
        "Run fails when the seven GPT blocks cannot be read");
  check(count_gcalls(IOCTL_A71GUARD_CONFIGURE, -1) == 0 &&
        count_gcalls(IOCTL_A71GUARD_WINDOW, -1) == 0 &&
        mock_created_handles_open == 0,
        "GPT read failure stops before CONFIGURE and WINDOW");

  setup_base();
  memcpy(tmp, base_blk[1], 4096);
  tmp[0] ^= 0xFF;
  mock_disk_set_block(2, base_lba[1], tmp);
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: GPT table refused: the primary GPT header is not valid"),
        "Run refuses a corrupt on-disk primary GPT header");
  check(count_gcalls(IOCTL_A71GUARD_CONFIGURE, -1) == 0 &&
        count_gcalls(IOCTL_A71GUARD_WINDOW, -1) == 0 &&
        mock_disks[2].guard.Mode == A71G_MODE_DENY,
        "refused GPT table leaves every guard in DENY");

  setup_base();
  mock_disks[4].guard_present = 0;
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: a UFS disk has no A71Guard below it"),
        "Run fails when a UFS LUN has no guard filter");
  check(count_gcalls(IOCTL_A71GUARD_DENY, 1) == 1 &&
        mock_disks[2].guard.Mode == A71G_MODE_DENY &&
        mock_disks[5].guard.Mode == A71G_MODE_DENY &&
        mock_disks[15].guard.Mode == A71G_MODE_DENY,
        "missing guard triggers broadcast DENY for every disk");

  setup_base();
  mock_guard_fail_code = IOCTL_A71GUARD_CONFIGURE;
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: A71GUARD_CONFIGURE failed on a UFS disk"),
        "Run fails when CONFIGURE is refused");
  check(count_gcalls(IOCTL_A71GUARD_DENY, 1) == 1 &&
        count_gcalls(IOCTL_A71GUARD_WINDOW, -1) == 0 &&
        all_ufs_guard_mode(A71G_MODE_DENY),
        "CONFIGURE failure broadcasts DENY and does not arm a window");

  setup_base();
  mock_guard_fail_code = IOCTL_A71GUARD_WINDOW;
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: A71GUARD_WINDOW refused LUN 0"),
        "Run fails when WINDOW is refused");
  check(count_gcalls(IOCTL_A71GUARD_DENY, 1) == 1 &&
        all_ufs_guard_mode(A71G_MODE_DENY) &&
        mock_disks[4].set_attrs_calls == 0,
        "WINDOW refusal broadcasts DENY before touching boot LUN attributes");

  setup_base();
  mock_disks[5].fail_set_attributes = 1;
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: could not mark a boot LUN offline and read-only"),
        "Run fails when a boot LUN cannot be set offline and read-only");
  check(mock_disks[2].guard.Mode == A71G_MODE_DENY &&
        mock_disks[4].guard.Mode == A71G_MODE_DENY &&
        count_gcalls(IOCTL_A71GUARD_DENY, 1) == 1,
        "attribute failure disarms the armed LUN0 window with broadcast DENY");
  check(mock_disks[15].set_attrs_calls == 0 &&
        mock_created_handles_open == 0,
        "attribute failure stops later LUN changes and closes handles");

  setup_base();
  mock_disks[5].ignore_set_attributes = 1;
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: system check: a bootloader LUN (1-3) is not offline + read-only for Windows"),
        "Run refuses a boot LUN that is not offline and read-only");
  check(mock_disks[2].guard.Mode == A71G_MODE_DENY &&
        count_gcalls(IOCTL_A71GUARD_DENY, 1) == 1,
        "system check failure disarms the LUN0 window");

  setup_base();
  mock_disks[5].Blocks = 2049;
  mock_disk_guard_default(5);
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: system check: a bootloader LUN (1-3) does not have its size (8, 8, 60 MiB)"),
        "Run refuses a boot LUN with the wrong capacity");
  check(mock_disks[2].guard.Mode == A71G_MODE_DENY &&
        count_gcalls(IOCTL_A71GUARD_DENY, 1) == 1,
        "boot LUN size failure disarms the LUN0 window");

  setup_base();
  mock_guard_bad_report = 1;
  ex = call_tool("a71lun0.exe", 0, &code);
  check(ex && code == 1 &&
        out_has("FAIL a71lun0: a UFS disk has no A71Guard below it"),
        "Run treats an invalid guard report as no guard");
  check(all_ufs_guard_mode(A71G_MODE_DENY) &&
        count_gcalls(IOCTL_A71GUARD_DENY, 1) == 1,
        "invalid guard report triggers broadcast DENY");
}

int
main(int argc, char **argv)
{
  int i;
  char path[512];
  unsigned len = 0;

  if (argc != 3) {
    fprintf(stderr, "usage: %s GPT_FIXTURE_DIR DISKPART_TEMPLATE\n", argv[0]);
    return 2;
  }
  for (i = 0; i < 7; i++) {
    snprintf(path, sizeof(path), "%s/%s", argv[1], base_files[i]);
    if (!load_file(path, base_blk[i], 4096, &len) || len != 4096) {
      fprintf(stderr, "FAIL cannot load %s\n", path);
      return 2;
    }
  }
  if (!load_file(argv[2], (unsigned char *)tpl_host, sizeof(tpl_host) - 1, &len) ||
      len == 0) {
    fprintf(stderr, "FAIL cannot load %s\n", argv[2]);
    return 2;
  }
  tpl_host[len] = 0;
  tpl_len = len;

  test_console_run();
  test_service();
  test_diskpart();
  test_write_gpt();
  test_run_failures();

  printf("H39: %d checks passed, %d failed\n", t_pass, t_fail);
  return t_fail == 0 ? 0 : 1;
}
