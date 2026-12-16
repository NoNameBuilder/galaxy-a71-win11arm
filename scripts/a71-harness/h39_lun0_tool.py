#!/usr/bin/env python3
"""H39: host-side test of the real windrv/a71lun0/a71lun0.c tool.

H36 checks the built ARM64 PE and its embedded strings. H35/H38 check the
guard driver side. This harness compiles the actual a71lun0 tool source for
the host against a small mock Win32/IOCTL layer (lun0_mock/) and runs real
entry-point paths:

  - console mode: the StartServiceCtrlDispatcher 1063 fallback; scan
    PhysicalDrive0..15, read bus/address/geometry/attributes, QUERY/CONFIGURE
    all UFS disks, arm the exact LUN0 WINDOW, mark LUN1-3 offline+read-only,
    re-query and print PASS; cleanup closes every handle.
  - service mode: ServiceMain registration, START_PENDING -> STOPPED status,
    success/failure service-specific exit code, handler failure and non-1063
    dispatcher errors.
  - --write-diskpart on the generated a71-install-stage.py template: rewrite
    select disk 0 to one/two-digit UFS indexes, preserve all other bytes;
    missing/short/oversize templates, missing/duplicate select lines, missing
    or duplicate UFS LUN0 disks.
  - --write-gpt: requires the exact armed LUN0 guard report, reads MBR block 0
    and the six host GPT files, refuses corrupt pins, writes exactly the six
    blocks in header-last order, flushes, reads back and verifies the pinned
    table; negative paths cover guard open/DENY/window/role, block 0 read,
    missing/short/corrupt files, write/flush/read-back failures and a stale
    read-back table.
  - Run failure paths: guard open, no drives, duplicate/wrong-size LUN0,
    GPT read/pin refusal, missing UFS guard, CONFIGURE/WINDOW refusal,
    attribute/check-system failures and invalid guard reports; every failure
    after arming broadcasts DENY and leaves all guarded disks in DENY.

--self-test applies eleven a71lun0.c mutations (dropped DENY cleanup,
READ_ONLY-only attributes, zero window first LBA, accepted bad table, fixed
diskpart index, duplicate select line allowed, skipped guard role/window,
skipped flush, skipped read-back check, wrong GPT write order) and requires
each to fail the matching check.
"""

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = lib.PROJECT
GUARD = os.path.join(ROOT, "windrv", "A71Guard")
LUN0 = os.path.join(ROOT, "windrv", "a71lun0")
CORE_DIR = os.path.join(lib.PKG, "Library", "DeviceBootManagerLib")
MOCK = os.path.join(HERE, "lun0_mock")
TMP = os.path.join(ROOT, "tmp", "harness-h39")
GPT_DUMP = os.path.join(ROOT, "tmp", "gpt4k.bin")
BACKUP_DUMP = os.path.join(ROOT, "tmp", "gpt-backup.bin")

MUTANTS = [
    ("system-check failure skips DenyAll",
     "  if (sysResult != A71L_OK) {\n"
     "    DenyAll();\n"
     "    Emit (\"FAIL a71lun0: system check: \");",
     "  if (sysResult != A71L_OK) {\n"
     "    Emit (\"FAIL a71lun0: system check: \");",
     "system check failure disarms the LUN0 window"),
    ("boot LUN attributes drop OFFLINE",
     "  sa.Attributes = DISK_ATTRIBUTE_OFFLINE | DISK_ATTRIBUTE_READ_ONLY;\n"
     "  sa.AttributesMask = DISK_ATTRIBUTE_OFFLINE | DISK_ATTRIBUTE_READ_ONLY;",
     "  sa.Attributes = DISK_ATTRIBUTE_READ_ONLY;\n"
     "  sa.AttributesMask = DISK_ATTRIBUTE_READ_ONLY;",
     "LUN1 is marked offline and read-only"),
    ("window request first LBA is zero",
     "  q->First = window ? A71G_WINDOW_FIRST : 0;",
     "  q->First = 0;",
     "console Run exits 0 with PASS"),
    ("corrupt on-disk GPT table accepted",
     "    if (tableResult != A71L_OK || plan != 2) {",
     "    if (tableResult != A71L_OK && plan == 2) {",
     "Run refuses a corrupt on-disk primary GPT header"),
    ("diskpart rewrite always writes disk 0",
     "  Emit (\"select disk \");\n"
     "  EmitDec ((unsigned long long)(unsigned)lun0);",
     "  Emit (\"select disk \");\n"
     "  EmitDec ((unsigned long long)(unsigned)0);",
     "write-diskpart rewrites select disk 0 to the UFS disk index 2"),
    ("duplicate select disk 0 line allowed",
     "  if (first < 0 || second >= 0) {",
     "  if (first < 0) {",
     "write-diskpart rejects two select disk 0 lines"),
    ("write-gpt ignores guard role",
     "          d->GuardRole == A71G_ROLE_DISK && d->GuardMode == A71G_MODE_WINDOW &&",
     "          1 && d->GuardMode == A71G_MODE_WINDOW &&",
     "write-gpt refuses a guard report with the wrong role"),
    ("write-gpt ignores exact window bounds",
     "          d->GuardFirst == A71G_WINDOW_FIRST && d->GuardLast == A71G_WINDOW_LAST)) {",
     "          1)) {",
     "write-gpt refuses a one-block-short guard window"),
    ("write-gpt ignores FlushFileBuffers failure",
     "  if (!FlushFileBuffers (gDisks[lun0].handle)) {\n"
     "    return Fail (\"could not flush the pinned GPT blocks\");\n"
     "  }",
     "  (void)FlushFileBuffers (gDisks[lun0].handle);",
     "write-gpt reports a flush failure"),
    ("write-gpt skips read-back table verification",
     "  rc = A71Lun0CheckTable (check, check + 4 * A71G_BLOCK, check + 6 * A71G_BLOCK, 1, &plan);\n"
     "  if (rc != A71L_OK || plan != 2) {",
     "  rc = A71Lun0CheckTable (check, check + 4 * A71G_BLOCK, check + 6 * A71G_BLOCK, 1, &plan);\n"
     "  if (rc == -999) {",
     "write-gpt refuses a read-back table that does not match"),
    ("write-gpt writes header first",
     "  static const unsigned order[6] = { 1, 2, 3, 4, 0, 5 };",
     "  static const unsigned order[6] = { 0, 1, 2, 3, 4, 5 };",
     "write-gpt writes exactly the six blocks in header-last order"),
]

REQUIRED = [
    "console Run exits 0 with PASS",
    "console Run opens the guard device once",
    "console Run closes every opened handle",
    "console Run prints the PASS line",
    "console Run reports the UFS LUN0 disk",
    "console Run scans up to PhysicalDrive15",
    "console Run reports the non-UFS disk without a guard",
    "Run queries present disks before and after arming",
    "Run configures all four UFS disks",
    "Run arms the window once",
    "WINDOW request carries exact LUN0 identity and window",
    "LUN0 guard ends in WINDOW mode with the exact window",
    "LUN1-3 guards stay in DENY mode",
    "LUN1 is marked offline and read-only",
    "LUN2 and LUN3 are marked offline and read-only",
    "service dispatch exits 0 after a successful Run",
    "service dispatcher invokes ServiceMain and registers the handler",
    "ServiceMain reports START_PENDING then STOPPED success",
    "failed service handler registration returns before touching disks",
    "ServiceMain reports a failed Run in SERVICE_STATUS",
    "a non-1063 dispatcher error exits 1 without touching the driver",
    "write-diskpart rewrites select disk 0 to the UFS disk index 2",
    "write-diskpart does not open the guard device",
    "write-diskpart emits a two-digit UFS disk index 15",
    "write-diskpart reports a missing template",
    "write-diskpart rejects an empty template",
    "write-diskpart rejects a full-size template",
    "write-diskpart rejects a template without select disk 0",
    "write-diskpart rejects two select disk 0 lines",
    "write-diskpart requires a line end after select disk 0",
    "write-diskpart fails when no UFS LUN0 exists",
    "write-diskpart rejects two UFS LUN0 candidates",
    "write-gpt exits 0 with PASS",
    "write-gpt prints the PASS line",
    "write-gpt reads all six pinned GPT files",
    "write-gpt only queries disks and changes no guard state",
    "write-gpt writes exactly the six blocks in header-last order",
    "write-gpt flushes the target disk once",
    "write-gpt writes only the UFS LUN0 disk",
    "write-gpt leaves all seven pinned blocks on LUN0",
    "write-gpt fails when the guard device is missing",
    "write-gpt fails when no disks exist",
    "write-gpt rejects two UFS LUN0 candidates",
    "write-gpt refuses a DENY-mode LUN0 guard",
    "write-gpt refuses a one-block-short guard window",
    "write-gpt refuses a guard report with the wrong role",
    "write-gpt fails when MBR block 0 cannot be read",
    "write-gpt reports a missing GPT block file",
    "write-gpt rejects a GPT file that is not 4096 bytes",
    "write-gpt refuses a corrupt pinned GPT block",
    "write-gpt reports a failed pinned block write",
    "write-gpt reports a flush failure",
    "write-gpt reports a read-back failure",
    "write-gpt refuses a read-back table that does not match",
    "Run fails when the guard control device cannot open",
    "Run fails when no physical drives open",
    "Run rejects two UFS LUN0 candidates",
    "Run rejects a UFS LUN0 with the wrong capacity",
    "Run fails when the seven GPT blocks cannot be read",
    "Run refuses a corrupt on-disk primary GPT header",
    "refused GPT table leaves every guard in DENY",
    "Run fails when a UFS LUN has no guard filter",
    "missing guard triggers broadcast DENY for every disk",
    "Run fails when CONFIGURE is refused",
    "CONFIGURE failure broadcasts DENY and does not arm a window",
    "Run fails when WINDOW is refused",
    "WINDOW refusal broadcasts DENY before touching boot LUN attributes",
    "Run fails when a boot LUN cannot be set offline and read-only",
    "attribute failure disarms the armed LUN0 window with broadcast DENY",
    "attribute failure stops later LUN changes and closes handles",
    "Run refuses a boot LUN that is not offline and read-only",
    "system check failure disarms the LUN0 window",
    "Run refuses a boot LUN with the wrong capacity",
    "boot LUN size failure disarms the LUN0 window",
    "Run treats an invalid guard report as no guard",
    "invalid guard report triggers broadcast DENY",
]


def build(exe, src_dir, warnings):
    args = ["cc", "-O1", "-g", "-fshort-wchar"]
    if warnings:
        args += ["-Wall", "-Wextra", "-Werror"]
    else:
        args += ["-w"]
    args += ["-I", src_dir, "-I", MOCK, "-I", LUN0, "-I", GUARD, "-I", CORE_DIR,
             "-o", exe, os.path.join(MOCK, "mock_main.c"),
             os.path.join(MOCK, "mockwin.c"),
             os.path.join(GUARD, "GuardCore.c"),
             os.path.join(CORE_DIR, "A71Lun0Core.c")]
    return subprocess.run(args, capture_output=True, text=True)


def run_exe(exe, gpt_dir, template):
    return subprocess.run([exe, gpt_dir, template], capture_output=True, text=True,
                          timeout=30)


def make_fixtures():
    gpt_dir = os.path.join(TMP, "gpt")
    stage = os.path.join(TMP, "stage")
    os.makedirs(gpt_dir)
    with open(GPT_DUMP, "rb") as f:
        mbr = f.read(4096)
    if len(mbr) != 4096:
        raise RuntimeError("GPT dump has no 4 KiB MBR block")
    with open(os.path.join(gpt_dir, "lba0-mbr.bin"), "wb") as f:
        f.write(mbr)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "repartition-a71.py"),
                        "--gpt", GPT_DUMP, "--backup", BACKUP_DUMP,
                        "--out", gpt_dir], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("repartition-a71.py failed: " + (r.stderr or r.stdout)[-300:])
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "a71-install-stage.py"),
                        "--out", stage], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("a71-install-stage.py failed: " + (r.stderr or r.stdout)[-300:])
    return gpt_dir, os.path.join(stage, "diskpart.txt")


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    cs = lib.Checks()
    if not os.path.isfile(GPT_DUMP) or not os.path.isfile(BACKUP_DUMP):
        cs.check(False, "GPT dumps exist for the fixture", "missing tmp/gpt*.bin")
        cs.report()
        return 1
    try:
        gpt_dir, template = make_fixtures()
    except Exception as e:
        cs.check(False, "host fixtures generate", str(e))
        cs.report()
        return 1

    exe = os.path.join(TMP, "lun0_mock")
    r = build(exe, LUN0, True)
    cs.check(r.returncode == 0, "a71lun0.c compiles cleanly against the mock Windows API",
             (r.stderr or r.stdout)[-400:])
    if r.returncode != 0:
        cs.report()
        shutil.rmtree(TMP, ignore_errors=True)
        return 1

    out = run_exe(exe, gpt_dir, template)
    lines = out.stdout.splitlines()
    ok_lines = [l for l in lines if l.startswith("ok ")]
    fail_lines = [l for l in lines if l.startswith("FAIL ")]
    summary = [l for l in lines if l.startswith("H39: ")]
    cs.check(out.returncode == 0 and not fail_lines,
             "host a71lun0 suite passes every real-tool check",
             "; ".join(fail_lines[:4]) + (" rc=%d" % out.returncode))
    cs.check(bool(summary) and "0 failed" in summary[-1] and len(ok_lines) >= 112,
             "a71lun0 suite executes >=112 checks with zero failures",
             summary[-1] if summary else (out.stdout + out.stderr)[-200:])
    have = set(l[3:] for l in ok_lines)
    missing = [n for n in REQUIRED if n not in have]
    cs.check(not missing, "all critical a71lun0 tool checks executed and passed",
             "missing: " + ", ".join(missing[:3]))

    src = open(os.path.join(LUN0, "a71lun0.c"), encoding="utf-8").read()
    if "--self-test" in sys.argv:
        for idx, (name, old, new, expected_fail) in enumerate(MUTANTS, 1):
            if src.count(old) != 1:
                cs.check(False, "M%d %s mutation site unique" % (idx, name),
                         "occurrences=%d" % src.count(old))
                continue
            mutdir = os.path.join(TMP, "mut%02d" % idx)
            os.makedirs(mutdir)
            with open(os.path.join(mutdir, "a71lun0.c"), "w", encoding="utf-8") as f:
                f.write(src.replace(old, new, 1))
            mut_exe = os.path.join(mutdir, "lun0_mock")
            rb = build(mut_exe, mutdir, False)
            if rb.returncode != 0:
                cs.check(False, "M%d %s compiles" % (idx, name),
                         (rb.stderr or rb.stdout)[-200:])
                continue
            ro = run_exe(mut_exe, gpt_dir, template)
            mut_out = ro.stdout + ro.stderr
            caught = (ro.returncode != 0 and
                      ("FAIL " + expected_fail) in mut_out)
            detail = ""
            if not caught:
                detail = "rc=%d, expected FAIL %r" % (ro.returncode, expected_fail)
            cs.check(caught, "M%d %s is caught" % (idx, name), detail)

    ok_all = cs.report()
    if ok_all:
        print("PASS H39: real a71lun0.c passes %d host checks and %d mutants" %
              (len(ok_lines), len(MUTANTS)))
    else:
        print("summary: PASS %d, FAIL %d" %
              (len(cs.rows) - len(cs.failed), len(cs.failed)))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
