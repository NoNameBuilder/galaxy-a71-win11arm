#!/usr/bin/env python3
"""Stage the test-signed Windows driver closures for the A71 GPU and WLAN paths.

The Snapdragon 730 Windows BSP tree in vendor/drivers has the GPU (DXKM), SoC,
WLAN, Bluetooth and subsystem drivers, but its original catalogs do not cover
the staged INFs/binaries (several catalogs even name the wrong SoC generation).
This script copies only the files an INF references (SourceDisksFiles,
CopyFiles sections, ServiceBinary, plus the INF itself) into a clean output
tree and generates a deterministic v2 SHA-256 catalog signed with the A71 test
certificate for every package.  It never patches vendor bytes; the INF and
driver binaries copied to the output are byte-equal to vendor/drivers.

Package sets:
  * GPU: GPU0 plus its transitive ACPI _DEP closure in merged10 (MMU/IMM, PEP,
    PMIC, SPMI, SCM, TrEE, PIL, RPEN, DXKM).
  * WLAN/BT: the WLAN and Bluetooth stack plus AMSS/GLINK/UART/PIL extension
    prerequisites bound from merged10.
  * System: every remaining complete ACPI-bound SM7150 peripheral vendor
    package (PMIC GPIO/apps, TLIO GPIO, I2C, SPI, ADC, ACPI button, BAM, cache,
    GPI, shutdown, UCSI, GNSS, cellular, ADSP RPC, audio service, camera,
    touch controller 556A, PEP/MPSS extensions, crash dump injector, FM
    transport, hardware LED, SoC partition and camera ISP).
The files are retained under /a71/drivers/vendor/<package>/ for install.cmd to
add to the offline Windows image with dism /Add-Driver /ForceUnsigned.

Usage:
  scripts/a71-stage-hwdrivers.py --out DIR [--vendor DIR]
"""
import argparse
import os
import re
import shutil
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_VENDOR = ROOT / "vendor" / "drivers"
CATALOG_SCRIPT = ROOT / "scripts" / "a71-catalog.py"
TEST_CERT = ROOT / "windrv" / "test-sign" / "A71-test.cer"
TEST_PVK = ROOT / "windrv" / "test-sign" / "A71-test.pvk"

# Order matters for install.cmd: prerequisites before GPU0.
PACKAGES = [
    {
        "name": "qcpep.wd7150",
        "inf": "Drivers/SOC/PowerManagement/qcpep.wd7150.inf",
        "acpi": ["QCOM1419"],
        "role": "PEP0",
    },
    {
        "name": "qcspmi7150",
        "inf": "Drivers/SOC/SPMI/qcspmi7150.inf",
        "acpi": ["QCOM140C"],
        "role": "SPMI",
    },
    {
        "name": "qcpmic7150",
        "inf": "Drivers/SOC/PMIC/Core/qcpmic7150.inf",
        "acpi": ["QCOM142E"],
        "role": "PMIC",
    },
    {
        "name": "qcscm7150",
        "inf": "Drivers/SOC/System/SCM/qcscm7150.inf",
        "acpi": ["QCOM140B"],
        "role": "SCM0",
    },
    {
        "name": "QcTrEE7150",
        "inf": "Drivers/SOC/TrEE/QcTrEE7150.inf",
        "acpi": ["QCOM1476"],
        "role": "TREE",
    },
    {
        "name": "qciommu7150",
        "inf": "Drivers/SOC/IOMMU/qciommu7150.inf",
        "acpi": ["QCOM149B"],
        "role": "IMM0/IMM1",
    },
    {
        "name": "qcsmmu7150",
        "inf": "Drivers/SOC/SMMU/qcsmmu7150.inf",
        "acpi": ["QCOM1409"],
        "role": "MMU0/MMU1",
    },
    {
        "name": "qcpil7150",
        "inf": "Drivers/SOC/HexagonLoader/qcpil7150.inf",
        "acpi": ["QCOM14DF"],
        "role": "PILC",
    },
    {
        "name": "qcrpen7150",
        "inf": "Drivers/SOC/ResetPower/ResetProtectionEnabler/qcrpen7150.inf",
        "acpi": ["QCOM14E0"],
        "role": "RPEN",
    },
    {
        "name": "qcdx7150",
        "inf": "Drivers/Graphics/DXKM/qcdx7150.inf",
        "acpi": ["QCOM143A"],
        "role": "GPU0",
    },
]

# WLAN/Bluetooth stack bound from merged10 (QWLN/BTH0/UAR4/AMSS and the QCMS
# WLAN child registered by qcsubsys). Order: prerequisites first, WLAN last.
WLAN_PACKAGES = [
    {
        "name": "qcglink7150",
        "inf": "Drivers/SOC/Buses/GLINK/qcglink7150.inf",
        "acpi": ["QCOM148D"],
        "role": "GLNK",
    },
    {
        "name": "qcuart7150",
        "inf": "Drivers/SOC/UART/qcuart7150.inf",
        "acpi": ["QCOM1418"],
        "role": "UAR4/UARD",
    },
    {
        "name": "qcipcrouter7150",
        "inf": "Drivers/Cellular/IPCRouter/qcipcrouter7150.inf",
        "acpi": ["QCOM140E"],
        "role": "IPC0",
    },
    {
        "name": "qcremotefs7150",
        "inf": "Drivers/Cellular/RemoteFS/Normal/qcremotefs7150.inf",
        "acpi": ["QCOM1417"],
        "role": "RFS0",
    },
    {
        "name": "QcTftpKmdf",
        "inf": "Drivers/SOC/Transports/QcTftpKmdf.inf",
        "acpi": ["QCOM148B"],
        "role": "TFTP",
    },
    {
        "name": "qcpdsr",
        "inf": "Drivers/Subsystems/ProtectionDomainServiceRegistry/qcpdsr.inf",
        "acpi": ["QCOM14DC"],
        "role": "PDSR",
    },
    {
        "name": "qcpilEXT7150",
        "inf": "Extensions/HexagonLoader/qcpilEXT7150.inf",
        "acpi": ["QCOM14DF"],
        "role": "PILC-ext",
    },
    {
        "name": "qcsubsys7150",
        "inf": "Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf",
        "acpi": ["QCOM141E", "QCOM1422", "QCOM1423", "QCOM141D"],
        "role": "AMSS/SSDD/CDSP/ADSP",
    },
    {
        "name": "qcbtfmuart7150",
        "inf": "Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf",
        "acpi": ["QCOM1471"],
        "role": "BTH0",
    },
    {
        "name": "qcbtfmuart_ext7150",
        "inf": "Extensions/Bluetooth/qcbtfmuart_ext7150.inf",
        "acpi": ["QCOM1471"],
        "role": "BTH0-ext",
    },
    {
        "name": "qcbtaddvscregistry7150",
        "inf": "Drivers/Bluetooth/AddVSCRegistry/qcbtaddvscregistry7150.inf",
        "acpi": [],
        "role": "BT-radio-registry",
    },
    {
        "name": "qcwlan7150",
        "inf": "Drivers/WLAN/qcwlan7150.inf",
        "acpi": ["QCOM142B"],
        "role": "WLAN",
    },
]

# Remaining ACPI-bound SM7150 platform peripherals whose vendor packages are
# complete in the BSP tree: PMIC GPIO/apps, TLMM GPIO, I2C, SPI, ADC, ACPI
# button, BAM, cache, GPI, shutdown, UCSI, GNSS, cellular, ADSP RPC, audio
# service and camera.  Foundational SoC/PMIC drivers come first.
SYSTEM_PACKAGES = [
    {"name": "qcpmicgpio7150", "inf": "Drivers/SOC/PMIC/GPIO/qcpmicgpio7150.inf", "role": "PM01"},
    {"name": "QcPmicApps7150", "inf": "Drivers/SOC/PMIC/Apps/QcPmicApps7150.inf", "role": "PMAP"},
    {"name": "qcgpio7150", "inf": "Drivers/SOC/GPIO/qcgpio7150.inf", "role": "GIO0"},
    {"name": "qci2c7150", "inf": "Drivers/SOC/I2C/qci2c7150.inf", "role": "I2C"},
    {"name": "qcspi7150", "inf": "Drivers/SOC/SPI/qcspi7150.inf", "role": "SPI"},
    {"name": "qcadc7150", "inf": "Drivers/SOC/VoltageCurrentMonitoring/qcadc7150.inf", "role": "ADC"},
    {"name": "qcabd", "inf": "Drivers/SOC/ACPI/qcabd.inf", "role": "ABD"},
    {"name": "qckmbam7150", "inf": "Drivers/SOC/System/BusAccessModule/qckmbam7150.inf", "role": "BAM"},
    {"name": "qcsyscache7150", "inf": "Drivers/SOC/System/CacheController/qcsyscache7150.inf", "role": "LLC"},
    {"name": "qcgpi7150", "inf": "Drivers/SOC/Buses/GPI/qcgpi7150.inf", "role": "QGP"},
    {"name": "qcshutdownsvc", "inf": "Drivers/Shutdown/qcshutdownsvc.inf", "role": "SSVC"},
    {"name": "qcusbcucsi7150", "inf": "Drivers/USB/UCSI/qcusbcucsi7150.inf", "role": "UCS0"},
    {"name": "qcgnss7150", "inf": "Drivers/GPS/qcgnss7150.inf", "role": "GPS"},
    {"name": "QcLteCoexMgr7150", "inf": "Drivers/Cellular/LteCoexistanceManager/QcLteCoexMgr7150.inf", "role": "COEX"},
    {"name": "qcccidbridge7150", "inf": "Drivers/Cellular/CCID/qcccidbridge7150.inf", "role": "CCID"},
    {"name": "qcdplbridge7150", "inf": "Drivers/Cellular/DPL/qcdplbridge7150.inf", "role": "DPLB"},
    {"name": "qcdatabus7150", "inf": "Drivers/Cellular/DataBus/qcdatabus7150.inf", "role": "DBUS"},
    {"name": "QCDiagBridge", "inf": "Drivers/Cellular/DiagBridge/QCDiagBridge.inf", "role": "QCDB"},
    {"name": "qcdiagcsi7150", "inf": "Drivers/Cellular/DiagCSI/qcdiagcsi7150.inf", "role": "QDCI"},
    {"name": "qcdiagrouter7150", "inf": "Drivers/Cellular/DiagRouter/qcdiagrouter7150.inf", "role": "QDIG"},
    {"name": "qcgsi7150", "inf": "Drivers/Cellular/GSI/qcgsi7150.inf", "role": "GSI"},
    {"name": "qcipa7150", "inf": "Drivers/Cellular/IPA/qcipa7150.inf", "role": "IPA"},
    {"name": "qcmbrg7150", "inf": "Drivers/Cellular/ModemBridge/qcmbrg7150.inf", "role": "MBRG"},
    {"name": "qcremoteat7150", "inf": "Drivers/Cellular/RemoteAT/qcremoteat7150.inf", "role": "RMAT"},
    {"name": "qcrevrmnet7150", "inf": "Drivers/Cellular/RevRmnet/qcrevrmnet7150.inf", "role": "RVRM"},
    {"name": "qcrmnetbridge7150", "inf": "Drivers/Cellular/RmNetBridge/qcrmnetbridge7150.inf", "role": "RMNT"},
    {"name": "qcadsprpc7150", "inf": "Drivers/Audio/RPC/ADSPRPC/qcadsprpc7150.inf", "role": "ARPC"},
    {"name": "qcadsprpcd7150", "inf": "Drivers/Audio/RPC/ADSPRPCD/qcadsprpcd7150.inf", "role": "ARPD"},
    {"name": "AudioService7150", "inf": "Drivers/Audio/Orientation/AudioService7150.inf", "role": "AUDS"},
    {"name": "qccamplatform7150", "inf": "Drivers/Camera/Platform/qccamplatform7150.inf", "role": "CAMP"},
    {"name": "qccammipicsi7150", "inf": "Drivers/Camera/MIPICSI/qccammipicsi7150.inf", "role": "MPCS"},
    {"name": "qccamjpege7150", "inf": "Drivers/Camera/JPEGEncoder/qccamjpege7150.inf", "role": "JPGE"},
    {"name": "fingertips556a", "inf": "fingertips556a/FingerTipS556A.inf", "role": "TSC1"},
    {"name": "qcpepextension7150", "inf": "Extensions/PowerManagement/qcpepextension7150.inf", "role": "PEP0-ext"},
    {"name": "qcsubsys_ext_mpss7150", "inf": "Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf", "role": "AMSS-ext"},
    {"name": "qccdi7150", "inf": "Drivers/SOC/ResetPower/CrashDumpInjector/qccdi7150.inf", "role": "CDI"},
    {"name": "qcfmtransport7150", "inf": "Drivers/FMRadio/qcfmtransport7150.inf", "role": "FMSL"},
    {"name": "qcfmtransportextension7150", "inf": "Extensions/FMRadio/qcfmtransportextension7150.inf", "role": "FMSL-ext"},
    {"name": "qchwnled7150", "inf": "Drivers/SOC/LED/qchwnled7150.inf", "role": "HWN0"},
    {"name": "QcSOCPartition", "inf": "Drivers/SOC/Provisioning/QcSOCPartition.inf", "role": "SOCP"},
    {"name": "qccamisp7150", "inf": "Drivers/Camera/ISP/qccamisp7150.inf", "role": "VFE0"},
]

ALL_PACKAGES = PACKAGES + WLAN_PACKAGES + SYSTEM_PACKAGES

PE_ARM64 = 0xAA64


def decode_inf(raw):
    if raw[:2] == b"\xff\xfe":
        return raw.decode("utf-16")
    if raw[:2] == b"\xfe\xff":
        return raw.decode("utf-16")
    return raw.decode("utf-8", "replace")


def parse_inf(raw):
    """Return catalog, referenced files, CopyFiles files and ServiceBinary names."""
    text = decode_inf(raw)
    lines = [raw_line.split(";", 1)[0].strip() for raw_line in text.splitlines()]
    copy_sections = set()
    direct_copy = []
    section = None
    for line in lines:
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1].strip().lower()
            continue
        if "=" not in line:
            continue
        lhs, rhs = (part.strip() for part in line.split("=", 1))
        if lhs.lower() != "copyfiles":
            continue
        for token in rhs.split(","):
            token = token.strip().strip('"')
            if not token:
                continue
            if token.startswith("@"):
                name = token[1:].strip()
                if name:
                    direct_copy.append(name)
            else:
                copy_sections.add(token.lower())

    catalog = None
    refs = []
    binaries = []
    seen_names = set()

    def add_ref(name):
        name = name.strip().strip('"').lstrip("@")
        if not name:
            return
        if name.lower() not in seen_names:
            seen_names.add(name.lower())
            refs.append(name)

    for name in direct_copy:
        add_ref(name)
    section = None
    for line in lines:
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1].strip().lower()
            continue
        if section and (section == "sourcedisksfiles" or
                        section.startswith("sourcedisksfiles.")):
            if "=" in line:
                add_ref(line.split("=", 1)[0].strip())
            continue
        if section and section in copy_sections:
            token = line.split("=", 1)[0].split(",", 1)[0].strip()
            add_ref(token)
            continue
        if "=" not in line:
            continue
        lhs, rhs = (part.strip() for part in line.split("=", 1))
        if lhs.lower().startswith("catalogfile"):
            if catalog and catalog != rhs.strip().strip('"'):
                raise ValueError("INF has multiple CatalogFile entries")
            catalog = rhs.strip().strip('"')
            continue
        if lhs.lower() == "servicebinary":
            binary = rhs.strip().strip('"').replace("/", "\\")
            binaries.append(binary.rsplit("\\", 1)[-1])
    if not catalog:
        raise ValueError("INF has no CatalogFile")
    if "/" in catalog or "\\" in catalog or not catalog.lower().endswith(".cat"):
        raise ValueError("unsafe CatalogFile name: %r" % catalog)
    for name in refs:
        if not name or "/" in name or "\\" in name or name in (".", ".."):
            raise ValueError("unsupported INF file reference: %r" % name)
    refs_lower = {r.lower() for r in refs}
    package_binaries = [b for b in binaries if b.lower() in refs_lower]
    return {"catalog": catalog, "refs": refs,
            "binaries": package_binaries, "all_binaries": binaries}


def pe_machine(data):
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    if pe + 6 > len(data) or data[pe:pe + 4] != b"PE\0\0":
        return None
    return struct.unpack_from("<H", data, pe + 4)[0]


def package_sources(vendor, pkg):
    """Resolve an INF's source folder and the exact case-insensitive file map."""
    inf_path = Path(vendor) / pkg["inf"]
    src_dir = inf_path.parent
    if not inf_path.is_file():
        raise ValueError("missing INF: %s" % inf_path)
    raw = inf_path.read_bytes()
    parsed = parse_inf(raw)
    files = {}
    for candidate in src_dir.iterdir():
        if candidate.is_file():
            files[candidate.name.lower()] = candidate
    wanted = [inf_path.name]
    for name in parsed["refs"]:
        actual = files.get(name.lower())
        if actual is None:
            raise ValueError("%s references missing file %s" % (pkg["name"], name))
        wanted.append(actual.name)
    # Deduplicate case-insensitively, preserving INF first then sorted refs.
    seen = set()
    out = []
    for name in wanted:
        actual = files.get(name.lower())
        if actual is None:
            raise ValueError("%s missing package file %s" % (pkg["name"], name))
        if actual.name.lower() not in seen:
            seen.add(actual.name.lower())
            out.append(actual)
    # A package ServiceBinary that is copied by the INF must exist and be an
    # ARM64 PE image.  ServiceBinary entries naming inbox binaries (WUDFRd.sys,
    # svchost.exe) are not package files and are left to Windows.
    for binary in parsed["binaries"]:
        actual = files.get(binary.lower())
        if binary.lower() not in seen:
            continue
        machine = pe_machine(actual.read_bytes())
        if machine != PE_ARM64:
            raise ValueError("%s ServiceBinary %s machine %r is not ARM64" %
                             (pkg["name"], binary, machine))
    return inf_path, raw, parsed, out


def stage_package(vendor, pkg, dest_root):
    inf_path, inf_raw, parsed, sources = package_sources(vendor, pkg)
    dest = Path(dest_root) / pkg["name"]
    if dest.exists():
        shutil.rmtree(dest)
    dest.mkdir(parents=True)
    for src in sources:
        data = src.read_bytes()
        if src.name.lower() == inf_path.name.lower():
            if data != inf_raw:
                raise ValueError("%s INF changed while staging" % pkg["name"])
        (dest / src.name).write_bytes(data)
    catalog = parsed["catalog"]
    files = sorted((p for p in dest.iterdir() if p.is_file() and
                    p.name.lower() != catalog.lower()), key=lambda p: p.name.lower())
    cmd = [sys.executable, str(CATALOG_SCRIPT), "--out", str(dest / catalog),
           "--cert", str(TEST_CERT), "--pvk", str(TEST_PVK)]
    for file in files:
        cmd += ["--file", str(file)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError("catalog generation failed for %s: %s" %
                           (pkg["name"], (r.stderr or r.stdout).strip()))
    return {
        "name": pkg["name"],
        "inf": inf_path.name,
        "catalog": catalog,
        "files": [p.name for p in files],
    }


def stage_all(out, vendor=DEFAULT_VENDOR):
    out = Path(out)
    vendor = Path(vendor)
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)
    results = []
    for pkg in ALL_PACKAGES:
        results.append(stage_package(vendor, pkg, out))
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--vendor", default=str(DEFAULT_VENDOR))
    a = ap.parse_args()
    try:
        results = stage_all(a.out, a.vendor)
    except (OSError, ValueError, RuntimeError) as e:
        sys.stderr.write("a71-stage-hwdrivers: %s\n" % e)
        return 1
    for row in results:
        print("staged %-13s %s (%d files, %s)" %
              (row["name"], row["inf"], len(row["files"]), row["catalog"]))
    print("staged %d GPU, WLAN/BT and system driver packages -> %s" %
          (len(results), a.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
