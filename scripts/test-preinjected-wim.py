#!/usr/bin/env python3
"""Pre-injected WIM route (b) harness: drivers inside install.wim via wim-stage.

Stdlib + xorriso/wimlib-imagex/mtools/mkfs.fat (+mkfs.ntfs if present).
Chain: fixture Windows tree -> wimlib capture base.wim -> scripts/wim-stage.py
apply+inject (2 fixture driver pkgs) -> wim-stage update -> injected.wim
(drivers now INSIDE the WIM) -> fresh apply round-trip asserts -> fake ISO
with sources/install.wim=injected.wim -> scripts/make-production-image.py
--wim-stage-dir (builder apply+inject re-run must be idempotent: final
staged-tree file counts == single-inject counts, packages hash-equal).
Edition index: a second capture is exported (append) into a copy of
injected.wim making a 2-image WIM; builder --wim-index 2 must pick the
image2 tree (image2 marker present, image1 marker absent). If the builder
lacked --wim-index the harness reports MISSING-FLAG FAIL honestly.
Exit 0 PASS, 1 FAIL (incl. tool-missing / missing-flag; never skip-pass).
Seed (--seed-only, or seed segment of a full run): corrupt one DriverStore
file in a tree copy of injected.wim, wim-stage update it into a seed WIM,
and carry the same corrupted bytes in the builder's inject source (builder
re-inject REPLACE would otherwise repair a WIM-only corruption -- proven
separately); the staged-tree hash assert must FAIL vs the original fixture
hash (mismatch detected = seed PASS).
Full run also runs regression scripts/test-production-e2e.py (subprocess,
serial; it rebuilds its own fixtures under tmp/phase-prodimg2/).
Scratch: tmp/phase-preinj/test only.
"""
import hashlib, os, re, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-preinj" / "test"
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
IMAGE_MIB, ESP_MIB = 768, 512
SEED_ONLY = "--seed-only" in sys.argv[1:]
SKIP_REGRESSION = "--skip-regression" in sys.argv[1:]
FAILS = []
WSTAGE = ROOT / "scripts" / "wim-stage.py"
BUILDER = ROOT / "scripts" / "make-production-image.py"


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
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def print_filtered(out, needles, tail=6):
    for ln in out.splitlines():
        if any(t in ln for t in needles):
            print("  | " + ln, flush=True)
    lines = out.splitlines()
    if tail and lines:
        print("  | ...tail...", flush=True)
        for ln in lines[-tail:]:
            print("  | " + ln, flush=True)


def run_builder(env_extra, args, timeout=900):
    env = dict(os.environ)
    for k in ("FD_PATH", "DRIVERS_DIR", "IMAGE_PATH"):
        env.pop(k, None)
    env.update(env_extra)
    cmd = [sys.executable, str(BUILDER)] + [str(x) for x in args]
    print("+ " + " ".join(cmd) + f"  env={env_extra}", flush=True)
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=str(ROOT), timeout=timeout)
        rc, out = r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired as e:
        rc, out = -1, ((e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")) + "TIMEOUT builder"
    print_filtered(out, ("FAIL", "WIM-", "NEXT-STEP", "ISO-FILE", "OUT ", "DONE", "WARNING",
                         "INJECTED", "ESP populated", "SNAP", "LAYOUT", "FD resolved",
                         "GPT writer", "ISO listing", "drivers dir", "WIM-PRESENCE"), tail=4)
    return rc, out


def wstage(*args):
    return run_cmd([sys.executable, WSTAGE] + [str(x) for x in args])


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


def count_files(d):
    return sum(1 for p in Path(d).rglob("*") if p.is_file()) if Path(d).is_dir() else 0


def repo_of(tree):
    return Path(tree) / "Windows" / "System32" / "DriverStore" / "FileRepository"


def repo_pkgs(tree):
    r = repo_of(tree)
    return sorted(p.name for p in r.iterdir() if p.is_dir()) if r.is_dir() else []


def parse_gpt(path):
    total = path.stat().st_size // SECTOR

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


# fixture DriverStore packages: {(pkg, relpath_in_pkg): bytes}
FIXTURE_PKGS = {
    ("PkgA", "fakedev.inf"): b"; fake fakedev.inf preinj fixture\n[Version]\nSignature=\"$Windows NT$\"\n",
    ("PkgA", "fakedev.sys"): b"FAKE-FAKEDEV-SYS-PREINJ-" + b"A" * 777,
    ("PkgA", "fakedev.cat"): b"FAKE-CAT-" + b"C" * 128,
    ("PkgB", "otherdev.inf"): b"; fake otherdev.inf preinj fixture\n[Version]\nSignature=\"$Windows NT$\"\n",
    ("PkgB", "otherdev.sys"): b"FAKE-OTHERDEV-SYS-PREINJ-" + b"B" * 555,
    ("PkgB", "otherdev.cat"): b"FAKE-CATB-" + b"D" * 128,
    ("PkgB", "otherdev.dat"): b"HELPER-DAT-" + b"H" * 64,
}
ORIG_HASH = {k: hashlib.sha256(v).hexdigest() for k, v in FIXTURE_PKGS.items()}


def assert_pkgs_in_repo(tree, label):
    repo = repo_of(tree)
    ok_all = True
    for (pkg, rel), h in sorted(ORIG_HASH.items()):
        dest = repo / pkg / rel
        ok = dest.is_file() and sha256(dest) == h
        check(f"{label}-pkg-{pkg}-{rel}", ok, f"{dest} sha={sha256(dest)[:16] if dest.is_file() else 'MISSING'}... fixture={h[:16]}...")
        ok_all = ok_all and ok
    return ok_all


def make_fake_iso(iso_dir_name, wim_src, iso_name):
    tree = WORK / iso_dir_name
    bootdir = tree / "EFI" / "Microsoft" / "Boot"
    bootdir.mkdir(parents=True)
    (tree / "sources").mkdir(parents=True)
    bootmgfw = bootdir / "bootmgfw.efi"
    bootmgfw.write_bytes(b"MZ-FAKE-BOOTMGFW-ARM64-A71PREINJ-" + b"B" * 4096)
    bcd = bootdir / "BCD"
    bcd.write_bytes(b"FAKE-BCD-HIVE-A71PREINJ-" + b"C" * 512)
    (bootdir / "memtest.efi").write_bytes(b"FAKE-MEMTEST-" + b"M" * 256)
    shutil.copy2(wim_src, tree / "sources" / "install.wim")
    iso = make_iso(tree, WORK / iso_name)
    return iso, bootmgfw, bcd


def main():
    print(f"INFO  preinj harness seed_only={SEED_ONLY} skip_regression={SKIP_REGRESSION} work={WORK}")
    missing = [t for t in ("xorriso", "wimlib-imagex", "mcopy", "mmd", "mdir", "mkfs.fat") if not shutil.which(t)]
    if missing:
        check(f"tool-present-{','.join(missing)}", False, f"missing {', '.join(missing)}; FAIL honestly, never skip-pass")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1
    for tool in ("xorriso", "wimlib-imagex", "mkfs.ntfs"):
        print(f"TOOL  {tool}: {shutil.which(tool) or 'MISSING'}")
    raw_args = [] if shutil.which("mkfs.ntfs") else ["--allow-raw-windows"]

    # --- snapshots at start: latest FD (windows7 > windows6 > ...), scripts ---
    fd = None
    for n in (7, 6, 5, 4, 3):
        cand = ROOT / "out" / f"SILICIUM_UEFI-windows{n}.fd"
        if cand.exists():
            fd = cand
            break
    if not check("fd-exists", fd is not None, "no SILICIUM_UEFI-windows*.fd in out/"):
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    fd_sha = sha256(fd)
    print(f"SNAP  FD chosen={fd} sha256={fd_sha} size={fd.stat().st_size}")
    snaps = {}
    for s in (BUILDER, WSTAGE, ROOT / "scripts" / "stage-drivers.py"):
        snaps[s.name] = sha256(s) if s.exists() else None
        print(f"SNAP  {s.name} sha256={snaps[s.name]} size={s.stat().st_size if s.exists() else 0}")
    rc, help_out = run_cmd([sys.executable, BUILDER, "--help"])
    wim_index_flag = "--wim-index" in help_out
    print(f"SNAP  builder --wim-index present={wim_index_flag}")

    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)

    # --- fixture driver packages (2 pkgs, 7 files) ---
    drivers = WORK / "drivers-fixture"
    for (pkg, rel), data in sorted(FIXTURE_PKGS.items()):
        p = drivers / pkg / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    manifest = WORK / "driver-manifest.json"
    manifest.write_text('{"fake_fixture": true, "infs": []}\n')
    print(f"SNAP  fixture drivers={drivers} files={count_files(drivers)} manifest sha256={sha256(manifest)}")
    check("fixture-drivers-2pkgs-7files", count_files(drivers) == 7 and
          sorted(p.name for p in drivers.iterdir() if p.is_dir()) == ["PkgA", "PkgB"])

    # --- fixture Windows tree image1 -> base.wim ---
    t1 = WORK / "win-tree1"
    files1 = {
        "Windows/System32/kernel32.dll": b"FAKE-KERNEL32-A71PREINJ-" + b"K" * 2048,
        "Windows/System32/ntdll.dll": b"FAKE-NTDLL-A71PREINJ-" + b"N" * 1024,
        "Windows/System32/config/SYSTEM": b"FAKE-SYSTEM-HIVE-" + b"S" * 512,
        "Windows/explorer.exe": b"MZ-FAKE-EXPLORER-" + b"E" * 1500,
        "Windows/image1-marker.txt": b"IMAGE1-ONLY-PREINJ\n",
    }
    for rel, data in files1.items():
        p = t1 / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    base_wim = WORK / "base.wim"
    rc, out = run_cmd(["wimlib-imagex", "capture", t1, base_wim, "Windows fixture preinj img1", "--compress=none"])
    print_filtered(out, ("CAPTURING", "TOTALBYTES", "ERROR", "FAIL"), tail=3)
    check("capture-base-wim", rc == 0 and base_wim.is_file() and base_wim.stat().st_size > 0,
          f"{base_wim} {base_wim.stat().st_size if base_wim.exists() else 0} B")
    if not base_wim.exists():
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    print(f"SNAP  base.wim sha256={sha256(base_wim)} size={base_wim.stat().st_size}")

    # --- wim-stage apply + inject -> single-inject baseline counts ---
    tree1 = WORK / "tree1-single-inject"
    rc, out = wstage("apply", "--wim", base_wim, "--index", 1, "--out", tree1)
    print_filtered(out, ("APPLIED", "FAIL"), tail=3)
    check("wstage-apply-base", rc == 0 and (tree1 / "Windows/image1-marker.txt").is_file(), f"exit={rc}")
    rc, out = wstage("inject", "--tree", tree1, "--drivers", drivers)
    print_filtered(out, ("INJECTED", "REPLACE", "WARNING", "FAIL"), tail=3)
    m_inj = re.search(r"INJECTED packages=(\d+) files=(\d+)", out)
    check("wstage-inject-2pkgs-7files", rc == 0 and bool(m_inj) and m_inj.group(1) == "2" and m_inj.group(2) == "7",
          f"exit={rc} {m_inj.group(0) if m_inj else out[-200:]}")
    assert_pkgs_in_repo(tree1, "single-inject")
    single_total = count_files(tree1)
    single_repo_files = count_files(repo_of(tree1))
    single_repo_pkgs = repo_pkgs(tree1)
    print(f"INFO  single-inject counts: total_files={single_total} repo_files={single_repo_files} repo_pkgs={single_repo_pkgs}")
    check("single-inject-counts", single_repo_files == 7 and single_repo_pkgs == ["PkgA", "PkgB"],
          f"repo_files={single_repo_files} pkgs={single_repo_pkgs}")

    # --- wim-stage update -> injected.wim (drivers INSIDE the WIM) ---
    injected_wim = WORK / "injected.wim"
    rc, out = wstage("update", "--tree", tree1, "--wim", base_wim, "--index", 1, "--out-wim", injected_wim)
    print_filtered(out, ("UPDATED", "UPDATE-", "FAIL"), tail=4)
    check("wstage-update-injected-wim", rc == 0 and injected_wim.is_file() and injected_wim.stat().st_size > base_wim.stat().st_size,
          f"exit={rc} base={base_wim.stat().st_size}B injected={injected_wim.stat().st_size if injected_wim.exists() else 0}B")
    if not injected_wim.exists():
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    print(f"SNAP  injected.wim sha256={sha256(injected_wim)} size={injected_wim.stat().st_size}")

    # --- round-trip: fresh apply of injected.wim -> pkgs present hash-equal ---
    rt_tree = WORK / "tree-rt"
    rc, out = wstage("apply", "--wim", injected_wim, "--index", 1, "--out", rt_tree)
    check("rt-apply-injected", rc == 0 and (rt_tree / "Windows/image1-marker.txt").is_file(), f"exit={rc}")
    assert_pkgs_in_repo(rt_tree, "rt")
    kern_rt = rt_tree / "Windows/System32/kernel32.dll"
    check("rt-base-kernel32-intact", kern_rt.is_file() and sha256(kern_rt) == sha256(t1 / "Windows/System32/kernel32.dll"), str(kern_rt))
    check("rt-counts-eq-single", count_files(rt_tree) == single_total and count_files(repo_of(rt_tree)) == single_repo_files,
          f"rt total={count_files(rt_tree)} single={single_total}; rt repo={count_files(repo_of(rt_tree))} single_repo={single_repo_files}")

    # --- standalone re-inject into already-injected tree: idempotent ---
    rc, out = wstage("inject", "--tree", rt_tree, "--drivers", drivers)
    print_filtered(out, ("INJECTED", "REPLACE", "FAIL"), tail=3)
    check("rt-reinject-exit0", rc == 0, f"exit={rc}")
    check("rt-reinject-idempotent-counts",
          count_files(rt_tree) == single_total and count_files(repo_of(rt_tree)) == single_repo_files
          and repo_pkgs(rt_tree) == single_repo_pkgs,
          f"after re-inject total={count_files(rt_tree)} repo={count_files(repo_of(rt_tree))} pkgs={repo_pkgs(rt_tree)}")
    assert_pkgs_in_repo(rt_tree, "rt-reinject")

    # --- seed segment (shared helper; runs in seed-only and full) ---
    base_env_seed = None  # set per-ISO below

    def run_seed():
        seed_tree = WORK / "seed-tree-copy"
        rc, out = wstage("apply", "--wim", injected_wim, "--index", 1, "--out", seed_tree)
        check("seed-apply-injected-copy", rc == 0, f"exit={rc}")
        victim = repo_of(seed_tree) / "PkgA" / "fakedev.sys"
        if not check("seed-victim-exists", victim.is_file(), str(victim)):
            return
        orig = ORIG_HASH[("PkgA", "fakedev.sys")]
        check("seed-victim-eq-orig-before-corrupt", sha256(victim) == orig)
        bad = bytearray(victim.read_bytes())
        bad[20] ^= 0xFF
        victim.write_bytes(bytes(bad))
        corrupt = sha256(victim)
        print(f"SEED  corrupt DriverStore file in injected.wim tree copy {victim}: orig={orig} corrupted={corrupt}")
        check("seed-corruption-applied", corrupt != orig, str(victim))
        seed_wim = WORK / "seed-injected.wim"
        rc, out = wstage("update", "--tree", seed_tree, "--wim", injected_wim, "--index", 1, "--out-wim", seed_wim)
        print_filtered(out, ("UPDATED", "FAIL"), tail=3)
        check("seed-update-wim", rc == 0 and seed_wim.is_file(), f"exit={rc}")
        if not seed_wim.exists():
            return
        # fresh apply of seed WIM alone already carries the corruption
        seed_rt = WORK / "seed-rt-tree"
        rc, out = wstage("apply", "--wim", seed_wim, "--index", 1, "--out", seed_rt)
        sv = repo_of(seed_rt) / "PkgA" / "fakedev.sys"
        check("seed-wim-carries-corruption", rc == 0 and sv.is_file() and sha256(sv) == corrupt and sha256(sv) != orig,
              f"seed-wim pkg sha={sha256(sv)[:16] if sv.is_file() else 'MISSING'}... corrupt={corrupt[:16]}... orig={orig[:16]}...")
        # carry same corrupted bytes in builder inject source (see docstring:
        # builder re-inject REPLACE would repair a WIM-only corruption)
        seed_drivers = WORK / "seed-drivers-fixture"
        shutil.copytree(drivers, seed_drivers)
        shutil.copy2(victim, seed_drivers / "PkgA" / "fakedev.sys")
        check("seed-drivers-carry-corruption", sha256(seed_drivers / "PkgA" / "fakedev.sys") == corrupt)
        iso, _bm, _bcd = make_fake_iso("fixture-iso-seed", seed_wim, "fake-preinj-seed.iso")
        print(f"SNAP  seed ISO sha256={sha256(iso)} size={iso.stat().st_size} seed wim sha256={sha256(seed_wim)}")
        seed_env = {"IMAGE_SIZE_MIB": str(IMAGE_MIB), "ESP_SIZE_MIB": str(ESP_MIB), "WIN11ARM_ISO": str(iso)}
        seed_stage = WORK / "seed-staged-tree"
        rc, out = run_builder(seed_env,
                              ["--out", WORK / "seed-preinj.img", "--work-dir", WORK / "build-seed",
                               "--fd", fd, "--drivers-dir", seed_drivers, "--manifest", manifest,
                               "--wim-stage-dir", "--wim-index", 1, "--wim-stage-out", seed_stage] + raw_args)
        check("seed-build-exit0", rc == 0, f"exit={rc}")
        check("seed-log-staged-dir", "WIM-STATUS STAGED-DIR" in out)
        staged_victim = repo_of(seed_stage) / "PkgA" / "fakedev.sys"
        if check("seed-staged-victim-exists", staged_victim.is_file(), str(staged_victim)):
            got = sha256(staged_victim)
            check("seed-staged-tree-hash-mismatch-detected", got != orig,
                  f"staged={got[:16]}... orig={orig[:16]}... (hash assert FAIL expected on seed)")
            check("seed-staged-tree-hash-eq-corrupted", got == corrupt,
                  f"staged={got[:16]}... corrupted={corrupt[:16]}...")
            print(f"SEED-DETECTED staged-tree PkgA/fakedev.sys hash != original fixture hash (orig={orig} staged={got})")
        # repair leg: same seed WIM + CLEAN drivers -> builder re-inject
        # REPLACE overwrites PkgA, so WIM-only corruption does not survive
        repair_stage = WORK / "seed-repair-tree"
        rc, out = run_builder(seed_env,
                              ["--out", WORK / "seed-repair.img", "--work-dir", WORK / "build-seed-repair",
                               "--fd", fd, "--drivers-dir", drivers, "--manifest", manifest,
                               "--wim-stage-dir", "--wim-index", 1, "--wim-stage-out", repair_stage] + raw_args)
        check("seed-repair-build-exit0", rc == 0, f"exit={rc}")
        rv = repo_of(repair_stage) / "PkgA" / "fakedev.sys"
        check("seed-reinject-repairs-wim-corruption", rv.is_file() and sha256(rv) == orig,
              f"{rv} sha={sha256(rv)[:16] if rv.is_file() else 'MISSING'}... orig={orig[:16]}...")

    if SEED_ONLY:
        run_seed()
        print(f"SNAP-END FD sha256={sha256(fd)} {'unchanged' if sha256(fd) == fd_sha else 'CHANGED'}")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0

    # --- main route-(b) builder run: fake ISO(injected.wim) + --wim-stage-dir ---
    iso, bootmgfw, bcd = make_fake_iso("fixture-iso-main", injected_wim, "fake-preinj-main.iso")
    print(f"SNAP  fixture bootmgfw sha256={sha256(bootmgfw)} size={bootmgfw.stat().st_size}")
    print(f"SNAP  fixture BCD sha256={sha256(bcd)} size={bcd.stat().st_size}")
    print(f"SNAP  fake ISO sha256={sha256(iso)} size={iso.stat().st_size} path={iso}")
    base_env = {"IMAGE_SIZE_MIB": str(IMAGE_MIB), "ESP_SIZE_MIB": str(ESP_MIB), "WIN11ARM_ISO": str(iso)}
    img = WORK / "prod-preinj.img"
    stage_tree = WORK / "wim-stage-tree-main"
    rc, out = run_builder(base_env,
                          ["--out", img, "--work-dir", WORK / "build-main",
                           "--fd", fd, "--drivers-dir", drivers, "--manifest", manifest,
                           "--wim-stage-dir", "--wim-index", 1, "--wim-stage-out", stage_tree] + raw_args)
    check("builder-exit0", rc == 0, f"exit={rc}")
    check("builder-log-staged-dir", "WIM-STATUS STAGED-DIR" in out)
    check("builder-log-no-applied-to-ntfs", "WIM-STATUS APPLIED" not in out and "APPLIED-TO-NTFS" not in out)
    check("builder-log-fd-chosen", fd.name in out and fd_sha in out, f"fd={fd.name} sha={fd_sha[:16]}...")
    check("builder-log-wim-presence", f"WIM-PRESENCE sources/install.wim size={injected_wim.stat().st_size}" in out)
    check("builder-log-wim-extracted-sha", f"sha256={sha256(injected_wim)}" in out)
    check("builder-log-index1", "index=1" in out)

    if check("image-exists", img.is_file(), str(img)):
        check("image-size-768mib", img.stat().st_size == IMAGE_MIB * 1024 * 1024, str(img.stat().st_size))
        parts, _total = parse_gpt(img)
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
            esp_file = WORK / "esp-main.fat"
            extract_esp(img, esp_off, esp_size, esp_file)
            try:
                xt = WORK / "extract-main"
                xt.mkdir(exist_ok=True)
                for src, dst, expect, label in (
                        (r"::/EFI/Microsoft/Boot/bootmgfw.efi", xt / "bootmgfw.efi", bootmgfw, "bootmgfw-sha256"),
                        (r"::/EFI/Microsoft/Boot/BCD", xt / "BCD", bcd, "bcd-sha256"),
                        (r"::/EFI/BOOT/SILICIUM_UEFI.fd", xt / "SILICIUM_UEFI.fd", fd, "fd-sha256"),
                        (r"::/A71DRV/driver-manifest.json", xt / "driver-manifest.json", manifest, "manifest-sha256"),
                        (r"::/A71DRV/PkgA/fakedev.sys", xt / "fakedev.sys", drivers / "PkgA" / "fakedev.sys", "pkgA-sys-sha256")):
                    mrun(["mcopy", "-i", esp_file, src, dst])
                    check(f"esp-{label}", sha256(dst) == sha256(expect),
                          f"extracted={sha256(dst)[:16]}... fixture={sha256(expect)[:16]}...")
                mrun(["mcopy", "-i", esp_file, r"::/A71DRV/README.txt", xt / "README.txt"])
                txt = (xt / "README.txt").read_text(errors="replace")
                check("esp-readme-staged-dir", "WIM-STATUS STAGED-DIR" in txt)
                check("esp-readme-fd-sha", fd_sha in txt)
            except Exception as e:
                check("esp-extract", False, str(e))

    # staged tree from injected.wim + builder re-inject: hash-equal + idempotent
    assert_pkgs_in_repo(stage_tree, "builder-staged")
    check("builder-staged-marker1", (stage_tree / "Windows/image1-marker.txt").is_file())
    check("builder-staged-no-marker2", not (stage_tree / "Windows/image2-marker.txt").exists())
    bt, br = count_files(stage_tree), count_files(repo_of(stage_tree))
    print(f"INFO  builder staged counts: total_files={bt} repo_files={br} single_total={single_total} single_repo={single_repo_files}")
    check("builder-idempotent-total-count", bt == single_total, f"builder={bt} single-inject={single_total}")
    check("builder-idempotent-repo-count", br == single_repo_files and repo_pkgs(stage_tree) == single_repo_pkgs,
          f"builder repo={br} pkgs={repo_pkgs(stage_tree)} single repo={single_repo_files} pkgs={single_repo_pkgs}")
    kern_b = stage_tree / "Windows/System32/kernel32.dll"
    check("builder-staged-kernel32", kern_b.is_file() and sha256(kern_b) == sha256(t1 / "Windows/System32/kernel32.dll"), str(kern_b))

    # --- edition index: 2-image WIM via export append, builder --wim-index 2 ---
    t2 = WORK / "win-tree2"
    files2 = {
        "Windows/System32/kernel32.dll": b"FAKE-KERNEL32-IMAGE2-A71PREINJ-" + b"K" * 2048,
        "Windows/System32/ntdll.dll": b"FAKE-NTDLL-A71PREINJ-" + b"N" * 1024,
        "Windows/System32/config/SYSTEM": b"FAKE-SYSTEM-HIVE-" + b"S" * 512,
        "Windows/explorer.exe": b"MZ-FAKE-EXPLORER-" + b"E" * 1500,
        "Windows/image2-marker.txt": b"IMAGE2-ONLY-PREINJ\n",
    }
    for rel, data in files2.items():
        p = t2 / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    img2_wim = WORK / "img2.wim"
    rc, out = run_cmd(["wimlib-imagex", "capture", t2, img2_wim, "Windows fixture preinj img2", "--compress=none"])
    print_filtered(out, ("CAPTURING", "TOTALBYTES", "ERROR", "FAIL"), tail=3)
    check("capture-img2-wim", rc == 0 and img2_wim.is_file(), f"exit={rc}")
    multi_wim = WORK / "multi.wim"
    if img2_wim.is_file():
        shutil.copy2(injected_wim, multi_wim)
        rc, out = run_cmd(["wimlib-imagex", "export", img2_wim, "all", multi_wim])
        print_filtered(out, ("Exporting", "done", "ERROR", "FAIL"), tail=3)
        check("export-append-img2", rc == 0 and multi_wim.is_file(), f"exit={rc}")
    rc, out = run_cmd(["wimlib-imagex", "info", multi_wim]) if multi_wim.exists() else (1, "")
    print_filtered(out, ("Image Count", "Name:"), tail=6)
    check("multi-wim-2-images", rc == 0 and re.search(r"Image Count:\s+2\b", out) is not None
          and "Windows fixture preinj img1" in out and "Windows fixture preinj img2" in out, f"exit={rc}")
    print(f"SNAP  multi.wim sha256={sha256(multi_wim) if multi_wim.exists() else 'missing'} size={multi_wim.stat().st_size if multi_wim.exists() else 0}")

    # direct applies prove export order (idx1=image1+pkgs, idx2=image2 no pkgs yet)
    mut1, mut2 = WORK / "multi-idx1-tree", WORK / "multi-idx2-tree"
    rc1, _o1 = wstage("apply", "--wim", multi_wim, "--index", 1, "--out", mut1) if multi_wim.exists() else (1, "")
    check("multi-idx1-marker1-only", rc1 == 0 and (mut1 / "Windows/image1-marker.txt").is_file()
          and not (mut1 / "Windows/image2-marker.txt").exists(), f"exit={rc1}")
    rc2, _o2 = wstage("apply", "--wim", multi_wim, "--index", 2, "--out", mut2) if multi_wim.exists() else (1, "")
    check("multi-idx2-marker2-only", rc2 == 0 and (mut2 / "Windows/image2-marker.txt").is_file()
          and not (mut2 / "Windows/image1-marker.txt").exists(), f"exit={rc2}")

    if not wim_index_flag:
        check("wim-index-flag-exists", False,
              "MISSING-FLAG: scripts/make-production-image.py has no --wim-index flag; required spec: "
              "--wim-index N (int, default 1) forwarded to wim-stage.py apply --index N and "
              "wimlib-imagex apply <wim> N for --apply-wim; index-selection leg skipped")
    elif multi_wim.exists():
        iso2, _bm2, _bcd2 = make_fake_iso("fixture-iso-idx2", multi_wim, "fake-preinj-idx2.iso")
        print(f"SNAP  idx2 ISO sha256={sha256(iso2)} size={iso2.stat().st_size}")
        env2 = {"IMAGE_SIZE_MIB": str(IMAGE_MIB), "ESP_SIZE_MIB": str(ESP_MIB), "WIN11ARM_ISO": str(iso2)}
        idx2_stage = WORK / "wim-stage-tree-idx2"
        rc, out = run_builder(env2,
                              ["--out", WORK / "prod-preinj-idx2.img", "--work-dir", WORK / "build-idx2",
                               "--fd", fd, "--drivers-dir", drivers, "--manifest", manifest,
                               "--wim-stage-dir", "--wim-index", 2, "--wim-stage-out", idx2_stage] + raw_args)
        check("idx2-builder-exit0", rc == 0, f"exit={rc}")
        check("idx2-log-index2-staged", "WIM-STATUS STAGED-DIR" in out and "index=2" in out)
        check("idx2-log-wim-extracted-sha", f"sha256={sha256(multi_wim)}" in out)
        check("idx2-staged-marker2-present", (idx2_stage / "Windows/image2-marker.txt").is_file(),
              str(idx2_stage / "Windows/image2-marker.txt"))
        check("idx2-staged-marker1-absent", not (idx2_stage / "Windows/image1-marker.txt").exists(),
              str(idx2_stage / "Windows/image1-marker.txt"))
        kern2 = idx2_stage / "Windows/System32/kernel32.dll"
        check("idx2-staged-kernel32-is-image2", kern2.is_file() and sha256(kern2) == sha256(t2 / "Windows/System32/kernel32.dll"), str(kern2))
        assert_pkgs_in_repo(idx2_stage, "idx2-staged")
        check("idx2-staged-repo-count", count_files(repo_of(idx2_stage)) == single_repo_files
              and repo_pkgs(idx2_stage) == single_repo_pkgs,
              f"idx2 repo={count_files(repo_of(idx2_stage))} pkgs={repo_pkgs(idx2_stage)}")

    # --- seed segment (full run) ---
    run_seed()

    # --- regression: CE harness test-production-e2e.py (serial subprocess) ---
    if SKIP_REGRESSION:
        print("INFO  regression skipped (--skip-regression)")
    else:
        clean = {k: v for k, v in os.environ.items()
                 if k not in ("FD_PATH", "WIN11ARM_ISO", "IMAGE_SIZE_MIB", "ESP_SIZE_MIB", "DRIVERS_DIR", "IMAGE_PATH")}
        try:
            rc, out = run_cmd([sys.executable, ROOT / "scripts" / "test-production-e2e.py"], env=clean, timeout=1800)
        except subprocess.TimeoutExpired:
            rc, out = -1, "TIMEOUT regression"
        for ln in out.splitlines():
            if ln.startswith("PASS") or ln.startswith("FAIL") or "ALL PASS" in ln or "FAILURES" in ln:
                print("  | " + ln, flush=True)
        print("  | regression tail:\n" + "\n".join("  | " + ln for ln in out.splitlines()[-8:]))
        check("regression-test-production-e2e", rc == 0 and "ALL PASS" in out, f"exit={rc}")

    for sname, h in snaps.items():
        p = ROOT / "scripts" / sname
        now = sha256(p) if p.exists() else None
        print(f"SNAP-END {sname} sha256={now} {'unchanged' if now == h else 'CHANGED'}")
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
