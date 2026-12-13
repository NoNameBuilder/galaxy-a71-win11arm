#!/usr/bin/env python3
"""BOOT292 harness: stock XBL extraction reproducibility, host-side.

Chain under test (each step pinned, see docs/mu-xbl-repro.txt):
  BL zip (50958440 B, sha256 a6d6fa4a...ff3ee50)
    -> .tar.md5 member (64655472 B per zip directory; full sha256
       61f3adb4...9be15d3 in docs/mu-xbl-repro.txt, not rehashed here
       to keep <=2s/case: tar is streamed, xbl.elf.lz4 is member 2)
    -> tar member xbl.elf.lz4 (2752506 B, sha256 a0dff29a...798ebcacb2)
    -> lz4 -dc -> xbl.elf (4194304 B, ELF64 AArch64,
       sha256 abd42e71ecc2f73148ded6aa9f17c860f3dd1d3cded9bcd660653510dc8f3500)
    -> scripts/extract-stock-drivers.py parse: extracted 42, missing 0,
       driver/raw rows byte-identical to the FD10-stack build log
       logs/phase-bootlane217-build-control2.log (source line sha256
       abd42e71..., census line "extracted 42 drivers, missing 0: none";
       FD10 builder scripts/fd-build-windows10.sh:213 runs the same
       extract command).
Python stdlib only; lz4 decompression uses the host lz4(1) binary
(stdlib has no lz4 codec). No compiling, no device/flash/QEMU, no git ops.

Baseline: PASS rc0. --seed N: N in 1..10 runs N mutated scratch copies,
any other N is an RNG seed for 3 copies; each case flips one byte in a
scratch lz4 copy or a scratch elf copy (alternating), must FAIL, overall
rc1, <=2s/case asserted. Scratch only tmp/phase-boot-292/; removed and
verified absent on exit in every mode.
"""
import argparse
import hashlib
import random
import shutil
import struct
import subprocess
import sys
import tarfile
import time
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BL_ZIP = Path("/home/signalss/Downloads/"
              "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip")
SCRATCH = ROOT / "tmp/phase-boot-292"
EXTRACT = ROOT / "scripts/extract-stock-drivers.py"
FD10_LOG = ROOT / "logs/phase-bootlane217-build-control2.log"
BL_ZIP_SHA = "a6d6fa4a569d4ee719e45ec40f76799390bc6a335e53f45a98abcd975ff3ee50"
BL_ZIP_SIZE = 50958440
TAR_NAME = "BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5"
TAR_SIZE = 64655472
LZ4_SHA = "a0dff29ab27f820dd8daba6e4d7f9c12e774c8a229567ec80a307a798ebcacb2"
LZ4_SIZE = 2752506
ELF_SHA = "abd42e71ecc2f73148ded6aa9f17c860f3dd1d3cded9bcd660653510dc8f3500"
ELF_SIZE = 4194304
CENSUS = "extracted 42 drivers, missing 0: none"
fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""), flush=True)
    if not ok:
        fails.append(label)
    return ok


def sha(b):
    return hashlib.sha256(b).hexdigest()


def fd10_rows():
    """Driver/raw/census lines after the pinned source line in FD10 log."""
    if not FD10_LOG.is_file():
        return []
    lines = FD10_LOG.read_text(errors="ignore").splitlines()
    src = [i for i, l in enumerate(lines) if l.startswith("source ") and ELF_SHA in l]
    if not src:
        return []
    i = src[-1]
    seg = []
    for l in lines[i + 1:]:
        seg.append(l)
        if l.startswith("extracted "):
            break
    return seg


def load_pristine(bl_zip):
    """(tar_name, tar_size, lz4_bytes) streamed from BL zip; raises on bad layout.

    Streaming stops after xbl.elf.lz4 (tar member 2), so the 51 MB of
    later tar members are never deflate-decompressed.
    """
    with zipfile.ZipFile(bl_zip) as zf:
        infos = [i for i in zf.infolist() if i.filename.endswith(".tar.md5")]
        if len(infos) != 1:
            raise ValueError(f"expected one .tar.md5 member, got {[i.filename for i in infos]}")
        info = infos[0]
        with zf.open(info) as raw, tarfile.open(fileobj=raw, mode="r|") as tf:
            for m in tf:
                if m.name == "xbl.elf.lz4":
                    return info.filename, info.file_size, tf.extractfile(m).read()
    raise ValueError("xbl.elf.lz4 not found in tar")


def lz4_decompress(path):
    """(rc, bytes); bytes empty on failure. Host lz4(1), frame format."""
    try:
        p = subprocess.run(["lz4", "-dc", "-q", str(path)], capture_output=True, timeout=5)
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, b"", str(e)
    return p.returncode, p.stdout, p.stderr.decode("utf-8", "replace").strip()[:200]


def verify(tag, lz4_path, elf_path, out_drivers, tar_info):
    """Check pinned sizes/shas, ELF header, lz4 round-trip, extract census."""
    t0 = time.time()
    before = len(fails)
    lz4b = lz4_path.read_bytes() if lz4_path.is_file() else b""
    elfb = elf_path.read_bytes() if elf_path.is_file() else b""
    print(f"[{tag}] lz4 size={len(lz4b)} sha256={sha(lz4b)}")
    print(f"[{tag}] elf size={len(elfb)} sha256={sha(elfb)}")
    if tar_info is not None:
        check(f"{tag} tar member name", tar_info[0] == TAR_NAME, tar_info[0])
        check(f"{tag} tar zip-dir size == {TAR_SIZE}", tar_info[1] == TAR_SIZE, f"got {tar_info[1]}")
    check(f"{tag} lz4 size == {LZ4_SIZE}", len(lz4b) == LZ4_SIZE, f"got {len(lz4b)}")
    check(f"{tag} lz4 sha256 == pinned", sha(lz4b) == LZ4_SHA, sha(lz4b))
    check(f"{tag} elf size == {ELF_SIZE}", len(elfb) == ELF_SIZE, f"got {len(elfb)}")
    check(f"{tag} elf sha256 == pinned", sha(elfb) == ELF_SHA, sha(elfb))
    hdr_ok = (len(elfb) >= 20 and elfb[:4] == b"\x7fELF" and elfb[4] == 2 and elfb[5] == 1
              and struct.unpack_from("<HH", elfb, 16) == (2, 183))
    check(f"{tag} elf header ELF64 LE EXEC AArch64", hdr_ok,
          f"magic={elfb[:4]!r} class={elfb[4] if len(elfb) > 4 else '-'} "
          f"type/machine={struct.unpack_from('<HH', elfb, 16) if len(elfb) >= 20 else '-'}")
    rc, dec, err = lz4_decompress(lz4_path)
    check(f"{tag} lz4 -dc scratch copy rc0", rc == 0, err)
    if rc == 0:
        check(f"{tag} lz4 round-trip == elf file", dec == elfb,
              f"dec size={len(dec)} sha256={sha(dec)}")
        check(f"{tag} lz4 round-trip sha256 == pinned", sha(dec) == ELF_SHA, sha(dec))
    # extract-stock parse path (same invocation shape as FD10 builder).
    p = subprocess.run([sys.executable, str(EXTRACT), str(elf_path), str(out_drivers)],
                       capture_output=True, text=True, timeout=10)
    out_lines = p.stdout.splitlines()
    check(f"{tag} extract-stock rc0", p.returncode == 0, p.stderr.strip()[:200])
    src_line = out_lines[0] if out_lines else ""
    check(f"{tag} extract source sha256 == elf sha", sha(elfb) in src_line and ELF_SHA in src_line,
          src_line)
    check(f"{tag} census == FD10 log", bool(out_lines) and out_lines[-1] == CENSUS,
          out_lines[-1] if out_lines else "no stdout")
    seg = fd10_rows()
    check(f"{tag} driver/raw rows == FD10 log segment", bool(seg) and out_lines[1:] == seg,
          f"new={len(out_lines) - 1} fd10={len(seg)} log={FD10_LOG.name}")
    return len(fails) - before, time.time() - t0


def cleanup_scratch():
    if SCRATCH.resolve().parent != (ROOT / "tmp").resolve() or SCRATCH.name != "phase-boot-292":
        print(f"SCRATCH-GUARD REFUSED {SCRATCH}")
        return False
    shutil.rmtree(SCRATCH, ignore_errors=True)
    absent = not SCRATCH.exists()
    print(f"SCRATCH {SCRATCH} absent_after_cleanup={absent}")
    return absent


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--bl", default=str(BL_ZIP))
    ap.add_argument("--seed", nargs="?", const=1, type=int, default=None,
                    help="fuzz scratch lz4/elf copies (N=1..10 cases, else RNG seed, 3 cases); must FAIL rc1")
    args = ap.parse_args(argv)
    print(f"BL {args.bl}")
    print(f"SCRATCH {SCRATCH}")
    bl = Path(args.bl)
    if not bl.is_file():
        print(f"BLOCKED BL zip missing: {bl}")
        cleanup_scratch()
        return 2
    if shutil.which("lz4") is None:
        print("BLOCKED lz4 binary not found on PATH")
        cleanup_scratch()
        return 2
    try:
        h = hashlib.sha256()
        n = 0
        with bl.open("rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                n += len(chunk)
                h.update(chunk)
        check("BL zip size == pinned", n == BL_ZIP_SIZE, f"got {n}")
        check("BL zip sha256 == pinned", h.hexdigest() == BL_ZIP_SHA, h.hexdigest())
        try:
            tar_name, tar_size, lz4_pristine = load_pristine(bl)
        except (zipfile.BadZipFile, tarfile.TarError, KeyError, ValueError) as e:
            check("BL zip/tar layout", False, str(e))
            print(f"RESULT: FAIL rc1 fails={len(fails)}")
            return 1
        SCRATCH.mkdir(parents=True, exist_ok=True)
        if args.seed is None:
            lz4_path = SCRATCH / "xbl.elf.lz4"
            elf_path = SCRATCH / "xbl.elf"
            lz4_path.write_bytes(lz4_pristine)
            rc, dec, err = lz4_decompress(lz4_path)
            check("baseline lz4 -dc rc0", rc == 0, err)
            elf_path.write_bytes(dec if rc == 0 else b"")
            new, dt = verify("baseline", lz4_path, elf_path,
                             SCRATCH / "out/Drivers", (tar_name, tar_size))
            print(f"BASELINE elapsed_s={dt:.3f} new_fails={new}")
            if dt > 2:
                check("baseline <=2s", False, f"{dt:.3f}s")
            if fails:
                print(f"RESULT: FAIL rc1 fails={len(fails)}")
                return 1
            print("RESULT: PASS rc0 (zip->tar->lz4->elf pinned; extract 42/0 rows == FD10 log)")
            return 0
        # Seed mode: mutated scratch lz4/elf copies must FAIL.
        n_cases = args.seed if 1 <= args.seed <= 10 else 3
        rng = random.Random(args.seed * 1000003 + 0xB292)
        rc, elf_pristine, err = lz4_decompress_after_write(lz4_pristine)
        if rc != 0:
            print(f"BLOCKED pristine lz4 decompress failed: {err}")
            return 2
        print(f"SEED N={args.seed} cases={n_cases} rng=Random({args.seed * 1000003 + 0xB292:#x})")
        seed_bad = 0
        for i in range(n_cases):
            target = "lz4" if i % 2 == 0 else "elf"
            src = lz4_pristine if target == "lz4" else elf_pristine
            mutated = bytearray(src)
            off = rng.randrange(len(mutated))
            mutated[off] ^= 0xFF
            lz4_path = SCRATCH / f"seed-{i}.xbl.elf.lz4"
            elf_path = SCRATCH / f"seed-{i}.xbl.elf"
            lz4_path.write_bytes(mutated if target == "lz4" else lz4_pristine)
            elf_path.write_bytes(mutated if target == "elf" else elf_pristine)
            saved = list(fails)
            fails.clear()
            new, dt = verify(f"seed{i}-{target}", lz4_path, elf_path,
                             SCRATCH / f"seed-{i}-out/Drivers", None)
            case_fails = list(fails)
            fails[:] = saved
            if dt > 2:
                seed_bad += 1
                print(f"SEED-CASE {i} target={target} off={off} elapsed_s={dt:.3f} >2s VIOLATION")
            elif new == 0:
                seed_bad += 1
                print(f"SEED-CASE {i} target={target} off={off} elapsed_s={dt:.3f} UNEXPECTED-PASS (must FAIL)")
            else:
                print(f"SEED-CASE {i} target={target} off={off} elapsed_s={dt:.3f} fails={new} as_required=FAIL")
                for f in case_fails:
                    print(f"  seed-fail: {f}")
            lz4_path.unlink(missing_ok=True)
            elf_path.unlink(missing_ok=True)
            shutil.rmtree(SCRATCH / f"seed-{i}-out", ignore_errors=True)
        if seed_bad:
            print(f"RESULT: FAIL rc1 (seed harness defect, bad_cases={seed_bad})")
            return 1
        print("RESULT: FAIL rc1 (all seeded lz4/elf copies failed their checks, as required)")
        return 1
    finally:
        if not cleanup_scratch():
            print("SCRATCH-CLEANUP FAILED")


def lz4_decompress_after_write(pristine):
    p = SCRATCH / "pristine.xbl.elf.lz4"
    p.write_bytes(pristine)
    rc, dec, err = lz4_decompress(p)
    p.unlink(missing_ok=True)
    return rc, dec, err


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
