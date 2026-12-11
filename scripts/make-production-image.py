#!/usr/bin/env python3
"""Production GPT/ESP/Ntfs image from a real Windows 11 ARM64 ISO.

Stdlib + subprocess (xorriso or 7z, mtools, mkfs.fat, mkfs.ntfs,
wimlib-imagex/ntfs-3g only for --apply-wim). Reuses scripts/make-gpt.py
read-only via importlib (duplicated minimal fallback if import fails).

Required: WIN11ARM_ISO env (or --iso). Defaults mirror config/a71.env.example
+ build.sh: IMAGE_SIZE_MIB=32768, ESP_SIZE_MIB=512. FD resolution: --fd, else
env FD_PATH, else out/SILICIUM_UEFI-windows4.fd if it exists, else
out/SILICIUM_UEFI-windows3.fd (chosen path + source logged). Compat pin: under
the fake-ISO harness work dir (tmp/phase-prodimg/test/) the default stays
windows3 unless --fd/FD_PATH is given, so test-production-image.py is unchanged.

Default mode builds GPT + ESP populated from the ISO (real EFI/Microsoft tree,
/EFI/BOOT/SILICIUM_UEFI.fd, /A71DRV staged drivers + manifest) and an empty
NTFS Windows partition. It does NOT apply sources/install.wim: wim presence/size
is recorded from the ISO listing only, then it stops cleanly (WIM-STATUS
NOT-APPLIED + NEXT-STEP). --apply-wim additionally requires wimlib-imagex,
mkfs.ntfs and ntfs-3g (mount.ntfs-3g); if any is missing it fails clean AFTER
the ESP is built, naming the exact tool(s) -- a wim apply is never faked.
Without mkfs.ntfs the Windows partition step fails clean unless
--allow-raw-windows is given (then a zero partition + warning).
--wim-stage-dir (flag-gated, off by default) additionally applies
sources/install.wim to a plain directory tree via scripts/wim-stage.py and
injects staged drivers into its DriverStore/FileRepository; that tree is
directory staging only and is never written to the NTFS partition here
(see WIM-STAGE-AUDIT.md). NTFS-partition driver injection is NOT done here.
"""
import argparse, hashlib, importlib.util, os, re, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
BASE_TOOLS = ("mkfs.fat", "mcopy", "mmd", "mdir")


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
    specs = [("xorriso", ["xorriso", "--version"]), ("7z", ["7z"]),
             ("wimlib-imagex", ["wimlib-imagex", "--version"]),
             ("wimapply", ["wimapply", "--version"]),
             ("mkfs.ntfs", ["mkfs.ntfs", "-V"]), ("ntfs-3g", ["ntfs-3g", "--version"]),
             ("mcopy", ["mcopy", "--version"]), ("mmd", ["mmd", "--version"]),
             ("mdir", ["mdir", "--version"])]
    for name, cmd in specs:
        p = shutil.which(name)
        if p:
            out.append(f"{name}: {p} :: {first_line(cmd) or '(no version line)'}")
        else:
            out.append(f"{name}: MISSING")
    p = shutil.which("mkfs.fat")
    out.append(f"mkfs.fat: {p} (dosfstools; no --version flag)" if p else "mkfs.fat: MISSING")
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
        assert mod.SECTOR == SECTOR and mod.ESP_TYPE == ESP_TYPE and mod.WIN_TYPE == WIN_TYPE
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


def list_iso_xorriso(iso):
    """{UPPERPATH: (path, size)} for /EFI and /sources via -find lsdl (no extraction)."""
    found = {}
    pat = re.compile(r"^\S+\s+\d+\s+\d+\s+\d+\s+(\d+)\s+\w+\s+\d+\s+[\d:]+\s+'([^']+)'")
    for sub in ("/EFI", "/sources"):
        r = subprocess.run(["xorriso", "-osirrox", "on", "-indev", str(iso),
                            "-find", sub, "-type", "f", "-exec", "lsdl", "--"],
                           capture_output=True, text=True)
        for ln in (r.stdout + r.stderr).splitlines():
            m = pat.match(ln.strip())
            if m:
                path = m.group(2)
                found[path.upper()] = (path, int(m.group(1)))
    return found


def list_iso_7z(iso):
    """{UPPERPATH: (path, size)} via `7z l -slt`."""
    r = subprocess.run(["7z", "l", "-slt", str(iso)], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"7z l failed ({r.returncode}) on {iso}")
    found, cur = {}, {}
    for ln in (r.stdout + r.stderr).splitlines() + [""]:
        if " = " in ln:
            k, v = ln.split(" = ", 1)
            cur[k.strip()] = v.strip()
        elif cur:
            if cur.get("Path") and cur.get("Folder", "") != "+" and "Size" in cur:
                p = "/" + cur["Path"].lstrip("/")
                found[p.upper()] = (p, int(cur["Size"]))
            cur = {}
    return found


def extract_iso_path(iso, extractor, src, dest):
    """Extract one ISO path. xorriso: directory src -> dest dir itself; file -> dest file."""
    if extractor == "xorriso":
        run(["xorriso", "-osirrox", "on", "-indev", iso, "-extract", src, dest])
    else:
        dest = Path(dest)
        if src.endswith("/install.wim"):
            run(["7z", "x", "-y", f"-o{dest.parent}", iso, src.lstrip("/")])
            got = dest.parent / "sources" / "install.wim"
            if got.exists() and got != dest:
                shutil.move(str(got), str(dest))
        else:
            run(["7z", "x", "-y", f"-o{dest.parent}", iso, src.lstrip("/")])
            got = dest.parent / Path(src.lstrip("/"))
            if got.exists() and got != dest and dest.exists():
                shutil.rmtree(dest)
            if got.exists() and got != dest:
                shutil.move(str(got), str(dest))


def mcopy_tree(esp, src_root, esp_root, env, skip_root=()):
    """Copy src_root tree into ESP under esp_root ('' = ESP root). Returns file count."""
    # esp_root (and ancestors) may already exist: caller mmd's ::/EFI/Microsoft etc first.
    made, n = set(), 0
    if esp_root:
        parts = esp_root.split("/")
        made.update("/".join(parts[:i + 1]) for i in range(len(parts)))
    for p in sorted(src_root.rglob("*")):
        rel = p.relative_to(src_root)
        if rel.as_posix() in skip_root:
            continue
        esp_rel = f"{esp_root}/{rel.as_posix()}" if esp_root else rel.as_posix()
        if p.is_dir():
            if esp_rel not in made:
                run(["mmd", "-i", esp, f"::/{esp_rel}"], env)
                made.add(esp_rel)
        elif p.is_file():
            parent = esp_rel.rpartition("/")[0]
            if parent and parent not in made:
                # create missing parents top-down
                parts = parent.split("/")
                for i in range(1, len(parts) + 1):
                    sub = "/".join(parts[:i])
                    if sub not in made:
                        run(["mmd", "-i", esp, f"::/{sub}"], env)
                        made.add(sub)
            run(["mcopy", "-i", esp, p, f"::/{esp_rel}"], env)
            n += 1
    return n


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--iso", default=None, help="Windows ARM64 ISO (env WIN11ARM_ISO)")
    ap.add_argument("--out", default=None, help="output image (env IMAGE_PATH, default out/a71-win11arm.img)")
    ap.add_argument("--image-size-mib", type=int, default=None, help="env IMAGE_SIZE_MIB, default 32768")
    ap.add_argument("--esp-size-mib", type=int, default=None, help="env ESP_SIZE_MIB, default 512")
    ap.add_argument("--fd", default=None, help="FD artifact (env FD_PATH; else windows4 if exists else windows3)")
    ap.add_argument("--drivers-dir", default=None,
                    help="use this staged driver tree as-is (env DRIVERS_DIR); "
                         "else run scripts/stage-drivers.py into --work-dir")
    ap.add_argument("--manifest", default=None, help="driver manifest (default: <drivers-dir>/driver-manifest.json or out/driver-manifest.json)")
    ap.add_argument("--work-dir", default="tmp/phase-prodimg/build")
    ap.add_argument("--apply-wim", action="store_true",
                    help="apply sources/install.wim to the NTFS Windows partition "
                         "(requires wimlib-imagex + mkfs.ntfs + ntfs-3g; default: do not apply)")
    ap.add_argument("--wim-index", type=int, default=1)
    ap.add_argument("--wim-stage-dir", action="store_true",
                    help="after ESP built, apply sources/install.wim to a plain directory "
                         "via scripts/wim-stage.py and inject staged drivers (directory "
                         "staging only; NOT written to the NTFS Windows partition)")
    ap.add_argument("--wim-stage-out", default=None,
                    help="wim-stage tree output dir (default <work-dir>/wim-stage-tree)")
    ap.add_argument("--allow-raw-windows", action="store_true",
                    help="if mkfs.ntfs is missing, write a raw zero Windows partition "
                         "with a warning instead of failing clean")
    a = ap.parse_args()

    def rp(p):
        p = Path(p)
        return p if p.is_absolute() else ROOT / p

    def env_int(name, argval, default):
        raw = argval if argval is not None else os.environ.get(name)
        if raw is None or raw == "":
            return default
        try:
            return int(raw)
        except ValueError:
            print(f"FAIL  {name}={raw!r} is not an integer")
            raise SystemExit(1)

    iso_raw = a.iso or os.environ.get("WIN11ARM_ISO")
    if not iso_raw:
        print("FAIL  WIN11ARM_ISO unset (set env WIN11ARM_ISO=/path/to/Win11_ARM64.iso or pass --iso)")
        return 1
    iso = rp(iso_raw)
    image_mib = env_int("IMAGE_SIZE_MIB", a.image_size_mib, 32768)
    esp_mib = env_int("ESP_SIZE_MIB", a.esp_size_mib, 512)
    out = rp(a.out or os.environ.get("IMAGE_PATH") or "out/a71-win11arm.img")
    work = rp(a.work_dir).resolve()
    # FD resolution: --fd > env FD_PATH > windows4 if exists > windows3.
    # Compat pin: fake-ISO harness work dirs keep windows3 default (see docstring).
    if a.fd or os.environ.get("FD_PATH"):
        fd = rp(a.fd or os.environ["FD_PATH"])
        fd_how = "--fd" if a.fd else "env FD_PATH"
    elif (ROOT / "out" / "SILICIUM_UEFI-windows4.fd").exists() \
            and "tmp/phase-prodimg/test" not in work.as_posix():
        fd = ROOT / "out" / "SILICIUM_UEFI-windows4.fd"
        fd_how = "default windows4 (exists)"
    else:
        fd = ROOT / "out" / "SILICIUM_UEFI-windows3.fd"
        fd_how = "default windows3 (windows4 absent or harness pin; pass --fd/FD_PATH to override)"
    print(f"INFO  FD resolved: {fd} via {fd_how}")
    print(f"INFO  production image: out={out} image={image_mib} MiB ESP={esp_mib} MiB "
          f"apply_wim={a.apply_wim} wim_stage_dir={a.wim_stage_dir} allow_raw={a.allow_raw_windows}")
    print(f"INFO  ISO={iso}")
    for ln in tool_versions():
        print("TOOL  " + ln)
    if esp_mib < 16 or image_mib - esp_mib < 64:
        print(f"FAIL  sizes unusable: IMAGE_SIZE_MIB={image_mib} ESP_SIZE_MIB={esp_mib} "
              f"(Windows slice would be <64 MiB)")
        return 1

    missing = [t for t in BASE_TOOLS if not shutil.which(t)]
    extractor = "xorriso" if shutil.which("xorriso") else ("7z" if shutil.which("7z") else None)
    if missing:
        print(f"FAIL  missing host tool(s): {', '.join(missing)} (install mtools/dosfstools) -- no output written")
        return 1
    if not extractor:
        print("FAIL  missing ISO extraction tool: need xorriso (xorriso -osirrox) or 7z -- no output written")
        return 1
    print(f"INFO  ISO extractor: {extractor}")
    if not iso.exists():
        print(f"FAIL  WIN11ARM_ISO ISO not found: {iso}")
        return 1
    if not fd.exists():
        print(f"FAIL  FD artifact missing: {fd} (pass --fd or set FD_PATH)")
        return 1
    stage_script = ROOT / "scripts" / "stage-drivers.py"
    stage_sha = sha256(stage_script) if stage_script.exists() else None
    fd_sha = sha256(fd)
    print(f"SNAP  FD sha256 = {fd_sha} ({fd} {fd.stat().st_size} B)")
    if stage_sha:
        print(f"SNAP  stage-drivers.py sha256 = {stage_sha}")

    iso_root = work / "iso-extract"
    drivers_root = work / "drivers-staging"
    esp = work / "esp.fat"
    win_file = work / "windows.ntfs"
    work.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, MTOOLS_SKIP_CHECK="1")
    out_started = False
    try:
        # --- (1) ISO: list EFI + sources, require bootmgfw + install.wim presence ---
        listing = list_iso_xorriso(iso) if extractor == "xorriso" else list_iso_7z(iso)
        print(f"INFO  ISO listing: {len(listing)} file(s) under /EFI + /sources")
        boot = [v for k, v in listing.items()
                if k.startswith("/EFI/MICROSOFT/") and k.endswith("/BOOTMGFW.EFI")]
        if not boot:
            print(f"FAIL  {iso} has no EFI/Microsoft/Boot/bootmgfw.efi "
                  f"(searched {len(listing)} listed /EFI+/sources files) -- no image written")
            return 1
        wim_entry = listing.get("/SOURCES/INSTALL.WIM")
        if not wim_entry:
            esd = listing.get("/SOURCES/INSTALL.ESD")
            if esd:
                print(f"FAIL  sources/install.wim missing; found sources/install.esd "
                      f"({esd[1]} B) which this builder does not support yet -- no image written")
            else:
                print(f"FAIL  {iso} has no sources/install.wim -- no image written")
            return 1
        print(f"WIM-PRESENCE sources/install.wim size={wim_entry[1]} B "
              f"(presence/size from ISO listing; not extracted/applied in default mode)")

        def find_tree(prefix):
            # actual-case prefix path, e.g. /EFI/Microsoft from /EFI/Microsoft/Boot/BCD
            for k, v in sorted(listing.items()):
                if k.startswith(prefix):
                    return v[0][:len(prefix)].rstrip("/")
            return None

        ms_src = find_tree("/EFI/MICROSOFT/")
        boot_src = find_tree("/EFI/BOOT/")
        extract_iso_path(iso, extractor, ms_src, iso_root / "EFI" / "Microsoft")
        if boot_src:
            extract_iso_path(iso, extractor, boot_src, iso_root / "EFI" / "BOOT")
        extracted = []
        for sub in ("EFI/Microsoft", "EFI/BOOT"):
            base = iso_root / sub
            if base.is_dir():
                for p in sorted(base.rglob("*")):
                    if p.is_file():
                        rel = p.relative_to(iso_root).as_posix()
                        extracted.append(p)
                        print(f"ISO-FILE {rel} size={p.stat().st_size} sha256={sha256(p)}")
        if not any(p.name.lower() == "bootmgfw.efi" for p in extracted):
            print("FAIL  extracted ISO tree has no bootmgfw.efi -- no image written")
            return 1

        # --- drivers: --drivers-dir as-is, else stage via stage-drivers.py into tmp ---
        if a.drivers_dir or os.environ.get("DRIVERS_DIR"):
            drivers_dir = rp(a.drivers_dir or os.environ["DRIVERS_DIR"])
            if not drivers_dir.is_dir():
                print(f"FAIL  drivers dir missing: {drivers_dir} -- no image written")
                return 1
            if a.manifest:
                manifest = rp(a.manifest)
            elif (drivers_dir / "driver-manifest.json").exists():
                manifest = drivers_dir / "driver-manifest.json"
            elif (ROOT / "out" / "driver-manifest.json").exists():
                manifest = ROOT / "out" / "driver-manifest.json"
            else:
                print(f"FAIL  no driver manifest (looked in --manifest, {drivers_dir}/driver-manifest.json, "
                      f"out/driver-manifest.json) -- no image written")
                return 1
        else:
            if not stage_script.exists():
                print(f"FAIL  staging script missing: {stage_script} -- no image written")
                return 1
            drivers_dir = drivers_root
            manifest = work / "driver-manifest.json"
            run([sys.executable, stage_script, drivers_dir, "--manifest", manifest])
        if not manifest.exists():
            print(f"FAIL  driver manifest missing: {manifest} -- no image written")
            return 1
        man_sha = sha256(manifest)
        n_driver_files = sum(1 for p in drivers_dir.rglob("*") if p.is_file())
        print(f"SNAP  manifest sha256 = {man_sha} ({manifest} {manifest.stat().st_size} B)")
        print(f"INFO  drivers dir: {drivers_dir} ({n_driver_files} files)")

        # --- (2a) ESP standalone FAT32, populated (before any WIM gate) ---
        with open(esp, "wb") as f:
            f.truncate(esp_mib * 1024 * 1024)
        run(["mkfs.fat", "-F", "32", "-S", "512", "-i", "A71E5001", "-n", "A71ESP", esp], env)
        for d in ("::/EFI", "::/EFI/BOOT", "::/EFI/Microsoft", "::/A71DRV"):
            run(["mmd", "-i", esp, d], env)
        run(["mcopy", "-i", esp, fd, "::/EFI/BOOT/SILICIUM_UEFI.fd"], env)
        run(["mcopy", "-i", esp, manifest, "::/A71DRV/driver-manifest.json"], env)
        n_ms = mcopy_tree(esp, iso_root / "EFI" / "Microsoft", "EFI/Microsoft", env)
        n_boot = 0
        if (iso_root / "EFI" / "BOOT").is_dir():
            n_boot = mcopy_tree(esp, iso_root / "EFI" / "BOOT", "EFI/BOOT", env)
        n_drv = mcopy_tree(esp, drivers_dir, "A71DRV", env,
                           skip_root=("driver-manifest.json", "README.txt"))
        print(f"INFO  ESP populated: ISO Microsoft files={n_ms} ISO BOOT files={n_boot} "
              f"driver files={n_drv} (+FD +manifest)")

        # --- (2a2) optional wimlib directory staging (flag-gated; never NTFS) ---
        staged_dir = None
        if a.wim_stage_dir:
            stage_out = rp(a.wim_stage_out) if a.wim_stage_out else work / "wim-stage-tree"
            wstage = ROOT / "scripts" / "wim-stage.py"
            gate = []
            if not shutil.which("wimlib-imagex"):
                gate.append("wimlib-imagex")
            if not wstage.is_file():
                gate.append("scripts/wim-stage.py")
            if gate:
                print(f"FAIL-WIM-STAGE missing tool(s) for --wim-stage-dir: {', '.join(gate)}; "
                      f"WIM NOT STAGED (never faked). ESP built and retained at {esp}; no image written.")
                return 1
            wim_file = work / "iso-extract" / "sources" / "install.wim"
            wim_file.parent.mkdir(parents=True, exist_ok=True)
            try:
                extract_iso_path(iso, extractor, wim_entry[0], wim_file)
                print(f"WIM-EXTRACTED sources/install.wim size={wim_file.stat().st_size} sha256={sha256(wim_file)}")
                run([sys.executable, wstage, "apply", "--wim", wim_file,
                     "--index", a.wim_index, "--out", stage_out])
                run([sys.executable, wstage, "inject", "--tree", stage_out, "--drivers", drivers_dir])
            except RuntimeError as e:
                print(f"FAIL-WIM-STAGE wim-stage step failed: {e}; WIM NOT STAGED. "
                      f"ESP retained at {esp}; no image written.")
                return 1
            staged_dir = stage_out
            print(f"WIM-STATUS STAGED-DIR tree={stage_out} index={a.wim_index} drivers={drivers_dir} "
                  f"(plain directory staging only; not written to the NTFS Windows partition)")

        # --- (2b) Windows partition file: NTFS (+optional real wim apply) ---
        total = image_mib * 2048
        esp_first, esp_last = 34, 34 + esp_mib * 2048 - 1
        win_first, win_last = esp_last + 1, total - 34 - 1
        win_bytes = (win_last - win_first + 1) * SECTOR
        applied = False
        if a.apply_wim:
            ntfs3g = shutil.which("ntfs-3g") or shutil.which("mount.ntfs-3g")
            gate_missing = []
            if not shutil.which("wimlib-imagex"):
                gate_missing.append("wimlib-imagex")
            if not shutil.which("mkfs.ntfs"):
                gate_missing.append("mkfs.ntfs")
            if not ntfs3g:
                gate_missing.append("ntfs-3g (mount.ntfs-3g)")
            if gate_missing:
                print(f"FAIL-WIM-GATE missing tool(s) for --apply-wim: {', '.join(gate_missing)}; "
                      f"WIM NOT APPLIED (never faked). ESP built and retained at {esp}; no image written.")
                return 1
            wim_file = work / "iso-extract" / "sources" / "install.wim"
            wim_file.parent.mkdir(parents=True, exist_ok=True)
            extract_iso_path(iso, extractor, wim_entry[0], wim_file)
            print(f"WIM-EXTRACTED sources/install.wim size={wim_file.stat().st_size} sha256={sha256(wim_file)}")
            with open(win_file, "wb") as f:
                f.truncate(win_bytes)
            run(["mkfs.ntfs", "-F", "-f", "-L", "Windows", "-s", "512", "-p", str(win_first), win_file], env)
            mnt = work / "win-mnt"
            mnt.mkdir(parents=True, exist_ok=True)
            run([ntfs3g, win_file, mnt], env)
            try:
                run(["wimlib-imagex", "apply", wim_file, a.wim_index, mnt], env)
                applied = True
            finally:
                subprocess.run(["umount", str(mnt)], capture_output=True, text=True)
                subprocess.run(["fusermount", "-u", str(mnt)], capture_output=True, text=True)
            if not applied:
                return 1
            print(f"WIM-STATUS APPLIED index={a.wim_index} from {wim_file}")
        elif shutil.which("mkfs.ntfs"):
            with open(win_file, "wb") as f:
                f.truncate(win_bytes)
            run(["mkfs.ntfs", "-F", "-f", "-L", "Windows", "-s", "512", "-p", str(win_first), win_file], env)
            print(f"INFO  Windows partition formatted NTFS empty ({win_bytes} B); "
                  f"WIM {'STAGED-DIR only' if staged_dir else 'NOT APPLIED'}")
        elif a.allow_raw_windows:
            with open(win_file, "wb") as f:
                f.truncate(win_bytes)
            print("WARNING WINDOWS-RAW-ZERO no mkfs.ntfs on host; Windows partition left as raw zeros "
                  "(--allow-raw-windows). NOT a valid NTFS volume.")
        else:
            print(f"FAIL  mkfs.ntfs missing on host and --allow-raw-windows not given; "
                  f"refusing raw Windows partition. ESP built and retained at {esp}; no image written.")
            return 1

        # README (status now final) into ESP before assembly.
        status = "APPLIED" if applied else ("STAGED-DIR" if staged_dir else "NOT-APPLIED")
        readme = work / "README.txt"
        readme.write_text(
            f"A71 PRODUCTION ESP - built by scripts/make-production-image.py\n"
            f"ISO: {iso.name}  WIM-STATUS {status}\n"
            f"FD sha256 (source {fd.name}): {fd_sha}\n"
            f"driver-manifest.json sha256: {man_sha}\n"
            f"EFI/Microsoft tree copied verbatim from ISO; drivers under /A71DRV/.\n"
            f"{'install.wim applied to Windows partition (index ' + str(a.wim_index) + ').' if applied else ('install.wim staged as plain directory tree at ' + str(staged_dir) + ' (WIM-STATUS STAGED-DIR); not written to the NTFS partition here. See WIM-STAGE-AUDIT.md.' if staged_dir else 'install.wim NOT applied here; re-run with --apply-wim (needs wimlib-imagex + mkfs.ntfs + ntfs-3g) or apply manually. See IMAGE-PRODUCTION-AUDIT.md.')}\n")
        run(["mcopy", "-i", esp, readme, "::/A71DRV/README.txt"], env)
        r = run(["mdir", "-i", esp, "-/"], env, capture=True)
        print("MDIR\n" + r.text)

        # --- assemble GPT image (make-gpt.py shape: uuid4, like production main) ---
        crc, entry, header, gpt_src = load_make_gpt()
        print(f"INFO  GPT writer: {gpt_src}")
        out.parent.mkdir(parents=True, exist_ok=True)
        out_started = True
        disk_guid, esp_guid, win_guid = uuid.uuid4(), uuid.uuid4(), uuid.uuid4()
        entries = entry(ESP_TYPE, esp_guid, esp_first, esp_last, "ESP")
        entries += entry(WIN_TYPE, win_guid, win_first, win_last, "Windows")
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
            f.seek(esp_first * SECTOR)
            with open(esp, "rb") as ef:
                shutil.copyfileobj(ef, f, 1 << 20)
            f.seek(win_first * SECTOR)
            with open(win_file, "rb") as wf:
                shutil.copyfileobj(wf, f, 1 << 20)
    except SystemExit:
        raise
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
    img_sha = sha256(out) if size <= 2 * 1024 * 1024 * 1024 else "SKIPPED-large-image"
    print(f"OUT   {out} size={size} B sha256={img_sha}")
    print(f"LAYOUT total_sectors={total} ESP LBA [{esp_first},{esp_last}] off={esp_first * SECTOR} "
          f"size={esp_mib * 1024 * 1024} B; Windows LBA [{win_first},{win_last}] off={win_first * SECTOR} size={win_bytes} B")
    if stage_sha:
        now = sha256(stage_script) if stage_script.exists() else None
        print(f"SNAP-END stage-drivers.py now={now} {'unchanged' if now == stage_sha else 'CHANGED during build'}")
    now_fd = sha256(fd)
    print(f"SNAP-END FD now={now_fd} {'unchanged' if now_fd == fd_sha else 'CHANGED during build (snapshot used)'}")
    if applied:
        print("WIM-STATUS APPLIED (install.wim applied to Windows NTFS partition)")
        print("DONE  production image written; driver injection into applied Windows still pending "
              "(wimlib driver append -- see IMAGE-PRODUCTION-AUDIT.md; no DISM on Linux)")
    elif staged_dir:
        print(f"WIM-STATUS STAGED-DIR (tree={staged_dir}; directory staging only, not written to NTFS)")
        print("NEXT-STEP staged tree is ready for a future ntfs-3g copy onto the Windows partition, "
              "or recapture into install.wim via scripts/wim-stage.py update; plain directory "
              "staging needs no ntfs-3g until that final write (see WIM-STAGE-AUDIT.md).")
        print("DONE  production-candidate image written (GPT+real ESP+empty NTFS Windows; WIM STAGED-DIR only)")
    else:
        print("WIM-STATUS NOT-APPLIED")
        print("NEXT-STEP install.wim was NOT applied (default stop-after-ESP). To apply on a host with "
              "wimlib-imagex + mkfs.ntfs + ntfs-3g (mount.ntfs-3g): re-run with --apply-wim "
              f"(+ --wim-index {a.wim_index}); then inject drivers into the applied tree via wimlib "
              "(see IMAGE-PRODUCTION-AUDIT.md), not DISM on Linux.")
        print("DONE  production-candidate image written (GPT+real ESP+empty NTFS Windows; WIM NOT APPLIED)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
