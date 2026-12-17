#!/usr/bin/env python3
"""Write the WinPE scripts for the A71 install, from the checked plan.

Everything here is derived from the same constants as the GPT bytes
(scripts/repartition-a71.py, checked by H20), so the diskpart sizes cannot
drift away from the table that the firmware will be pinned to:

    win      20,937,474 .. 31,087,582   39,648 MiB
    winpe    31,087,583 .. 31,218,654      512 MiB   (the ESP)

The scripts never call `clean`: partitions 1-34 (Android, modem, efs, ...) must
stay exactly as they are. Only 33 and 35 are deleted, then recreated inside
the same region.

    scripts/a71-install-stage.py --out DIR [--media X:\\a71]

Outputs in DIR: startnet.cmd, diskpart.txt, install.cmd, README.txt,
a71lun0.exe, drivers/ (A71Touch, A71Guard, and vendor/ with the test-signed
GPU0 ACPI _DEP driver closure), gpt/ (the six pinned GPT blocks),
BCD (host-built with make-bcd.py) and efi/ (the phone's boot files).
"""
import argparse
import importlib.util
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# from scripts/repartition-a71.py / H20
BLOCK = 4096
WIN_FIRST = 20937474
WIN_LAST = 31087582
ESP_FIRST = 31087583
ESP_LAST = 31218654
ESP_MIB = (ESP_LAST - ESP_FIRST + 1) * BLOCK // (1 << 20)
WIN_MIB = (WIN_LAST - WIN_FIRST + 1) * BLOCK // (1 << 20)
# diskpart offset= is in kilobytes; the table is pinned in 4096-byte blocks.
WIN_OFFSET_KB = WIN_FIRST * BLOCK // 1024
ESP_OFFSET_KB = ESP_FIRST * BLOCK // 1024

DISKPART = """\
rem A71: delete only the WinPE payload partition and the Windows partition,
rem then put them back at the pinned LBAs. Never touch partitions 1-32 or
rem 34 (Android, modem, efs, hakios). The disk is not 1 MiB aligned, so the
rem explicit offset plus align=4 keeps diskpart from rounding to a 1 MiB
rem boundary; --write-gpt later restores the exact GPT entries (including
rem the ESP type/name and win's extra 221 trailing blocks).
select disk 0
select partition 33
delete partition override
select partition 35
delete partition override
rem win: LBA {wfirst}..{wlast}, offset {woff} KB, {wmib} MiB
create partition primary size={wmib} offset={woff} align=4
format quick fs=ntfs label="WIN"
assign letter=W
rem ESP: LBA {efirst}..{elast}, offset {eoff} KB, {esp} MiB
create partition primary size={esp} offset={eoff} align=4
format quick fs=fat32 label="ESP"
assign letter=S
exit
""".format(esp=ESP_MIB, win=WIN_MIB, woff=WIN_OFFSET_KB, eoff=ESP_OFFSET_KB,
           wfirst=WIN_FIRST, wlast=WIN_LAST, wmib=WIN_MIB,
           efirst=ESP_FIRST, elast=ESP_LAST)

INSTALL = """\
@echo off
rem Runs inside WinPE, after diskpart.txt. {media} is where install.esd lives.
dism /Apply-Image /ImageFile:{media}\\install.esd /Index:1 /ApplyDir:W:\\
if errorlevel 1 goto fail
rem the drivers carry test signatures: testsigning is required for them to load
if not exist X:\\a71\\drivers\\A71Touch.inf goto fail
if not exist X:\\a71\\drivers\\A71Touch.sys goto fail
if not exist X:\\a71\\drivers\\A71Touch.cat goto fail
dism /Image:W:\\ /Add-Driver /Driver:X:\\a71\\drivers\\A71Touch.inf /ForceUnsigned
if errorlevel 1 goto fail
copy /y X:\\a71\\drivers\\A71Touch.sys W:\\Windows\\System32\\drivers\\A71Touch.sys
if errorlevel 1 goto fail
{vendor_drivers}
rem A71Guard is the boot-start DiskDrive lower filter and a71lun0 arms it
if not exist X:\\a71\\drivers\\A71Guard.sys goto fail
if not exist X:\\a71\\drivers\\A71Guard.cat goto fail
if not exist X:\\a71\\a71lun0.exe goto fail
copy /y X:\\a71\\drivers\\A71Guard.sys W:\\Windows\\System32\\drivers\\A71Guard.sys
if errorlevel 1 goto fail
copy /y X:\\a71\\a71lun0.exe W:\\Windows\\System32\\a71lun0.exe
if errorlevel 1 goto fail
reg load HKLM\\A71SYSTEM W:\\Windows\\System32\\config\\SYSTEM
if errorlevel 1 goto fail
rem fail closed unless the applied image's current control set is ControlSet001
set A71CS=
for /f "tokens=3" %%A in ('reg query HKLM\\A71SYSTEM\\Select /v Current 2^>nul ^| findstr /i /c:"Current"') do set A71CS=%%A
if /i not "%A71CS%"=="0x1" goto fail
rem the checked Win11 image has LowerFilters=EhStorClass; keep it before A71Guard
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Control\\Class\\{{4D36E967-E325-11CE-BFC1-08002BE10318}}" /v LowerFilters /t REG_MULTI_SZ /d "EhStorClass\\0A71Guard" /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Guard" /v Type /t REG_DWORD /d 1 /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Guard" /v Start /t REG_DWORD /d 0 /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Guard" /v ErrorControl /t REG_DWORD /d 3 /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Guard" /v Group /t REG_SZ /d "SCSI Class" /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Guard" /v ImagePath /t REG_EXPAND_SZ /d "System32\\drivers\\A71Guard.sys" /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Guard" /v DisplayName /t REG_SZ /d "Galaxy A71 UFS write guard" /f
if errorlevel 1 goto fail
rem auto-start helper verifies LUN0's GPT and arms the guard window as LocalSystem
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Lun0" /v Type /t REG_DWORD /d 16 /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Lun0" /v Start /t REG_DWORD /d 2 /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Lun0" /v ErrorControl /t REG_DWORD /d 1 /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Lun0" /v ImagePath /t REG_EXPAND_SZ /d "%%SystemRoot%%\\System32\\a71lun0.exe" /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Lun0" /v ObjectName /t REG_SZ /d "LocalSystem" /f
if errorlevel 1 goto fail
reg add "HKLM\\A71SYSTEM\\ControlSet001\\Services\\A71Lun0" /v DisplayName /t REG_SZ /d "Galaxy A71 LUN0 guard arming" /f
if errorlevel 1 goto fail
reg unload HKLM\\A71SYSTEM
if errorlevel 1 goto fail
rem boot files and BCD are built on the host: no bcdboot on the device
if not exist X:\\a71\\efi\\boot\\bootaa64.efi goto fail
if not exist X:\\a71\\BCD goto fail
xcopy /E /I /Y /Q X:\\a71\\efi S:\\EFI
if errorlevel 1 goto fail
copy /y X:\\a71\\BCD S:\\EFI\\Microsoft\\Boot\\BCD
if errorlevel 1 goto fail
bcdedit /store S:\\EFI\\Microsoft\\Boot\\BCD /set {{default}} testsigning on
if errorlevel 1 goto fail
rem restore the exact pinned GPT table diskpart's create/format replaced
if not exist X:\\a71\\gpt\\lba1-primary-header.bin goto fail
X:\\a71\\a71lun0.exe --write-gpt
if errorlevel 1 goto fail
echo A71: Windows 11 applied to W:, guard registered, pinned GPT and boot files on S:
goto end
:fail
echo A71: install failed, nothing else was touched
exit /b 1
:end
exit /b 0
""".format(media="{media}", vendor_drivers="{vendor_drivers}")

STARTNET = """\
@echo off
wpeinit
echo A71: guard driver (installed in the WinPE image registry)
if not exist X:\\Windows\\System32\\drivers\\A71Guard.sys goto fail
if not exist X:\\a71\\a71lun0.exe goto fail
echo A71: arm LUN0
X:\\a71\\a71lun0.exe
if errorlevel 1 goto fail
echo A71: diskpart
X:\\a71\\a71lun0.exe --write-diskpart > X:\\a71\\diskpart-run.txt
if errorlevel 1 goto fail
diskpart /s X:\\a71\\diskpart-run.txt
if errorlevel 1 goto fail
echo A71: apply
call X:\\a71\\install.cmd
if errorlevel 1 goto fail
goto end
:fail
echo A71: guard or diskpart failed, nothing else was touched
:end
"""

README = """\
A71 WinPE bundle
================

This directory is already inside boot.wim as \\a71, together with
\\a71\\drivers (A71Touch and A71Guard, each with a test-signed .cat catalog).
Put install.esd from tmp/uup/media on the volume WinPE reads, and tell
install.cmd its drive letter with --media.

drivers/vendor/ carries the SM7150 BSP GPU0 dependency closure (qcpep,
qcspmi, qcpmic, qcscm, QcTrEE, qciommu, qcsmmu, qcpil, qcrpen, qcdx), the
WLAN/Bluetooth stack (qcglink, qcuart, qcipcrouter, qcremotefs, QcTftpKmdf,
qcpdsr, qcpilEXT, qcsubsys, qcbtfmuart + ext, qcbtaddvscregistry, qcwlan)
and all remaining complete ACPI-bound peripheral vendor packages (PMIC
GPIO/apps, GPIO, I2C, SPI, ADC, ABD, BAM, cache, GPI, shutdown, UCSI, GNSS,
cellular, ADSP RPC, audio service, camera + ISP, touch 556A, PEP/MPSS
extensions, crash dump injector, FM transport, hardware LED, SoC partition),
including Bluetooth firmware TLVs/BINs and WLAN bdwlan/WLANMDSP/Data.msc.
Its INFs and binaries are byte-equal to vendor/drivers; each package catalog
is re-signed with the A71 test certificate because the BSP catalogs do not
cover the staged bytes. install.cmd adds every package to W: with dism
/Add-Driver.

This bundle uses the write-enabled firmware variant
(scripts/build-a71-fd.py --write), whose UEFI write path is bounded to the same
four GPT ranges as Windows-side A71Guard. Before bootmgfw runs, that firmware
patches the old ESP BCD so testsigning is enabled for the WinPE guard driver.

Order: startnet.cmd (A71Guard is already installed in the WinPE SYSTEM hive
and loaded at boot) -> a71lun0.exe checks the GPT and arms LUN0's window ->
a71lun0.exe --write-diskpart turns diskpart.txt into diskpart-run.txt with
the UFS disk's real index -> diskpart (partition 33 + 35 only, win then ESP
at the pinned offsets) ->
install.cmd (dism apply, drivers, boot-start guard service registration, host
BCD + EFI boot files, testsigning, a71lun0.exe --write-gpt restores the six
pinned GPT blocks). No bcdboot runs on the device. The ESP is {esp} MiB at LBA
{efirst}..{elast}; win is {wmib} MiB at LBA {wfirst}..{wlast}.
""".format(esp=ESP_MIB, efirst=ESP_FIRST, elast=ESP_LAST,
           wmib=WIN_MIB, wfirst=WIN_FIRST, wlast=WIN_LAST)


def load_hwdrivers():
    path = os.path.join(ROOT, "scripts", "a71-stage-hwdrivers.py")
    spec = importlib.util.spec_from_file_location("a71_stage_hwdrivers", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def render_vendor_drivers(results):
    lines = [
        "rem GPU0 ACPI _DEP and WLAN/BT stack from the SM7150 Windows BSP (test-signed catalogs)",
    ]
    for row in results:
        base = "X:\\a71\\drivers\\vendor\\%s" % row["name"]
        inf = base + "\\" + row["inf"]
        cat = base + "\\" + row["catalog"]
        lines.extend([
            "if not exist %s goto fail" % inf,
            "if not exist %s goto fail" % cat,
            "dism /Image:W:\\ /Add-Driver /Driver:%s /ForceUnsigned" % inf,
            "if errorlevel 1 goto fail",
        ])
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--media", default="Y:")
    a = ap.parse_args()

    os.makedirs(a.out, exist_ok=True)

    # Ship the built drivers next to the scripts so install.cmd can add them
    # to the applied image, and the guard tool at \\a71\\a71lun0.exe.
    dest = os.path.join(a.out, "drivers")
    os.makedirs(dest, exist_ok=True)
    for name in ("A71Touch", "A71Guard"):
        drv = os.path.join(ROOT, "windrv", name)
        sysfile = os.path.join(drv, "out", name + ".sys")
        if os.path.exists(sysfile):
            shutil.copy(sysfile, dest)
            shutil.copy(os.path.join(drv, name + ".inf"), dest)
            catfile = os.path.join(drv, "out", name + ".cat")
            if os.path.exists(catfile):
                shutil.copy(catfile, dest)
    tool = os.path.join(ROOT, "windrv", "a71lun0", "out", "a71lun0.exe")
    if os.path.exists(tool):
        shutil.copy(tool, a.out)

    # Vendor SM7150 BSP closure for GPU0's ACPI _DEP (test-signed catalogs).
    hwdrivers = load_hwdrivers()
    try:
        hw_results = hwdrivers.stage_all(os.path.join(dest, "vendor"))
    except (OSError, ValueError, RuntimeError) as e:
        sys.stderr.write("a71-install-stage: vendor drivers: %s\n" % e)
        return 1
    vendor_block = render_vendor_drivers(hw_results)

    # Pinned GPT blocks (the same six blocks repartition-a71.py and H20 check).
    gpt_dir = os.path.join(a.out, "gpt")
    shutil.rmtree(gpt_dir, ignore_errors=True)
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "repartition-a71.py"),
                        "--gpt", os.path.join(ROOT, "tmp", "gpt4k.bin"),
                        "--backup", os.path.join(ROOT, "tmp", "gpt-backup.bin"),
                        "--out", gpt_dir], capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stdout + r.stderr)
        return 1

    # Host-built BCD for the pinned disk/win/winpe GUIDs.
    r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "make-bcd.py"),
                        "--gpt", os.path.join(ROOT, "tmp", "gpt4k.bin"),
                        "--template", os.path.join(ROOT, "scripts", "a71-harness",
                                                   "fixtures", "BCDfresh"),
                        "--out", os.path.join(a.out, "BCD")],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(r.stdout + r.stderr)
        return 1

    # The boot files from the phone's ESP, minus its old BCD.
    efi_src = os.path.join(ROOT, "tmp", "esp-tree", "efi")
    efi_dst = os.path.join(a.out, "efi")
    shutil.rmtree(efi_dst, ignore_errors=True)
    shutil.copytree(efi_src, efi_dst)
    old_bcd = os.path.join(efi_dst, "microsoft", "boot", "bcd")
    if os.path.exists(old_bcd):
        os.remove(old_bcd)

    with open(os.path.join(a.out, "diskpart.txt"), "w", newline="\r\n") as f:
        f.write(DISKPART)
    with open(os.path.join(a.out, "install.cmd"), "w", newline="\r\n") as f:
        f.write(INSTALL.replace("{media}", a.media).replace(
            "{vendor_drivers}", vendor_block))
    with open(os.path.join(a.out, "startnet.cmd"), "w", newline="\r\n") as f:
        f.write(STARTNET)
    with open(os.path.join(a.out, "README.txt"), "w", newline="\r\n") as f:
        f.write(README)

    print("wrote %s: startnet.cmd diskpart.txt install.cmd README.txt BCD gpt/ efi/ drivers/" % a.out)
    print("  ESP %d MiB (%d..%d), win %d MiB (%d..%d)" % (
        ESP_MIB, ESP_FIRST, ESP_LAST, WIN_MIB, WIN_FIRST, WIN_LAST))
    return 0


if __name__ == "__main__":
    sys.exit(main())
