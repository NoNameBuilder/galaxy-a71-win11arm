#!/usr/bin/env python3
"""Rehearsal GPT/ESP image (NOT bootable, no ISO). Stdlib + mtools/mkfs.fat.

Builds out/a71-esp-rehearsal.img: GPT (512 MiB ESP + 256 MiB placeholder
Windows partition) reusing scripts/make-gpt.py functions read-only via
importlib (fallback: duplicated minimal writer below if import fails).
ESP is formatted FAT32 standalone, populated with mtools, then dd-written
into the GPT ESP slice. Windows partition gets only a text marker.

Production layout (32768 MiB, build.sh/`make image`) is unchanged; the
256 MiB Windows slice here is a rehearsal deviation, see
IMAGE-REHEARSAL-AUDIT.md. Inputs are hash-snapshotted at start and copied
to scratch, so a concurrent AR-lane manifest regeneration cannot tear
the build; any post-build change of the originals is logged.
"""
import argparse, hashlib, importlib.util, os, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
DISK_GUID = uuid.UUID("a71e5000-0001-4000-8000-000000000001")
ESP_GUID = uuid.UUID("a71e5000-0002-4000-8000-000000000002")
WIN_GUID = uuid.UUID("a71e5000-0003-4000-8000-000000000003")
TOOLS = ("mkfs.fat", "mcopy", "mmd", "mdir")


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")

README_TEMPLATE = """\
A71 ESP REHEARSAL - NOT BOOTABLE - NO WINDOWS INSTALLED HERE
============================================================

This ESP slice was built by scripts/make-image-rehearsal.py on the host.
It proves the GPT + FAT32 ESP pipeline only. It is NOT a bootable
Windows image: there is no bootmgfw.efi, no EFI/Microsoft BCD, and the
Windows partition contains only a text placeholder marker.

Files here:
  /EFI/BOOT/SILICIUM_UEFI.fd     snapshot of out/SILICIUM_UEFI-windows3.fd
  /A71DRV/driver-manifest.json   snapshot of out/driver-manifest.json
  /A71DRV/README.txt             this file

Snapshot hashes (sha256, taken at build start):
  SILICIUM_UEFI-windows3.fd  {fd_sha}
  driver-manifest.json       {manifest_sha}

Production image (with a real Windows 11 ARM ISO):
  bootmgfw.efi and the rest of EFI/Microsoft/Boot come from the
  user-supplied ISO (EFI/Microsoft/Boot/bootmgfw.efi inside it); they
  are proprietary Microsoft files and are never fabricated here.

  1. Copy config/a71.env.example to config/a71.env and set:
       WIN11ARM_ISO=/path/to/Win11_ARM64.iso
       IMAGE_PATH=out/a71-win11arm.img
       IMAGE_SIZE_MIB=32768
       ESP_SIZE_MIB=512
       DRIVERS_DIR=vendor/drivers   (staged Moorea tree, see DRIVERS-AUDIT.md)
  2. make image        # = bash build.sh; needs 7z, mtools, mkfs.fat on host
  3. Populate ESP with EFI/Microsoft + EFI/BOOT from the extracted ISO,
     apply install.wim to the Windows partition, inject drivers
     (build.sh lists these as manual steps; they are not automated).
  4. python3 scripts/validate.py
"""


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def run(cmd, env=None, capture=False):
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], env=env,
                       capture_output=True if capture else False, text=True)
    if capture:
        out = (r.stdout or "") + (r.stderr or "")
        r.text = out
    if r.returncode != 0:
        raise RuntimeError(f"command failed ({r.returncode}): {cmd[0]}")
    return r


def tool_versions():
    lines = []
    def probe(cmd):
        try:
            return subprocess.run(cmd, capture_output=True, text=True)
        except OSError:
            return None

    for t in ("mcopy", "mdir", "mmd"):
        p = shutil.which(t)
        if p:
            r = probe([t, "--version"])
            first = (((r.stdout + r.stderr).strip().splitlines() or [""])[0]
                     if r else "(probe failed)")
            lines.append(f"{t}: {p} :: {first}")
    mk = shutil.which("mkfs.fat")
    if mk:
        lines.append(f"mkfs.fat: {mk} (dosfstools; no --version flag)")
        q = probe(["pacman", "-Q", "dosfstools", "mtools"])
        if q is not None and q.returncode == 0:
            lines.append("pacman -Q: " + "; ".join(q.stdout.splitlines()))
        else:
            s = probe(["strings", mk])
            hits = [ln.strip() for ln in (s.stdout.splitlines() if s else [])
                    if "dosfstools" in ln.lower()][:2]
            if hits:
                lines.append("strings mkfs.fat: " + "; ".join(hits))
    return lines


# --- GPT writer: reused from make-gpt.py when importable, else minimal copy ---
def load_make_gpt():
    path = ROOT / "scripts" / "make-gpt.py"
    try:
        spec = importlib.util.spec_from_file_location("a71_make_gpt", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        assert mod.SECTOR == SECTOR and mod.ESP_TYPE == ESP_TYPE and mod.WIN_TYPE == WIN_TYPE
        return mod.crc, mod.entry, mod.header, "imported scripts/make-gpt.py"
    except Exception as e:  # fallback duplicated below; log why
        print(f"INFO  make-gpt.py import failed ({e}); using duplicated minimal GPT writer")

        def crc(b):
            return zlib.crc32(b) & 0xFFFFFFFF

        def entry(typ, uniq, first, last, name):
            e = struct.pack("<16s16sQQQ", typ.bytes_le, uniq.bytes_le, first, last, 0)
            return e + name.encode("utf-16-le")[:72].ljust(72, b"\0")

        def header(my_lba, alt_lba, ent_lba, disk_guid, ent_crc, total):
            h = struct.pack("<8sIIIIQQQQ16sQIII", b"EFI PART", 0x00010000, 92, 0, 0,
                            my_lba, alt_lba, 34, total - 34, disk_guid.bytes_le,
                            ent_lba, 32, 128, ent_crc)
            h = h.ljust(92, b"\0")
            return h[:16] + struct.pack("<I", crc(h)) + h[20:]

        return crc, entry, header, "duplicated minimal writer (import failed)"


def main():
    ap = _Parser(description=__doc__)
    ap.add_argument("--out", default="out/a71-esp-rehearsal.img")
    ap.add_argument("--fd", default="out/SILICIUM_UEFI-windows3.fd")
    ap.add_argument("--manifest", default="out/driver-manifest.json")
    ap.add_argument("--esp-mib", type=int, default=512)
    ap.add_argument("--win-mib", type=int, default=256)
    ap.add_argument("--work-dir", default="tmp/phase-image")
    a = ap.parse_args()

    def rp(p):
        p = Path(p)
        return p if p.is_absolute() else ROOT / p

    out, fd, manifest, work = rp(a.out), rp(a.fd), rp(a.manifest), rp(a.work_dir)
    print(f"INFO  rehearsal image: {out} ESP={a.esp_mib} MiB Windows-placeholder={a.win_mib} MiB")
    if a.esp_mib < 1 or a.win_mib < 1 or a.esp_mib > 1048576 or a.win_mib > 1048576 or a.esp_mib + a.win_mib > 1048576:
        print(f"FAIL  sizes unusable: ESP={a.esp_mib} MiB Windows={a.win_mib} MiB (need >=1 MiB each, sum <=1048576 MiB)")
        return 1

    # Tool check first: fail clean before creating any output.
    missing = [t for t in TOOLS if not shutil.which(t)]
    for ln in tool_versions():
        print("TOOL  " + ln)
    if missing:
        print(f"FAIL  missing host tool(s): {', '.join(missing)} (install mtools/dosfstools)")
        return 1
    for p, label in ((fd, "FD"), (manifest, "driver-manifest")):
        if not p.is_file():
            print(f"FAIL  {label} input missing/not a regular file: {p}")
            return 1

    # Snapshot inputs at start (AR lane may regenerate manifest concurrently).
    try:
        fd_sha, man_sha = sha256(fd), sha256(manifest)
        print(f"SNAP  FD sha256       = {fd_sha}  ({fd} {fd.stat().st_size} B)")
        print(f"SNAP  manifest sha256 = {man_sha}  ({manifest} {manifest.stat().st_size} B)")
    except OSError as e:
        print(f"FAIL  cannot read input (FD/driver-manifest): {e}")
        return 1

    work = work.resolve()
    # ponytail: alias/fifo guards before staging writes; staged names fixed so fd/man basename collisions cannot overwrite each other/README (upgrade: per-input staged names if work dir ever inspected externally)
    _outr = out.resolve()
    _fdr, _manr = fd.resolve(), manifest.resolve()
    _alias = _outr.is_relative_to(work) or _outr == _fdr or _outr == _manr or _fdr.is_relative_to(work) or _manr.is_relative_to(work)
    if out.exists() and not out.is_symlink() and (os.path.samefile(out, fd) or os.path.samefile(out, manifest)):
        _alias = True
    if out.is_symlink() or (out.exists() and not out.is_file()) or (out.exists() and out.is_file() and out.stat().st_nlink > 1):
        print(f"FAIL  --out is not a single-link regular file (symlink/fifo/device/hardlink refused): {out}")
        return 1
    if _alias or work.is_relative_to(_fdr.parent) or work.is_relative_to(_manr.parent):
        print(f"FAIL  --out/--work-dir overlaps input/work: out={out} work={work} -- no output written")
        return 1
    for _wp in (work / "input", work / "input" / "input.fd", work / "input" / "input.json", work / "input" / "README.txt", work / "esp.fat"):
        if _wp.is_symlink() or (_wp.exists() and not _wp.is_file() and _wp.name != "input") or (_wp.exists() and _wp.is_file() and _wp.stat().st_nlink > 1):
            print(f"FAIL  --work-dir contains non-regular/symlink/multi-link file: {_wp} -- no output written")
            return 1
    try:
        (work / "input").mkdir(parents=True, exist_ok=True)
        staged_fd = work / "input" / "input.fd"
        staged_man = work / "input" / "input.json"
        shutil.copy2(fd, staged_fd)
        shutil.copy2(manifest, staged_man)
        readme = work / "input" / "README.txt"
        readme.write_text(README_TEMPLATE.format(fd_sha=fd_sha, manifest_sha=man_sha))
        os.utime(readme, (1704067200, 1704067200))  # fixed mtime: deterministic-ish ESP
    except (OSError, shutil.Error) as e:
        print(f"FAIL  cannot stage inputs in work dir {work}: {e}")
        return 1

    crc, entry, header, gpt_src = load_make_gpt()
    print(f"INFO  GPT writer: {gpt_src}")

    esp_sectors, win_sectors = a.esp_mib * 2048, a.win_mib * 2048
    total = 34 + esp_sectors + win_sectors + 33
    esp_first, esp_last = 34, 34 + esp_sectors - 1
    win_first, win_last = esp_last + 1, esp_last + win_sectors
    print(f"INFO  total={total} sectors ({total * SECTOR} B) ESP=[{esp_first},{esp_last}] "
          f"Windows(placeholder)=[{win_first},{win_last}]")

    try:
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        print(f"FAIL  cannot create output dir {out.parent}: {e}")
        return 1
    env = dict(os.environ, MTOOLS_SKIP_CHECK="1")
    try:
        entries = entry(ESP_TYPE, ESP_GUID, esp_first, esp_last, "ESP")
        entries += entry(WIN_TYPE, WIN_GUID, win_first, win_last, "Windows")
        entries = entries.ljust(32 * 128, b"\0")  # make-gpt.py shape: 32 entries x 128 B
        ecrc = crc(entries)
        with open(out, "wb") as f:
            f.truncate(total * SECTOR)
            f.seek(446)
            f.write(bytes([0x00, 0x00, 0x02, 0x00, 0xEE, 0xFF, 0xFF, 0xFF])
                    + struct.pack("<II", 1, min(total - 1, 0xFFFFFFFF)))
            f.write(b"\0" * 48 + b"\x55\xaa")
            f.seek(SECTOR)
            f.write(header(1, total - 1, 2, DISK_GUID, ecrc, total))
            f.seek(2 * SECTOR)
            f.write(entries)
            f.seek((total - 33) * SECTOR)
            f.write(entries)
            f.seek((total - 1) * SECTOR)
            f.write(header(total - 1, 1, total - 33, DISK_GUID, ecrc, total))
            # Windows placeholder: text marker only, rest stays zeroed.
            marker = (b"REHEARSAL PLACEHOLDER - NOT WINDOWS - NOT BOOTABLE\r\n"
                      b"Real Windows is applied here only by the production\n"
                      b"`make image` path from WIN11ARM_ISO. See README.txt.\r\n")
            f.seek(win_first * SECTOR)
            f.write(marker.ljust(4096, b"\0"))

        # ESP: standalone FAT32 file, populated via mtools, then written in.
        esp = work / "esp.fat"
        with open(esp, "wb") as f:
            f.truncate(a.esp_mib * 1024 * 1024)
        run(["mkfs.fat", "-F", "32", "-S", "512", "-i", "A71E5001", "-n", "A71ESP", esp], env)
        for d in ("::/EFI", "::/EFI/BOOT", "::/A71DRV"):
            run(["mmd", "-i", esp, d], env)
        run(["mcopy", "-i", esp, staged_fd, "::/EFI/BOOT/SILICIUM_UEFI.fd"], env)
        run(["mcopy", "-i", esp, staged_man, "::/A71DRV/driver-manifest.json"], env)
        run(["mcopy", "-i", esp, readme, "::/A71DRV/README.txt"], env)
        r = run(["mdir", "-i", esp, "-/"], env, capture=True)
        print("MDIR\n" + r.text)
        with open(out, "r+b") as f, open(esp, "rb") as ef:
            f.seek(esp_first * SECTOR)
            shutil.copyfileobj(ef, f, 1 << 20)
    except Exception as e:
        print(f"FAIL  build failed: {e}; removing partial image {out}")
        try:
            out.unlink(missing_ok=True)
        except OSError:
            pass
        return 1

    img_sha = sha256(out)
    print(f"OUT   {out} size={out.stat().st_size} B sha256={img_sha}")
    print(f"LAYOUT ESP LBA [{esp_first},{esp_last}] off={esp_first * SECTOR} "
          f"size={esp_sectors * SECTOR} B; Windows LBA [{win_first},{win_last}] "
          f"off={win_first * SECTOR} size={win_sectors * SECTOR} B; total sectors={total}")
    # Re-check originals: note (do not fail) concurrent regeneration.
    now_fd, now_man = sha256(fd), sha256(manifest)
    for label, snap, now in (("FD", fd_sha, now_fd), ("manifest", man_sha, now_man)):
        note = "unchanged" if snap == now else "CHANGED during build (snapshot used)"
        print(f"SNAP-END {label} now={now} {note}")
    print("DONE  rehearsal image written (NOT bootable; no ISO, no bootmgfw.efi)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
