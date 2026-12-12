#!/usr/bin/env python3
"""Production Windows GPT image: layout/GPT real, payload NOT faked.

Stdlib only. Imports scripts/make-gpt.py (crc/entry/header) by path and
reuses its GPT writers; no duplicated GPT writer, no subprocess tools.

Layout (512 B sectors, make-gpt.py conventions: first usable LBA 34,
contiguous partitions, NO 1 MiB alignment in make-gpt.py):
  ESP      512 MiB (make-gpt.py --esp-mib default, build.sh ESP_SIZE_MIB)
  Windows  ceil(ISO size / 512) sectors (placeholder sized for the ISO)
  pe       1638332 sectors = 838825984 B (scripts/deploy-winpe-pe.py)
  userdata remainder, minimum 2048 sectors (deploy-winpe-pe.py remainder rule)

Default is dry-run: prints the plan, writes NOTHING. --execute writes the
GPT (primary+backup) plus one placeholder marker sector at each partition
start. IMPLEMENTATION-LIMIT: no FAT32/NTFS formatting and no ISO/WIM/ESD
payload copy is done by this stdlib-only tool -- partition contents are
documented follow-up steps (see LIMIT lines), never faked here.

Every refusal is a clean FAIL rc 1, never a traceback.
"""
import argparse
import hashlib
import importlib.util
import os
import stat
import struct
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")  # basic data (make-gpt WIN_TYPE, deploy PE_TYPE)
ESP_SECTORS = 512 * 2048            # 512 MiB, make-gpt.py/build.sh default
PE_SECTORS = 1638332                # 838825984 B, deploy-winpe-pe.py SHRINK_SECTORS
MIN_USERDATA_SECTORS = 2048         # deploy-winpe-pe.py MIN_REMAINDER_SECTORS (1 MiB)
TAIL_SECTORS = 34                   # sectors after last partition sector (make-gpt.py: win_last = total-34-1, i.e. last = total-35; backup entries+header live in the tail)
DEFAULT_TOTAL_SECTORS = 32768 * 2048  # IMAGE_SIZE_MIB default (build.sh / validate.py)
# ISO floor: repo builder/validate have NO size check; the only stated size
# class on disk is ISOHUNT's >500MiB (>524288000 B) hunt threshold
# (ISOSPEC-AUDIT.md, TEST-GUIDE.md). Adopted here as the stated floor.
MIN_ISO_BYTES = 524288001           # refuse ISO size <= 524288000 B


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_make_gpt():
    path = ROOT / "scripts" / "make-gpt.py"
    spec = importlib.util.spec_from_file_location("a71_make_gpt", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod.SECTOR == SECTOR and mod.ESP_TYPE == ESP_TYPE and mod.WIN_TYPE == WIN_TYPE
    return mod.crc, mod.entry, mod.header


def fail(msg):
    print(f"FAIL {msg}")
    return 1


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--iso", default=None, help="Windows ARM64 ISO (env WIN11ARM_ISO)")
    ap.add_argument("--out", required=True, help="output GPT image path")
    ap.add_argument("--size-bytes", type=int, default=None,
                    help="total image size in bytes (default 32768 MiB; must be a multiple of 512)")
    ap.add_argument("--dry-run", action="store_true", help="print plan, write nothing (default)")
    ap.add_argument("--execute", action="store_true", help="write GPT + placeholder markers")
    ap.add_argument("--force", action="store_true", help="allow overwriting an existing --out")
    a = ap.parse_args(argv)
    if a.dry_run and a.execute:
        return fail("--dry-run and --execute are mutually exclusive")
    execute = a.execute

    # --- preflight: ISO ---
    iso_raw = a.iso or os.environ.get("WIN11ARM_ISO")
    if not iso_raw:
        return fail("WIN11ARM_ISO unset (set env WIN11ARM_ISO=/path/to/Win11_ARM64.iso or pass --iso); "
                    "no output written")
    iso = Path(iso_raw)
    try:
        ist = iso.stat()
    except OSError as e:
        return fail(f"ISO missing/unreadable: cannot stat ISO {iso}: {e}")
    if not stat.S_ISREG(ist.st_mode):
        return fail(f"ISO {iso} is not a regular file")
    if not os.access(iso, os.R_OK):
        return fail(f"ISO {iso} is not readable")
    try:
        with open(iso, "rb") as f:
            f.read(1)
    except OSError as e:
        return fail(f"ISO {iso} is not readable: {e}")
    if ist.st_size < MIN_ISO_BYTES:
        return fail(f"ISO {iso} size {ist.st_size} B below minimum {MIN_ISO_BYTES} B "
                    f"(floor: >524288000 B class, ISOSPEC-AUDIT.md/TEST-GUIDE.md; "
                    f"validate.py/old builder have no size check)")

    # --- preflight: out ---
    out = Path(a.out)
    parent = out.parent if str(out.parent) else Path(".")
    if not parent.is_dir():
        return fail(f"out parent {parent} does not exist or is not a directory (create it first); "
                    f"no output written")
    if not os.access(parent, os.W_OK | os.X_OK):
        return fail(f"out parent {parent} is not writable; no output written")
    try:
        same = out.resolve() == iso.resolve()
        if not same and out.exists():
            same = os.path.samefile(out, iso)
    except OSError:
        same = False
    if same:
        return fail(f"--out {out} is the same file as the ISO {iso}; refusing")
    if out.exists():
        if not stat.S_ISREG(out.stat().st_mode):
            return fail(f"--out {out} exists and is not a regular file")
        if not a.force:
            return fail(f"--out {out} already exists (pass --force to overwrite); no output written")

    # --- layout math (sectors) ---
    if a.size_bytes is not None and a.size_bytes < 0:
        return fail(f"--size-bytes {a.size_bytes} is negative")
    if a.size_bytes is not None and a.size_bytes % SECTOR:
        return fail(f"--size-bytes {a.size_bytes} is not a multiple of {SECTOR} B sectors")
    win_sectors = (ist.st_size + SECTOR - 1) // SECTOR
    esp_first = 34
    esp_last = esp_first + ESP_SECTORS - 1
    win_first = esp_last + 1
    win_last = win_first + win_sectors - 1
    pe_first = win_last + 1
    pe_last = pe_first + PE_SECTORS - 1
    ud_first = pe_last + 1
    ud_last_min = ud_first + MIN_USERDATA_SECTORS - 1
    min_total_sectors = ud_last_min + 1 + TAIL_SECTORS  # last partition sector = total-35
    min_total_bytes = min_total_sectors * SECTOR
    if a.size_bytes is not None:
        total_sectors = a.size_bytes // SECTOR
        if total_sectors < min_total_sectors:
            return fail(f"--size-bytes {a.size_bytes} B ({total_sectors} sectors) below minimum "
                        f"{min_total_bytes} B ({min_total_sectors} sectors) = 34 front + ESP {ESP_SECTORS} "
                        f"+ Windows {win_sectors} (ISO {ist.st_size} B ceil/512) + pe {PE_SECTORS} "
                        f"+ userdata_min {MIN_USERDATA_SECTORS} + {TAIL_SECTORS} tail")
    else:
        total_sectors = max(DEFAULT_TOTAL_SECTORS, min_total_sectors)
    ud_last = total_sectors - 1 - TAIL_SECTORS
    parts = [
        ("ESP", ESP_TYPE, esp_first, esp_last),
        ("Windows", WIN_TYPE, win_first, win_last),
        ("pe", WIN_TYPE, pe_first, pe_last),
        ("userdata", WIN_TYPE, ud_first, ud_last),
    ]

    print(f"INFO iso={iso} size={ist.st_size} B floor={MIN_ISO_BYTES} B out={out} "
          f"execute={execute} force={a.force}")
    print(f"INFO sector={SECTOR}B first_usable=34 alignment=none (make-gpt.py contiguous from LBA 34)")
    print(f"PLAN total_bytes={total_sectors * SECTOR} total_sectors={total_sectors} "
          f"minimum_total_bytes={min_total_bytes} minimum_total_sectors={min_total_sectors}")
    print(f"PLAN math sectors: 34 front + ESP {ESP_SECTORS} + Windows {win_sectors} + pe {PE_SECTORS} "
          f"+ userdata {ud_last - ud_first + 1} + {TAIL_SECTORS} tail = {total_sectors}")
    for name, _t, first, last in parts:
        n = last - first + 1
        print(f"PLAN {name} LBA [{first},{last}] sectors={n} bytes={n * SECTOR} offset={first * SECTOR}")
    print("LIMIT IMPLEMENTATION-LIMIT: GPT+layout real, payload copy NOT done by this tool "
          "(no FAT32/NTFS format, no ISO/WIM/ESD extraction, stdlib only); "
          "contents = documented follow-up: format ESP FAT32 + copy EFI/Microsoft from ISO, "
          "apply install.wim to NTFS Windows (wimlib+ntfs-3g host step), "
          "push pe slice via scripts/push-winpe-contents.py; placeholders sized for ISO only")

    if not execute:
        print("DRY-RUN default: plan printed, NOTHING written (pass --execute to write GPT)")
        return 0

    try:
        crc, entry, header = load_make_gpt()
    except Exception as e:
        return fail(f"cannot import GPT primitives from scripts/make-gpt.py: {e}")
    print("INFO GPT writer: imported scripts/make-gpt.py (crc/entry/header reused, not duplicated)")

    out_started = False
    try:
        entries = b"".join(entry(t, uuid.uuid4(), first, last, name) for name, t, first, last in parts)
        entries = entries.ljust(32 * 128, b"\0")
        ecrc = crc(entries)
        guid = uuid.uuid4()
        total = total_sectors
        with open(out, "wb") as f:
            out_started = True
            f.truncate(total * SECTOR)
            f.seek(446)
            f.write(bytes([0x00, 0x00, 0x02, 0x00, 0xEE, 0xFF, 0xFF, 0xFF])
                    + struct.pack("<II", 1, min(total - 1, 0xFFFFFFFF)))
            f.write(b"\0" * 48 + b"\x55\xaa")
            f.seek(SECTOR)
            f.write(header(1, total - 1, 2, guid, ecrc, total))
            f.seek(2 * SECTOR)
            f.write(entries)
            f.seek((total - 33) * SECTOR)
            f.write(entries)
            f.seek((total - 1) * SECTOR)
            f.write(header(total - 1, 1, total - 33, guid, ecrc, total))
            for name, _t, first, _l in parts:
                marker = (f"A71PRODIMG1 PLACEHOLDER partition={name} IMPLEMENTATION-LIMIT "
                          f"payload-not-written GPT-layout-only\n").encode()
                f.seek(first * SECTOR)
                f.write(marker[:SECTOR])
            f.flush()
            os.fsync(f.fileno())
    except Exception as e:
        print(f"FAIL build failed: {e}")
        if out_started:
            print(f"FAIL removing partial image {out}")
            try:
                out.unlink(missing_ok=True)
            except OSError:
                pass
        return 1

    size = out.stat().st_size
    sha = sha256(out) if size <= 2 * 1024 * 1024 * 1024 else "SKIPPED-large-image"
    print(f"OUT {out} size={size} B sha256={sha}")
    print("DONE execute: GPT (primary+backup) + placeholder markers written; "
          "partition payloads NOT written (IMPLEMENTATION-LIMIT)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(1)
    except Exception as e:  # last-resort clean FAIL, never a traceback
        print(f"FAIL clean error (no traceback): {e}")
        sys.exit(1)
