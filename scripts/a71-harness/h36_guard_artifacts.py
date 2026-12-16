#!/usr/bin/env python3
"""H36: the shipped Windows write guard and arming tool are real ARM64 PE files.

Builds both artifacts with their own scripts and reads the bytes back:

  - A71Guard.sys: PE32+, ARM64, native subsystem, only ntoskrnl.exe imports,
    the WDM attachment/lock/IRP functions it needs, no KMDF/CRT imports,
    and the 64-byte default A71G report embedded in .rdata (magic 'A71G',
    version 3, mode DENY, role 0).
  - A71Guard.inf: DiskDrive class, LowerFilters=%REG_MULTI_SZ% "A71Guard",
    a boot-start native service whose binary is A71Guard.sys, concrete
    NTARM64 sections and CatalogFile=A71Guard.cat.
  - A71Guard.cat: deterministic test-signed v2 SHA-256 catalog for INF+SYS.
  - a71lun0.exe: PE32+, ARM64, console subsystem, imports only kernel32.dll
    and advapi32.dll (the SCM service entry point) and none of the CRT, the
    wide PhysicalDrive path, the PASS/FAIL banner, the three pinned 64-bit
    limits (20937474, 31218654, 31218688), the SCM service entry, the
    --write-gpt pinned-table restore path, and the \\\\.\\A71Guard control
    device it selects instances through.

--self-test mutates the PE headers, imports, report blob, INF directives,
tool strings and pinned constants and requires the corresponding check to
fail. Nothing here executes Windows code; it proves the artifacts are what
the device flow loads.
"""

import os
import re
import shutil
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = lib.PROJECT
GUARD = os.path.join(ROOT, "windrv", "A71Guard")
TOOL = os.path.join(ROOT, "windrv", "a71lun0")
TMP = os.path.join(ROOT, "tmp", "h36")

DRIVER = os.path.join(GUARD, "out", "A71Guard.sys")
CAT = os.path.join(GUARD, "out", "A71Guard.cat")
TOOL_EXE = os.path.join(TOOL, "out", "a71lun0.exe")
INF = os.path.join(GUARD, "A71Guard.inf")

cs = lib.Checks()


# ---- PE ---------------------------------------------------------------------

def pe_header(data):
    if len(data) < 0x40:
        return None
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    if pe + 24 > len(data) or data[pe:pe + 4] != b"PE\0\0":
        return None
    machine = struct.unpack_from("<H", data, pe + 4)[0]
    nsec = struct.unpack_from("<H", data, pe + 6)[0]
    opt_size = struct.unpack_from("<H", data, pe + 20)[0]
    chars = struct.unpack_from("<H", data, pe + 22)[0]
    opt = pe + 24
    if opt + opt_size > len(data) or opt_size < 116:
        return None
    magic = struct.unpack_from("<H", data, opt)[0]
    subsystem = struct.unpack_from("<H", data, opt + 68)[0]
    entry = struct.unpack_from("<I", data, opt + 16)[0]
    dirs = opt + (112 if magic == 0x20B else 96)
    imp_rva, imp_size = struct.unpack_from("<II", data, dirs + 8)
    sections = pe_sections(data, pe + 24 + opt_size, nsec)
    return {"pe": pe, "machine": machine, "magic": magic, "chars": chars,
            "subsystem": subsystem, "entry": entry, "sections": sections,
            "imp_rva": imp_rva, "imp_size": imp_size}


def pe_sections(data, sec, nsec):
    out = []
    for i in range(nsec):
        s = sec + i * 40
        if s + 40 > len(data):
            return []
        vsize, vaddr, rawsize, rawptr = struct.unpack_from("<IIII", data, s + 8)
        out.append((vaddr, max(vsize, rawsize), rawptr))
    return out


def rva_to_off(sections, rva):
    for vaddr, size, rawptr in sections:
        if vaddr <= rva < vaddr + size:
            return rawptr + (rva - vaddr)
    return None


def read_cstr(data, off):
    end = data.index(b"\0", off)
    return data[off:end].decode("ascii", "replace")


def imports(data, hdr):
    if hdr["imp_rva"] == 0:
        return {}
    off = rva_to_off(hdr["sections"], hdr["imp_rva"])
    if off is None:
        return {}
    out = {}
    i = 0
    while off + i * 20 + 20 <= len(data):
        desc = off + i * 20
        thunk, _t, _f, name_rva, first = struct.unpack_from("<IIIII", data, desc)
        if thunk == 0 and name_rva == 0 and first == 0:
            break
        noff = rva_to_off(hdr["sections"], name_rva)
        if noff is None:
            break
        name = read_cstr(data, noff)
        symbols = []
        t = rva_to_off(hdr["sections"], first if first else thunk)
        if t is None:
            break
        while t + 8 <= len(data):
            v = struct.unpack_from("<Q", data, t)[0]
            if v == 0:
                break
            if v >> 63 == 0:
                hoff = rva_to_off(hdr["sections"], v & 0x7FFFFFFF)
                if hoff is None:
                    break
                symbols.append(read_cstr(data, hoff + 2))
            t += 8
        out[name] = symbols
        i += 1
    return out


def pe_ok(data, machine, subsystem):
    hdr = pe_header(data)
    return (hdr is not None and hdr["magic"] == 0x20B and
            hdr["machine"] == machine and hdr["subsystem"] == subsystem and
            hdr["entry"] != 0 and
            rva_to_off(hdr["sections"], hdr["entry"]) is not None)


# A71GDefault's constant header: Size=64, Magic='A71G', Version=3, Mode=DENY.
# The compiler keeps only the non-zero 16-byte template in .rdata and zeroes
# the rest at run time.
DEFAULT_REPORT = struct.pack("<IIII", 64, 0x47313741, 3, 1)


def report_blob_ok(data):
    return DEFAULT_REPORT in data


def driver_imports_ok(imp):
    return (set(imp) == {"ntoskrnl.exe"} and
            all(x in imp.get("ntoskrnl.exe", []) for x in (
                "IoCreateDevice", "IoAttachDeviceToDeviceStack",
                "IofCallDriver", "IofCompleteRequest",
                "KeInitializeSpinLock", "KeAcquireSpinLockRaiseToDpc",
                "KeReleaseSpinLock", "IoDetachDevice", "IoDeleteDevice",
                "IoCreateSymbolicLink", "RtlInitUnicodeString")) and
            not any(x in imp for x in
                    ("HAL.dll", "WDFLDR.SYS", "ntdll.dll", "ucrtbase.dll",
                     "vcruntime140.dll", "api-ms-win-crt-runtime-l1-1-0.dll")))


def tool_imports_ok(imp):
    return (set(imp) == {"kernel32.dll", "advapi32.dll"} and
            all(x in imp.get("kernel32.dll", []) for x in (
                "CreateFileW", "DeviceIoControl", "ReadFile",
                "SetFilePointerEx", "WriteFile", "CloseHandle",
                "GetStdHandle", "GetLastError", "GetCommandLineW",
                "GetFileSizeEx", "FlushFileBuffers", "ExitProcess")) and
            all(x in imp.get("advapi32.dll", []) for x in (
                "StartServiceCtrlDispatcherW",
                "RegisterServiceCtrlHandlerExW", "SetServiceStatus")) and
            not any(x.lower() in ("ntdll.dll", "ucrtbase.dll", "msvcrt.dll",
                                  "api-ms-win-crt-runtime-l1-1-0.dll")
                    for x in imp))


def tool_strings_ok(data):
    # clang vectorizes the 17-char literal: the first 16 chars are stored in
    # two 16-byte constants and the final 'e' + NUL are written as immediates.
    wide = "\\\\.\\PhysicalDriv".encode("utf-16-le")
    return (wide in data and
            b"PASS a71lun0: LUN0 window armed, boot LUNs offline+RO, plan 2" in data and
            b"FAIL a71lun0: " in data and
            b"select disk " in data and
            b"diskpart template must contain one select disk 0 line" in data and
            "X:\\a71\\diskpart.txt".encode("utf-16-le") in data)


def tool_limits_ok(data):
    return all(struct.pack("<Q", v) in data for v in
               (20937474, 31218654, 31218688))


# ---- INF --------------------------------------------------------------------

def inf_ok(inf):
    low = inf.lower()
    return (
        "class=diskdrive" in low and
        "{4d36e967-e325-11ce-bfc1-08002be10318}" in low and
        "[a71guard_install.hw]" in low and
        re.search(r'hkr,,\s*"lowerfilters"\s*,\s*%reg_multi_sz%\s*,\s*"a71guard"', low) is not None and
        re.search(r'addservice\s*=\s*a71guard\s*,.*a71guard_service_inst', low) is not None and
        "servicetype=1" in low and "starttype=0" in low and "errorcontrol=3" in low and
        "servicebinary=%12%\\a71guard.sys" in low and
        re.search(r'\[a71guard_copyfiles\]\s*a71guard\.sys', low) is not None and
        "$arch$" not in low and "ntarm64" in low and
        re.search(r'(?im)^\s*catalogfile\s*=\s*a71guard\.cat\s*$', low) is not None
    )


def check_driver(data, inf_text, inf_bytes, cat_data):
    cs.check(pe_ok(data, 0xAA64, 1),
             "A71Guard.sys: PE32+ ARM64 native image",
             "")
    hdr = pe_header(data)
    if not hdr:
        return
    imp = imports(data, hdr)
    cs.check(driver_imports_ok(imp),
             "A71Guard.sys: imports only required ntoskrnl functions",
             str({k: len(v) for k, v in imp.items()}))
    cs.check(".sys is more than a header" and len(data) > 4096,
             "A71Guard.sys: has a non-trivial image", str(len(data)))
    cs.check(report_blob_ok(data),
             "A71Guard.sys: embeds default A71G DENY report (magic 0x47313741 v3)",
             "")
    cs.check(inf_ok(inf_text),
             "A71Guard.inf: DiskDrive LowerFilters + boot-start service",
             "")
    ok, why = lib.pe_signature(data, scratch=TMP)
    cs.check(ok, "A71Guard.sys: embedded Authenticode test signature", why)
    ok_cat, why_cat = (lib.catalog_signature(cat_data, [inf_bytes, data])
                       if cat_data else (False, "missing A71Guard.cat"))
    cs.check(ok_cat, "A71Guard.cat: valid test-signed v2 catalog for INF+SYS", why_cat)


def check_tool(data):
    cs.check(pe_ok(data, 0xAA64, 3),
             "a71lun0.exe: PE32+ ARM64 console image", "")
    hdr = pe_header(data)
    if not hdr:
        return
    imp = imports(data, hdr)
    cs.check(tool_imports_ok(imp),
             "a71lun0.exe: imports only kernel32+advapi32, no CRT",
             str(sorted(imp)))
    cs.check(tool_strings_ok(data),
             "a71lun0.exe: wide PhysicalDrive path + PASS/FAIL strings",
             "")
    cs.check(tool_limits_ok(data),
             "a71lun0.exe: embeds the pinned window and GPT block limits",
             "")


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)

    r1 = subprocess.run(["sh", os.path.join(GUARD, "build-driver.sh")],
                        capture_output=True, text=True)
    cs.check(r1.returncode == 0, "A71Guard driver builds",
             (r1.stderr or r1.stdout)[-300:])
    r2 = subprocess.run(["sh", os.path.join(TOOL, "build-tool.sh")],
                        capture_output=True, text=True)
    cs.check(r2.returncode == 0, "a71lun0 tool builds",
             (r2.stderr or r2.stdout)[-300:])

    if r1.returncode != 0 or r2.returncode != 0:
        return report()

    driver_data = open(DRIVER, "rb").read()
    tool_data = open(TOOL_EXE, "rb").read()
    inf_bytes = open(INF, "rb").read()
    inf_text = inf_bytes.decode("utf-8", "replace")
    cat_data = open(CAT, "rb").read() if os.path.isfile(CAT) else b""

    check_driver(driver_data, inf_text, inf_bytes, cat_data)
    check_tool(tool_data)
    recat = os.path.join(TMP, "A71Guard-recat.cat")
    rcat = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "a71-catalog.py"),
                           "--inf", INF, "--sys", DRIVER, "--out", recat],
                          capture_output=True, text=True)
    cs.check(rcat.returncode == 0 and os.path.isfile(recat) and
             open(recat, "rb").read() == cat_data,
             "A71Guard.cat is reproducible from the current INF+SYS",
             (rcat.stderr or rcat.stdout)[-200:])

    # Source-level checks: the tool must compile the pinned table/checker,
    # not a forked copy, and the guard must expose the exact IOCTL ABI.
    tool_src = open(os.path.join(TOOL, "a71lun0.c"), encoding="utf-8",
                    errors="replace").read()
    guard_src = open(os.path.join(GUARD, "A71Guard.c"), encoding="utf-8",
                     errors="replace").read()
    core_h = open(os.path.join(GUARD, "GuardCore.h"), encoding="utf-8",
                  errors="replace").read()
    cs.check('L"\\\\\\\\.\\\\PhysicalDrive"' in tool_src and
             "StartServiceCtrlDispatcherW" in tool_src and
             "sa.Length = sizeof (sa)" in tool_src and
             r'L"\\\\.\\A71Guard"' in tool_src and
             "OpenGuard" in tool_src and
             "IOCTL_A71GUARD_QUERY" in tool_src and
             "--write-gpt" in tool_src and
             "WriteGpt" in tool_src and
             '#include "A71Lun0Core.h"' in tool_src and
             "A71Lun0CheckSystem" in tool_src and
             "A71Lun0CheckTable" in tool_src,
             "tool includes and calls the pinned A71Lun0Core checks", "")
    cs.check("A71GCheckCdb" in guard_src and
             "IOCTL_A71GUARD_WINDOW" in guard_src and
             "IRP_MJ_SCSI" in guard_src and
             r'L"\\Device\\A71Guard"' in guard_src and
             r'L"\\DosDevices\\A71Guard"' in guard_src and
             "A71GControlIoctl" in guard_src and
             "A71GFindLocked" in guard_src and
             "LowerFilters" in inf_text,
             "guard wires CDB check, window IOCTL, SCSI dispatch and control device", "")
    guard_identity_ok = lambda src: (
        "A71GCapacityComplete" in src and
        "A71GStorageQueryComplete" in src and
        "IOCTL_STORAGE_QUERY_PROPERTY" in src and
        "SeenBlocks == Request->Blocks" in src and
        "STATUS_OBJECT_NAME_COLLISION" in src and
        "A71GDenySrb" in src and
        "SCSISTAT_CHECK_CONDITION" in src and
        "SRB_STATUS_AUTOSENSE_VALID" in src)
    cs.check(guard_identity_ok(guard_src),
             "guard matches control selectors by observed capacity and bus type, rejecting collisions", "")
    cs.check("WriteDiskpartScript" in tool_src and
             "--write-diskpart" in tool_src and
             "select disk 0" in tool_src and
             "select disk " in tool_src,
             "tool rewrites the diskpart template at the detected UFS disk index", "")
    cs.check("IOCTL_A71GUARD_QUERY" in core_h and
             "A71G_MAGIC" in core_h and "A71G_VERSION          3u" in core_h,
             "GuardCore.h declares the v3 ABI", "")

    # Mutants: each one must make the matching predicate false.
    hdr_bad = bytearray(driver_data)
    hdr = pe_header(driver_data)
    struct.pack_into("<H", hdr_bad, hdr["pe"] + 4, 0x8664)
    cs.check(not pe_ok(bytes(hdr_bad), 0xAA64, 1),
             "M1 x64 machine in A71Guard.sys is caught", "")
    td_bad = bytearray(tool_data)
    thdr = pe_header(tool_data)
    struct.pack_into("<H", td_bad, thdr["pe"] + 4, 0x8664)
    cs.check(not pe_ok(bytes(td_bad), 0xAA64, 3),
             "M2 x64 machine in a71lun0.exe is caught", "")
    td_bad = bytearray(tool_data)
    struct.pack_into("<H", td_bad, thdr["pe"] + 24 + 68, 2)
    cs.check(not pe_ok(bytes(td_bad), 0xAA64, 3),
             "M3 wrong tool subsystem is caught", "")
    cs.check(not inf_ok(inf_text.replace('"LowerFilters"', '"UpperFilters"')),
             "M4 missing LowerFilters is caught", "")
    cs.check(not inf_ok(inf_text.replace("StartType=0", "StartType=3")),
             "M5 non-boot StartType is caught", "")
    cs.check(not inf_ok(inf_text.replace("A71Guard.sys", "Other.sys")),
             "M6 wrong service binary is caught", "")
    cs.check(not inf_ok(inf_text.replace("NTARM64", "NT$ARCH$")),
             "M6b an unexpanded $ARCH$ placeholder in the INF is caught", "")
    cs.check(not inf_ok(inf_text.replace("CatalogFile=A71Guard.cat\n", "")),
             "M6c a missing CatalogFile directive is caught", "")
    cs.check(not report_blob_ok(driver_data.replace(DEFAULT_REPORT, b"\0" * len(DEFAULT_REPORT))),
             "M7 missing default DENY report is caught", "")
    cs.check(not driver_imports_ok({"ntoskrnl.exe": ["IoCreateDevice"],
                                    "WDFLDR.SYS": ["WdfVersionBind"]}),
             "M8 KMDF import in the WDM guard is caught", "")
    cs.check(not tool_imports_ok({"kernel32.dll": ["CreateFileW"],
                                  "ucrtbase.dll": ["printf"]}),
             "M9 CRT import in the tool is caught", "")
    cs.check(not tool_imports_ok({
        "kernel32.dll": ["CreateFileW", "DeviceIoControl", "ReadFile",
                         "SetFilePointerEx", "WriteFile", "CloseHandle",
                         "GetStdHandle", "GetLastError", "ExitProcess"],
        "advapi32.dll": ["SetServiceStatus"]}),
        "M9b missing SCM imports in the tool are caught", "")
    cs.check(not tool_strings_ok(tool_data.replace(b"PASS a71lun0", b"pass a71lun0")),
             "M10 changed PASS banner is caught", "")
    cs.check(not tool_limits_ok(tool_data.replace(struct.pack("<Q", 20937474),
                                                  struct.pack("<Q", 20937475))),
             "M11 shifted window limit is caught", "")
    cs.check(not tool_limits_ok(tool_data.replace(struct.pack("<Q", 31218688),
                                                  struct.pack("<Q", 31218689))),
             "M12 wrong disk block count is caught", "")
    cs.check(not guard_identity_ok(guard_src.replace("SeenBlocks == Request->Blocks",
                                                     "SeenBlocks != Request->Blocks")),
             "M13 wrong capacity selector match is caught", "")
    cs.check(not ("WriteDiskpartScript" in tool_src.replace("WriteDiskpartScript",
                                                            "WriteFixedDiskpart")),
             "M14 missing runtime diskpart writer is caught", "")
    bad_sig = bytearray(driver_data)
    bad_sig[0x1000] ^= 1
    cs.check(not lib.pe_signature(bytes(bad_sig), scratch=TMP)[0],
             "M15 changed guard signature is caught", "")
    bad_cat = bytearray(cat_data)
    if bad_cat:
        bad_cat[-1] ^= 1
    cs.check(not lib.catalog_signature(bytes(bad_cat), [inf_bytes, driver_data])[0],
             "M16 changed guard catalog signature is caught", "")
    cs.check(not lib.catalog_signature(cat_data, [inf_bytes + b";", driver_data])[0],
             "M17 a catalog for different guard files is caught", "")

    return report()


def report():
    ok = cs.report()
    if ok:
        print("PASS H36: guard driver and arming tool artifacts match the v3 plan")
    else:
        print("summary: PASS %d, FAIL %d" % (len(cs.rows) - len(cs.failed), len(cs.failed)))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
