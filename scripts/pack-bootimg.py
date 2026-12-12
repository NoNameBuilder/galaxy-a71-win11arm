#!/usr/bin/env python3
"""Pack Mu-sister Android boot.img (header v1) from an existing FD.

Host-only. No device, no flashing, no fastboot calls.

Method per acpi/MU-SISTER-AUDIT.md section 5 / Mu build_uefi.py:
  BootShim.bin + FD --gzip--> blob, then + a71.dtb == kernel file
  mkbootimg.py --kernel <kernel> --ramdisk <ramdisk> -o <out> --header_version 1
No other mkbootimg args (sister defaults: pagesize 2048, base 0x10000000,
kernel_offset 0x8000, ramdisk_offset 0x01000000, tags_offset 0x100,
os_version/os_patch_level 0, empty cmdline/board).
Deviation from sister gzip: mtime=0 (reproducible; audit section 5 note d).

Original Mu tree is read-only: every Mu input is copied into the work dir
(default tmp/phase-pack/) and only the copies are used / built on.
"""
import argparse
import gzip
import hashlib
import shlex
import shutil
import struct
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")
# ponytail: mtime=0 gzip is the only deviation from sister nondeterminism.


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail_missing(missing):
    for p in missing:
        print(f"MISSING: {p}", file=sys.stderr)
    sys.exit(2)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--fd", type=Path, default=None,
                    help="FD path (default: auto windows8.fd else windows7.fd in out/)")
    ap.add_argument("--out", type=Path, default=ROOT / "out" / "Mu-a71-boot.img")
    ap.add_argument("--model", type=int, default=None,
                    help="device model (default: 0 per build_uefi.py -m 0, "
                         "validated against a71.toml [status] model_count)")
    ap.add_argument("--mu-src", type=Path, default=DEFAULT_MU_SRC)
    ap.add_argument("--work-dir", type=Path, default=ROOT / "tmp" / "phase-pack")
    ap.add_argument("--bootshim-bin", type=Path, default=None,
                    help="override BootShim.bin (default: <mu-src>/BootShim/BootShim.bin, "
                         "built from a tmp copy if absent)")
    ap.add_argument("--dtb", type=Path, default=None, help="default: <mu-src>/Resources/DTBs/a71.dtb")
    ap.add_argument("--ramdisk", type=Path, default=None, help="default: <mu-src>/Resources/ramdisk")
    ap.add_argument("--mkbootimg-py", type=Path, default=None,
                    help="default: <mu-src>/Resources/Scripts/mkbootimg.py")
    args = ap.parse_args()

    mu = args.mu_src
    toml_src = mu / "Resources" / "Configs" / "a71.toml"
    dtb_src = args.dtb or (mu / "Resources" / "DTBs" / "a71.dtb")
    ramdisk_src = args.ramdisk or (mu / "Resources" / "ramdisk")
    mkbootimg_src = args.mkbootimg_py or (mu / "Resources" / "Scripts" / "mkbootimg.py")
    bootshim_prebuilt = args.bootshim_bin or (mu / "BootShim" / "BootShim.bin")

    # FD auto-choice: prefer windows8, fall back windows7 (log chosen + sha).
    if args.fd is not None:
        fd_src = args.fd
    elif (ROOT / "out" / "SILICIUM_UEFI-windows8.fd").is_file():
        fd_src = ROOT / "out" / "SILICIUM_UEFI-windows8.fd"
    elif (ROOT / "out" / "SILICIUM_UEFI-windows7.fd").is_file():
        fd_src = ROOT / "out" / "SILICIUM_UEFI-windows7.fd"
    else:
        fd_src = ROOT / "out" / "SILICIUM_UEFI-windows8.fd"  # named in missing list below

    # Refuse --out aliasing any input file (FUZZFIX5 pattern: resolved path
    # catches ./../symlink aliases, dev+inode catches hardlinks).
    out_resolved = args.out if args.out.is_absolute() else (Path.cwd() / args.out)
    try:
        out_canon = out_resolved.resolve()
    except (OSError, RuntimeError):
        out_canon = out_resolved
    for inp in (fd_src, toml_src, dtb_src, ramdisk_src, mkbootimg_src,
                bootshim_prebuilt):
        try:
            same = inp.resolve() == out_canon
        except (OSError, RuntimeError):
            same = False
        if not same:
            try:
                si = inp.stat()
                so = out_resolved.stat()
                same = (si.st_dev, si.st_ino) == (so.st_dev, so.st_ino)
            except OSError:
                same = False
        if same:
            print(f"ERROR: --out is the same file as input {inp}: {out_resolved}; "
                  f"refusing to overwrite input", file=sys.stderr)
            sys.exit(1)

    work = args.work_dir.resolve()
    scratch_root = (ROOT / "tmp").resolve()
    if not str(work).startswith(str(scratch_root) + "/") and work != scratch_root:
        print(f"ERROR: --work-dir must be under {scratch_root}: {work}", file=sys.stderr)
        sys.exit(2)

    missing = [p for p in (fd_src, toml_src, dtb_src, ramdisk_src, mkbootimg_src)
               if not p.is_file()]
    if not bootshim_prebuilt.is_file() and not (mu / "BootShim" / "Makefile").is_file():
        missing.append(mu / "BootShim" / "Makefile")
        missing.append(mu / "BootShim" / "BootShim.S")
    if missing:
        fail_missing(missing)

    try:
        work.mkdir(parents=True, exist_ok=True)
        inputs = work / "inputs"
        inputs.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"ERROR: cannot create work dir {work}: {e}", file=sys.stderr)
        sys.exit(1)

    # --- a71.toml (copy; read model + all pack params from the copy) ---
    toml_copy = inputs / "a71.toml"
    try:
        shutil.copyfile(toml_src, toml_copy)
        with toml_copy.open("rb") as f:
            cfg = tomllib.load(f)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError, OSError) as e:
        print(f"ERROR: cannot parse a71.toml {toml_src}: {e}", file=sys.stderr)
        sys.exit(1)
    try:
        fd_base = cfg["uefi_fd"]["base"]
        fd_size = cfg["uefi_fd"]["size"]
        header_version = cfg["boot_image"]["header_version"]
        kernel_compression = cfg["boot_image_kernel"]["kernel_compression"]
        append_dtb = cfg["boot_image_kernel"]["append_dtb"]
        requires_khdr = cfg.get("boot_shim", {}).get("requires_kernel_header", False)
        model_count = cfg.get("status", {}).get("model_count")
    except (KeyError, TypeError, AttributeError) as e:
        print(f"ERROR: missing/invalid key in a71.toml {toml_src}: {e!r}", file=sys.stderr)
        sys.exit(1)
    def _is_int(v):
        return isinstance(v, int) and not isinstance(v, bool)
    if (not _is_int(fd_base) or not _is_int(fd_size) or not _is_int(header_version)
            or not isinstance(kernel_compression, str) or not isinstance(append_dtb, bool)
            or not isinstance(requires_khdr, bool)
            or (model_count is not None and not _is_int(model_count))):
        print(f"ERROR: wrong type in a71.toml {toml_src}: uefi_fd.base={fd_base!r} "
              f"uefi_fd.size={fd_size!r} header_version={header_version!r} "
              f"kernel_compression={kernel_compression!r} append_dtb={append_dtb!r} "
              f"requires_kernel_header={requires_khdr!r} model_count={model_count!r}",
              file=sys.stderr)
        sys.exit(1)
    model = 0 if args.model is None else args.model
    if model_count is not None and not (0 <= model < model_count):
        print(f"ERROR: model {model} out of range for model_count={model_count} in {toml_src}",
              file=sys.stderr)
        sys.exit(2)
    if header_version != 1 or kernel_compression != "gzip" or not append_dtb:
        print(f"ERROR: unsupported a71.toml pack params header_version={header_version} "
              f"kernel_compression={kernel_compression} append_dtb={append_dtb} in {toml_src}",
              file=sys.stderr)
        sys.exit(2)
    if fd_src.stat().st_size != fd_size:
        print(f"ERROR: FD size {fd_src.stat().st_size} != toml uefi_fd.size {fd_size}: {fd_src}",
              file=sys.stderr)
        sys.exit(1)
    try:
        fd_sha = sha256(fd_src)
    except OSError as e:
        print(f"ERROR: cannot read FD {fd_src}: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"FD chosen: {fd_src} sha256={fd_sha} size={fd_src.stat().st_size}")
    print(f"model: {model} (a71.toml status.model_count={model_count}, "
          f"build_uefi.py -m default 0) toml_sha256={sha256(toml_copy)}")
    print(f"toml params: uefi_fd.base={fd_base:#x} uefi_fd.size={fd_size:#x} "
          f"header_version={header_version} kernel_compression={kernel_compression} "
          f"append_dtb={append_dtb} requires_kernel_header={requires_khdr}")

    # --- BootShim.bin: copy prebuilt, else build from tmp copy per audit ---
    if bootshim_prebuilt.is_file():
        bootshim_copy = inputs / "BootShim.bin"
        try:
            shutil.copyfile(bootshim_prebuilt, bootshim_copy)
        except OSError as e:
            print(f"ERROR: cannot copy BootShim.bin {bootshim_prebuilt}: {e}", file=sys.stderr)
            sys.exit(1)
        print(f"BootShim.bin: prebuilt {bootshim_prebuilt} "
              f"sha256={sha256(bootshim_copy)} size={bootshim_copy.stat().st_size}")
    else:
        print(f"BootShim.bin: prebuilt absent ({bootshim_prebuilt}); building from tmp copy")
        shim_src_dir = work / "BootShim"
        try:
            shim_src_dir.mkdir(parents=True, exist_ok=True)
        except OSError as e:
            print(f"ERROR: cannot create work dir {shim_src_dir}: {e}", file=sys.stderr)
            sys.exit(1)
        for name in ("Makefile", "BootShim.S"):
            shutil.copyfile(mu / "BootShim" / name, shim_src_dir / name)
        cmd = ["make", f"REQUIRES_KERNEL_HEADER={int(requires_khdr)}",
               f"FD_BASE={hex(fd_base)}", f"FD_SIZE={hex(fd_size)}"]
        print("+ " + shlex.join(cmd) + f"  (cwd={shim_src_dir})")
        r = subprocess.run(cmd, cwd=shim_src_dir)
        if r.returncode != 0:
            print(f"ERROR: BootShim make failed rc={r.returncode}", file=sys.stderr)
            sys.exit(1)
        bootshim_copy = inputs / "BootShim.bin"
        shutil.copyfile(shim_src_dir / "BootShim.bin", bootshim_copy)
        print(f"BootShim.bin: built sha256={sha256(bootshim_copy)} size={bootshim_copy.stat().st_size}")

    # Kernel-header check: TextOffset/image_size quads must match toml FD geometry.
    shim = bootshim_copy.read_bytes()
    if requires_khdr:
        if len(shim) < 24:
            print(f"ERROR: BootShim.bin too short for kernel header ({len(shim)} < 24 bytes): {bootshim_prebuilt}",
                  file=sys.stderr)
            sys.exit(1)
        text_off, image_size = struct.unpack_from("<QQ", shim, 8)
        print(f"BootShim kernel-header check: text_offset={text_off:#x} image_size={image_size:#x}")
        if (text_off, image_size) != (fd_base, fd_size):
            print(f"ERROR: BootShim.bin built for FD_BASE={text_off:#x} FD_SIZE={image_size:#x}, "
                  f"a71.toml says {fd_base:#x}/{fd_size:#x}: {bootshim_prebuilt}", file=sys.stderr)
            sys.exit(1)

    # --- Copy remaining inputs ---
    dtb_copy = inputs / "a71.dtb"
    ramdisk_copy = inputs / "ramdisk"
    mkbootimg_copy = inputs / "mkbootimg.py"
    try:
        shutil.copyfile(dtb_src, dtb_copy)
        shutil.copyfile(ramdisk_src, ramdisk_copy)
        shutil.copyfile(mkbootimg_src, mkbootimg_copy)
    except OSError as e:
        print(f"ERROR: cannot copy pack inputs (dtb/ramdisk/mkbootimg) from {mu}: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"DTB: {dtb_src} sha256={sha256(dtb_copy)} size={dtb_copy.stat().st_size}")
    print(f"ramdisk: {ramdisk_src} sha256={sha256(ramdisk_copy)} size={ramdisk_copy.stat().st_size}")
    print(f"mkbootimg.py: {mkbootimg_src} sha256={sha256(mkbootimg_copy)}")

    # --- Steps per audit: concat -> gzip(mtime=0) -> +DTB -> mkbootimg v1 ---
    combined = work / "SILICIUM_UEFI.fd-bootshim"
    gz = work / "SILICIUM_UEFI.fd-bootshim.gz"
    kernel = work / "a71-kernel"
    try:
        combined.write_bytes(bootshim_copy.read_bytes() + fd_src.read_bytes())
        with gz.open("wb") as raw, gzip.GzipFile(filename="", mode="wb", compresslevel=9,
                                                  mtime=0, fileobj=raw) as g:
            g.write(combined.read_bytes())
        kernel.write_bytes(gz.read_bytes() + dtb_copy.read_bytes())
    except OSError as e:
        print(f"ERROR: cannot build kernel blob in {work}: {e}", file=sys.stderr)
        sys.exit(1)
    print(f"combined={combined.stat().st_size} gzip={gz.stat().st_size} (mtime=0) "
          f"kernel(gzip+dtb)={kernel.stat().st_size}")

    out = args.out if args.out.is_absolute() else (Path.cwd() / args.out)
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"ERROR: cannot create output parent dir {out.parent}: {e}", file=sys.stderr)
        sys.exit(1)
    cmd = [sys.executable, str(mkbootimg_copy),
           "--kernel", str(kernel), "--ramdisk", str(ramdisk_copy),
           "-o", str(out), "--header_version", str(header_version)]
    print("+ " + shlex.join(cmd))
    r = subprocess.run(cmd)
    if r.returncode != 0:
        print(f"ERROR: mkbootimg failed rc={r.returncode}", file=sys.stderr)
        sys.exit(1)

    head = out.read_bytes()[:2048]
    magic = head[:8]
    ksize, kaddr, _rsize = struct.unpack_from("<III", head, 8)
    print(f"out: {out} size={out.stat().st_size} sha256={sha256(out)}")
    print(f"header: magic={magic!r} kernel_size={ksize} kernel_addr={kaddr:#x}")
    if magic != b"ANDROID!" or ksize != kernel.stat().st_size:
        print("ERROR: output self-check failed (magic/kernel_size)", file=sys.stderr)
        sys.exit(1)
    print("pack-bootimg: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
