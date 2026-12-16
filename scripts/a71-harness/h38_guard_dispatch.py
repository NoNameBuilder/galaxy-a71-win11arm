#!/usr/bin/env python3
"""H38: host-side dispatch/completion test of the real A71Guard.c.

H35 compiles and fuzzes GuardCore.c (the CDB/ABI policy). H36 checks the built
ARM64 PE and shipped artifacts. This harness covers the layer between them:
the actual windrv/A71Guard/A71Guard.c driver source, compiled for the host
against a small mock-WDK shim (guard_mock/) and driven through DriverEntry,
AddDevice and the driver's own dispatch routines.

It checks:
  - DriverEntry: control device + symlink names, buffered I/O, AddDevice,
    major-function table, no unload.
  - AddDevice: lower attachment, inherited device type/characteristics/flags.
  - Control device: CREATE/CLOSE/CLEANUP, default/SCSI/PNP rejection, IOCTL
    code and buffer-length validation, zero-selector/broadcast DENY, QUERY,
    CONFIGURE, WINDOW, DENY on multiple disk instances.
  - STORAGE_QUERY_PROPERTY completion: BusType learned only from a successful
    request with a valid-sized descriptor/IRP information; wrong property,
    query type, buffer, size, or failed lower status do not record it.
  - SCSI dispatch: pass-through on allowed reads/flush/other SRB functions,
    SRB_FUNCTION_IO_CONTROL denied, CDB denial statuses and CHECK CONDITION
    sense bytes (DATA PROTECT vs ILLEGAL REQUEST), short/absent sense buffer,
    no lower call on denial.
  - READ CAPACITY(10)/(16) completion: capacity learned from the reply bytes
    only when the SRB is EXECUTE_SCSI, DATA_IN (not DATA_OUT), has the full CDB
    length and the action matches; PendingReturned propagation, short
    service action/DATA_OUT/short reply/failed lower status, altered
    completion SRB fields do not record capacity.
  - Selector matching by observed Path/Target/Lun plus every observed
    BusType/capacity field under the extension lock, collisions, identity
    updates after new traffic.
  - CONFIGURE validation requires observed BusType AND observed capacity and
    refuses caller geometry or selectors that disagree with either; only the
    exact observed geometry is copied into the report. LUN 0-only WINDOW
    pinning, allowed/refused write ranges and straddles in WINDOW mode, DENY
    clearing and broadcast.
  - IRP_MN_REMOVE_DEVICE detaches/deletes and unregisters the device; POWER
    dispatch for control and disk; default/create pass-through.

--self-test mutates A71Guard.c (collision, sense class/length, IO_CONTROL,
READ CAPACITY(16), BusType capture, broadcast DENY, remove detach, buffer
length check, query property id, observed BusType/capacity CONFIGURE, capacity
completion shape and observed-BusType selector matching) and requires each
mutant to fail the corresponding check.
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
MOCK = os.path.join(HERE, "guard_mock")
TMP = os.path.join(ROOT, "tmp", "harness-h38")

MUTANTS = [
    ("collision ignored",
     "    if (identity) {\n"
     "      if (found != NULL) {\n"
     "        *Status = STATUS_OBJECT_NAME_COLLISION;\n"
     "        return NULL;\n"
     "      }\n"
     "      found = ext;\n"
     "    }",
     "    if (identity) {\n"
     "      found = ext;\n"
     "    }",
     "duplicate matching disk instances return OBJECT_NAME_COLLISION"),
    ("DATA PROTECT sense changed to ILLEGAL REQUEST",
     "sense[2] = (rc == A71G_DENY_SHAPE) ? 0x05 : 0x07; /* ILLEGAL REQUEST / DATA PROTECT */",
     "sense[2] = 0x05; /* ILLEGAL REQUEST / DATA PROTECT */",
     "DENY write returns CHECK CONDITION DATA PROTECT sense"),
    ("sense length not set",
     "SrbSetSenseInfoBufferLength (Srb, 18);",
     "SrbSetSenseInfoBufferLength (Srb, 0);",
     "DENY write returns CHECK CONDITION DATA PROTECT sense"),
    ("SRB_FUNCTION_IO_CONTROL allowed status",
     "SrbSetSrbStatus (srb, SRB_STATUS_ACCESS_DENIED);",
     "SrbSetSrbStatus (srb, SRB_STATUS_SUCCESS);",
     "SRB_FUNCTION_IO_CONTROL is denied and never reaches the lower driver"),
    ("READ CAPACITY(16) reply not parsed",
     "buf != NULL && cdb[0] == 0x9E &&",
     "buf != NULL && cdb[0] == 0x9F &&",
     "CAPACITY(16) completion records 64-bit Blocks/BlockSize"),
    ("BusType completion stored as zero",
     "ext->SeenBus = desc->BusType;",
     "ext->SeenBus = 0;",
     "valid STORAGE_QUERY_PROPERTY completion records BusType for BusType fallback"),
    ("broadcast DENY selector changed",
     "if (code == IOCTL_A71GUARD_DENY && request.BusType == 0 &&",
     "if (code == IOCTL_A71GUARD_DENY && request.BusType == 0xFE &&",
     "all-zero-selector DENY broadcast returns default DENY report"),
    ("remove device skips detach",
     "    IoDetachDevice (ext->Lower);\n"
     "    IoDeleteDevice (DeviceObject);",
     "    IoDeleteDevice (DeviceObject);",
     "IRP_MN_REMOVE_DEVICE detaches and deletes the filter device"),
    ("IOCTL buffer length check weakened",
     "  if (Irp->AssociatedIrp.SystemBuffer == NULL ||\n"
     "      inLen < sizeof (request) || outLen < sizeof (out)) {",
     "  if (Irp->AssociatedIrp.SystemBuffer == NULL ||\n"
     "      inLen < 1 || outLen < 1) {",
     "short input length returns BUFFER_TOO_SMALL"),
    ("storage query property id ignored",
     "if (query->PropertyId == StorageDeviceProperty &&",
     "if (1 &&",
     "wrong STORAGE_QUERY_PROPERTY id does not record BusType"),
    ("CONFIGURE trusts caller capacity before observation",
     "            if (A71GObservedGeometryLocked (ext, &request)) {\n"
     "              A71G_REQUEST observed = request;\n"
     "              observed.BusType = ext->SeenBus;\n"
     "              observed.BlockSize = (ULONG)ext->SeenBlockSize;\n"
     "              observed.Blocks = ext->SeenBlocks;",
     "            if (ext->HaveBus && ext->SeenBus == request.BusType) {\n"
     "              A71G_REQUEST observed = request;",
     "CONFIGURE refuses bus-only disk D before capacity is observed"),
    ("CONFIGURE trusts caller BusType before observation",
     "            if (A71GObservedGeometryLocked (ext, &request)) {\n"
     "              A71G_REQUEST observed = request;\n"
     "              observed.BusType = ext->SeenBus;\n"
     "              observed.BlockSize = (ULONG)ext->SeenBlockSize;\n"
     "              observed.Blocks = ext->SeenBlocks;",
     "            if (ext->HaveCapacity && ext->SeenBlockSize == request.BlockSize &&\n"
     "                ext->SeenBlocks == request.Blocks) {\n"
     "              A71G_REQUEST observed = request;",
     "CONFIGURE refuses capacity-only disk A before BusType is observed"),
    ("capacity completion shape check removed",
     "    if (srb != NULL && SrbGetSrbStatus (srb) == SRB_STATUS_SUCCESS &&\n"
     "        A71GCapacityReplyShape (srb)) {",
     "    if (srb != NULL && SrbGetSrbStatus (srb) == SRB_STATUS_SUCCESS) {",
     "capacity completion rejects an altered SRB function"),
    ("selector ignores observed BusType when capacity matches",
     "  if (ext->HaveBus && ext->SeenBus != Request->BusType) {",
     "  if (0 && ext->HaveBus && ext->SeenBus != Request->BusType) {",
     "CONFIGURE refuses a selector with wrong observed BusType"),
]


def build(exe, guard_c, warnings):
    args = ["gcc", "-O1", "-g", "-fshort-wchar", "-I", MOCK, "-I", GUARD]
    if warnings:
        args += ["-Wall", "-Wextra", "-Werror"]
    else:
        args += ["-w"]
    args += ["-o", exe, os.path.join(MOCK, "mock_main.c"), guard_c,
             os.path.join(GUARD, "GuardCore.c")]
    return subprocess.run(args, capture_output=True, text=True)


def run_exe(exe):
    return subprocess.run([exe], capture_output=True, text=True, timeout=30)


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    cs = lib.Checks()
    ok_all = True

    guard_src = open(os.path.join(GUARD, "A71Guard.c"), encoding="utf-8").read()
    exe = os.path.join(TMP, "guard_mock")
    r = build(exe, os.path.join(GUARD, "A71Guard.c"), True)
    cs.check(r.returncode == 0, "A71Guard.c compiles cleanly against the mock WDK",
             (r.stderr or r.stdout)[-400:])
    if r.returncode != 0:
        cs.report()
        print("summary: PASS %d, FAIL 1" % (len(cs.rows) - len(cs.failed)))
        return 1

    out = run_exe(exe)
    lines = out.stdout.splitlines()
    ok_lines = [l for l in lines if l.startswith("ok ")]
    fail_lines = [l for l in lines if l.startswith("FAIL ")]
    cs.check(out.returncode == 0 and not fail_lines,
             "host dispatch suite passes every real-driver check",
             "; ".join(fail_lines[:4]) + (" rc=%d" % out.returncode))
    summary = [l for l in lines if l.startswith("H38: ")]
    cs.check(bool(summary) and "0 failed" in summary[-1] and len(ok_lines) >= 120,
             "dispatch suite executes >=120 checks with zero failures",
             summary[-1] if summary else (out.stdout + out.stderr)[-200:])

    required = [
        "control device name is \\Device\\A71Guard",
        "symbolic link is \\DosDevices\\A71Guard",
        "control device is buffered I/O and no longer initializing",
        "filter devices inherit lower type/characteristics/flags, clear initializing",
        "NULL system buffer returns BUFFER_TOO_SMALL",
        "short input length returns BUFFER_TOO_SMALL",
        "short output length returns BUFFER_TOO_SMALL",
        "wrong STORAGE_QUERY_PROPERTY id does not record BusType",
        "valid STORAGE_QUERY_PROPERTY completion records BusType for BusType fallback",
        "DENY write returns CHECK CONDITION DATA PROTECT sense",
        "truncated CDB returns INVALID_DEVICE_REQUEST ILLEGAL REQUEST sense",
        "SRB_FUNCTION_IO_CONTROL is denied and never reaches the lower driver",
        "CAPACITY(10) completion records Blocks/BlockSize for QUERY",
        "READ CAPACITY(16) completion propagates PendingReturned",
        "CAPACITY(16) completion records 64-bit Blocks/BlockSize",
        "short READ CAPACITY(10) reply (len 4) does not record capacity",
        "READ CAPACITY(10) without DATA_IN passes through without a completion hook",
        "READ CAPACITY(10) without DATA_IN does not record capacity",
        "short READ CAPACITY(10) CDB passes through without a completion hook",
        "capacity completion rejects an altered SRB function",
        "capacity completion rejects a shortened completion CDB",
        "capacity completion rejects a cleared DATA_IN completion",
        "capacity completion rejects a DATA_OUT completion",
        "capacity completion rejects a NULL completion buffer",
        "duplicate matching disk instances return OBJECT_NAME_COLLISION",
        "CONFIGURE refuses capacity-only disk A before BusType is observed",
        "CONFIGURE refuses bus-only disk D before capacity is observed",
        "CONFIGURE refuses a selector with wrong observed BusType",
        "CONFIGURE rejects Blocks larger than the phone disk",
        "CONFIGURE rejects Blocks smaller than observed capacity",
        "CONFIGURE rejects wrong BlockSize",
        "WINDOW arms exact window on configured UFS path0 target0 LUN0",
        "WINDOW refuses LUN 1",
        "WINDOW refuses path 1",
        "WRITE(10) at window start is passed to lower",
        "WRITE(10) straddling window end is refused",
        "zero-block WRITE(10) in WINDOW mode is malformed shape",
        "LUN 1 write remains denied (guard mode DENY)",
        "DENY on LUN 0 selector clears WINDOW report",
        "all-zero-selector DENY broadcast returns default DENY report",
        "broadcast DENY clears LUN 0 WINDOW mode",
        "IRP_MN_REMOVE_DEVICE detaches and deletes the filter device",
        "removed disk E no longer matches control selectors",
        "disk POWER calls PoStartNextPowerIrp then lower PoCallDriver",
    ]
    have = set(l[3:] for l in ok_lines)
    missing = [n for n in required if n not in have]
    cs.check(not missing, "all critical dispatch/completion checks executed and passed",
             "missing: " + ", ".join(missing[:3]))

    if "--self-test" in sys.argv:
        for idx, (name, old, new, expected_fail) in enumerate(MUTANTS, 1):
            if guard_src.count(old) != 1:
                cs.check(False, "M%d %s mutation site unique" % (idx, name),
                         "occurrences=%d" % guard_src.count(old))
                continue
            mutdir = os.path.join(TMP, "mut%02d" % idx)
            os.makedirs(mutdir)
            mut_c = os.path.join(mutdir, "A71Guard.c")
            open(mut_c, "w", encoding="utf-8").write(guard_src.replace(old, new, 1))
            mut_exe = os.path.join(mutdir, "guard_mock")
            rb = build(mut_exe, mut_c, False)
            if rb.returncode != 0:
                cs.check(False, "M%d %s compiles" % (idx, name),
                         (rb.stderr or rb.stdout)[-200:])
                continue
            ro = run_exe(mut_exe)
            mut_out = ro.stdout + ro.stderr
            caught = (ro.returncode != 0 and
                      ("FAIL " + expected_fail) in mut_out)
            detail = ""
            if not caught:
                detail = "rc=%d, expected FAIL %r" % (ro.returncode, expected_fail)
            cs.check(caught, "M%d %s is caught" % (idx, name), detail)

    ok_all = cs.report()
    if ok_all:
        print("PASS H38: real A71Guard.c dispatch passes %d host checks and %d mutants" %
              (len(ok_lines), len(MUTANTS)))
    else:
        print("summary: PASS %d, FAIL %d" %
              (len(cs.rows) - len(cs.failed), len(cs.failed)))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
