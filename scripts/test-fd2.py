#!/usr/bin/env python3
"""Verify a Windows-variant FD carries merged DSDT + moorea-fixed tables.

Method (primary, artifact-only): locate FVMAIN_COMPACT's GUIDED LZMA
section in the FD (FV_IMAGE file GUID 9E21FD93-..., EE4E5898 LZMA GUID),
decompress with stdlib lzma, find the AcpiTables FFS (GUID
7E374E25-8E01-4FEE-87F2-390C23C606CD), walk its RAW sections keyed by
ACPI signature, and compare payload size+sha256 against the expected
inputs (compiled merged DSDT + acpi/moorea-fixed/*.aml). CSRT/MCFG must
be absent.

Fallback (only if LZMA extraction fails): parse the EDK2 build tree's
FFS directory for the AcpiTables sections. This is accepted ONLY when
--expect-sha256 ties the FD file to the recorded v2 hash; otherwise the
harness FAILs rather than trusting build-dir evidence for a FD it cannot
read. Method is stated in every run; no fake passes.

Exit 0 = all checks pass. Exit 1 = any FAIL / BLOCKED.
"""
import argparse
import hashlib
import lzma
import os
import struct
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ACPI_TABLES_GUID = uuid.UUID("7E374E25-8E01-4FEE-87F2-390C23C606CD")
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
FIXED_TABLES = ["APIC", "DBG2", "FACP", "FACS", "GTDT", "IORT", "PPTT"]
DROPPED_TABLES = ["CSRT", "MCFG"]
KNOWN_SIGS = {"DSDT", "SSDT", "APIC", "CSRT", "DBG2", "FACP", "FACS",
              "GTDT", "IORT", "MCFG", "PPTT"}
RAW_SECTION, UI_SECTION = 0x19, 0x15

fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def resolve(p):
    p = Path(p)
    return p if p.is_absolute() else (Path.cwd() / p if (Path.cwd() / p).exists() or not (ROOT / p).exists() else ROOT / p)


def env_from_config(key):
    if os.environ.get(key):
        return os.environ[key]
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text().splitlines():
            if line.startswith(key + "="):
                return line.split("=", 1)[1].strip()
    return ""


def merged_dsdt_aml(args):
    """Return (path, bytes) for the merged DSDT AML, compiling if needed."""
    aml = resolve(args.dsdt_aml)
    if aml.is_file():
        return aml, aml.read_bytes()
    dsl = resolve(args.merged_dsl)
    if not dsl.is_file():
        return aml, None
    import shutil
    if not shutil.which("iasl"):
        print(f"BLOCKED  merged DSDT.aml missing ({aml}) and iasl unavailable to build it from {dsl}")
        return aml, None
    aml.parent.mkdir(parents=True, exist_ok=True)
    prefix = str(aml)[:-4] if aml.name.endswith(".aml") else str(aml)
    r = subprocess.run(["iasl", "-p", prefix, str(dsl)], capture_output=True, text=True)
    tail = (r.stdout + r.stderr).strip().splitlines()[-3:]
    for line in tail:
        print(f"iasl: {line}")
    if r.returncode != 0 or not aml.is_file():
        print(f"BLOCKED  iasl failed on {dsl} (exit {r.returncode})")
        return aml, None
    return aml, aml.read_bytes()


def try_lzma_extract(fd_bytes):
    """Return decompressed FVMAIN blob, or raise ValueError with reason."""
    reasons = []
    start = 0
    needle = FV_IMAGE_GUID.bytes_le
    while True:
        i = fd_bytes.find(needle, start)
        if i < 0:
            break
        start = i + 1
        sec = i + 24  # FFS header
        if sec + 24 > len(fd_bytes):
            continue
        size = int.from_bytes(fd_bytes[sec:sec + 3], "little")
        if fd_bytes[sec + 3] != 0x02 or size < 28:
            reasons.append(f"@{i:#x}: guided-section header mismatch (type {fd_bytes[sec+3]:#x})")
            continue
        if fd_bytes[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            reasons.append(f"@{i:#x}:not LZMA GUID")
            continue
        data_off, = struct.unpack_from("<H", fd_bytes, sec + 20)
        if data_off != 24 or sec + size > len(fd_bytes):
            reasons.append(f"@{i:#x}:bad DataOffset/size")
            continue
        comp = fd_bytes[sec + data_off:sec + size]
        try:
            out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(comp)
        except Exception as e:  # noqa: BLE001 - report reason, try next/feedback
            reasons.append(f"@{i:#x}:lzma: {e}")
            continue
        if out.find(b"_FVH") >= 0:
            return out
        reasons.append(f"@{i:#x}:decompressed blob has no _FVH")
    raise ValueError("LZMA FVMAIN extraction failed: " + ("; ".join(reasons[:3]) or "FV_IMAGE GUID not found"))


def tables_from_fv(blob):
    """Walk AcpiTables FFS RAW sections in decompressed FVMAIN. Return {sig: payload} best candidate."""
    needle = ACPI_TABLES_GUID.bytes_le
    best, start = {}, 0
    while True:
        i = blob.find(needle, start)
        if i < 0:
            break
        start = i + 1
        tables, q = {}, i + 24
        while q + 4 <= len(blob):
            ssize = int.from_bytes(blob[q:q + 3], "little")
            stype = blob[q + 3]
            if ssize < 4 or q + ssize > len(blob):
                break
            if stype != RAW_SECTION:
                break
            payload = blob[q + 4:q + ssize]
            sig = payload[:4].decode("ascii", "ignore")
            if sig not in KNOWN_SIGS or sig in tables:
                break
            tables[sig] = payload
            q = (q + ssize + 3) & ~3
        if len(tables) > len(best):
            best = tables
    return best


def tables_from_build_dir(build_dir):
    """Fallback: FFS section files under *AcpiTables* dir in the EDK2 build tree."""
    root = Path(build_dir)
    if not root.is_dir():
        return {}
    for d in root.rglob("*AcpiTables*"):
        if not d.is_dir():
            continue
        tables = {}
        for f in sorted(d.rglob("*")):
            if not f.is_file():
                continue
            data = f.read_bytes()
            for payload in (data[4:] if len(data) > 4 else data, data):
                sig = payload[:4].decode("ascii", "ignore")
                if sig in KNOWN_SIGS and sig not in tables:
                    tables[sig] = payload
                    break
        if tables:
            return tables
    return {}


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows2.fd"))
    ap.add_argument("--dsdt-aml", default=str(ROOT / "tmp/phase-fd2/DSDT.aml"))
    ap.add_argument("--merged-dsl", default=str(ROOT / "acpi/merged/a71-merged.dsl"))
    ap.add_argument("--moorea-fixed-dir", default=str(ROOT / "acpi/moorea-fixed"))
    ap.add_argument("--build-dir", default="", help="EDK2 Build dir (fallback method only)")
    ap.add_argument("--ssdt-aml", default="", help="expected Common/SSDT.aml (default: from MU_SILICIUM_SRC)")
    ap.add_argument("--expect-sha256", default="", help="expected FD sha256 (required for fallback method)")
    ap.add_argument("--expect-size", type=int, default=3145728)
    args = ap.parse_args()

    fd_path = resolve(args.fd)
    if not fd_path.is_file():
        print(f"BLOCKED  FD missing: {fd_path}")
        return 1
    fd_bytes = fd_path.read_bytes()
    fd_sha = sha256(fd_bytes)
    print(f"FD: {fd_path}")
    print(f"sha256 {fd_sha}")
    print(f"size {len(fd_bytes)}")
    if args.expect_size:
        check(f"FD size == {args.expect_size}", len(fd_bytes) == args.expect_size, f"got {len(fd_bytes)}")
    if args.expect_sha256:
        check("FD sha256 == --expect-sha256", fd_sha == args.expect_sha256.lower())

    # Expected inputs
    aml_path, aml_bytes = merged_dsdt_aml(args)
    check("merged DSDT AML available", aml_bytes is not None, str(aml_path))
    fixed = {}
    fixed_dir = resolve(args.moorea_fixed_dir)
    for t in FIXED_TABLES:
        p = fixed_dir / f"{t}.aml"
        if p.is_file():
            fixed[t] = (p, p.read_bytes())
        else:
            check(f"moorea-fixed {t}.aml present", False, f"missing {p}")
    ssdt_path = Path(args.ssdt_aml) if args.ssdt_aml else None
    if ssdt_path is None:
        src = env_from_config("MU_SILICIUM_SRC")
        if src:
            cand = Path(src) / "Silicium-ACPI/Common/SSDT.aml"
            ssdt_path = cand if cand.is_file() else None

    # Extract tables from the FD itself
    method = ""
    tables = {}
    try:
        blob = try_lzma_extract(fd_bytes)
        tables = tables_from_fv(blob)
        if len(tables) >= 5:
            method = "primary: stdlib-lzma decompress of FVMAIN_COMPACT guided section in FD, AcpiTables FFS RAW-section walk"
        else:
            tables = {}
            raise ValueError(f"only {len(tables)} ACPI tables in AcpiTables FFS")
    except ValueError as e:
        print(f"note: {e}")
    if not tables:
        build_dir = args.build_dir or str(ROOT / "tmp/phase-fd2/uefi/Build")
        tables = tables_from_build_dir(build_dir)
        if tables and args.expect_sha256 and fd_sha == args.expect_sha256.lower():
            method = ("fallback: EDK2 build-tree FFS sections, tied to FD only via "
                      "--expect-sha256 matching the recorded FD hash (FD bytes not decompressed)")
        elif tables:
            print("note: build-tree FFS tables found but FD hash is not tied via --expect-sha256; refusing to trust them for this FD")
            tables = {}
    if not tables:
        print("RESULT: FAIL  no trustworthy table extraction (method: none succeeded; see notes above)")
        return 1
    print(f"method: {method}")
    print(f"tables in FD: {', '.join(f'{k}={len(v)}B' for k, v in sorted(tables.items()))}")

    # DSDT vs merged
    if aml_bytes is not None:
        got = tables.get("DSDT")
        check("DSDT present", got is not None)
        if got is not None:
            check("DSDT size == merged AML size", len(got) == len(aml_bytes), f"fd {len(got)}B vs merged {len(aml_bytes)}B")
            check("DSDT sha256 == merged AML sha256", sha256(got) == sha256(aml_bytes),
                  f"fd {sha256(got)[:16]} vs merged {sha256(aml_bytes)[:16]}")
    # Moorea fixed tables
    for t in FIXED_TABLES:
        if t not in fixed:
            continue
        p, want = fixed[t]
        got = tables.get(t)
        check(f"{t} present", got is not None)
        if got is not None:
            check(f"{t} size == moorea-fixed size", len(got) == len(want), f"fd {len(got)}B vs fixed {len(want)}B ({p.name})")
            check(f"{t} sha256 == moorea-fixed sha256", sha256(got) == sha256(want),
                  f"fd {sha256(got)[:16]} vs fixed {sha256(want)[:16]}")
    # Dropped tables must be absent
    for t in DROPPED_TABLES:
        check(f"{t} absent from FD AcpiTables", t not in tables,
              f"present size {len(tables[t])}B" if t in tables else "")
    # SSDT (informational-strong when expected input is locatable)
    if ssdt_path is not None and Path(ssdt_path).is_file():
        want = Path(ssdt_path).read_bytes()
        got = tables.get("SSDT")
        check("SSDT present", got is not None)
        if got is not None:
            check("SSDT sha256 == Common/SSDT.aml sha256", sha256(got) == sha256(want),
                  f"fd {sha256(got)[:16]} vs src {sha256(want)[:16]}")
    else:
        print(f"note: SSDT expected input not locatable (MU_SILICIUM_SRC={env_from_config('MU_SILICIUM_SRC') or 'unset'}); SSDT size in FD = {len(tables.get('SSDT', b''))}B (not checked)")

    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
