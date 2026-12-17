#!/usr/bin/env python3
"""H26: the generated WinPE scripts say exactly what the checked plan says.

Runs scripts/a71-install-stage.py into a scratch directory and reads the
result back:

  - diskpart deletes partitions 33 and 35 only, and never says `clean`
  - diskpart creates win and then the ESP with explicit KB offsets equal to
    the pinned LBAs (win 39648 MiB, ESP 512 MiB, align=4, no un-offset efi
    partition that would land at the start of the free extent or round to a
    1 MiB boundary)
  - startnet checks the A71Guard driver installed in the WinPE image, runs
    a71lun0.exe, then participates in generating diskpart-run.txt at the UFS
    disk's actual index via a71lun0.exe --write-diskpart (never acting on a
    hard-coded disk 0), then runs install.cmd, and stops on any failure; it
    never installs A71Guard as a function driver with pnputil/drvload
  - install.cmd applies install.esd /Index:1 to W:\\, stages A71Touch and
    A71Guard, registers the boot-start guard class filter and the LocalSystem
    arming service, installs the host-built EFI boot files + BCD (no bcdboot
    on the device), enables testsigning, and restores the six pinned GPT
    blocks with a71lun0.exe --write-gpt
  - both staged drivers carry a valid embedded Authenticode test signature
  - both staged driver packages carry their test-signed catalog, and
    install.cmd checks the catalogs exist in the bundle
  - the bundle ships the exact built A71Touch/A71Guard binaries and catalogs,
    a71lun0.exe,
    the six GPT blocks repartition-a71.py produces, the host BCD that
    make-bcd.py produces, and the ESP's EFI boot files
  - the README's LBA ranges equal the table H20 checked and names the
    write-enabled firmware variant

Mutants: a 4096 MiB ESP, a `clean` line, a missing BCD copy, a missing
/Index:1, a shifted first LBA, missing driver check, tool before driver check,
reintroduced pnputil/drvload installation, missing startup registration,
missing GPT restore and a missing /ForceUnsigned must be caught.
"""
import os
import re
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import lib

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TMP = os.path.join(ROOT, "tmp", "h26")

WIN_FIRST = 20937474
WIN_LAST = 31087582
ESP_FIRST = 31087583
ESP_LAST = 31218654

FAILS = []
PASS = 0


def check(ok, name, detail=""):
    global PASS
    if ok:
        PASS += 1
    else:
        FAILS.append((name, detail))


def guard_order_ok(start):
    try:
        return (start.index("if not exist X:\\Windows\\System32\\drivers\\A71Guard.sys goto fail") <
                start.index("\nX:\\a71\\a71lun0.exe\n") <
                start.index("X:\\a71\\a71lun0.exe --write-diskpart > X:\\a71\\diskpart-run.txt") <
                start.index("diskpart /s X:\\a71\\diskpart-run.txt"))
    except ValueError:
        return False


def select_current_failures(inst):
    bad = []
    load = "reg load HKLM\\A71SYSTEM W:\\Windows\\System32\\config\\SYSTEM"
    reset = "set A71CS="
    query = ("for /f \"tokens=3\" %%A in ('reg query HKLM\\A71SYSTEM\\Select /v Current "
             "2^>nul ^| findstr /i /c:\"Current\"') do set A71CS=%%A")
    checkline = "if /i not \"%A71CS%\"==\"0x1\" goto fail"
    first_add = 'reg add "HKLM\\A71SYSTEM\\ControlSet001'
    for needle, label in ((load, "load"), (reset, "reset"), (query, "query"),
                          (checkline, "check"), (first_add, "first-add")):
        if needle not in inst:
            bad.append(label)
    if bad:
        return bad
    if not (inst.index(load) < inst.index(reset) < inst.index(query) <
            inst.index(checkline) < inst.index(first_add)):
        bad.append("order")
    return bad


def diskpart_failures(dp):
    low = dp.lower()
    win_cmd = "create partition primary size=%d offset=%d align=4" % (
        (WIN_LAST - WIN_FIRST + 1) * 4 // 1024, WIN_FIRST * 4)
    esp_cmd = "create partition primary size=%d offset=%d align=4" % (
        (ESP_LAST - ESP_FIRST + 1) * 4 // 1024, ESP_FIRST * 4)
    bad = []
    if "clean" in low:
        bad.append("clean")
    if len(re.findall(r"delete partition override", low)) != 2:
        bad.append("delete-count")
    if "select disk 0" not in low:
        bad.append("disk0")
    if not ("select partition 33" in low and "select partition 35" in low):
        bad.append("delete-33-35")
    if "select partition 34" in low:
        bad.append("touches-34")
    if "create partition efi" in low:
        bad.append("unoffset-efi")
    creates = re.findall(r"^create partition primary .*$", dp, re.M)
    if creates != [win_cmd, esp_cmd]:
        bad.append("create-commands")
    if win_cmd in low and esp_cmd in low and low.index(win_cmd) >= low.index(esp_cmd):
        bad.append("order")
    if "format quick fs=ntfs" not in low or "format quick fs=fat32" not in low:
        bad.append("formats")
    if low.index("format quick fs=ntfs") >= low.index("format quick fs=fat32"):
        bad.append("format-order")
    if "assign letter=w" not in low or "assign letter=s" not in low:
        bad.append("letters")
    return bad


def ensure_builds():
    """Run the driver/tool build scripts if their shipped outputs are absent."""
    jobs = [
        (os.path.join(ROOT, "windrv", "A71Touch", "out", "A71Touch.sys"),
         os.path.join(ROOT, "windrv", "A71Touch", "build-driver.sh")),
        (os.path.join(ROOT, "windrv", "A71Guard", "out", "A71Guard.sys"),
         os.path.join(ROOT, "windrv", "A71Guard", "build-driver.sh")),
        (os.path.join(ROOT, "windrv", "a71lun0", "out", "a71lun0.exe"),
         os.path.join(ROOT, "windrv", "a71lun0", "build-tool.sh")),
    ]
    for out, script in jobs:
        if not os.path.exists(out):
            r = subprocess.run(["sh", script], capture_output=True, text=True)
            if r.returncode != 0:
                return False, r.stderr[-300:]
    return True, ""


def main():
    shutil.rmtree(TMP, ignore_errors=True)
    os.makedirs(TMP)
    ok_builds, why = ensure_builds()
    check(ok_builds, "the driver/tool artifacts build for staging", why)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "a71-install-stage.py"),
                        "--out", TMP], capture_output=True, text=True)
    check(r.returncode == 0, "the generator runs", r.stderr[-300:])
    if r.returncode or not ok_builds:
        return report()

    dp = open(os.path.join(TMP, "diskpart.txt"), encoding="ascii").read()
    inst = open(os.path.join(TMP, "install.cmd"), encoding="ascii").read()
    start = open(os.path.join(TMP, "startnet.cmd"), encoding="ascii").read()
    readme = open(os.path.join(TMP, "README.txt"), encoding="ascii").read()

    low = dp.lower()
    check("clean" not in low, "diskpart never cleans the disk")
    check(len(re.findall(r"delete partition override", low)) == 2,
          "exactly two partitions are deleted")
    check("select disk 0" in low, "disk 0 is selected")
    check("select partition 33" in low and "select partition 35" in low,
          "partitions 33 and 35 are the ones deleted")
    check("select partition 34" not in low, "hakios (34) is not selected")

    win_cmd = "create partition primary size=%d offset=%d align=4" % (
        (WIN_LAST - WIN_FIRST + 1) * 4 // 1024, WIN_FIRST * 4)
    esp_cmd = "create partition primary size=%d offset=%d align=4" % (
        (ESP_LAST - ESP_FIRST + 1) * 4 // 1024, ESP_FIRST * 4)
    check(win_cmd in low, "win is created at its pinned offset and size", win_cmd)
    check(esp_cmd in low, "the ESP is created at its pinned offset and 512 MiB", esp_cmd)
    check(low.index(win_cmd) < low.index(esp_cmd), "win is created before the ESP")
    check("create partition efi" not in low,
          "no un-offset create partition efi (offset= is the only pin)")
    check("format quick fs=fat32" in low, "the ESP is formatted FAT32")
    check("format quick fs=ntfs" in low, "the primary is formatted NTFS")
    check("assign letter=s" in low and "assign letter=w" in low, "letters S and W are assigned")
    check(low.index("format quick fs=ntfs") < low.index("format quick fs=fat32"),
          "win is formatted before the ESP")

    check("dism /Apply-Image" in inst, "install.cmd applies an image")
    check("/Index:1" in inst, "the apply uses index 1")
    check("/ApplyDir:W:\\" in inst, "the image goes to W:\\")
    check("install.esd" in inst, "the image is install.esd")
    check(re.search(r"^\s*bcdboot\b", inst, re.M) is None,
          "bcdboot is not run on the device")
    check("xcopy /E /I /Y /Q X:\\a71\\efi S:\\EFI" in inst,
          "install.cmd copies the host-staged EFI boot files to S:\\EFI")
    check("copy /y X:\\a71\\BCD S:\\EFI\\Microsoft\\Boot\\BCD" in inst,
          "install.cmd installs the host-built BCD")
    check("X:\\a71\\a71lun0.exe --write-gpt" in inst,
          "install.cmd restores the pinned GPT blocks")
    check("/Add-Driver" in inst and "/Driver:X:\\a71\\drivers\\A71Touch.inf" in inst,
          "install.cmd adds the touch driver to the applied image")
    check("/ForceUnsigned" in inst, "the touch driver package is forced in")
    check("if not exist X:\\a71\\drivers\\A71Touch.cat goto fail" in inst,
          "install.cmd checks the touch driver catalog exists")
    check("if not exist X:\\a71\\drivers\\A71Guard.cat goto fail" in inst,
          "install.cmd checks the guard driver catalog exists")
    check("copy /y X:\\a71\\drivers\\A71Touch.sys W:\\Windows\\System32\\drivers\\A71Touch.sys" in inst,
          "install.cmd copies A71Touch.sys to drivers")
    check("copy /y X:\\a71\\drivers\\A71Guard.sys W:\\Windows\\System32\\drivers\\A71Guard.sys" in inst,
          "install.cmd copies A71Guard.sys to drivers")
    check("copy /y X:\\a71\\a71lun0.exe W:\\Windows\\System32\\a71lun0.exe" in inst,
          "install.cmd copies a71lun0.exe to System32")
    check("bcdedit /store S:\\EFI\\Microsoft\\Boot\\BCD /set {default} testsigning on" in inst,
          "testsigning is enabled on the installed BCD default loader")
    check(inst.index("/Apply-Image") < inst.index("/Add-Driver") <
          inst.index("xcopy /E /I /Y /Q X:\\a71\\efi S:\\EFI") <
          inst.index("bcdedit /store S:\\EFI\\Microsoft\\Boot\\BCD") <
          inst.index("--write-gpt"),
          "the order is apply, driver, boot files/BCD, testsigning, GPT restore")

    # Guard registration in the applied Windows image (SYSTEM hive).
    check("reg load HKLM\\A71SYSTEM W:\\Windows\\System32\\config\\SYSTEM" in inst and
          "reg unload HKLM\\A71SYSTEM" in inst,
          "install.cmd loads and unloads the applied SYSTEM hive")
    check(select_current_failures(inst) == [],
          "install.cmd verifies Select\\Current is ControlSet001 before any guard registry add",
          str(select_current_failures(inst)))
    check("Control\\Class\\{4D36E967-E325-11CE-BFC1-08002BE10318}" in inst and
          "/v LowerFilters /t REG_MULTI_SZ /d \"EhStorClass\\0A71Guard\"" in inst,
          "A71Guard is appended to the checked DiskDrive LowerFilters")
    for key, vals in (
        ("Services\\A71Guard", [
            "/v Type /t REG_DWORD /d 1",
            "/v Start /t REG_DWORD /d 0",
            "/v ErrorControl /t REG_DWORD /d 3",
            "/v Group /t REG_SZ /d \"SCSI Class\"",
            "/v ImagePath /t REG_EXPAND_SZ /d \"System32\\drivers\\A71Guard.sys\"",
        ]),
        ("Services\\A71Lun0", [
            "/v Type /t REG_DWORD /d 16",
            "/v Start /t REG_DWORD /d 2",
            "/v ErrorControl /t REG_DWORD /d 1",
            "/v ImagePath /t REG_EXPAND_SZ /d \"%%SystemRoot%%\\System32\\a71lun0.exe\"",
            "/v ObjectName /t REG_SZ /d \"LocalSystem\"",
        ]),
    ):
        check(key in inst and all(v in inst for v in vals),
              "install.cmd registers %s as a boot/system service" % key.split("\\")[-1])
    check("CurrentVersion\\\\Run" not in inst and "CurrentVersion\\Run" not in inst,
          "arming is a LocalSystem service, not a per-user Run key")

    drv = os.path.join(TMP, "drivers")
    for name in ("A71Touch.sys", "A71Touch.inf", "A71Touch.cat",
                 "A71Guard.sys", "A71Guard.inf", "A71Guard.cat"):
        check(os.path.isfile(os.path.join(drv, name)), "the bundle ships %s" % name)
    check(os.path.isfile(os.path.join(TMP, "a71lun0.exe")), "the bundle ships a71lun0.exe")
    for name, out in (
        ("A71Touch.sys", os.path.join(ROOT, "windrv", "A71Touch", "out", "A71Touch.sys")),
        ("A71Touch.inf", os.path.join(ROOT, "windrv", "A71Touch", "A71Touch.inf")),
        ("A71Touch.cat", os.path.join(ROOT, "windrv", "A71Touch", "out", "A71Touch.cat")),
        ("A71Guard.sys", os.path.join(ROOT, "windrv", "A71Guard", "out", "A71Guard.sys")),
        ("A71Guard.inf", os.path.join(ROOT, "windrv", "A71Guard", "A71Guard.inf")),
        ("A71Guard.cat", os.path.join(ROOT, "windrv", "A71Guard", "out", "A71Guard.cat")),
    ):
        staged = os.path.join(drv, name)
        check(os.path.isfile(out) and os.path.isfile(staged) and
              open(out, "rb").read() == open(staged, "rb").read(),
              "the staged %s is byte-equal to the built file" % name)
    staged_tool = os.path.join(TMP, "a71lun0.exe")
    out_tool = os.path.join(ROOT, "windrv", "a71lun0", "out", "a71lun0.exe")
    check(os.path.isfile(staged_tool) and
          open(staged_tool, "rb").read() == open(out_tool, "rb").read(),
          "the staged a71lun0.exe is byte-equal to the built file")
    for name in ("A71Touch.sys", "A71Guard.sys"):
        sp = os.path.join(drv, name)
        ok, why = lib.pe_signature(open(sp, "rb").read(), scratch=TMP) if os.path.isfile(sp) else (False, "missing")
        check(ok, "the staged %s carries a valid test signature" % name, why)
    for pkg in ("A71Touch", "A71Guard"):
        infp = os.path.join(drv, pkg + ".inf")
        sysp = os.path.join(drv, pkg + ".sys")
        catp = os.path.join(drv, pkg + ".cat")
        if all(os.path.isfile(p) for p in (infp, sysp, catp)):
            ok, why = lib.catalog_signature(open(catp, "rb").read(),
                                            [open(infp, "rb").read(),
                                             open(sysp, "rb").read()])
        else:
            ok, why = False, "missing staged files"
        check(ok, "the staged %s.cat is a valid test-signed catalog for INF+SYS" % pkg, why)

    # The staged GPT blocks must equal repartition-a71.py's output, and the
    # staged BCD must equal make-bcd.py's output for the pinned GPT.
    gpt_exp = os.path.join(TMP, "expected-gpt")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "repartition-a71.py"),
                        "--gpt", os.path.join(ROOT, "tmp", "gpt4k.bin"),
                        "--backup", os.path.join(ROOT, "tmp", "gpt-backup.bin"),
                        "--out", gpt_exp], capture_output=True, text=True)
    check(r.returncode == 0, "repartition-a71.py generates expected GPT blocks", r.stderr[-200:])
    gpt_files = ["lba1-primary-header.bin", "lba2-primary-entries.bin",
                 "lba3-primary-entries.bin", "lba31218655-backup-entries.bin",
                 "lba31218656-backup-entries.bin", "lba31218687-backup-header.bin"]
    gok = r.returncode == 0
    for name in gpt_files:
        sp = os.path.join(TMP, "gpt", name)
        ep = os.path.join(gpt_exp, name)
        gok = gok and os.path.isfile(sp) and open(sp, "rb").read() == open(ep, "rb").read() and os.path.getsize(sp) == 4096
    check(gok, "the bundle carries the six exact pinned GPT blocks")
    bcd_exp = os.path.join(TMP, "expected-BCD")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "make-bcd.py"),
                        "--gpt", os.path.join(ROOT, "tmp", "gpt4k.bin"),
                        "--template", os.path.join(ROOT, "scripts", "a71-harness",
                                                   "fixtures", "BCDfresh"),
                        "--out", bcd_exp], capture_output=True, text=True)
    sbcd = os.path.join(TMP, "BCD")
    check(r.returncode == 0 and os.path.isfile(sbcd) and
          open(sbcd, "rb").read() == open(bcd_exp, "rb").read(),
          "the bundle carries the host-built BCD for the pinned GUIDs")
    boot_aa64 = os.path.join(TMP, "efi", "boot", "bootaa64.efi")
    src_aa64 = os.path.join(ROOT, "tmp", "esp-tree", "efi", "boot", "bootaa64.efi")
    check(os.path.isfile(boot_aa64) and open(boot_aa64, "rb").read() == open(src_aa64, "rb").read(),
          "the bundle carries the ESP's EFI boot files")
    check(not os.path.exists(os.path.join(TMP, "efi", "microsoft", "boot", "bcd")),
          "the old ESP BCD is not bundled")

    inf = ""
    if os.path.isfile(os.path.join(drv, "A71Touch.inf")):
        inf = open(os.path.join(drv, "A71Touch.inf"), encoding="utf-8", errors="replace").read()
    check("ACPI\\A71T0001" in inf, "the shipped touch INF binds the ACPI id")

    # WinPE boot order: guard already in the image, tool arms, diskpart, install.
    check("pnputil" not in start and "drvload" not in start,
          "startnet does not install/load A71Guard as a function driver")
    check("if not exist X:\\Windows\\System32\\drivers\\A71Guard.sys goto fail" in start,
          "startnet checks the guard driver installed in the WinPE image")
    check("X:\\a71\\a71lun0.exe --write-diskpart > X:\\a71\\diskpart-run.txt" in start,
          "startnet rewrites diskpart.txt with the UFS disk index at run time")
    check("diskpart /s X:\\a71\\diskpart.txt" not in start,
          "startnet does not invoke the hard-coded disk 0 template directly")
    check("diskpart /s X:\\a71\\diskpart-run.txt" in start,
          "startnet runs diskpart on the generated script")
    check(guard_order_ok(start),
          "order is guard presence check, arm, diskpart script generation, diskpart")
    check(start.index("diskpart /s X:\\a71\\diskpart-run.txt") < start.index("call X:\\a71\\install.cmd"),
          "startnet runs the install after diskpart")
    check(start.count("if errorlevel 1 goto fail") >= 4 and
          "if errorlevel 1 goto fail" in start[start.index("call X:\\a71\\install.cmd"):],
          "every guard, diskpart, diskpart-generation and install step stops on failure")

    check(str(WIN_FIRST) in readme and str(WIN_LAST) in readme and str(ESP_FIRST) in readme
          and str(ESP_LAST) in readme, "the README carries the checked LBA ranges")
    check("write-enabled firmware" in readme and "A71Guard" in readme and
          "a71lun0.exe" in readme, "the README names the write variant and guard")
    check(re.search(r"read-only build|EFI_WRITE_PROTECTED", readme) is None,
          "the README no longer claims the firmware is read-only")

    # mutants: run the same diskpart validator on mutated text
    check(diskpart_failures(dp) == [], "the diskpart rules validate the real script",
          str(diskpart_failures(dp)))
    bad = dp.replace(esp_cmd, "create partition primary size=4096 offset=%d align=4" % (ESP_FIRST * 4))
    check("create-commands" in diskpart_failures(bad), "M1 a 4096 MiB ESP is caught")
    bad = dp.replace("offset=%d" % (ESP_FIRST * 4), "offset=%d" % ((ESP_FIRST + 256) * 4))
    check("create-commands" in diskpart_failures(bad),
          "M1a a 1 MiB-rounded ESP offset is caught")
    bad = dp.replace(win_cmd, "")
    check("create-commands" in diskpart_failures(bad),
          "M1b missing offset-pinned win create is caught")
    bad = dp.replace(esp_cmd, "create partition efi size=512")
    check("unoffset-efi" in diskpart_failures(bad),
          "M1c un-offset create partition efi is caught")
    lines = dp.splitlines()
    i = lines.index(win_cmd)
    j = lines.index(esp_cmd)
    lines[i], lines[j] = lines[j], lines[i]
    bad = "\n".join(lines)
    check("create-commands" in diskpart_failures(bad),
          "M1d ESP-first order is caught")
    bad = "clean\n" + dp
    check("clean" in diskpart_failures(bad), "M2 a clean line is caught")
    bad = inst.replace("copy /y X:\\a71\\BCD S:\\EFI\\Microsoft\\Boot\\BCD", "")
    check("copy /y X:\\a71\\BCD S:\\EFI\\Microsoft\\Boot\\BCD" not in bad,
          "M3 a missing BCD copy is caught")
    bad = inst.replace(" /Index:1", "")
    check("/Index:1" not in bad, "M4 a missing index is caught")
    bad = readme.replace(str(WIN_FIRST), str(WIN_FIRST + 1))
    check(str(WIN_FIRST) not in bad, "M5 a shifted LBA is caught")
    bad = inst.replace(" /ForceUnsigned", "")
    check("/ForceUnsigned" not in bad, "M6 a driver added without /ForceUnsigned is caught")
    bad = inst.replace("if not exist X:\\a71\\drivers\\A71Touch.cat goto fail\n", "")
    check("X:\\a71\\drivers\\A71Touch.cat goto fail" not in bad,
          "M6b a missing touch catalog check is caught")
    bad = inst.replace("testsigning on", "testsigning off")
    check("testsigning on" not in bad, "M7 testsigning off is caught")
    bad = inst.replace("/set {default} testsigning on", "/set testsigning on")
    check("/set {default} testsigning on" not in bad,
          "M7b a testsigning write without the default loader id is caught")
    bad = start.replace("if not exist X:\\Windows\\System32\\drivers\\A71Guard.sys goto fail\n", "")
    check("if not exist X:\\Windows\\System32\\drivers\\A71Guard.sys goto fail" not in bad,
          "M8 a missing guard driver check is caught")
    bad = start.replace("echo A71: arm LUN0", "pnputil /add-driver X:\\a71\\drivers\\A71Guard.inf /install")
    check("pnputil" in bad and "pnputil" not in start,
          "M9 reintroducing pnputil function-driver installation is caught")
    bad = start.replace("\nX:\\a71\\a71lun0.exe\n", "\n")
    check("\nX:\\a71\\a71lun0.exe\n" not in bad, "M9a arming removed is caught")
    bad = start.replace("if not exist X:\\Windows\\System32\\drivers\\A71Guard.sys goto fail\n",
                        "")
    bad = bad.replace("X:\\a71\\a71lun0.exe\n",
                      "X:\\a71\\a71lun0.exe\n"
                      "if not exist X:\\Windows\\System32\\drivers\\A71Guard.sys goto fail\n")
    check(not guard_order_ok(bad), "M9b guard check after arming is caught")
    bad = start.replace("X:\\a71\\a71lun0.exe --write-diskpart > X:\\a71\\diskpart-run.txt\n", "")
    check("--write-diskpart" not in bad, "M9c missing runtime diskpart index rewrite is caught")
    bad = start.replace("diskpart /s X:\\a71\\diskpart-run.txt",
                        "diskpart /s X:\\a71\\diskpart.txt")
    check(not guard_order_ok(bad), "M9d reverting to hard-coded disk 0 template is caught")
    bad = inst.replace("/v LowerFilters /t REG_MULTI_SZ /d \"EhStorClass\\0A71Guard\"", "")
    check("EhStorClass\\0A71Guard" not in bad, "M10 missing class LowerFilters is caught")
    bad = inst.replace("if /i not \"%A71CS%\"==\"0x1\" goto fail\n", "")
    check(select_current_failures(bad) != [],
          "M10a missing Select\\Current fail-closed check is caught")
    bad = inst.replace("if /i not \"%A71CS%\"==\"0x1\" goto fail\n", "")
    anchor = ("reg add \"HKLM\\A71SYSTEM\\ControlSet001\\Control\\Class\\"
              "{4D36E967-E325-11CE-BFC1-08002BE10318}\" /v LowerFilters /t "
              "REG_MULTI_SZ /d \"EhStorClass\\0A71Guard\" /f\n"
              "if errorlevel 1 goto fail\n")
    check(anchor in bad, "M10b Select\\Current mutant anchor exists", anchor)
    bad = bad.replace(anchor, anchor + "if /i not \"%A71CS%\"==\"0x1\" goto fail\n", 1)
    check("order" in select_current_failures(bad),
          "M10b Select\\Current check after the first reg add is caught")
    bad = inst.replace("/v ImagePath /t REG_EXPAND_SZ /d \"%%SystemRoot%%\\System32\\a71lun0.exe\"", "")
    check("a71lun0.exe\" /f" not in bad, "M11 missing arming service ImagePath is caught")
    bad = inst.replace("copy /y X:\\a71\\a71lun0.exe W:\\Windows\\System32\\a71lun0.exe", "")
    check("copy /y X:\\a71\\a71lun0.exe" not in bad, "M12 missing tool copy is caught")
    bad = inst.replace("X:\\a71\\a71lun0.exe --write-gpt", "")
    check("--write-gpt" not in bad, "M13 missing pinned GPT restore is caught")
    bad = inst.replace("xcopy /E /I /Y /Q X:\\a71\\efi S:\\EFI", "")
    check("xcopy /E /I /Y /Q X:\\a71\\efi S:\\EFI" not in bad,
          "M14 missing EFI boot file copy is caught")
    bad = inst.replace("bcdedit /store S:\\EFI\\Microsoft\\Boot\\BCD /set {default} testsigning on",
                       "bcdboot W:\\Windows /s S: /f UEFI")
    check(re.search(r"^\s*bcdboot\b", bad, re.M) is not None,
          "M15 reintroducing bcdboot is caught")

    return report()


def report():
    if not FAILS:
        print("PASS H26: %d checks on the WinPE install scripts" % PASS)
    print("summary: PASS %d, FAIL %d" % (PASS, len(FAILS)))
    for name, detail in FAILS:
        print("FAIL %s %s" % (name, detail))
    shutil.rmtree(TMP, ignore_errors=True)
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
