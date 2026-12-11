#!/usr/bin/env python3
"""E2E harness: fake ISO (real tiny WIM) + latest FD + wim-stage -> production image.

Stdlib + xorriso/wimlib-imagex/mtools/mkfs.fat (+mkfs.ntfs if present).
Builds fixtures in tmp/phase-prodimg2/test: a small Windows-ish tree captured
to a REAL valid install.wim (wimlib-imagex capture, like test-wim-stage.py),
a fake ISO via xorriso (bootmgfw.efi/BCD/memtest.efi + that WIM) carrying the
staged Moorea driver tree from scripts/stage-drivers.py, then runs
scripts/make-production-image.py with --fd <latest FD> --wim-stage-dir at
IMAGE_SIZE_MIB=768 and asserts: ESP bootmgfw/BCD/FD/driver-manifest hashes,
ESP staged-driver spot hashes, wim-stage-tree DriverStore injection spot
hashes, builder log WIM-STATUS STAGED-DIR (never APPLIED-TO-NTFS), GPT parse.
Seed mode (--seed-only, or the seed segment of a full run): corrupt a staged
driver file in a tmp staging copy BEFORE the builder run, then the ESP hash
assert must FAIL (mismatch detected, reported as seed PASS).
Full run also runs regressions test-production-image.py + test-wim-stage.py.
Exit 0 PASS, 1 FAIL (incl. tool-missing; never skip-passes).
"""
import hashlib, json, os, re, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-prodimg2" / "test"
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
IMAGE_MIB, ESP_MIB = 768, 512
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


def run_cmd(cmd, env=None, timeout=None):
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       env=env, timeout=timeout, cwd=str(ROOT))
    out = (r.stdout or "") + (r.stderr or "")
    return r.returncode, out


def print_filtered(out, needles, tail=6):
    for ln in out.splitlines():
        if any(t in ln for t in needles):
            print("  | " + ln, flush=True)
    lines = out.splitlines()
    if tail and lines:
        print("  | ...tail...", flush=True)
        for ln in lines[-tail:]:
            print("  | " + ln, flush=True)


def run_builder(env_extra, args, timeout=1800):
    env = dict(os.environ)
    env.pop("FD_PATH", None)
    env.pop("DRIVERS_DIR", None)
    env.update(env_extra)
    cmd = [sys.executable, str(ROOT / "scripts" / "make-production-image.py")] + [str(x) for x in args]
    print("+ " + " ".join(cmd) + f"  env={env_extra}", flush=True)
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=str(ROOT), timeout=timeout)
        rc, out = r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired as e:
        rc, out = -1, ((e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")) + "TIMEOUT builder"
    print_filtered(out, ("FAIL", "WIM-", "NEXT-STEP", "ISO-FILE", "OUT ", "DONE", "WARNING",
                         "INJECTED", "ESP populated", "SNAP", "LAYOUT", "FD resolved",
                         "GPT writer", "ISO listing", "drivers dir", "WIM-PRESENCE"))
    return rc, out


def make_iso(tree, iso_path):
    rc, out = run_cmd(["xorriso", "-as", "mkisofs", "-J", "-R", "-V", "FAKEA71", "-o", iso_path, tree])
    if rc != 0:
        raise RuntimeError(f"xorriso mkisofs failed: {out[-500:]}")
    return iso_path


def mrun(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       env={**os.environ, "MTOOLS_SKIP_CHECK": "1"})
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} exit {r.returncode}: {(r.stderr or r.stdout or '')[:400]}")
    return r


def parse_gpt(path):
    """Streaming GPT parse (primary+backup header/entries CRCs, parts)."""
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

    sig, hcrc, calc, ent_lba, n_ent, ent_sz, ent_crc, ents = hdr(1)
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


def extract_esp(img, esp_off, esp_size, dest):
    with open(img, "rb") as f, open(dest, "wb") as o:
        f.seek(esp_off)
        remaining = esp_size
        while remaining > 0:
            chunk = f.read(min(1 << 20, remaining))
            if not chunk:
                break
            o.write(chunk)
            remaining -= len(chunk)


def expected_packages(staging):
    cands = [staging] + sorted(p for p in staging.rglob("*") if p.is_dir())
    pkgs = []
    for d in cands:
        rel = d.relative_to(staging)
        if ".git" in rel.parts:
            continue
        if any(p.is_file() and p.suffix.lower() == ".inf" for p in d.iterdir()):
            pkgs.append(d)
    return pkgs


def main():
    print(f"INFO  e2e harness seed_only={SEED_ONLY} work={WORK}")
    missing = [t for t in ("xorriso", "wimlib-imagex", "mcopy", "mmd", "mdir", "mkfs.fat") if not shutil.which(t)]
    if missing:
        check(f"tool-present-{','.join(missing)}", False, f"missing {', '.join(missing)}; FAIL honestly, never skip-pass")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1
    for tool in ("xorriso", "wimlib-imagex", "mkfs.ntfs"):
        print(f"TOOL  {tool}: {shutil.which(tool) or 'MISSING'}")
    raw_args = [] if shutil.which("mkfs.ntfs") else ["--allow-raw-windows"]

    # --- snapshots at start: latest FD (windows6 > windows5 > ...), stage script ---
    fd = None
    for n in (6, 5, 4, 3):
        cand = ROOT / "out" / f"SILICIUM_UEFI-windows{n}.fd"
        if cand.exists():
            fd = cand
            break
    if not check("fd-exists", fd is not None, "no SILICIUM_UEFI-windows*.fd in out/"):
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    fd_sha = sha256(fd)
    print(f"SNAP  FD chosen={fd} sha256={fd_sha} size={fd.stat().st_size}")
    stage_script = ROOT / "scripts" / "stage-drivers.py"
    print(f"SNAP  stage-drivers.py sha256={sha256(stage_script)} size={stage_script.stat().st_size}")

    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)

    # --- fixture Windows tree -> REAL tiny valid WIM (BG harness pattern) ---
    t1 = WORK / "win-tree"
    files = {
        "Windows/System32/kernel32.dll": b"FAKE-KERNEL32-A71E2E-" + b"K" * 2048,
        "Windows/System32/ntdll.dll": b"FAKE-NTDLL-A71E2E-" + b"N" * 1024,
        "Windows/System32/config/SYSTEM": b"FAKE-SYSTEM-HIVE-" + b"S" * 512,
        "Windows/explorer.exe": b"MZ-FAKE-EXPLORER-" + b"E" * 1500,
        "Program Files/App/readme.txt": b"fake app e2e\n",
    }
    for rel, data in files.items():
        p = t1 / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    fixture_wim = WORK / "fixture.wim"
    rc, out = run_cmd(["wimlib-imagex", "capture", t1, fixture_wim, "Windows fixture e2e", "--compress=none"])
    print_filtered(out, ("CAPTURING", "TOTALBYTES", "ERROR", "FAIL"), tail=3)
    check("capture-fixture-wim", rc == 0 and fixture_wim.is_file() and fixture_wim.stat().st_size > 0,
          f"{fixture_wim} {fixture_wim.stat().st_size if fixture_wim.exists() else 0} B")
    if not fixture_wim.exists():
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    rc, out = run_cmd(["wimlib-imagex", "info", fixture_wim, "1"])
    print_filtered(out, ("Name:", "Description:", "TOTALBYTES", "Image Count"), tail=4)
    check("wiminfo-fixture-index1", rc == 0 and "Windows fixture e2e" in out, f"exit={rc}")
    wim_sha = sha256(fixture_wim)

    # --- fake ISO (AY harness pattern) with the real WIM as sources/install.wim ---
    tree = WORK / "fixture-tree"
    bootdir = tree / "EFI" / "Microsoft" / "Boot"
    bootdir.mkdir(parents=True)
    (tree / "sources").mkdir(parents=True)
    bootmgfw = bootdir / "bootmgfw.efi"
    bootmgfw.write_bytes(b"MZ-FAKE-BOOTMGFW-ARM64-A71E2E-" + b"B" * 4096)
    bcd = bootdir / "BCD"
    bcd.write_bytes(b"FAKE-BCD-HIVE-A71E2E-" + b"C" * 512)
    (bootdir / "memtest.efi").write_bytes(b"FAKE-MEMTEST-" + b"M" * 256)
    shutil.copy2(fixture_wim, tree / "sources" / "install.wim")
    iso = make_iso(tree, WORK / "fake-win11arm-e2e.iso")
    print(f"SNAP  fixture bootmgfw sha256={sha256(bootmgfw)} size={bootmgfw.stat().st_size}")
    print(f"SNAP  fixture BCD sha256={sha256(bcd)} size={bcd.stat().st_size}")
    print(f"SNAP  fixture install.wim sha256={wim_sha} size={fixture_wim.stat().st_size}")
    print(f"SNAP  fake ISO sha256={sha256(iso)} size={iso.stat().st_size} path={iso}")
    base_env = {"IMAGE_SIZE_MIB": str(IMAGE_MIB), "ESP_SIZE_MIB": str(ESP_MIB), "WIN11ARM_ISO": str(iso)}

    # --- seed segment builder (shared helper) ---
    def run_seed():
        seed_drv = WORK / "seed-staging"
        pkg = seed_drv / "PkgA"
        pkg.mkdir(parents=True)
        (pkg / "fakedev.inf").write_bytes(b"; fake fakedev.inf e2e seed fixture\n[Version]\nSignature=\"$Windows NT$\"\n")
        (pkg / "fakedev.cat").write_bytes(b"FAKE-CAT-" + b"C" * 128)
        victim = pkg / "fakedev.sys"
        victim.write_bytes(b"FAKE-FAKEDEV-SYS-" + b"A" * 777)
        orig_sys = sha256(victim)
        seed_manifest = seed_drv / "driver-manifest.json"
        seed_manifest.write_text('{"fake_fixture": true, "infs": []}\n')
        bad = bytearray(victim.read_bytes())
        bad[20] ^= 0xFF
        victim.write_bytes(bytes(bad))
        corrupt_sys = sha256(victim)
        print(f"SEED  corrupt tmp staging copy {victim}: orig={orig_sys} corrupted={corrupt_sys}")
        check("seed-corruption-applied", corrupt_sys != orig_sys, str(victim))
        seed_img = WORK / "seed-e2e.img"
        seed_tree = WORK / "seed-wim-tree"
        rc, out = run_builder({**base_env},
                              ["--out", seed_img, "--work-dir", WORK / "build-seed",
                               "--fd", fd, "--drivers-dir", seed_drv, "--manifest", seed_manifest,
                               "--wim-stage-dir", "--wim-stage-out", seed_tree] + raw_args)
        check("seed-build-exit0", rc == 0, f"exit={rc}")
        check("seed-log-staged-dir", "WIM-STATUS STAGED-DIR" in out)
        check("seed-log-no-applied-to-ntfs", "WIM-STATUS APPLIED" not in out and "APPLIED-TO-NTFS" not in out)
        if not seed_img.exists():
            check("seed-image-exists", False, str(seed_img))
            return
        check("seed-image-exists", True, f"{seed_img} {seed_img.stat().st_size} B")
        esp_file = WORK / "esp-seed.fat"
        extract_esp(seed_img, 34 * SECTOR, ESP_MIB * 1024 * 1024, esp_file)
        xt = WORK / "seed-extract"
        xt.mkdir(exist_ok=True)
        dst = xt / "fakedev.sys"
        try:
            mrun(["mcopy", "-i", esp_file, r"::/A71DRV/PkgA/fakedev.sys", dst])
            got = sha256(dst)
            check("seed-esp-driver-hash-mismatch-detected", got != orig_sys,
                  f"esp={got[:16]}... orig={orig_sys[:16]}... (assert FAIL expected on seed)")
            check("seed-esp-driver-hash-eq-corrupted", got == corrupt_sys,
                  f"esp={got[:16]}... corrupted={corrupt_sys[:16]}...")
            print(f"SEED-DETECTED esp fakedev.sys hash != original staged hash (orig={orig_sys} esp={got})")
        except Exception as e:
            check("seed-esp-extract", False, str(e))
        srepo = seed_tree / "Windows/System32/DriverStore/FileRepository/PkgA/fakedev.sys"
        check("seed-wimstage-propagates-corruption", srepo.is_file() and sha256(srepo) == corrupt_sys, str(srepo))

    if SEED_ONLY:
        run_seed()
        print(f"SNAP-END FD sha256={sha256(fd)} {'unchanged' if sha256(fd) == fd_sha else 'CHANGED'}")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0

    # --- real staged drivers via scripts/stage-drivers.py into tmp (manifest in tmp) ---
    staging = WORK / "staging"
    manifest = WORK / "driver-manifest.json"
    rc, out = run_cmd([sys.executable, stage_script, staging, "--manifest", manifest])
    print_filtered(out, ("applied ", "WARNING", "FAIL", "summary", "INFs", "wrote"), tail=8)
    check("stage-drivers-exit0", rc == 0 and staging.is_dir(), f"exit={rc} {staging}")
    if not staging.is_dir() or not manifest.exists():
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    man = json.loads(manifest.read_text())
    infs = man.get("infs", [])
    staging_files = sorted(p for p in staging.rglob("*") if p.is_file())
    man_sha = sha256(manifest)
    print(f"SNAP  staging manifest sha256={man_sha} size={manifest.stat().st_size} infs={len(infs)}")
    print(f"SNAP  staging dir={staging} files={len(staging_files)}")
    check("staging-infs-109", len(infs) == 109, f"infs={len(infs)}")
    check("staging-files-gt0", len(staging_files) > 0, f"files={len(staging_files)}")
    first_inf_rel = infs[0]["path"] if infs else ""
    first_inf = staging / first_inf_rel
    check("staging-first-inf-hash-vs-manifest",
          first_inf.is_file() and sha256(first_inf) == infs[0].get("sha256_after"),
          f"{first_inf_rel} sha={sha256(first_inf)[:16] if first_inf.exists() else 'missing'}... manifest={str(infs[0].get('sha256_after'))[:16]}...")
    pkgs = expected_packages(staging)
    print(f"INFO  expected driver packages (dirs w/ direct .inf)={len(pkgs)}")
    check("staging-packages-gt0", len(pkgs) > 0, f"packages={len(pkgs)}")

    # spot-check files: manifest's first INF + same-dir .sys/.cat + a mid-tree .sys
    spots, seen = [], set()

    def add_spot(p):
        if p is not None and p.is_file() and str(p) not in seen:
            seen.add(str(p))
            spots.append(p)

    add_spot(first_inf)
    if first_inf.is_file():
        sibs = sorted(first_inf.parent.iterdir())
        for suf in (".sys", ".cat"):
            add_spot(next((s for s in sibs if s.suffix.lower() == suf), None))
    mid_pkg = pkgs[len(pkgs) // 2] if pkgs else None
    if mid_pkg is not None:
        add_spot(next((s for s in sorted(mid_pkg.iterdir()) if s.suffix.lower() == ".sys"), None))
        add_spot(next((s for s in sorted(mid_pkg.iterdir()) if s.suffix.lower() == ".inf"), None))
    spots = spots[:4]
    spot_info = [(s, sha256(s)) for s in spots]
    for s, h in spot_info:
        print(f"SPOT  {s.relative_to(staging)} sha256={h} size={s.stat().st_size}")
    check("spot-files-selected", len(spot_info) >= 2, f"spots={len(spot_info)}")

    # --- main builder run: fake ISO + latest FD + wim-stage-dir ---
    img = WORK / "prod-e2e.img"
    stage_tree = WORK / "wim-stage-tree"
    rc, out = run_builder(base_env,
                          ["--out", img, "--work-dir", WORK / "build",
                           "--fd", fd, "--drivers-dir", staging, "--manifest", manifest,
                           "--wim-stage-dir", "--wim-stage-out", stage_tree] + raw_args)
    check("builder-exit0", rc == 0, f"exit={rc}")
    check("builder-log-staged-dir", "WIM-STATUS STAGED-DIR" in out)
    check("builder-log-no-applied-to-ntfs", "WIM-STATUS APPLIED" not in out and "APPLIED-TO-NTFS" not in out)
    check("builder-log-fd-chosen", fd.name in out and fd_sha in out, f"fd={fd.name} sha={fd_sha[:16]}...")
    check("builder-log-wim-presence", f"WIM-PRESENCE sources/install.wim size={fixture_wim.stat().st_size}" in out)
    m_drv = re.search(r"ESP populated:.*driver files=(\d+)", out)
    n_drv = int(m_drv.group(1)) if m_drv else -1
    check("builder-esp-driver-file-count", n_drv == len(staging_files),
          f"builder driver files={n_drv} staging files={len(staging_files)}")
    m_inj = re.search(r"INJECTED packages=(\d+) files=(\d+)", out)
    check("builder-injected-count", bool(m_inj) and int(m_inj.group(1)) == len(pkgs),
          f"INJECTED packages={m_inj.group(1) if m_inj else '?'} expected={len(pkgs)}")

    if not check("image-exists", img.exists(), str(img)):
        print(f"\nFAILURES: {', '.join(FAILS)}")
    else:
        check("image-size-768mib", img.stat().st_size == IMAGE_MIB * 1024 * 1024, str(img.stat().st_size))
        parts, total_sectors = parse_gpt(img)
        by_name = {p["name"]: p for p in parts}
        esp_part, win_part = by_name.get("ESP"), by_name.get("Windows")
        check("gpt-esp-partition", bool(esp_part) and esp_part["type"] == ESP_TYPE, str(esp_part))
        check("gpt-windows-partition", bool(win_part) and win_part["type"] == WIN_TYPE, str(win_part))
        esp_off = esp_size = None
        if esp_part:
            esp_off = esp_part["first"] * SECTOR
            esp_size = (esp_part["last"] - esp_part["first"] + 1) * SECTOR
            check("gpt-esp-lba", esp_part["first"] == 34, f"first={esp_part['first']}")
            check("gpt-esp-size", esp_size == ESP_MIB * 1024 * 1024, f"{esp_size} B")
        if win_part and esp_part:
            check("gpt-windows-after-esp", win_part["first"] == esp_part["last"] + 1,
                  f"win first={win_part['first']} esp last={esp_part['last']}")
            if shutil.which("mkfs.ntfs"):
                with open(img, "rb") as f:
                    f.seek(win_part["first"] * SECTOR)
                    marker = f.read(11)
                check("windows-ntfs-bytes", marker[3:11] == b"NTFS    ", repr(marker))
        if esp_part:
            esp_file = WORK / "esp.fat"
            extract_esp(img, esp_off, esp_size, esp_file)
            try:
                listing = mrun(["mdir", "-i", esp_file, "-/"]).stdout
                print("MDIR (recursive, first 40 lines)\n" + "\n".join(listing.splitlines()[:40]))
                up = listing.upper()
                for needle, alts in (("BOOTMGFW.EFI", ("BOOTMGFW.EFI", "BOOTMGFW EFI")),
                                     ("BCD", ("BCD",)),
                                     ("SILICIUM_UEFI.FD", ("SILICIUM_UEFI.FD", "SILICI~1 FD")),
                                     ("DRIVER-MANIFEST.JSON", ("DRIVER-MANIFEST.JSON", "DRIVER~1 JSO")),
                                     ("README.TXT", ("README.TXT", "README   TXT"))):
                    check(f"mdir-has-{needle}", any(a in up for a in alts))
                xt = WORK / "extract"
                xt.mkdir(exist_ok=True)
                for src, dst, expect, label in (
                        (r"::/EFI/Microsoft/Boot/bootmgfw.efi", xt / "bootmgfw.efi", bootmgfw, "bootmgfw-sha256"),
                        (r"::/EFI/Microsoft/Boot/BCD", xt / "BCD", bcd, "bcd-sha256"),
                        (r"::/EFI/BOOT/SILICIUM_UEFI.fd", xt / "SILICIUM_UEFI.fd", fd, "fd-sha256"),
                        (r"::/A71DRV/driver-manifest.json", xt / "driver-manifest.json", manifest, "manifest-sha256")):
                    mrun(["mcopy", "-i", esp_file, src, dst])
                    check(f"esp-{label}", sha256(dst) == sha256(expect),
                          f"extracted={sha256(dst)[:16]}... fixture={sha256(expect)[:16]}...")
                for i, (s, h) in enumerate(spot_info):
                    rel = s.relative_to(staging).as_posix()
                    dst = xt / f"spot{i}-{s.name}"
                    mrun(["mcopy", "-i", esp_file, f"::/A71DRV/{rel}", dst])
                    check(f"esp-driver-spot{i}-{s.name}", sha256(dst) == h,
                          f"rel={rel} extracted={sha256(dst)[:16]}... staged={h[:16]}...")
                mrun(["mcopy", "-i", esp_file, r"::/A71DRV/README.txt", xt / "README.txt"])
                txt = (xt / "README.txt").read_text(errors="replace")
                check("esp-readme-staged-dir", "WIM-STATUS STAGED-DIR" in txt)
                check("esp-readme-fd-sha", fd_sha in txt)
            except Exception as e:
                check("esp-extract", False, str(e))

        # --- wim-stage tree: base applied intact + injected packages spot hashes ---
        kern = stage_tree / "Windows/System32/kernel32.dll"
        check("wimstage-base-kernel32", kern.is_file() and sha256(kern) == sha256(t1 / "Windows/System32/kernel32.dll"), str(kern))
        repo = stage_tree / "Windows/System32/DriverStore/FileRepository"
        repo_pkgs = sorted(p for p in repo.iterdir() if p.is_dir()) if repo.is_dir() else []
        check("wimstage-package-count", len(repo_pkgs) == len(pkgs),
              f"repo packages={len(repo_pkgs)} expected={len(pkgs)}")
        inj_files = sum(1 for p in repo.rglob("*") if p.is_file()) if repo.is_dir() else 0
        print(f"INFO  wim-stage-tree packages={len(repo_pkgs)} injected_files={inj_files} tree={stage_tree}")
        for i, (s, h) in enumerate(spot_info):
            dest = repo / s.parent.name / s.name
            check(f"wimstage-inject-spot{i}-{s.name}", dest.is_file() and sha256(dest) == h,
                  f"{dest} staged={h[:16]}...")

    # --- seed segment (full run) ---
    run_seed()

    # --- regressions (plain env: FD_PATH/WIN11ARM_ISO/sizes unset) ---
    clean = {k: v for k, v in os.environ.items()
             if k not in ("FD_PATH", "WIN11ARM_ISO", "IMAGE_SIZE_MIB", "ESP_SIZE_MIB", "DRIVERS_DIR", "IMAGE_PATH")}
    for script, label in (("test-production-image.py", "regression-test-production-image"),
                          ("test-wim-stage.py", "regression-test-wim-stage")):
        try:
            rc, out = run_cmd([sys.executable, ROOT / "scripts" / script], env=clean, timeout=900)
        except subprocess.TimeoutExpired:
            rc, out = -1, "TIMEOUT regression"
        for ln in out.splitlines():
            if ln.startswith("PASS") or ln.startswith("FAIL") or "ALL PASS" in ln or "FAILURES" in ln:
                print("  | " + ln, flush=True)
        print("  | regression tail:\n" + "\n".join("  | " + ln for ln in out.splitlines()[-8:]))
        check(label, rc == 0 and "ALL PASS" in out, f"exit={rc}")

    print(f"SNAP-END FD sha256={sha256(fd)} {'unchanged' if sha256(fd) == fd_sha else 'CHANGED'} stage-drivers.py sha256={sha256(stage_script)}")
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}")
        print(f"\nFAILURES: {', '.join(FAILS + [str(e)])}")
        sys.exit(1)
