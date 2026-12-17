#!/usr/bin/env python3
"""H24: the install media is the image this phone needs.

Checks the files `scripts/uup-to-media.sh` produces, using wimlib's own reader:

  - install.esd: one image, "Windows 11 Pro", architecture ARM64, OS version
    10.0.26100 (the 25H2 enablement base), and a non-zero image size
  - boot.wim: one index, named WinPE, carrying cmd.exe, Dism, diskpart,
    bcdboot and storufs
  - storufs.sys is in the WinPE index (in-box UFS driver, which binds the
    QCOM24A5 node in the DSDT)
  - A71Guard is installed in the WinPE image: the offline SYSTEM hive has the
    boot-start service and DiskDrive class LowerFilters, and the driver file
    under Windows\\System32\\drivers is byte-equal to the built A71Guard.sys
  - the embedded /a71 scripts, tool, driver files, test-signed driver
    catalogs, BCD and WinPE startnet/winpeshl.ini are byte-equal to freshly
    generated/checked files, and each WIM catalog validates its INF+SYS
  - the vendor GPU0 dependency closure under /a71/drivers/vendor is present,
    byte-equal to the freshly staged bundle, and every regenerated catalog
    validates all of its package files
  - the recorded sha256 matches, so the bytes on disk are the bytes noted in
    docs/install/WIN11-PLAN.md

Prints SKIP when the media has not been built yet.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
WORK = os.path.join(ROOT, "tmp", "uup", "media")
ESD = os.path.join(WORK, "install.esd")
BOOT = os.path.join(WORK, "boot.wim")
PLAN = os.path.join(ROOT, "docs", "install", "WIN11-PLAN.md")

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def wiminfo(path, *args):
    r = subprocess.run(["wimlib-imagex", "info", path] + list(args),
                       capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def field(text, name):
    m = re.search(r"^%s:\s*(.*)$" % re.escape(name), text, re.M)
    return m.group(1).strip() if m else None


def listdir(path, index):
    r = subprocess.run(["wimlib-imagex", "dir", path, str(index)],
                       capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def export_reg(hive, key, out):
    r = subprocess.run(["reged", "-x", hive, "HKEY_LOCAL_MACHINE", key, out],
                       capture_output=True, text=True)
    text = open(out, encoding="utf-8", errors="replace").read() if os.path.exists(out) else ""
    return r.returncode == 0, text


def main():
    if not os.path.exists(ESD) or not os.path.exists(BOOT):
        print("SKIP: no install media yet (%s)" % WORK)
        print("NOT-EVIDENCED: install.esd/boot.wim")
        return 0

    ok, out = wiminfo(ESD)
    check(ok == 0, "wimlib reads install.esd", out[-200:])
    check(field(out, "Image Count") == "1", "install.esd has one image", field(out, "Image Count"))
    check(field(out, "Architecture") == "ARM64", "architecture is ARM64", field(out, "Architecture"))
    check(field(out, "Compression") == "LZMS", "the image is LZMS solid",
          str(field(out, "Compression")))
    ok, iout = wiminfo(ESD, "1")
    major = field(iout, "Major Version")
    minor = field(iout, "Minor Version")
    build = field(iout, "Build")
    check(ok == 0 and major == "10" and minor == "0" and build in ("26100", "26200"),
          "OS version is 10.0.26100/26200", "%s.%s.%s" % (major, minor, build))
    check("Professional" in out, "the image is Professional")
    size = field(out, "Total Bytes")
    check(size is not None and int(re.sub(r"[^0-9]", "", size) or 0) > (1 << 30),
          "the image is larger than 1 GiB", str(size))

    # install.cmd writes the guard into ControlSet001 and overwrites LowerFilters
    # with EhStorClass\0A71Guard; prove both assumptions against the applied image.
    esdh = os.path.join(ROOT, "tmp", "h24-esd-hive")
    shutil.rmtree(esdh, ignore_errors=True)
    os.makedirs(esdh)
    try:
        r = subprocess.run(["wimlib-imagex", "extract", ESD, "1",
                            "/Windows/System32/config/SYSTEM", "--dest-dir", esdh],
                           capture_output=True, text=True)
        ehive = os.path.join(esdh, "SYSTEM")
        check(r.returncode == 0 and os.path.isfile(ehive),
              "install.esd carries the applied SYSTEM hive", (r.stderr or "")[-200:])
        if os.path.isfile(ehive):
            oks, sel = export_reg(ehive, r"Select", os.path.join(esdh, "select.reg"))
            check(oks and '"Current"=dword:00000001' in sel,
                  "applied image Select\\Current is ControlSet001 (install.cmd hard-codes it)")
            okc, cls = export_reg(
                ehive,
                r"ControlSet001\Control\Class\{4d36e967-e325-11ce-bfc1-08002be10318}",
                os.path.join(esdh, "class.reg"))
            joined = re.sub(r"\\\r?\n\s*", "", cls)
            ehhex = ",".join("%02x" % b for b in
                             ("EhStorClass\0".encode("utf-16-le") + b"\0\0"))
            check(okc and '"LowerFilters"=hex(7):' in joined and ehhex in joined and
                  joined.count('"LowerFilters"=') == 1,
                  "applied DiskDrive LowerFilters is exactly EhStorClass (install.cmd adds A71Guard)")
    finally:
        shutil.rmtree(esdh, ignore_errors=True)

    ok, bout = wiminfo(BOOT)
    check(ok == 0, "wimlib reads boot.wim", bout[-200:])
    count = field(bout, "Image Count")
    check(count == "1", "boot.wim has one image (our WinPE)", str(count))
    check("Windows PE" in bout, "the image is named as WinPE")

    pe = listdir(BOOT, 1)
    low = pe.lower()
    check("windows/system32/cmd.exe" in low, "WinPE carries cmd.exe")
    check("windows/system32/diskpart.exe" in low, "WinPE carries diskpart.exe")
    check("windows/system32/dism.exe" in low or "windows/system32/dism/dism.exe" in low,
          "WinPE carries dism")
    check("windows/system32/bcdboot.exe" in low, "WinPE carries bcdboot")
    check("windows/system32/drivers/storufs.sys" in low,
          "WinPE carries storufs.sys (the in-box UFS driver)")
    check("windows/system32/drivers/a71guard.sys" in low,
          "WinPE carries A71Guard.sys in the boot driver directory")
    check("windows/system32/startnet.cmd" in low, "WinPE runs our startnet.cmd")
    check("a71/diskpart.txt" in low, "WinPE carries the diskpart script")
    check("a71/install.cmd" in low, "WinPE carries the install script")
    check("a71/drivers/a71touch.sys" in low, "WinPE carries the touch driver")
    check("a71/drivers/a71touch.inf" in low, "WinPE carries the touch INF")
    check("a71/drivers/a71touch.cat" in low, "WinPE carries the touch catalog")
    check("a71/drivers/a71guard.sys" in low, "WinPE carries the write guard driver")
    check("a71/drivers/a71guard.inf" in low, "WinPE carries the write guard INF")
    check("a71/drivers/a71guard.cat" in low, "WinPE carries the guard catalog")
    check("a71/drivers/vendor/qcdx7150/qcdx7150.inf" in low,
          "WinPE carries the GPU driver INF")
    check("a71/drivers/vendor/qcdx7150/qcdx7150.cat" in low,
          "WinPE carries the test-signed GPU driver catalog")
    check("a71/drivers/vendor/qcsmmu7150/qcsmmu7150.inf" in low,
          "WinPE carries the GPU SMMU prerequisite")
    check("a71/drivers/vendor/qciommu7150/qciommu7150.inf" in low,
          "WinPE carries the GPU IOMMU prerequisite")
    check("a71/a71lun0.exe" in low, "WinPE carries the LUN0 arming tool")
    check("a71/bcd" in low, "WinPE carries the host-built BCD")
    for name in ("lba1-primary-header.bin", "lba2-primary-entries.bin",
                 "lba3-primary-entries.bin",
                 "lba31218655-backup-entries.bin",
                 "lba31218656-backup-entries.bin",
                 "lba31218687-backup-header.bin"):
        check("a71/gpt/" + name in low, "WinPE carries pinned GPT block " + name)
    check("a71/efi/boot/bootaa64.efi" in low, "WinPE carries EFI bootaa64.efi")
    check("a71/efi/microsoft/boot/bootmgfw.efi" in low, "WinPE carries EFI bootmgfw.efi")
    check("windows/system32/winpeshl.ini" in low, "WinPE has a winpeshl.ini")

    # The offline SYSTEM hive must load A71Guard as a DiskDrive lower filter
    # before startnet runs, and the shipped driver must be the built one.
    hdir = os.path.join(ROOT, "tmp", "h24-hive")
    shutil.rmtree(hdir, ignore_errors=True)
    os.makedirs(hdir)
    try:
        r = subprocess.run(["wimlib-imagex", "extract", BOOT, "1",
                            "/Windows/System32/config/SYSTEM",
                            "--dest-dir", hdir], capture_output=True, text=True)
        hive = None
        for root, _dirs, files in os.walk(hdir):
            if "SYSTEM" in files:
                hive = os.path.join(root, "SYSTEM")
                break
        check(r.returncode == 0 and hive is not None,
              "WinPE SYSTEM hive extracts", r.stderr[-200:])
        if hive:
            oksel, sel = export_reg(hive, r"Select", os.path.join(hdir, "select.reg"))
            check(oksel and '"Current"=dword:00000001' in sel,
                  "WinPE SYSTEM hive Select\\Current is ControlSet001")
            svc_reg = os.path.join(hdir, "svc.reg")
            cls_reg = os.path.join(hdir, "class.reg")
            r1 = subprocess.run(["reged", "-x", hive, "HKEY_LOCAL_MACHINE",
                                 r"ControlSet001\Services\A71Guard", svc_reg],
                                capture_output=True, text=True)
            svc = open(svc_reg, encoding="utf-8", errors="replace").read() if os.path.exists(svc_reg) else ""
            check(r1.returncode == 0 and '"Type"=dword:00000001' in svc and
                  '"Start"=dword:00000000' in svc and
                  '"ErrorControl"=dword:00000003' in svc and
                  '"Group"="SCSI Class"' in svc and
                  "A71Guard.sys" in svc,
                  "WinPE SYSTEM hive has the boot-start A71Guard service")
            r2 = subprocess.run(["reged", "-x", hive, "HKEY_LOCAL_MACHINE",
                                 r"ControlSet001\Control\Class\{4d36e967-e325-11ce-bfc1-08002be10318}",
                                 cls_reg], capture_output=True, text=True)
            cls = open(cls_reg, encoding="utf-8", errors="replace").read() if os.path.exists(cls_reg) else ""
            # REG_MULTI_SZ UTF-16LE, joined when reged wraps the line.
            joined = re.sub(r"\\\r?\n\s*", "", cls)
            a71hex = ",".join("%02x" % b for b in "A71Guard\0".encode("utf-16-le"))
            ehhex = ",".join("%02x" % b for b in "EhStorClass\0".encode("utf-16-le"))
            check(r2.returncode == 0 and '"LowerFilters"=hex(7):' in joined and
                  a71hex in joined and ehhex in joined,
                  "WinPE DiskDrive LowerFilters keeps EhStorClass and adds A71Guard")
        drv_out = os.path.join(hdir, "A71Guard.sys")
        r3 = subprocess.run(["wimlib-imagex", "extract", BOOT, "1",
                             "/Windows/System32/drivers/A71Guard.sys",
                             "--dest-dir", hdir], capture_output=True, text=True)
        built = os.path.join(ROOT, "windrv", "A71Guard", "out", "A71Guard.sys")
        check(r3.returncode == 0 and os.path.isfile(drv_out) and
              os.path.isfile(built) and
              open(drv_out, "rb").read() == open(built, "rb").read(),
              "WinPE drivers\\A71Guard.sys is byte-equal to the built driver")
        ok_sig, why_sig = lib.pe_signature(open(drv_out, "rb").read(), scratch=hdir) if os.path.isfile(drv_out) else (False, "missing")
        check(ok_sig, "WinPE A71Guard.sys carries a valid test signature", why_sig)
    finally:
        shutil.rmtree(hdir, ignore_errors=True)

    # The image's scripts/tool/drivers/BCD must be the current generated bytes,
    # not an older build left in the WIM.
    stage = os.path.join(ROOT, "tmp", "h24-stage")
    xdir = os.path.join(ROOT, "tmp", "h24-extract")
    shutil.rmtree(stage, ignore_errors=True)
    shutil.rmtree(xdir, ignore_errors=True)
    try:
        rs = subprocess.run([sys.executable,
                             os.path.join(ROOT, "scripts", "a71-install-stage.py"),
                             "--out", stage], capture_output=True, text=True)
        check(rs.returncode == 0, "a71-install-stage.py regenerates the bundle",
              rs.stderr[-200:])
        if rs.returncode == 0:
            pairs = [
                ("/a71/diskpart.txt", os.path.join(stage, "diskpart.txt")),
                ("/a71/install.cmd", os.path.join(stage, "install.cmd")),
                ("/Windows/System32/startnet.cmd", os.path.join(stage, "startnet.cmd")),
                ("/a71/README.txt", os.path.join(stage, "README.txt")),
                ("/a71/a71lun0.exe", os.path.join(ROOT, "windrv", "a71lun0", "out", "a71lun0.exe")),
                ("/a71/drivers/A71Touch.sys", os.path.join(ROOT, "windrv", "A71Touch", "out", "A71Touch.sys")),
                ("/a71/drivers/A71Touch.inf", os.path.join(ROOT, "windrv", "A71Touch", "A71Touch.inf")),
                ("/a71/drivers/A71Touch.cat", os.path.join(ROOT, "windrv", "A71Touch", "out", "A71Touch.cat")),
                ("/a71/drivers/A71Guard.sys", os.path.join(ROOT, "windrv", "A71Guard", "out", "A71Guard.sys")),
                ("/a71/drivers/A71Guard.inf", os.path.join(ROOT, "windrv", "A71Guard", "A71Guard.inf")),
                ("/a71/drivers/A71Guard.cat", os.path.join(ROOT, "windrv", "A71Guard", "out", "A71Guard.cat")),
                ("/a71/BCD", os.path.join(stage, "BCD")),
            ]
            for wpath, disk in pairs:
                shutil.rmtree(xdir, ignore_errors=True)
                os.makedirs(xdir)
                rx = subprocess.run(["wimlib-imagex", "extract", BOOT, "1", wpath,
                                     "--dest-dir", xdir], capture_output=True, text=True)
                out = os.path.join(xdir, os.path.basename(wpath))
                okb = (rx.returncode == 0 and os.path.isfile(out) and
                       os.path.isfile(disk) and
                       open(out, "rb").read() == open(disk, "rb").read())
                check(okb, "WinPE %s is the current generated file" % wpath,
                      (rx.stderr or "")[-120:])
            for pkg in ("A71Touch", "A71Guard"):
                blobs = {}
                for ext in (".inf", ".sys", ".cat"):
                    wpath = "/a71/drivers/" + pkg + ext
                    shutil.rmtree(xdir, ignore_errors=True)
                    os.makedirs(xdir)
                    rx = subprocess.run(["wimlib-imagex", "extract", BOOT, "1", wpath,
                                         "--dest-dir", xdir], capture_output=True, text=True)
                    out = os.path.join(xdir, pkg + ext)
                    blobs[ext] = open(out, "rb").read() if rx.returncode == 0 and os.path.isfile(out) else None
                if all(blobs[e] is not None for e in (".inf", ".sys", ".cat")):
                    okc, whyc = lib.catalog_signature(blobs[".cat"],
                                                      [blobs[".inf"], blobs[".sys"]])
                else:
                    okc, whyc = False, "missing WIM driver files"
                check(okc, "WinPE %s.cat validates the WIM INF+SYS" % pkg, whyc)

            # The complete vendor closure must be the current staged tree.
            shutil.rmtree(xdir, ignore_errors=True)
            os.makedirs(xdir)
            rx = subprocess.run(["wimlib-imagex", "extract", BOOT, "1",
                                 "/a71/drivers/vendor", "--dest-dir", xdir],
                                capture_output=True, text=True)
            got_vendor = os.path.join(xdir, "vendor")
            want_vendor = os.path.join(stage, "drivers", "vendor")

            def tree_bytes(root):
                out = {}
                for base, _dirs, files in os.walk(root):
                    for name in files:
                        full = os.path.join(base, name)
                        out[os.path.relpath(full, root)] = hashlib.sha256(
                            open(full, "rb").read()).hexdigest()
                return out

            same = (rx.returncode == 0 and os.path.isdir(got_vendor) and
                    os.path.isdir(want_vendor) and
                    tree_bytes(got_vendor) == tree_bytes(want_vendor))
            check(same, "WinPE vendor closure tree is byte-equal to the generated bundle",
                  (rx.stderr or "")[-200:])
            if same:
                for pkg in sorted(os.listdir(got_vendor)):
                    pdir = os.path.join(got_vendor, pkg)
                    infs = [f for f in os.listdir(pdir) if f.lower().endswith(".inf")]
                    cats = [f for f in os.listdir(pdir) if f.lower().endswith(".cat")]
                    blobs = [open(os.path.join(pdir, f), "rb").read()
                             for f in sorted(os.listdir(pdir))
                             if not f.lower().endswith(".cat")]
                    okc, whyc = (lib.catalog_signature(
                        open(os.path.join(pdir, cats[0]), "rb").read(), blobs)
                        if len(infs) == 1 and len(cats) == 1 else
                        (False, "expected one INF and one CAT"))
                    check(okc, "WinPE vendor %s catalog validates every package file" % pkg,
                          whyc)
        shutil.rmtree(xdir, ignore_errors=True)
        os.makedirs(xdir)
        rx = subprocess.run(["wimlib-imagex", "extract", BOOT, "1",
                             "/Windows/System32/winpeshl.ini",
                             "--dest-dir", xdir], capture_output=True, text=True)
        p = os.path.join(xdir, "winpeshl.ini")
        want = (b"[LaunchApps]\n%SYSTEMROOT%\\System32\\cmd.exe,/c "
                b"X:\\Windows\\System32\\startnet.cmd\n")
        check(rx.returncode == 0 and os.path.isfile(p) and open(p, "rb").read() == want,
              "WinPE winpeshl.ini launches startnet.cmd")
    finally:
        shutil.rmtree(stage, ignore_errors=True)
        shutil.rmtree(xdir, ignore_errors=True)

    # the plan must record the hash of the exact bytes on disk
    digest = hashlib.sha256(open(ESD, "rb").read()).hexdigest()
    plan = open(PLAN, encoding="utf-8", errors="replace").read()
    m = re.search(r"install\.esd sha256\s*`?([0-9a-f]{64})", plan)
    if m is None:
        check(False, "the plan records install.esd's sha256",
              "no 'install.esd sha256 <hex>' line yet: %s" % digest)
    else:
        check(m.group(1) == digest, "the recorded sha256 matches", digest)

    bdigest = hashlib.sha256(open(BOOT, "rb").read()).hexdigest()
    m = re.search(r"boot\.wim sha256\s*`?([0-9a-f]{64})", plan)
    if m is None:
        check(False, "the plan records boot.wim's sha256",
              "no 'boot.wim sha256 <hex>' line yet: %s" % bdigest)
    else:
        check(m.group(1) == bdigest, "the recorded boot.wim sha256 matches", bdigest)

    if not FAILS:
        print("PASS H24: %d checks on install.esd and boot.wim" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
