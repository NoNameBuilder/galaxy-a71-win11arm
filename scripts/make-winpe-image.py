#!/usr/bin/env python3
"""WinPE GPT image builder (host-side proof; fixture PE tree stand-in).

Stdlib + mtools/mkfs.fat only. ntfs-3g NOT required and never used.

Layout decision (see WINPE-AUDIT.md): Project-Silicium guide puts the WinPE
tree at the ROOT of a dedicated FAT32 partition named `pe` (Method 2) or
`cust` (Method 1): `sources`, `efi`, `boot`. Renegade SimpleInit example
locates that partition by GPT name "pe" and boots
`@part_pe:\\efi\\boot\\bootaa64.efi`. Mu-Silicium A71 instead uses standard
EDK2 Boot####/BootOrder enumeration (no SimpleInit), whose default path is
the ESP `\\EFI\\Microsoft\\Boot\\bootmgfw.efi`. This builder therefore writes
BOTH partitions with the identical PE tree preserved verbatim:
  ESP  (GPT type ESP, name "ESP", FAT32)  -- Mu/EDK2 default bootmgfw path
  pe   (GPT type basic-data, name "pe", FAT32) -- guide Method-2 layout
plus a synthesized `EFI/BOOT/BOOTAA64.EFI` copy of bootmgfw.efi when the
PE tree lacks one (fallback/removable-media + Renegade entry point). When
the tree lacks bootmgfw.efi but carries EFI/BOOT/BOOTAA64.EFI (the same
binary in the Driverless zip), bootmgfw.efi is synthesized from it in the
staged tree only (input tree untouched).
Optional --fd embeds the FD at /EFI/BOOT/SILICIUM_UEFI.fd on the ESP
(production-image convention). No faking: missing required PE files
(EFI/Microsoft/Boot/bootmgfw.efi, EFI/Microsoft/Boot/BCD, sources/boot.wim)
fail clean BEFORE any output image is written.
"""
import argparse, hashlib, importlib.util, os, shutil, stat, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
PE_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")  # basic data (project WIN_TYPE)
REQUIRED = ("EFI/Microsoft/Boot/bootmgfw.efi", "EFI/Microsoft/Boot/BCD", "sources/boot.wim")
BASE_TOOLS = ("mkfs.fat", "mcopy", "mmd", "mdir")


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(1, f"{self.prog}: error: {message}\n")


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def first_line(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True)
    except OSError:
        return None
    lines = [ln.strip() for ln in (r.stdout + r.stderr).splitlines() if ln.strip()]
    return lines[0] if lines else None


def tool_versions():
    out = []
    for name, cmd in (("mkfs.fat", None), ("mcopy", ["mcopy", "--version"]),
                      ("mmd", ["mmd", "--version"]), ("mdir", ["mdir", "--version"]),
                      ("wimlib-imagex", ["wimlib-imagex", "--version"]),
                      ("ntfs-3g", ["ntfs-3g", "--version"])):
        p = shutil.which(name)
        extra = ""
        if name == "ntfs-3g":
            extra = "" if p else " (not required by this builder)"
        elif name == "mkfs.fat":
            extra = " (dosfstools)" if p else ""
        out.append(f"{name}: {p + (' :: ' + (first_line(cmd) or '(no version line)') if cmd and p else '' + extra) if p else 'MISSING' + extra}")
    out.append(f"python3: {sys.executable} ({sys.version.split()[0]})")
    return out


def run(cmd, env=None, capture=False):
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], env=env,
                       capture_output=True if capture else False, text=True)
    if capture:
        r.text = (r.stdout or "") + (r.stderr or "")
    if r.returncode != 0:
        raise RuntimeError(f"command failed ({r.returncode}): {cmd[0]}")
    return r


def load_make_gpt():
    path = ROOT / "scripts" / "make-gpt.py"
    try:
        spec = importlib.util.spec_from_file_location("a71_make_gpt", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        assert mod.SECTOR == SECTOR and mod.ESP_TYPE == ESP_TYPE and mod.WIN_TYPE == PE_TYPE
        return mod.crc, mod.entry, mod.header, "imported scripts/make-gpt.py"
    except Exception as e:
        print(f"INFO  make-gpt.py import failed ({e}); using duplicated minimal GPT writer")

        def crc(b):
            return zlib.crc32(b) & 0xFFFFFFFF

        def entry(typ, uniq, first, last, name):
            ee = struct.pack("<16s16sQQQ", typ.bytes_le, uniq.bytes_le, first, last, 0)
            return ee + name.encode("utf-16-le")[:72].ljust(72, b"\0")

        def header(my_lba, alt_lba, ent_lba, disk_guid, ent_crc, total):
            h = struct.pack("<8sIIIIQQQQ16sQIII", b"EFI PART", 0x00010000, 92, 0, 0,
                            my_lba, alt_lba, 34, total - 34, disk_guid.bytes_le,
                            ent_lba, 32, 128, ent_crc)
            h = h.ljust(92, b"\0")
            return h[:16] + struct.pack("<I", crc(h)) + h[20:]

        return crc, entry, header, "duplicated minimal writer (import failed)"


def find_rel(root, rel):
    """Case-insensitive path lookup of rel under root; returns Path or None."""
    cur = root
    for part in rel.split("/"):
        if not cur.is_dir():
            return None
        nxt = next((c for c in sorted(cur.iterdir()) if c.name.lower() == part.lower()), None)
        if nxt is None:
            return None
        cur = nxt
    return cur if cur.is_file() else None


def mcopy_tree(img, src_root, env, label):
    """Copy src_root tree into FAT image at its root, preserving paths."""
    made, n = set(), 0
    for p in sorted(src_root.rglob("*")):
        rel = p.relative_to(src_root).as_posix()
        if p.is_dir():
            if rel not in made:
                run(["mmd", "-i", img, f"::/{rel}"], env)
                made.add(rel)
        elif p.is_file():
            parent = rel.rpartition("/")[0]
            if parent and parent not in made:
                parts = parent.split("/")
                for i in range(1, len(parts) + 1):
                    sub = "/".join(parts[:i])
                    if sub not in made:
                        run(["mmd", "-i", img, f"::/{sub}"], env)
                        made.add(sub)
            run(["mcopy", "-i", img, p, f"::/{rel}"], env)
            n += 1
    print(f"INFO  {label} populated: {n} file(s) from {src_root}")
    return n


def main():
    ap = _Parser(description=__doc__)
    ap.add_argument("--pe-dir", required=True, help="WinPE file tree (fixture stand-in for Driverless WinPE zip)")
    ap.add_argument("--out", default="out/a71-winpe.img", help="output GPT image (default out/a71-winpe.img)")
    ap.add_argument("--size-mib", type=int, default=64, help="total image size MiB (default 64)")
    ap.add_argument("--esp-mib", type=int, default=None, help="ESP size MiB (default: half of total, min 16)")
    ap.add_argument("--fd", default=None, help="optional FD to embed at ESP /EFI/BOOT/SILICIUM_UEFI.fd")
    ap.add_argument("--work-dir", default="tmp/phase-winpe/build", help="scratch dir for FAT images")
    a = ap.parse_args()

    def rp(p):
        p = Path(p)
        return p if p.is_absolute() else ROOT / p

    pe_dir, out, work = rp(a.pe_dir), rp(a.out), rp(a.work_dir).resolve()
    total_mib = a.size_mib
    esp_mib = a.esp_mib if a.esp_mib is not None else max(16, total_mib // 2)
    total = total_mib * 2048
    esp_first, esp_last = 34, 34 + esp_mib * 2048 - 1
    pe_first, pe_last = esp_last + 1, total - 34 - 1
    pe_mib = (pe_last - pe_first + 1) // 2048
    print(f"INFO  winpe image: pe-dir={pe_dir} out={out} total={total_mib} MiB "
          f"ESP={esp_mib} MiB LBA[{esp_first},{esp_last}] pe={pe_mib} MiB LBA[{pe_first},{pe_last}] fd={a.fd or '(none)'}")
    for ln in tool_versions():
        print("TOOL  " + ln)

    missing_tools = [t for t in BASE_TOOLS if not shutil.which(t)]
    if missing_tools:
        print(f"FAIL  missing host tool(s): {', '.join(missing_tools)} (install mtools/dosfstools) -- no output written")
        return 1
    if not pe_dir.is_dir():
        print(f"FAIL  --pe-dir not a directory: {pe_dir} -- no output written")
        return 1
    if esp_mib < 16 or pe_mib < 8 or total_mib < 40:
        print(f"FAIL  sizes unusable: total={total_mib} MiB ESP={esp_mib} MiB pe={pe_mib} MiB "
              f"(need total>=40, ESP>=16, pe>=8) -- no output written")
        return 1
    fd = rp(a.fd) if a.fd else None
    if fd and not fd.is_file():
        print(f"FAIL  --fd artifact missing: {fd} -- no output written")
        return 1

    screen = work / "pe-tree"
    # ponytail: --work-dir inside --pe-dir makes copytree recurse into its own output; fail fast instead of RecursionError (upgrade: copytree ignore callback if nested work ever legitimate)
    if screen.resolve().is_relative_to(pe_dir.resolve()) or pe_dir.resolve().is_relative_to(screen.resolve()):
        print(f"FAIL  --work-dir overlaps --pe-dir: work={work} pe-dir={pe_dir} -- no output written")
        return 1
    # ponytail: alias/fifo/size guards before tree scan or any writes; --out must not alias inputs/work (upgrade: allowlist only if --out-in-work ever legitimate)
    if total_mib > 1048576 or esp_mib > 1048576:
        print(f"FAIL  sizes unusable: total={total_mib} MiB ESP={esp_mib} MiB (cap 1048576 MiB each) -- no output written")
        return 1
    _outr = out.resolve()
    _alias = _outr.is_relative_to(pe_dir.resolve()) or _outr.is_relative_to(work)
    if fd:
        _fdr = fd.resolve()
        _alias = _alias or _outr == _fdr or _fdr.is_relative_to(work)
        if out.exists() and not out.is_symlink() and os.path.samefile(out, fd):
            _alias = True
    if out.is_symlink() or (out.exists() and not out.is_file()) or (out.exists() and out.is_file() and out.stat().st_nlink > 1):
        print(f"FAIL  --out is not a single-link regular file (symlink/fifo/device/hardlink refused): {out} -- no output written")
        return 1
    if _alias:
        print(f"FAIL  --out overlaps --pe-dir/--fd/--work-dir: out={out} -- no output written")
        return 1
    for _wp in (work / "esp.fat", work / "pe.fat", work / "A71WINPE.txt"):
        if _wp.is_symlink() or (_wp.exists() and not _wp.is_file()) or (_wp.exists() and _wp.is_file() and _wp.stat().st_nlink > 1):
            print(f"FAIL  --work-dir contains non-regular/symlink/multi-link file: {_wp} -- no output written")
            return 1
    _bad = None
    for _p in pe_dir.rglob("*"):
        try:
            _m = _p.stat().st_mode if _p.is_symlink() else os.lstat(_p).st_mode
        except OSError:
            continue
        if not (stat.S_ISREG(_m) or stat.S_ISDIR(_m)):
            _bad = _p
            break
    if _bad is not None:
        print(f"FAIL  --pe-dir contains special file (fifo/device/socket refused): {_bad} -- no output written")
        return 1

    n_pe_files = sum(1 for p in pe_dir.rglob("*") if p.is_file())
    print(f"INFO  pe-dir file count: {n_pe_files}")

    env = dict(os.environ, MTOOLS_SKIP_CHECK="1")
    # Staged copy: verbatim tree + synthesized bootmgfw.efi/BOOTAA64.EFI
    # fallbacks when absent (same binary; input tree untouched).
    try:
        work.mkdir(parents=True, exist_ok=True)
        if screen.exists():
            shutil.rmtree(screen)
        shutil.copytree(pe_dir, screen)
        boot_aa64 = find_rel(screen, "EFI/BOOT/BOOTAA64.EFI")
        bootmgfw = find_rel(screen, "EFI/Microsoft/Boot/bootmgfw.efi")
        if bootmgfw is None and boot_aa64 is not None:
            bcd = find_rel(screen, "EFI/Microsoft/Boot/BCD")
            dest_dir = bcd.parent if bcd else screen / "EFI" / "Microsoft" / "Boot"
            dest_dir.mkdir(parents=True, exist_ok=True)
            dest = dest_dir / "bootmgfw.efi"
            shutil.copy2(boot_aa64, dest)
            print(f"SYNTH EFI/Microsoft/Boot/bootmgfw.efi copied from {boot_aa64.relative_to(screen)} sha256={sha256(dest)} "
                  f"(Driverless zip carries bootmgfw binary as EFI/BOOT/BOOTAA64.EFI; Mu EDK2 default path)")
            bootmgfw = dest

        # --- required PE files on staged tree (fail clean, naming each missing file) ---
        missing = [rel for rel in REQUIRED if find_rel(screen, rel) is None]
        for rel in REQUIRED:
            got = find_rel(screen, rel)
            print(f"PE-FILE {rel} {'present' if got else 'MISSING'}"
                  + (f" size={got.stat().st_size} sha256={sha256(got)} path={got.relative_to(screen)}" if got else ""))
        if missing:
            for rel in missing:
                print(f"FAIL  missing required PE file: {rel} under --pe-dir {pe_dir} -- no output written")
            if "EFI/Microsoft/Boot/bootmgfw.efi" in missing:
                print(f"FAIL  no synthesis source for bootmgfw.efi: EFI/BOOT/BOOTAA64.EFI also absent under --pe-dir {pe_dir} -- no output written")
            return 1
        if boot_aa64 is None:
            dest = screen / "EFI" / "BOOT" / "BOOTAA64.EFI"
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(bootmgfw, dest)
            print(f"SYNTH EFI/BOOT/BOOTAA64.EFI copied from {bootmgfw.relative_to(screen)} sha256={sha256(dest)} "
                  f"(Renegade @part_pe:\\efi\\boot\\bootaa64.efi entry point / UEFI fallback)")
        else:
            print(f"PE-FILE EFI/BOOT/BOOTAA64.EFI present sha256={sha256(boot_aa64)} (no synthesis)")
    except (OSError, shutil.Error, RecursionError) as e:
        print(f"FAIL  cannot stage --pe-dir {pe_dir}: {e} -- no output written")
        return 1

    esp, pe_img = work / "esp.fat", work / "pe.fat"
    out_started = False
    try:
        for img, mib, vol, lab in ((esp, esp_mib, "A71ESP", "ESP"), (pe_img, pe_mib, "A71PE", "pe")):
            with open(img, "wb") as f:
                f.truncate(mib * 1024 * 1024)
            run(["mkfs.fat", "-F", "32", "-S", "512", "-s", "1", "-i", "A71E5001", "-n", vol, img], env)
            print(f"INFO  {lab} FAT32 formatted: {img} {mib} MiB volume={vol} (guide mkfs.fat -F32 -s1)")
        n_esp = mcopy_tree(esp, screen, env, "ESP")
        n_pe = mcopy_tree(pe_img, screen, env, "pe")
        if fd:
            run(["mcopy", "-i", esp, fd, "::/EFI/BOOT/SILICIUM_UEFI.fd"], env)
            print(f"INFO  FD embedded: {fd.name} -> ESP /EFI/BOOT/SILICIUM_UEFI.fd sha256={sha256(fd)}")
        readme = work / "A71WINPE.txt"
        readme.write_text(
            "A71 WINPE IMAGE - built by scripts/make-winpe-image.py (host-side proof)\n"
            f"pe-dir files={n_pe_files} copied verbatim; ESP files={n_esp} pe files={n_pe}\n"
            "Layout: ESP=EFI/Microsoft/Boot/bootmgfw.efi+BCD+sources/boot.wim (Mu EDK2 path);\n"
            "pe partition same tree at root (Project-Silicium guide Method 2).\n"
            f"FD: {fd.name + ' sha256=' + sha256(fd) if fd else '(none embedded)'}\n"
            "Synthesized EFI/BOOT/BOOTAA64.EFI from bootmgfw.efi / bootmgfw.efi from BOOTAA64.EFI (staged tree only) when tree lacked one.\n")
        run(["mcopy", "-i", esp, readme, "::/A71WINPE.txt"], env)
        for img, lab in ((esp, "ESP"), (pe_img, "pe")):
            r = run(["mdir", "-i", img, "-/"], env, capture=True)
            print(f"MDIR-{lab}\n" + r.text)

        crc, entry, header, gpt_src = load_make_gpt()
        print(f"INFO  GPT writer: {gpt_src}")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.unlink(missing_ok=True)  # pre-existing regular out verified above; fresh inode avoids slow ext4 close-flush on overwrite under load
        out_started = True
        disk_guid = uuid.uuid4()
        entries = entry(ESP_TYPE, uuid.uuid4(), esp_first, esp_last, "ESP")
        entries += entry(PE_TYPE, uuid.uuid4(), pe_first, pe_last, "pe")
        entries = entries.ljust(32 * 128, b"\0")
        ecrc = crc(entries)
        with open(out, "wb") as f:
            f.truncate(total * SECTOR)
            f.seek(446)
            f.write(bytes([0x00, 0x00, 0x02, 0x00, 0xEE, 0xFF, 0xFF, 0xFF])
                    + struct.pack("<II", 1, min(total - 1, 0xFFFFFFFF)))
            f.write(b"\0" * 48 + b"\x55\xaa")
            f.seek(SECTOR)
            f.write(header(1, total - 1, 2, disk_guid, ecrc, total))
            f.seek(2 * SECTOR)
            f.write(entries)
            f.seek((total - 33) * SECTOR)
            f.write(entries)
            f.seek((total - 1) * SECTOR)
            f.write(header(total - 1, 1, total - 33, disk_guid, ecrc, total))
            for img, first in ((esp, esp_first), (pe_img, pe_first)):
                f.seek(first * SECTOR)
                with open(img, "rb") as tf:
                    shutil.copyfileobj(tf, f, 1 << 20)
    except Exception as e:
        print(f"FAIL  build failed: {e}")
        if out_started:
            print(f"FAIL  removing partial image {out}")
            try:
                out.unlink(missing_ok=True)
            except OSError:
                pass
        return 1

    size = out.stat().st_size
    print(f"OUT   {out} size={size} B sha256={sha256(out)}")
    print(f"LAYOUT total_sectors={total} ESP LBA [{esp_first},{esp_last}] off={esp_first * SECTOR} "
          f"size={esp_mib * 1024 * 1024} B; pe LBA [{pe_first},{pe_last}] off={pe_first * SECTOR} "
          f"size={(pe_last - pe_first + 1) * SECTOR} B")
    print("DONE  winpe image written (GPT + ESP FAT32 + pe FAT32, PE tree verbatim; host-side proof only, NOT flashed)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
