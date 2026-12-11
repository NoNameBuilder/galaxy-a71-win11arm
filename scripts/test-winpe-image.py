#!/usr/bin/env python3
"""Harness: fixture WinPE tree -> scripts/make-winpe-image.py -> parse-back.

Stdlib + wimlib-imagex + mtools/mkfs.fat. Builds fixture PE tree in
tmp/phase-winpe/test (tiny REAL sources/boot.wim via wimlib capture),
runs the builder at --size-mib 64 with --fd out/SILICIUM_UEFI-windows8.fd,
parses GPT (protective MBR, CRCs, ESP+pe types/LBAs), extracts both FAT
slices with mtools and asserts hash equality for
EFI/Microsoft/Boot/bootmgfw.efi, BCD, sources/boot.wim, synthesized
EFI/BOOT/BOOTAA64.EFI, and the FD (ESP only). A second builder run
WITHOUT --fd asserts the FD is then absent. Seed mode (--seed-only, and
the seed segment of a full run): fixture tree missing sources/boot.wim
must make the builder exit 1 naming boot.wim and write no image.
Exit 0 PASS, 1 FAIL (incl. tool-missing; never skip-pass).
"""
import hashlib, os, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-winpe" / "test"
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
PE_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
SIZE_MIB, ESP_MIB = 64, 32
SEED_ONLY = "--seed-only" in sys.argv[1:]
FAILS = []


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILS.append(name)
    return ok


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run_cmd(cmd):
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, cwd=str(ROOT))
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def run_builder(args):
    cmd = [sys.executable, str(ROOT / "scripts" / "make-winpe-image.py")] + [str(x) for x in args]
    print("+ " + " ".join(cmd), flush=True)
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, cwd=str(ROOT), timeout=600)
        rc, out = r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        rc, out = -1, "TIMEOUT builder"
    for ln in out.splitlines():
        if any(t in ln for t in ("FAIL", "MISSING", "SYNTH", "PE-FILE", "OUT ", "DONE", "LAYOUT", "FD embedded", "populated")):
            print("  | " + ln, flush=True)
    return rc, out


def mrun(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       env={**os.environ, "MTOOLS_SKIP_CHECK": "1"})
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} exit {r.returncode}: {(r.stderr or r.stdout or '')[:400]}")
    return r


def parse_gpt(path):
    size = path.stat().st_size
    total = size // SECTOR

    def read_at(off, n):
        with open(path, "rb") as f:
            f.seek(off)
            return f.read(n)

    def hdr(lba):
        h = read_at(lba * SECTOR, SECTOR)
        sig, _rev, hsz, hcrc = struct.unpack_from("<8sIII", h, 0)
        calc = zlib.crc32(h[:16] + b"\0\0\0\0" + h[20:20 + hsz - 20]) & 0xFFFFFFFF if 92 <= hsz <= 512 else None
        ent_lba, n_ent, ent_sz, ent_crc = struct.unpack_from("<QIII", h, 72)
        ents = read_at(ent_lba * SECTOR, n_ent * ent_sz)
        return sig, hcrc, calc, ent_lba, n_ent, ent_sz, ent_crc, ents

    sig, hcrc, calc, _el, n_ent, ent_sz, ent_crc, ents = hdr(1)
    check("gpt-primary-sig", sig == b"EFI PART", repr(sig))
    check("gpt-primary-crc", hcrc == calc)
    check("gpt-entries-crc", ent_crc == (zlib.crc32(ents) & 0xFFFFFFFF))
    check("gpt-entries-shape", n_ent == 32 and ent_sz == 128, f"n={n_ent} sz={ent_sz}")
    sig2, hcrc2, calc2 = hdr(total - 1)[:3]
    check("gpt-backup-sig-crc", sig2 == b"EFI PART" and hcrc2 == calc2)
    mbr = read_at(0, SECTOR)
    check("protective-mbr", mbr[510:512] == b"\x55\xaa" and mbr[450] == 0xEE, f"sig={mbr[510:512].hex()}")
    parts = []
    for i in range(len(ents) // 128):
        e = ents[i * 128:(i + 1) * 128]
        typ = uuid.UUID(bytes_le=e[0:16])
        if typ == uuid.UUID(int=0):
            continue
        first, last, _a = struct.unpack_from("<QQQ", e, 32)
        name = e[56:128].decode("utf-16-le", "replace").rstrip("\0")
        parts.append({"type": typ, "first": first, "last": last, "name": name})
    return parts, total


def extract_slice(img, off, size, dest):
    with open(img, "rb") as f, open(dest, "wb") as o:
        f.seek(off)
        remaining = size
        while remaining > 0:
            chunk = f.read(min(1 << 20, remaining))
            if not chunk:
                break
            o.write(chunk)
            remaining -= len(chunk)


def build_fixture(tree, with_wim=True):
    bootdir = tree / "EFI" / "Microsoft" / "Boot"
    bootdir.mkdir(parents=True)
    (tree / "sources").mkdir(parents=True)
    files = {
        "EFI/Microsoft/Boot/bootmgfw.efi": b"MZ-FAKE-BOOTMGFW-ARM64-A71WINPE-" + b"B" * 4096,
        "EFI/Microsoft/Boot/BCD": b"FAKE-BCD-HIVE-A71WINPE-" + b"C" * 512,
        "EFI/Microsoft/Boot/boot.sdi": b"FAKE-BOOT-SDI-A71WINPE-" + b"S" * 1024,
        "EFI/Microsoft/Boot/winload.efi": b"MZ-FAKE-WINLOAD-ARM64-A71WINPE-" + b"W" * 2048,
    }
    for rel, data in files.items():
        p = tree / rel
        p.write_bytes(data)
    if with_wim:
        wimsrc = tree.parent / (tree.name + "-wimsrc")
        for rel, data in (("Windows/System32/winpeshl.ini", b"[LaunchApps]\n"),
                          ("Windows/System32/test.txt", b"winpe fixture " + b"T" * 512),
                          ("Windows/explorer.exe", b"MZ-FAKE-EXPLORER-" + b"E" * 512)):
            p = wimsrc / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
        wim = tree / "sources" / "boot.wim"
        rc, out = run_cmd(["wimlib-imagex", "capture", wimsrc, wim, "Windows PE fixture", "--compress=none"])
        if rc != 0 or not wim.is_file():
            raise RuntimeError(f"wimlib capture failed rc={rc}: {out[-500:]}")
    return tree


def run_seed():
    seed_tree = WORK / "seed-pe"
    if seed_tree.exists():
        shutil.rmtree(seed_tree)
    build_fixture(seed_tree, with_wim=False)
    seed_img = WORK / "seed-winpe.img"
    seed_img.unlink(missing_ok=True)
    rc, out = run_builder(["--pe-dir", seed_tree, "--out", seed_img,
                           "--size-mib", SIZE_MIB, "--work-dir", WORK / "build-seed"])
    check("seed-exit1", rc == 1, f"exit={rc}")
    check("seed-names-boot-wim", "missing required PE file: sources/boot.wim" in out)
    check("seed-no-image", not seed_img.exists(), str(seed_img))
    if rc == 1 and "sources/boot.wim" in out and not seed_img.exists():
        print("SEED-DETECTED builder refused tree missing sources/boot.wim, named the file, wrote nothing")


def main():
    print(f"INFO  winpe harness seed_only={SEED_ONLY} work={WORK}")
    missing = [t for t in ("mkfs.fat", "mcopy", "mmd", "mdir", "wimlib-imagex") if not shutil.which(t)]
    if missing:
        check(f"tool-present-{','.join(missing)}", False, f"missing {', '.join(missing)}; FAIL honestly, never skip-pass")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1
    for tool in ("mkfs.fat", "mcopy", "mdir", "wimlib-imagex", "ntfs-3g"):
        print(f"TOOL  {tool}: {shutil.which(tool) or 'MISSING'}")
    fd = ROOT / "out" / "SILICIUM_UEFI-windows8.fd"
    if not check("fd-exists", fd.is_file(), str(fd)):
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    fd_sha = sha256(fd)
    print(f"SNAP  FD {fd} sha256={fd_sha} size={fd.stat().st_size}")
    print(f"SNAP  builder sha256={sha256(ROOT / 'scripts' / 'make-winpe-image.py')}")

    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)

    if SEED_ONLY:
        run_seed()
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0

    tree = WORK / "pe-tree"
    build_fixture(tree, with_wim=True)
    rc, out = run_cmd(["wimlib-imagex", "info", tree / "sources" / "boot.wim", "1"])
    check("wiminfo-fixture-index1", rc == 0 and "Windows PE fixture" in out, f"exit={rc}")
    fx = {rel: sha256(tree / rel) for rel in
          ("EFI/Microsoft/Boot/bootmgfw.efi", "EFI/Microsoft/Boot/BCD",
           "EFI/Microsoft/Boot/boot.sdi", "EFI/Microsoft/Boot/winload.efi", "sources/boot.wim")}
    for rel, h in fx.items():
        print(f"SNAP  fixture {rel} sha256={h} size={(tree / rel).stat().st_size}")

    img = WORK / "winpe.img"
    rc, out = run_builder(["--pe-dir", tree, "--out", img, "--size-mib", SIZE_MIB,
                           "--esp-mib", ESP_MIB, "--fd", fd, "--work-dir", WORK / "build"])
    check("builder-exit0", rc == 0, f"exit={rc}")
    check("builder-log-synth-bootaa64", "SYNTH EFI/BOOT/BOOTAA64.EFI" in out)
    check("builder-log-no-ntfs-needed", "ntfs-3g: MISSING" in out or "ntfs-3g:" in out, "ntfs-3g logged, never gated")
    if not check("image-exists", img.is_file(), str(img)):
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    check("image-size-64mib", img.stat().st_size == SIZE_MIB * 1024 * 1024, str(img.stat().st_size))
    print(f"SNAP  image sha256={sha256(img)}")

    parts, total_sectors = parse_gpt(img)
    by_name = {p["name"]: p for p in parts}
    esp_part, pe_part = by_name.get("ESP"), by_name.get("pe")
    check("gpt-partition-count-2", len(parts) == 2, str([(p["name"], str(p["type"])) for p in parts]))
    check("gpt-esp-partition", bool(esp_part) and esp_part["type"] == ESP_TYPE
          and esp_part["first"] == 34 and esp_part["last"] == 34 + ESP_MIB * 2048 - 1, str(esp_part))
    check("gpt-pe-partition", bool(pe_part) and pe_part["type"] == PE_TYPE
          and pe_part["first"] == esp_part["last"] + 1 and pe_part["last"] == total_sectors - 34 - 1,
          str(pe_part))

    xt = WORK / "extract"
    xt.mkdir(exist_ok=True)
    for part, label, fatname, want_fd in ((esp_part, "ESP", "esp.fat", True), (pe_part, "pe", "pe.fat", False)):
        if not part:
            continue
        off = part["first"] * SECTOR
        size = (part["last"] - part["first"] + 1) * SECTOR
        fat = WORK / fatname
        extract_slice(img, off, size, fat)
        try:
            listing = mrun(["mdir", "-i", fat, "-/"]).stdout
            print(f"MDIR-{label} (recursive, first 30 lines)\n" + "\n".join(listing.splitlines()[:30]))
            up = listing.upper()
            for needle in ("BOOTMGFW.EFI", "WINLOAD.EFI", "BOOT.SDI", "BOOT.WIM", "BOOTAA64.EFI"):
                check(f"{label}-mdir-has-{needle}", needle in up)
            check(f"{label}-mdir-fd-iff", ("SILICIUM_UEFI.FD" in up or "SILICI~1 FD" in up) == want_fd,
                  f"fd-listed={('SILICIUM' in up)} expected={want_fd}")
            for src, rel, key in ((r"::/EFI/Microsoft/Boot/bootmgfw.efi", "EFI/Microsoft/Boot/bootmgfw.efi", "bootmgfw"),
                                  (r"::/EFI/Microsoft/Boot/BCD", "EFI/Microsoft/Boot/BCD", "BCD"),
                                  (r"::/sources/boot.wim", "sources/boot.wim", "boot.wim"),
                                  (r"::/EFI/BOOT/BOOTAA64.EFI", "EFI/Microsoft/Boot/bootmgfw.efi", "bootaa64")):
                dst = xt / f"{label}-{key}"
                mrun(["mcopy", "-i", fat, src, dst])
                check(f"{label}-{key}-sha256", sha256(dst) == fx[rel],
                      f"extracted={sha256(dst)[:16]}... fixture={fx[rel][:16]}... rel={rel}")
            if want_fd:
                dst = xt / "ESP-SILICIUM_UEFI.fd"
                mrun(["mcopy", "-i", fat, r"::/EFI/BOOT/SILICIUM_UEFI.fd", dst])
                check("ESP-fd-sha256", sha256(dst) == fd_sha,
                      f"extracted={sha256(dst)[:16]}... fd={fd_sha[:16]}... ({fd.name})")
        except Exception as e:
            check(f"{label}-extract", False, str(e))

    # --- no-FD run: FD must be absent ---
    img2 = WORK / "winpe-nofd.img"
    rc, out = run_builder(["--pe-dir", tree, "--out", img2, "--size-mib", SIZE_MIB,
                           "--esp-mib", ESP_MIB, "--work-dir", WORK / "build-nofd"])
    check("nofd-builder-exit0", rc == 0, f"exit={rc}")
    if img2.is_file():
        esp2 = WORK / "esp-nofd.fat"
        extract_slice(img2, 34 * SECTOR, ESP_MIB * 1024 * 1024, esp2)
        try:
            up = mrun(["mdir", "-i", esp2, "-/"]).stdout.upper()
            check("nofd-fd-absent", "SILICIUM_UEFI" not in up and "SILICI~1" not in up)
        except Exception as e:
            check("nofd-extract", False, str(e))

    run_seed()
    print(f"SNAP-END FD sha256={sha256(fd)} {'unchanged' if sha256(fd) == fd_sha else 'CHANGED'}")
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}")
        print(f"\nFAILURES: {', '.join(FAILS + [str(e)])}")
        sys.exit(1)
