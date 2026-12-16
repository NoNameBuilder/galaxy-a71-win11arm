#!/usr/bin/env python3
"""H40: host-side WDF integration test of the real A71Touch.c driver.

H19 and H21 test Transport.c and Report.c in isolation; H22 checks the built
A71Touch.sys image and H23 checks the TCH0 ACPI windows. This harness compiles
the actual windrv/A71Touch/A71Touch.c with Transport.c and Report.c against a
mock WDF/WDK layer (touch_mock/) and runs the driver's real entry points:

  - DriverEntry -> WdfDriverCreate stores EvtDriverDeviceAdd; no add callback
    is invoked during WdfDriverCreate.
  - EvtDriverDeviceAdd marks the FDO filter, installs all four PnP power
    callbacks, allocates the DEVICE_CONTEXT, creates a parallel default IOCTL
    queue, a manual non-power-managed pending read queue and a stopped timer.
    WdfDriverCreate/DeviceCreate/queue/timer failure paths each abort cleanly.
  - PrepareHardware maps only CmResourceTypeMemory windows (up to four) with
    MmMapIoSpace and fails on no memory or map failure; ReleaseHardware unmaps
    every mapped window including partial mappings.
  - D0Entry switches AVDD with IN_OUT=2 then CFG=0x203 when off, accepts an
    already-on AVDD without writing, rejects CFG=0 and non-plain-function pins,
    delays exactly 70 ms before the first bus write, drains to a boot status
    event (or falls back to SENSE_ON after four polls), fails on controller
    NACKs and starts the 8 ms poll timer only on success.
  - D0Exit stops the timer with wait=TRUE and releases only an AVDD it owns.
  - The real timer callback drains up to eight events, stops on Left=0,
    parses coordinates/status/reset events, applies Report.c state, suppresses
    unchanged reports unless forced, completes one pending HID read per poll,
    handles short output buffers, queue-retrieval and forwarding failures,
    clears the controller stack on reset, restarts once after a read NACK and
    keeps a powered-off driver idle until D0Entry is called again.
  - Every HID internal IOCTL: device/report descriptors, attributes, short
    output buffers, unsupported feature/string/idle IOCTLs, accounted
    write/feature/output IOCTLs and unknown codes.

--self-test mutates A71Touch.c (filter flag, timer start, AVDD checks and
ownership, D0Entry failure/event-return bug, publish force, poll limit/reset/
restart/Left, pending queue mode/power, vendor ID, powered flag) and requires
each mutant to fail the matching check.
"""

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = lib.PROJECT
DRV = os.path.join(ROOT, "windrv", "A71Touch")
MOCK = os.path.join(HERE, "touch_mock")
TMP = os.path.join(ROOT, "tmp", "harness-h40")

MUTANTS = [
    ("device add stops marking the FDO as a filter",
     "  WdfFdoInitSetFilter (DeviceInit);\n",
     "",
     "device add registers an FDO filter"),
    ("D0Entry never starts the poll timer",
     "  WdfTimerStart (Context->Timer, WDF_REL_TIMEOUT_IN_MS (A71T_POLL_MS));\n",
     "",
     "D0Entry starts the 8 ms poll timer"),
    ("AVDD accepts a non-plain-function pin",
     "  if (((Cfg >> 2) & 0xFu) != 0) {\n"
     "    return FALSE;                               /* not a plain 2 mA GPIO */\n"
     "  }",
     "  if (0) {\n"
     "    return FALSE;                               /* not a plain 2 mA GPIO */\n"
     "  }",
     "D0Entry rejects a non-plain-function AVDD pin"),
    ("already-on AVDD is rewritten",
     "  if ((Io & 1u) != 0 && (Cfg & (1u << 9)) != 0) {\n"
     "    Context->PowerOwned = FALSE;\n"
     "    return TRUE;                                /* already on */\n"
     "  }",
     "  if (0) {\n"
     "    Context->PowerOwned = FALSE;\n"
     "    return TRUE;                                /* already on */\n"
     "  }",
     "already-on AVDD is not written by D0Entry"),
    ("owned AVDD switch is never recorded",
     "  Context->PowerOwned = TRUE;\n",
     "",
     "D0Exit stops the timer and releases an owned AVDD switch"),
    ("D0Exit releases an externally powered AVDD",
     "  if (Context->PowerOwned) {\n"
     "    A71tWrite (Context, A71T_GPIO56, A71T_BB_RELEASE);",
     "  if (1) {\n"
     "    A71tWrite (Context, A71T_GPIO56, A71T_BB_RELEASE);",
     "D0Exit leaves an externally powered AVDD on"),
    ("D0Entry ignores a failed start",
     "  if (!A71tStart (Context)) {\n"
     "    return STATUS_DEVICE_NOT_READY;\n"
     "  }",
     "  if (!A71tStart (Context)) {\n"
     "    return STATUS_SUCCESS;\n"
     "  }",
     "D0Entry fails when the touch controller never acknowledges"),
    ("boot status requires the parser's coordinate return value",
     "      (VOID) A71tParseEvent (Event, &Frame);\n"
     "      if (Frame.Boot) {",
     "      if (A71tParseEvent (Event, &Frame) && Frame.Boot) {",
     "D0Entry settles AVDD for 70 ms and drains to the boot status event"),
    ("publish always forces the report",
     "  A71tPublish (Context, Activity ? FALSE : TRUE);",
     "  A71tPublish (Context, TRUE);",
     "unchanged report does not complete a pending read request"),
    ("poll drains four events instead of eight",
     "#define A71T_EVENTS_PER_POLL   8",
     "#define A71T_EVENTS_PER_POLL   4",
     "poll drains at most eight queued events per tick"),
    ("reset status stops clearing the stack",
     "    } else if (Frame.Reset) {\n"
     "      Context->LastValid = FALSE;\n"
     "      (VOID) A71tClearStack (&Context->Hw, &Context->Bus);\n"
     "    }",
     "    } else if (0) {\n"
     "      Context->LastValid = FALSE;\n"
     "      (VOID) A71tClearStack (&Context->Hw, &Context->Bus);\n"
     "    }",
     "reset status clears the controller stack and republishes"),
    ("read failure does not restart the controller",
     "      if (A71tStart (Context)) {\n"
     "        Context->LastValid = FALSE;\n"
     "      }",
     "      if (0) {\n"
     "        Context->LastValid = FALSE;\n"
     "      }",
     "read failure restarts the controller and invalidates the report cache"),
    ("Left zero does not stop the event loop",
     "    if (Frame.Left == 0) {\n"
     "      break;\n"
     "    }",
     "    if (0) {\n"
     "      break;\n"
     "    }",
     "event left count zero stops draining for that poll"),
    ("pending queue uses sequential dispatch",
     "  WDF_IO_QUEUE_CONFIG_INIT (&QueueConfig, WdfIoQueueDispatchManual);",
     "  WDF_IO_QUEUE_CONFIG_INIT (&QueueConfig, WdfIoQueueDispatchSequential);",
     "pending read queue is manual"),
    ("pending queue becomes power managed",
     "  QueueConfig.PowerManaged = WdfFalse;",
     "  QueueConfig.PowerManaged = WdfTrue;",
     "pending read queue is not power managed"),
    ("device attributes advertise a different vendor",
     "    Attributes.VendorID = A71T_VID;",
     "    Attributes.VendorID = 0x1234;",
     "GET_DEVICE_ATTRIBUTES returns size 32, VID 04E8, PID A715, version 0100"),
    ("powered-off poll still touches the controller",
     "  if (!Context->Powered) {\n"
     "    return;\n"
     "  }",
     "  if (0) {\n"
     "    return;\n"
     "  }",
     "a powered-off poll returns without touching the controller"),
]

REQUIRED = [
    'DriverEntry succeeds and creates the WDF driver once',
    'WdfDriverCreate does not call EvtDriverDeviceAdd itself',
    'EvtDriverDeviceAdd creates the device',
    'device add registers an FDO filter',
    'Prepare/Release/D0Entry/D0Exit callbacks are installed',
    'device context is allocated for DEVICE_CONTEXT',
    'device add creates the default and pending queues',
    'default IOCTL queue dispatches in parallel',
    'pending read queue is manual',
    'pending read queue is not power managed',
    'poll timer is created stopped',
    'DriverEntry returns WdfDriverCreate failure and creates no device',
    'WdfDeviceCreate failure aborts device add before queues/timer',
    'default queue failure aborts device add',
    'pending queue failure aborts before timer creation',
    'timer creation failure is returned from device add',
    'PrepareHardware maps both memory windows and skips interrupt resources',
    'first window maps the gpio6/7/9 page at 0x03906000 + 0x4000',
    'second window maps the gpio56 page at 0x03538000 + 0x1000',
    'ReleaseHardware unmaps both mapped windows',
    'second ReleaseHardware has nothing left to unmap',
    'PrepareHardware rejects a resource list with no memory window',
    'PrepareHardware rejects an empty resource list',
    'MmMapIoSpace failure on the second window fails PrepareHardware',
    'ReleaseHardware cleans up a partially mapped resource list',
    'PrepareHardware stops mapping after four windows',
    'ReleaseHardware unmaps all four capped windows',
    'D0Entry succeeds when AVDD can be switched and the controller boots',
    'D0Entry switches AVDD on with IN_OUT=2 then CFG=0x203',
    'D0Entry settles AVDD for 70 ms and drains to the boot status event',
    'D0Entry starts the 8 ms poll timer',
    'AVDD IN_OUT stores the output-high bit while the live input reads high',
    'D0Entry accepts an AVDD already switched on before Windows',
    'already-on AVDD is not written by D0Entry',
    'D0Entry falls back to SENSE_ON when no event waits',
    'D0Exit leaves an externally powered AVDD on',
    'D0Entry rejects an unreadable AVDD pin (CFG zero) without writing',
    'D0Entry rejects a non-plain-function AVDD pin',
    'D0Entry fails when the touch controller never acknowledges',
    'D0Entry fails when the gpio56 memory window is not mapped',
    'running setup leaves the poll timer armed',
    'D0Exit stops the timer and releases an owned AVDD switch',
    'a stopped timer does not invoke the poll callback',
    'running setup completes the boot drain',
    'poll with no pending read and no event does nothing',
    'IOCTL_HID_READ_REPORT forwards the request to the manual pending queue',
    'poll completes a pending read report with 32 bytes',
    'idle read report is 0x54 0x00 plus five zeroed slots',
    'a second pending read is answered with the same idle report',
    'one coordinate event is read with READ_ONE and consumed',
    'coordinate press publishes the exact 32-byte finger report',
    'coordinate event with no pending request updates state silently',
    'queued read receives the latest state on a no-event force poll',
    'poll applies two queued finger events in order',
    'release clears tip/in-range but retains the last point and confidence',
    'unchanged report does not complete a pending read request',
    'force poll answers the request left pending by an unchanged report',
    'reset status clears the controller stack and republishes',
    'poll drains at most eight queued events per tick',
    'next poll drains the remaining events',
    'event left count zero stops draining for that poll',
    'short-buffer read request is queued before polling',
    'short-buffer pending read completes with BUFFER_TOO_SMALL',
    'retrieve-next failure leaves the pending read queued',
    'pending read completes once queue retrieval succeeds',
    'one poll completes only one queued read request',
    'next poll answers the second queued read request',
    'pending-queue forwarding failure completes the read with an error',
    'read failure restarts the controller and invalidates the report cache',
    'controller remains usable after a one-shot read restart',
    'poll stops without completing a read when the controller is down',
    'a powered-off poll returns without touching the controller',
    'setup running for IOCTL checks',
    'GET_DEVICE_DESCRIPTOR returns the 9-byte HID descriptor',
    'HID descriptor advertises report descriptor length 306',
    'GET_REPORT_DESCRIPTOR returns all 306 descriptor bytes',
    'report descriptor starts with digitizer/touch screen/id 0x54 and ends collection',
    'report descriptor carries X max 1079 and Y max 2399',
    'GET_DEVICE_ATTRIBUTES returns size 32, VID 04E8, PID A715, version 0100',
    'short GET_DEVICE_DESCRIPTOR buffer fails with BUFFER_TOO_SMALL',
    'short GET_REPORT_DESCRIPTOR buffer fails with BUFFER_TOO_SMALL',
    'short GET_DEVICE_ATTRIBUTES buffer fails with BUFFER_TOO_SMALL',
    'IOCTL GET_FEATURE completes STATUS_NOT_SUPPORTED',
    'IOCTL GET_INPUT_REPORT completes STATUS_NOT_SUPPORTED',
    'IOCTL GET_STRING completes STATUS_NOT_SUPPORTED',
    'IOCTL GET_INDEXED_STRING completes STATUS_NOT_SUPPORTED',
    'IOCTL ACTIVATE completes STATUS_NOT_SUPPORTED',
    'IOCTL DEACTIVATE completes STATUS_NOT_SUPPORTED',
    'IOCTL PHYSICAL_DESC completes STATUS_NOT_SUPPORTED',
    'IOCTL SEND_IDLE completes STATUS_NOT_SUPPORTED',
    'IOCTL WRITE_REPORT completes SUCCESS with zero bytes',
    'IOCTL SET_FEATURE completes SUCCESS with zero bytes',
    'IOCTL SET_OUTPUT completes SUCCESS with zero bytes',
    'unknown internal IOCTL completes STATUS_INVALID_DEVICE_REQUEST'
]


def build(exe, touch_c, warnings):
    args = ["cc", "-O1", "-g", "-fshort-wchar", "-I", MOCK, "-I", DRV]
    if warnings:
        args += ["-Wall", "-Wextra", "-Werror"]
    else:
        args += ["-w"]
    args += ["-o", exe,
             os.path.join(MOCK, "mock_main.c"), touch_c,
             os.path.join(DRV, "Transport.c"),
             os.path.join(DRV, "Report.c")]
    return subprocess.run(args, capture_output=True, text=True)


def run_exe(exe):
    return subprocess.run([exe], capture_output=True, text=True, timeout=30)


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    cs = lib.Checks()

    src_path = os.path.join(DRV, "A71Touch.c")
    src = open(src_path, encoding="utf-8").read()
    exe = os.path.join(TMP, "touch_mock")
    r = build(exe, src_path, True)
    cs.check(r.returncode == 0, "A71Touch.c compiles cleanly against the mock WDF",
             (r.stderr or r.stdout)[-400:])
    if r.returncode != 0:
        cs.report()
        shutil.rmtree(TMP, ignore_errors=True)
        return 1

    out = run_exe(exe)
    lines = out.stdout.splitlines()
    ok_lines = [l for l in lines if l.startswith("ok ")]
    fail_lines = [l for l in lines if l.startswith("FAIL ")]
    summary = [l for l in lines if l.startswith("H40: ")]
    cs.check(out.returncode == 0 and not fail_lines,
             "host touch driver suite passes every check",
             "; ".join(fail_lines[:4]) + (" rc=%d" % out.returncode))
    cs.check(bool(summary) and "0 failed" in summary[-1] and len(ok_lines) >= 94,
             "touch driver suite executes >=94 checks with zero failures",
             summary[-1] if summary else (out.stdout + out.stderr)[-200:])
    have = set(l[3:] for l in ok_lines)
    missing = [n for n in REQUIRED if n not in have]
    cs.check(not missing, "all critical touch driver checks executed and passed",
             "missing: " + ", ".join(missing[:3]))

    if "--self-test" in sys.argv:
        for idx, (name, old, new, expected_fail) in enumerate(MUTANTS, 1):
            if src.count(old) != 1:
                cs.check(False, "M%d %s mutation site unique" % (idx, name),
                         "occurrences=%d" % src.count(old))
                continue
            mutdir = os.path.join(TMP, "mut%02d" % idx)
            os.makedirs(mutdir)
            mut_src = os.path.join(mutdir, "A71Touch.c")
            with open(mut_src, "w", encoding="utf-8") as f:
                f.write(src.replace(old, new, 1))
            mut_exe = os.path.join(mutdir, "touch_mock")
            rb = build(mut_exe, mut_src, False)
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
        print("PASS H40: real A71Touch.c passes %d host checks and %d mutants" %
              (len(ok_lines), len(MUTANTS)))
    else:
        print("summary: PASS %d, FAIL %d" %
              (len(cs.rows) - len(cs.failed), len(cs.failed)))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if ok_all else 1


if __name__ == "__main__":
    sys.exit(main())
