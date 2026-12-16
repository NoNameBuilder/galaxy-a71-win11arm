"""H6: the ACPI tables in the built FD are the audited ones, and UFS0 stays passive.

Checks on the real FD:

  - exactly DSDT, APIC, FACP, FACS, GTDT, PPTT (no IORT/CSRT/DBG2/MCFG);
  - every table has a valid length field; the ones ACPI checksums must sum to 0;
    FACP is exempt because AcpiPlatformDxe recomputes it at install time (asserted);
  - the DSDT bytes equal a fresh iasl build of the package source, after copying
    the compiler revision stamp the image was built with (that field is iasl's
    own version and carries nothing for the device);
  - the UFS0 device has no GpioIo/GpioInt, no _DEP, no reset method, and SOSI keeps
    its "no SMEM" value. A hardware reset would clear the power-on write protection.

--self-test flips one DSDT byte, adds a table, and injects a reset GPIO into a
DSDT text copy; each must be rejected.
"""

import os
import re
import shutil
import struct
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

DIR = os.path.join(lib.PKG, "AcpiFull")
ASL = os.path.join(DIR, "DSDT_A71_FULL_P5_USB.asl")
TMP = os.path.join(lib.PROJECT, "tmp", "harness-h6")
EXPECTED = {b"DSDT", b"APIC", b"FACP", b"FACS", b"GTDT", b"PPTT"}
# FACP is not listed: AcpiPlatformDxe recomputes its checksum at install time (checked below)
CHECKSUMMED = {b"DSDT", b"APIC", b"GTDT", b"PPTT"}


def device_block(dsl, name):
    """Text of Device (name) { ... } with balanced braces."""
    m = re.search(r"Device\s*\(%s\)\s*\{" % re.escape(name), dsl)
    if not m:
        return None
    i = m.end() - 1
    depth = 0
    for j in range(i, len(dsl)):
        if dsl[j] == "{":
            depth += 1
        elif dsl[j] == "}":
            depth -= 1
            if depth == 0:
                return dsl[i:j + 1]
    return None


def dsdt_text_rules(dsl):
    fails = []
    ufs = device_block(dsl, "UFS0")
    if ufs is None:
        return ["no Device (UFS0) in the DSDT"]
    for bad in ("GpioIo", "GpioInt", "_DEP", "_RST", "Name (RES", "Method (RST"):
        if bad in ufs:
            fails.append("UFS0 exposes %s" % bad)
    m = re.search(r"Name\s*\(SOSI,\s*(0x[0-9A-Fa-f]+)\)", dsl)
    if not m:
        fails.append("SOSI is not a plain name")
    elif int(m.group(1), 16) != 0xFFFFFFFFFFFFFFFE:
        fails.append("SOSI is %s, expected 0xFFFFFFFFFFFFFFFE" % m.group(1))
    for want in ("PEP0", "GIO0", "ADC2", "SPMI"):
        if not re.search(r"Device\s*\(%s\)" % want, dsl):
            fails.append("device %s is missing" % want)
    return fails


def compile_dsdt(workdir):
    os.makedirs(workdir, exist_ok=True)
    out = os.path.join(workdir, "dsdt")
    r = subprocess.run(["iasl", "-p", out, ASL], capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("iasl failed: %s" % r.stderr[-400:])
    return open(out + ".aml", "rb").read()


def stamp_compiler_revision(aml, revision):
    """Copy the compiler revision (AML header 0x20..0x23) and fix the checksum.

    iasl writes its own version there, so an image built by 20251212 and a host
    running 20260930 differ in four bytes although the AML is identical. That
    stamp carries no meaning for the device; everything else must still match.
    """
    if len(aml) < 36 or aml[:4] != b"DSDT":
        return aml
    buf = bytearray(aml)
    buf[32:36] = revision
    buf[9] = 0
    buf[9] = (-sum(buf)) & 0xFF
    return bytes(buf)


def disassemble(aml, workdir):
    os.makedirs(workdir, exist_ok=True)
    p = os.path.join(workdir, "table")
    with open(p + ".aml", "wb") as f:
        f.write(aml)
    subprocess.run(["iasl", "-d", "-p", p, p + ".aml"], capture_output=True)
    return open(p + ".dsl", encoding="utf-8", errors="replace").read()


def run(tables, expected_dsdt=None, dsl=None):
    fails = []
    sigs = [s for s, _ in tables]
    if set(sigs) != EXPECTED:
        fails.append("table set %r" % [s.decode("latin-1") for s in sigs])
    for sig, t in tables:
        if len(t) < 36 or struct.unpack_from("<I", t, 4)[0] != len(t):
            fails.append("%s length field" % sig.decode("latin-1"))
            continue
        if sig in CHECKSUMMED and (sum(t) & 0xFF) != 0:
            fails.append("%s checksum 0x%02x" % (sig.decode("latin-1"), sum(t) & 0xFF))
        if sig in (b"IORT", b"CSRT", b"DBG2", b"MCFG"):
            fails.append("%s must not be shipped" % sig.decode("latin-1"))
    found = dict((s, t) for s, t in tables)
    if expected_dsdt is not None:
        if found.get(b"DSDT") != expected_dsdt:
            fails.append("DSDT bytes differ from the iasl build of the source")
    if dsl is not None:
        fails.extend(dsdt_text_rules(dsl))
    if not os.path.isfile(os.path.join(lib.UEFI,
                                       "Mu_Basecore/MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatform.c")):
        fails.append("AcpiPlatformDxe source is gone: FACP would stay unchecked")
    else:
        with open(os.path.join(lib.UEFI,
                               "Mu_Basecore/MdeModulePkg/Universal/Acpi/AcpiPlatformDxe/AcpiPlatform.c"),
                  encoding="utf-8", errors="replace") as f:
            src = f.read()
        if "AcpiPlatformChecksum" not in src or "CalculateCheckSum8" not in src:
            fails.append("AcpiPlatformDxe no longer computes table checksums")
    return fails


def main():
    fb = open(lib.FD, "rb").read()
    fv, files = lib.load_image(fb)
    tables = lib.acpi_tables(files)
    shutil.rmtree(TMP, ignore_errors=True)
    expected = compile_dsdt(os.path.join(TMP, "src"))
    found_dsdt = dict((s, t) for s, t in tables).get(b"DSDT", b"")
    if len(found_dsdt) >= 36:
        expected = stamp_compiler_revision(expected, found_dsdt[32:36])
    dsl = disassemble(found_dsdt, os.path.join(TMP, "dis"))
    fails = run(tables, expected, dsl)
    print("tables: %s, DSDT %d bytes" % (", ".join(s.decode() for s, _ in tables), len(expected)))
    if fails:
        for f in fails:
            print("FAIL", f)
        shutil.rmtree(TMP, ignore_errors=True)
        return 1
    print("PASS H6: ACPI set audited, DSDT == source, UFS0 passive")

    if "--self-test" in sys.argv:
        mut = [(s, t) for s, t in tables]
        bad = 0
        # 1. one flipped DSDT byte
        flip = [(s, (t[:100] + bytes([t[100] ^ 1]) + t[101:]) if s == b"DSDT" else t) for s, t in tables]
        if not run(flip, expected, dsl):
            print("SELF-TEST FAIL: flipped DSDT passed")
            bad += 1
        # 2. IORT added
        with_iort = mut + [(b"IORT", b"IORT" + struct.pack("<I", 36) + b"\0" * 28)]
        if not run(with_iort, expected, dsl):
            print("SELF-TEST FAIL: IORT passed")
            bad += 1
        # 3. missing table
        if not run([(s, t) for s, t in tables if s != b"GTDT"], expected, dsl):
            print("SELF-TEST FAIL: missing GTDT passed")
            bad += 1
        # 4. reset GPIO injected into UFS0
        if not run(tables, expected, dsl.replace("Device (UFS0)\n        {",
                                                 "Device (UFS0)\n        {\n            Name (GpioIo, Zero)")):
            print("SELF-TEST FAIL: reset GPIO passed")
            bad += 1
        # 5. wrong SOSI
        if not run(tables, expected, dsl.replace("0xFFFFFFFFFFFFFFFE", "0xFFFFFFFFFFFFFFFF", 1)):
            print("SELF-TEST FAIL: wrong SOSI passed")
            bad += 1
        print("self-test: %d/5 mutants rejected" % (5 - bad))
        shutil.rmtree(TMP, ignore_errors=True)
        if bad:
            return 1
        return 0
    shutil.rmtree(TMP, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
