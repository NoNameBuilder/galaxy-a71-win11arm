#!/usr/bin/env python3
"""Production Windows GPT image: layout/GPT real, payload NOT faked.

Stdlib only. Imports scripts/make-gpt.py (crc/entry/header) by path and
reuses its GPT writers; no duplicated GPT writer, no subprocess tools.

Layout (512 B sectors, make-gpt.py conventions: first usable LBA 34,
contiguous partitions, NO 1 MiB alignment in make-gpt.py):
  ESP      512 MiB (make-gpt.py --esp-mib default, build.sh ESP_SIZE_MIB)
  Windows  ceil(ISO size / 512) sectors (placeholder sized for the ISO)
  userdata remainder INCLUDING the future pe region: minimum
             1638332 (future pe) + 2048 (remainder) = 1640380 sectors.
             No pe GPT entry is created here; pe is created later by
             scripts/deploy-winpe-pe.py shrinking userdata (SEAMFIX1).

Default is dry-run: prints the plan, writes NOTHING. --execute writes the
GPT (primary+backup), the ESP placeholder marker sector (bytes in this
script, kept), and a real payload copy: a bounded streaming copy of the
ISO source window into the Windows partition slice only (seek-write,
fsync, sha256 slice-verify vs source window). Window rule:
window = min(ISO size, Windows capacity); an ISO larger than the Windows
capacity is REFUSED rc1 in preflight (never a truncated copy), so every
successful execute copies window = whole ISO. No pe partition exists yet
(created later by scripts/deploy-winpe-pe.py; contents afterwards via
scripts/push-winpe-contents.py, separate step) and userdata (including
the future pe region) is zeroed. Remaining LIMIT (never faked): no FAT32/NTFS
formatting and no WIM/ESD extraction/apply -- raw ISO bytes copy only,
the Windows partition is not formatted/bootable Windows by this alone.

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


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")


def main(argv=None):
    try:
        sys.stdout.reconfigure(errors="backslashreplace")
        sys.stderr.reconfigure(errors="backslashreplace")
    except Exception:
        pass
    argv = list(sys.argv[1:] if argv is None else argv)
    ap = _Parser(description=__doc__)
    ap.add_argument("--iso", default=None, help="Windows ARM64 ISO (env WIN11ARM_ISO)")
    ap.add_argument("--out", required=True, help="output GPT image path")
    ap.add_argument("--size-bytes", type=int, default=None,
                    help="total image size in bytes (default 32768 MiB; must be a multiple of 512)")
    ap.add_argument("--dry-run", action="store_true", help="print plan, write nothing (default)")
    ap.add_argument("--execute", action="store_true",
                    help="write GPT + ESP marker + raw ISO payload copy into Windows slice")
    ap.add_argument("--windows-bytes", type=int, default=None,
                    help="explicit Windows partition size in bytes (default ceil(ISO/512) sectors); "
                         "ISO larger than this capacity is refused rc1")
    ap.add_argument("--allow-small-iso", action="store_true",
                    help="bypass the >500MiB ISO floor (synthetic/test ISOs only)")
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
    if ist.st_size < MIN_ISO_BYTES and not a.allow_small_iso:
        return fail(f"ISO {iso} size {ist.st_size} B below minimum {MIN_ISO_BYTES} B "
                    f"(floor: >524288000 B class, ISOSPEC-AUDIT.md/TEST-GUIDE.md; "
                    f"validate.py/old builder have no size check)")
    if ist.st_size == 0:
        return fail(f"ISO {iso} is empty (0 B); refusing "
                    f"(Windows partition would have 0 sectors)")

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
    if a.windows_bytes is not None:
        if a.windows_bytes <= 0:
            return fail(f"--windows-bytes {a.windows_bytes} must be positive")
        win_sectors = (a.windows_bytes + SECTOR - 1) // SECTOR
    else:
        win_sectors = (ist.st_size + SECTOR - 1) // SECTOR
    win_capacity = win_sectors * SECTOR
    if ist.st_size > win_capacity:
        return fail(f"ISO {iso} size {ist.st_size} B exceeds Windows partition capacity "
                    f"{win_capacity} B (window=min(ISO,capacity)); refusing, "
                    f"never a truncated copy; no output written")
    esp_first = 34
    esp_last = esp_first + ESP_SECTORS - 1
    win_first = esp_last + 1
    win_last = win_first + win_sectors - 1
    # SEAMFIX1: no pe entry here. userdata starts right after Windows and
    # includes the future pe region, so its minimum size is
    # PE_SECTORS + MIN_USERDATA_SECTORS (= deploy's shrink+minimum rule).
    ud_first = win_last + 1
    ud_last_min = ud_first + PE_SECTORS + MIN_USERDATA_SECTORS - 1
    min_total_sectors = ud_last_min + 1 + TAIL_SECTORS  # last partition sector = total-35
    min_total_bytes = min_total_sectors * SECTOR
    if a.size_bytes is not None:
        total_sectors = a.size_bytes // SECTOR
        if total_sectors < min_total_sectors:
            return fail(f"--size-bytes {a.size_bytes} B ({total_sectors} sectors) below minimum "
                        f"{min_total_bytes} B ({min_total_sectors} sectors) = 34 front + ESP {ESP_SECTORS} "
                        f"+ Windows {win_sectors} ({('--windows-bytes ' + str(a.windows_bytes) + ' B') if a.windows_bytes is not None else ('ISO ' + str(ist.st_size) + ' B')} ceil/512) "
                        f"+ userdata_min_incl_future_pe {PE_SECTORS + MIN_USERDATA_SECTORS} "
                        f"(pe {PE_SECTORS} created later by scripts/deploy-winpe-pe.py "
                        f"+ userdata remainder min {MIN_USERDATA_SECTORS}) + {TAIL_SECTORS} tail")
    else:
        total_sectors = max(DEFAULT_TOTAL_SECTORS, min_total_sectors)
    ud_last = total_sectors - 1 - TAIL_SECTORS
    parts = [
        ("ESP", ESP_TYPE, esp_first, esp_last),
        ("Windows", WIN_TYPE, win_first, win_last),
        ("userdata", WIN_TYPE, ud_first, ud_last),
    ]

    print(f"INFO iso={iso} size={ist.st_size} B floor={MIN_ISO_BYTES} B out={out} "
          f"execute={execute} force={a.force}")
    print(f"INFO sector={SECTOR}B first_usable=34 alignment=none (make-gpt.py contiguous from LBA 34)")
    print(f"PLAN total_bytes={total_sectors * SECTOR} total_sectors={total_sectors} "
          f"minimum_total_bytes={min_total_bytes} minimum_total_sectors={min_total_sectors}")
    print(f"PLAN math sectors: 34 front + ESP {ESP_SECTORS} + Windows {win_sectors} "
          f"+ userdata {ud_last - ud_first + 1} (includes future pe {PE_SECTORS} sectors "
          f"= {PE_SECTORS * SECTOR} B, created later by scripts/deploy-winpe-pe.py, "
          f"+ remainder min {MIN_USERDATA_SECTORS}) + {TAIL_SECTORS} tail = {total_sectors}")
    print(f"INFO pe: no pe GPT entry created by this tool; pe ({PE_SECTORS} sectors, "
          f"{PE_SECTORS * SECTOR} B) is created later by scripts/deploy-winpe-pe.py "
          f"shrinking userdata, contents then via scripts/push-winpe-contents.py")
    for name, _t, first, last in parts:
        n = last - first + 1
        print(f"PLAN {name} LBA [{first},{last}] sectors={n} bytes={n * SECTOR} offset={first * SECTOR}")
    print(f"PLAN payload window_bytes={min(ist.st_size, win_capacity)} "
          f"windows_capacity_bytes={win_capacity} source={iso} "
          f"(whole ISO on success; oversize refused preflight, never truncated)")
    print("LIMIT raw-payload-only: --execute streaming-copies raw ISO bytes into the Windows "
          "slice only, ESP placeholder marker kept, no pe entry yet (pe created later by "
          "scripts/deploy-winpe-pe.py, contents via scripts/push-winpe-contents.py "
          "separately), userdata zeroed; NO FAT32/NTFS "
          "format, NO WIM/ESD extraction/apply, stdlib only -- not bootable Windows by this alone")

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
            marker = (f"A71PRODIMG1 PLACEHOLDER partition=ESP IMPLEMENTATION-LIMIT "
                      f"payload-not-written GPT-layout-only\n").encode()
            f.seek(esp_first * SECTOR)
            f.write(marker[:SECTOR])
            # payload: raw ISO source window -> Windows slice only, bounded streaming copy
            win_offset = win_first * SECTOR
            window = min(ist.st_size, win_capacity)
            src_h = hashlib.sha256()
            copied = 0
            with open(iso, "rb") as src:
                f.seek(win_offset)
                while copied < window:
                    chunk = src.read(min(1 << 20, window - copied))
                    if not chunk:
                        break
                    f.write(chunk)
                    src_h.update(chunk)
                    copied += len(chunk)
            if copied != window:
                raise RuntimeError(f"payload copy short: copied {copied} B of window "
                                   f"{window} B from {iso}")
            f.flush()
            os.fsync(f.fileno())
            exp_h = src_h.copy()
            pad = win_capacity - copied
            while pad:
                n = min(pad, 1 << 20)
                exp_h.update(b"\0" * n)
                pad -= n
            act_h = hashlib.sha256()
            left = win_capacity
            with open(out, "rb") as vf:
                vf.seek(win_offset)
                while left:
                    chunk = vf.read(min(1 << 20, left))
                    if not chunk:
                        break
                    act_h.update(chunk)
                    left -= len(chunk)
            if act_h.hexdigest() != exp_h.hexdigest():
                raise RuntimeError(f"payload slice sha256 mismatch src-window="
                                   f"{exp_h.hexdigest()} slice={act_h.hexdigest()}")
            print(f"PAYLOAD windows offset={win_offset} window_bytes={copied} "
                  f"capacity_bytes={win_capacity} sha256={src_h.hexdigest()} slice-verify=OK")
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
    print("DONE execute: GPT (primary+backup) + ESP placeholder marker + raw ISO payload "
          "copy into Windows slice (sha256 slice-verified); userdata zeroed, no pe entry "
          "(pe created later by scripts/deploy-winpe-pe.py, then contents via "
          "scripts/push-winpe-contents.py separately)")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(1)
    except Exception as e:  # last-resort clean FAIL, never a traceback
        print(f"FAIL clean error (no traceback): {e}")
        sys.exit(1)
