#!/usr/bin/env python3
"""Install A71Guard into a WinPE boot.wim before it is packed into media.

A disk lower filter cannot be installed by `pnputil /install` from WinPE: the
INF would be ranked as a function driver for the disk. Instead the offline
SYSTEM hive of the WinPE image gets the boot-start service and the DiskDrive
class LowerFilters entry, and the driver binary is placed at
Windows\\System32\\drivers\\A71Guard.sys. The filter is then part of every disk
stack when WinPE boots, before startnet runs diskpart.

Usage:
  scripts/patch-winpe.py --wim FILE --driver A71Guard.sys

Uses wimlib-imagex for the WIM and chntpw's reged for the registry edit.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

DRIVER_DEST = "/Windows/System32/drivers/A71Guard.sys"
SYSTEM_DEST = "/Windows/System32/config/SYSTEM"
IMAGE_INDEX = "1"


class Fail(Exception):
    pass


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        raise Fail("%s failed (%d): %s" % (" ".join(cmd), r.returncode,
                                           (r.stdout + r.stderr)[-400:]))
    return r.stdout + r.stderr


def export_key(hive, key, out):
    run(["reged", "-x", hive, "HKEY_LOCAL_MACHINE", key, out])
    return open(out, encoding="utf-8", errors="replace").read()


def reg_values(text):
    """Parse simple "name"=value lines from reged's .reg output."""
    values = {}
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        i += 1
        if not line.startswith('"'):
            continue
        while line.endswith("\\") and i < len(lines):
            line = line[:-1] + lines[i].strip()
            i += 1
        m = re.match(r'^"((?:[^"\\]|\\.)*)"=(.*)$', line)
        if not m:
            continue
        name = m.group(1).replace('\\"', '"')
        raw = m.group(2).strip()
        if raw.startswith("dword:"):
            values[name] = int(raw[6:], 16)
        elif raw.startswith("hex(7):") or raw.startswith("hex(2):"):
            blob = bytes(int(x, 16) for x in raw.split(":", 1)[1].split(",") if x)
            textv = blob.decode("utf-16-le", "replace").rstrip("\0")
            values[name] = [x for x in textv.split("\0") if x]
        elif raw.startswith('"') and raw.endswith('"'):
            values[name] = raw[1:-1].replace('\\\\', '\\').replace('\\"', '"')
        else:
            values[name] = raw
    return values


def hex_multi_sz(names):
    blob = "".join(n + "\0" for n in names) + "\0"
    data = blob.encode("utf-16-le")
    return "hex(7):" + ",".join("%02x" % b for b in data)


def current_control_set(hive, tmp):
    select = reg_values(export_key(hive, "Select", os.path.join(tmp, "select.reg")))
    cur = select.get("Current")
    if cur not in (1, 2):
        raise Fail("unexpected Select\\Current: %r" % (cur,))
    return "ControlSet%03d" % cur


def patch_hive(hive, tmp):
    cs = current_control_set(hive, tmp)
    class_key = cs + r"\Control\Class\{4d36e967-e325-11ce-bfc1-08002be10318}"
    svc_key = cs + r"\Services\A71Guard"

    class_text = export_key(hive, class_key, os.path.join(tmp, "class.reg"))
    vals = reg_values(class_text)
    old = vals.get("LowerFilters", [])
    if isinstance(old, str):
        old = [x for x in old.split("\0") if x]
    filters = list(old)
    if "A71Guard" not in filters:
        filters.append("A71Guard")
    if "A71Guard" not in filters:
        raise Fail("could not append A71Guard to LowerFilters")

    reg = (
        "Windows Registry Editor Version 5.00\r\n\r\n"
        "[HKEY_LOCAL_MACHINE\\%s]\r\n"
        '"LowerFilters"=%s\r\n\r\n'
        "[HKEY_LOCAL_MACHINE\\%s]\r\n"
        '"Type"=dword:00000001\r\n'
        '"Start"=dword:00000000\r\n'
        '"ErrorControl"=dword:00000003\r\n'
        '"Group"="SCSI Class"\r\n'
        '"ImagePath"="System32\\\\drivers\\\\A71Guard.sys"\r\n'
        '"DisplayName"="Galaxy A71 UFS write guard"\r\n'
    ) % (class_key, hex_multi_sz(filters), svc_key)
    reg_path = os.path.join(tmp, "patch.reg")
    with open(reg_path, "w", encoding="utf-8", newline="") as f:
        f.write(reg)
    # reged exits 2 even when the import succeeds and the hive is committed;
    # the text markers below are the authoritative result.
    r = subprocess.run(["reged", "-C", "-I", hive, "HKEY_LOCAL_MACHINE", reg_path],
                       capture_output=True, text=True)
    out = r.stdout + r.stderr
    if "operation SUCCEEDED" not in out or "Not written" in out or " - OK" not in out:
        raise Fail("reged import failed:\n" + out[-600:])

    # Verify what was written.
    got_class = reg_values(export_key(hive, class_key,
                                      os.path.join(tmp, "class2.reg")))
    got_svc = reg_values(export_key(hive, svc_key,
                                    os.path.join(tmp, "svc.reg")))
    if got_class.get("LowerFilters") != filters:
        raise Fail("LowerFilters mismatch after import: %r != %r" %
                   (got_class.get("LowerFilters"), filters))
    expect = {
        "Type": 1, "Start": 0, "ErrorControl": 3,
        "Group": "SCSI Class",
        "ImagePath": r"System32\drivers\A71Guard.sys",
    }
    for k, v in expect.items():
        if got_svc.get(k) != v:
            raise Fail("service value %s mismatch: %r != %r" %
                       (k, got_svc.get(k), v))
    return filters


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--wim", required=True)
    ap.add_argument("--driver", required=True)
    a = ap.parse_args()
    if not os.path.isfile(a.wim):
        sys.stderr.write("no boot.wim at %s\n" % a.wim)
        return 2
    if not os.path.isfile(a.driver):
        sys.stderr.write("no driver at %s\n" % a.driver)
        return 2

    tmp = tempfile.mkdtemp(prefix="a71-patch-winpe-")
    try:
        extract = os.path.join(tmp, "extract")
        os.makedirs(extract)
        run(["wimlib-imagex", "extract", a.wim, IMAGE_INDEX, SYSTEM_DEST,
             "--dest-dir", extract])
        hive = None
        for root, _dirs, files in os.walk(extract):
            if "SYSTEM" in files:
                hive = os.path.join(root, "SYSTEM")
                break
        if hive is None:
            raise Fail("SYSTEM hive not found in %s" % extract)
        filters = patch_hive(hive, tmp)
        work = os.path.join(tmp, "work")
        os.makedirs(work)
        staged_sys = os.path.join(work, "SYSTEM")
        staged_drv = os.path.join(work, "A71Guard.sys")
        shutil.copyfile(hive, staged_sys)
        shutil.copyfile(a.driver, staged_drv)
        script = os.path.join(tmp, "update.txt")
        with open(script, "w", encoding="utf-8") as f:
            f.write("add %s %s\n" % (staged_sys, SYSTEM_DEST))
            f.write("add %s %s\n" % (staged_drv, DRIVER_DEST))
        with open(script, "rb") as f:
            r = subprocess.run(["wimlib-imagex", "update", a.wim, IMAGE_INDEX],
                               stdin=f, capture_output=True)
        if r.returncode != 0:
            raise Fail("wimlib-imagex update failed: " +
                       r.stdout.decode("utf-8", "replace")[-500:])
        print("patched %s: LowerFilters=%s, service A71Guard + %s" %
              (a.wim, ",".join(filters), DRIVER_DEST))
        return 0
    except Fail as e:
        sys.stderr.write("patch-winpe: %s\n" % e)
        return 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
