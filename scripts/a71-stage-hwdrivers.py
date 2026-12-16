#!/usr/bin/env python3
"""Stage the test-signed Windows driver closure for the A71 GPU/display path.

The Snapdragon 730 Windows BSP tree in vendor/drivers has the GPU (DXKM) and
SoC drivers, but its original catalogs do not cover the staged INFs/binaries.
This script copies only the files an INF references (SourceDisksFiles) plus
the INF itself into a clean output tree and generates a deterministic v2
SHA-256 catalog signed with the A71 test certificate for every package.  It
never patches vendor bytes; the INF and driver binaries copied to the output
are byte-equal to vendor/drivers.

Package set: GPU0 plus every device in GPU0's ACPI _DEP closure (merged10),
so Windows can bind and start the IOMMU/SMMU/SoC prerequisites before DXKM.
The file is retained under /a71/drivers/vendor/<package>/ for install.cmd to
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

PE_ARM64 = 0xAA64


def decode_inf(raw):
    if raw[:2] == b"\xff\xfe":
        return raw.decode("utf-16")
    if raw[:2] == b"\xfe\xff":
        return raw.decode("utf-16")
    return raw.decode("utf-8", "replace")


def parse_inf(raw):
    """Return catalog name, SourceDisksFiles entries and ServiceBinary files."""
    text = decode_inf(raw)
    catalog = None
    refs = []
    binaries = []
    section = None
    for raw_line in text.splitlines():
        line = raw_line.split(";", 1)[0].strip()
        if not line:
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1].strip().lower()
            continue
        if "=" not in line:
            continue
        lhs, rhs = (part.strip() for part in line.split("=", 1))
        if lhs.lower() == "catalogfile":
            catalog = rhs.strip().strip('"')
            continue
        if section and section.startswith("sourcedisksfiles"):
            name = lhs.strip().strip('"')
            if name:
                refs.append(name)
            continue
        if lhs.lower() == "servicebinary":
            binary = rhs.strip().strip('"').replace("/", "\\")
            binaries.append(binary.rsplit("\\", 1)[-1])
    if not catalog:
        raise ValueError("INF has no CatalogFile")
    if "/" in catalog or "\\" in catalog or not catalog.lower().endswith(".cat"):
        raise ValueError("unsafe CatalogFile name: %r" % catalog)
    for name in refs:
        if not name or "/" in name.replace("\\", "/").strip("/") or \
                "\\" in name or name in (".", ".."):
            raise ValueError("unsupported SourceDisksFiles path: %r" % name)
    return {"catalog": catalog, "refs": refs, "binaries": binaries}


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
    # Every ServiceBinary must exist and be an ARM64 PE image.
    for binary in parsed["binaries"]:
        actual = files.get(binary.lower())
        if actual is None:
            raise ValueError("%s ServiceBinary %s missing" % (pkg["name"], binary))
        if binary.lower() not in seen:
            seen.add(binary.lower())
            out.append(actual)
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
    for pkg in PACKAGES:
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
    print("staged %d GPU/display dependency packages -> %s" %
          (len(results), a.out))
    return 0


if __name__ == "__main__":
    sys.exit(main())
