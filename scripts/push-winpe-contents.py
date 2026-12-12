#!/usr/bin/env python3
"""Push WinPE image contents into the `pe` partition slice of a GPT image.

Writes a pe-image file (e.g. the FAT32 pe slice/FAT image produced by
scripts/make-winpe-image.py) ONLY into the byte slice
[pe_first_lba*512, pe_first_lba*512 + len(pe-image)) of an already-deployed
GPT image (one where scripts/deploy-winpe-pe.py has created `pe`).
Default is dry-run: prints the plan, writes NOTHING. --execute seek-writes
only that slice, fsyncs, then verifies by re-reading the slice
(sha256 == pe-image sha256). Whole-image dd/deployment is PROHIBITED by
design: no such flag exists here, and any --whole* token is refused rc 1.

GPT parse REUSED (not forked) from scripts/deploy-winpe-pe.py: this tool
imports that sibling module by path and calls its load_gpt / parse_header /
parse_entries / read_at / crc, bounds-checked there. Sector size source:
deploy-winpe-pe.py `SECTOR = 512` (its docstring: "GPT format matches
scripts/make-gpt.py (512 B sectors, 128-byte entries...)"; make-gpt.py
likewise `SECTOR = 512`). Byte offset/size = LBA * 512 from that constant.

Stdlib only. Regular files only; every failure is a clean FAIL rc 1,
never a traceback.
"""
import argparse
import hashlib
import importlib.util
import os
import stat
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        print(f"{self.prog}: error: {message}", file=sys.stderr)
        raise SystemExit(1)


def load_deploy():
    path = HERE / "deploy-winpe-pe.py"
    try:
        spec = importlib.util.spec_from_file_location("a71_deploy_winpe_pe", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod, "imported scripts/deploy-winpe-pe.py (GPT parse reused, not forked)"
    except Exception as e:
        raise RuntimeError(f"cannot import GPT parser from {path}: {e}")


def sha256_stream(f, nbytes=None):
    h = hashlib.sha256()
    left = nbytes
    while True:
        want = 1 << 20 if left is None else min(1 << 20, left)
        if want <= 0:
            break
        chunk = f.read(want)
        if not chunk:
            break
        h.update(chunk)
        if left is not None:
            left -= len(chunk)
    return h.hexdigest()


def main(argv=None):
    try:
        sys.stdout.reconfigure(errors="backslashreplace")
        sys.stderr.reconfigure(errors="backslashreplace")
    except Exception:
        pass
    argv = list(sys.argv[1:] if argv is None else argv)
    for tok in argv:
        if tok == "--whole" or tok.startswith("--whole-") or tok.startswith("--whole="):
            print("FAIL refused --whole flag: whole-image dd/deployment is PROHIBITED "
                  "(TEST-GUIDE Step 2: only the `pe` partition slice may be written, never the whole image)")
            return 1
    ap = _Parser(description=__doc__)
    ap.add_argument("image", help="already-deployed GPT image file with a `pe` partition (regular file only)")
    ap.add_argument("--pe-image", required=True, help="WinPE image/contents file to push into the `pe` slice (regular file only)")
    ap.add_argument("--execute", action="store_true",
                    help="seek-write ONLY [pe_offset, pe_offset+len(pe-image)) in IMAGE, fsync, verify sha256")
    ap.add_argument("--dry-run", action="store_true", help="print plan, write nothing (default)")
    a = ap.parse_args(argv)
    if a.execute and a.dry_run:
        print("FAIL --execute and --dry-run are mutually exclusive")
        return 1
    execute = a.execute
    image, pe_image = Path(a.image), Path(a.pe_image)
    try:
        dep, reuse_note = load_deploy()
    except RuntimeError as e:
        print(f"FAIL {e}")
        return 1
    SECTOR = dep.SECTOR  # 512; deploy-winpe-pe.py:28, matching make-gpt.py:10
    Fail = dep.Fail

    try:
        ist = image.stat()
    except OSError as e:
        print(f"FAIL cannot stat image {image}: {e}")
        return 1
    if not stat.S_ISREG(ist.st_mode):
        print(f"FAIL image {image} is not a regular file (device/disk ops refused by this tool)")
        return 1
    try:
        pst = pe_image.stat()
    except OSError as e:
        print(f"FAIL cannot stat --pe-image {pe_image}: {e}")
        return 1
    if not stat.S_ISREG(pst.st_mode):
        print(f"FAIL --pe-image {pe_image} is not a regular file")
        return 1
    try:
        same = image.resolve() == pe_image.resolve()
        if not same:
            same = os.path.samefile(image, pe_image)
    except OSError:
        same = False
    if same:
        print(f"FAIL IMAGE and --pe-image are the same path ({image} == {pe_image}); refusing")
        return 1
    if pst.st_size == 0:
        print(f"FAIL --pe-image {pe_image} size is 0 B; refusing")
        return 1
    if execute and not (ist.st_mode & 0o222):
        print(f"FAIL image {image} has no write permission bits (execute refused)")
        return 1

    try:
        with open(image, "rb") as f:
            g = dep.load_gpt(f, ist.st_size)  # bounds-checked GPT parse, reused
        prim, entries = g["prim"], g["entries"]
        print(f"INFO GPT parse reused: {reuse_note}")
        print(f"INFO image={image} size={ist.st_size} B sectors={g['total']} "
              f"last_usable={prim['last_usable']} entries={prim['num']}x{prim['ent_size']}B sector={SECTOR}B")
        for e in entries:
            if e:
                print(f"PART [{e['idx']}] name={e['name']!r} LBA [{e['first']},{e['last']}] "
                      f"sectors={e['last'] - e['first'] + 1} bytes={(e['last'] - e['first'] + 1) * SECTOR}")
        pes = [e for e in entries if e and e["name"].lower() == "pe"]
        if not pes:
            raise Fail("no partition named `pe` in image; refusing (run scripts/deploy-winpe-pe.py --execute first)")
        if len(pes) != 1:
            raise Fail(f"expected exactly one `pe` partition, found {len(pes)}")
        pe = pes[0]
        if pe["name"] != "pe":
            raise Fail(f"partition named {pe['name']!r} is not exact `pe`; refusing")
        _esz = prim["ent_size"]
        _nf = bytes(g["entries_raw"][pe["idx"] * _esz + 56:(pe["idx"] + 1) * _esz])
        if _nf != "pe".encode("utf-16-le").ljust(_esz - 56, b"\0"):
            raise Fail(f"`pe` entry [{pe['idx']}] name field is not canonical 'pe' (junk after NUL?); refusing")
        if pe["first"] > pe["last"]:
            raise Fail(f"`pe` range inverted [{pe['first']},{pe['last']}]; refusing")
        if pe["first"] < max(34, prim["first_usable"]) or pe["last"] > prim["last_usable"]:
            raise Fail(f"`pe` [{pe['first']},{pe['last']}] outside usable "
                       f"[{prim['first_usable']},{prim['last_usable']}]; refusing")
        for e in entries:
            if e and e["idx"] != pe["idx"] and e["first"] <= pe["last"] and pe["first"] <= e["last"]:
                raise Fail(f"`pe` [{pe['first']},{pe['last']}] overlaps partition [{e['idx']}] {e['name']!r}; refusing")
        pe_offset = pe["first"] * SECTOR
        pe_bytes = (pe["last"] - pe["first"] + 1) * SECTOR
        if pe_offset + pe_bytes > ist.st_size:
            raise Fail(f"`pe` slice [{pe_offset},{pe_offset + pe_bytes}) exceeds image size {ist.st_size} B; refusing")
        if pst.st_size > pe_bytes:
            raise Fail(f"--pe-image size {pst.st_size} B exceeds `pe` partition size {pe_bytes} B "
                       f"(pe [{pe['first']},{pe['last']}] = {pe_bytes} B); refusing")
        if pe_offset + pst.st_size > ist.st_size:
            raise Fail(f"slice [{pe_offset},{pe_offset + pst.st_size}) exceeds image size {ist.st_size} B; refusing")
        print(f"PLAN pe [{pe['idx']}] name='pe' LBA [{pe['first']},{pe['last']}] "
              f"sectors={pe['last'] - pe['first'] + 1} partition_bytes={pe_bytes} byte_offset={pe_offset}")
        print(f"PLAN bytes_to_write={pst.st_size} write_range=[{pe_offset},{pe_offset + pst.st_size}) "
              f"from pe-image={pe_image}")
        print(f"PLAN remainder_untouched_bytes={pe_bytes - pst.st_size} "
              f"remainder_range=[{pe_offset + pst.st_size},{pe_offset + pe_bytes}) "
              f"(plus all bytes before {pe_offset} and after {pe_offset + pe_bytes} untouched)")
        print("LIMIT whole-image write does not exist: only the slice above is ever seeked/written")

        if not execute:
            print("DRY-RUN default: plan printed, NOTHING written (pass --execute to push contents)")
            return 0

        with open(pe_image, "rb") as pf:
            pe_sha = sha256_stream(pf)
        written = 0
        with open(pe_image, "rb") as pf:
            fst = os.fstat(pf.fileno())
            if (fst.st_size, fst.st_ino, fst.st_dev, fst.st_mtime_ns) != (pst.st_size, pst.st_ino, pst.st_dev, pst.st_mtime_ns):
                print("FAIL --pe-image changed on disk after hashing (size/inode/mtime differ from stat); refusing before any write")
                return 1
            with open(image, "r+b") as f:
                f.seek(pe_offset)
                left = pst.st_size
                while left > 0:
                    chunk = pf.read(min(1 << 20, left))
                    if not chunk:
                        break
                    f.write(chunk)
                    written += len(chunk)
                    left -= len(chunk)
                f.flush()
                os.fsync(f.fileno())
        if written != pst.st_size:
            print(f"FAIL short write: wrote {written} B, pe-image was {pst.st_size} B")
            return 1
        with open(image, "rb") as f:
            f.seek(pe_offset)
            slice_sha = sha256_stream(f, written)
        if slice_sha != pe_sha:
            print(f"FAIL verify mismatch: slice sha256={slice_sha} != pe-image sha256={pe_sha} "
                  f"(wrote [{pe_offset},{pe_offset + written}))")
            return 1
        print(f"DONE execute: wrote {written} B only into slice [{pe_offset},{pe_offset + written}) of {image}; "
              f"fsync done; verify slice sha256 == pe-image sha256 = {pe_sha}; remainder untouched")
        return 0
    except Fail as e:
        print(f"FAIL {e}")
        return 1
    except (OSError, ValueError, OverflowError) as e:
        print(f"FAIL clean error (no traceback): {e}")
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(1)
    except Exception as e:  # last-resort clean FAIL, never a traceback
        print(f"FAIL clean error (no traceback): {e}")
        sys.exit(1)
