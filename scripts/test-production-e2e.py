#!/usr/bin/env python3
"""E2E harness (SUITEFIX2-migrated): fake ISO (real tiny WIM) -> production image.

Stdlib + xorriso/wimlib-imagex.
Builds fixtures in tmp/phase-prodimg2/test: a small Windows-ish tree captured
to a REAL valid install.wim (wimlib-imagex capture, like test-wim-stage.py),
a fake ISO via xorriso (bootmgfw.efi/BCD/memtest.efi + that WIM), stages the
real Moorea driver tree via scripts/stage-drivers.py (fixture evidence only;
the current builder does not consume staging/FD/manifest), then runs
scripts/make-production-image.py with its CURRENT CLI
(--iso/--out/--size-bytes/--execute/--allow-small-iso/--force; builder
L93-105, PRODIMG1 stdlib GPT+raw-copy replacement) and asserts the current
contract: GPT ESP+Windows+userdata (no pe entry; pe created later by
deploy-winpe-pe.py), ESP placeholder marker (no FAT), Windows slice ==
whole ISO bytes (slice-verify), userdata zeroed incl. future pe region.
The pre-PRODIMG1 rich-builder contract (--fd/--drivers-dir/--manifest/
--wim-stage-dir, ESP FAT hashes, INJECTED counts) was removed by PRODIMG1
("CLI compatibility with it is not claimed", PRODIMG1-AUDIT.md); WIM
injection itself is owned by scripts/wim-stage.py and covered by
scripts/test-preinjected-wim.py.
Seed mode (--seed-only, or the seed segment of a full run): flip one byte in
a tmp copy of the ISO BEFORE the builder run; the Windows-slice sha256 must
equal the corrupted ISO window and differ from the original ISO window
(mismatch vs original detected, reported as seed PASS).
No nested regressions: test-production-image.py (pre-PRODIMG1 rich-builder
harness) and test-wim-stage.py (dead-ends in that same regression leg) are
named follow-ups outside SUITEFIX2 scope; wim-stage is exercised directly
by test-preinjected-wim.py.
Exit 0 PASS, 1 FAIL (incl. tool-missing; never skip-passes).
Scratch tmp/phase-prodimg2/test recreated per run, removed on exit.
"""
import hashlib, json, os, re, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-prodimg2" / "test"
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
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


def run_builder(args, timeout=120):
    env = dict(os.environ)
    for k in ("WIN11ARM_ISO", "FD_PATH", "DRIVERS_DIR", "IMAGE_SIZE_MIB", "ESP_SIZE_MIB"):
        env.pop(k, None)
    cmd = [sys.executable, str(ROOT / "scripts" / "make-production-image.py")] + [str(x) for x in args]
    print("+ " + " ".join(cmd), flush=True)
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=str(ROOT), timeout=timeout)
        rc, out = r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired as e:
        rc = -1
        out = ((e.stdout or b"").decode(errors="replace") if isinstance(e.stdout, bytes) else (e.stdout or "")) + "TIMEOUT builder"
    print_filtered(out, ("FAIL", "PAYLOAD", "DONE", "OUT ", "LIMIT", "INFO pe", "slice-verify", "PLAN"), tail=4)
    return rc, out
def make_iso(tree, iso_path):
    rc, out = run_cmd(["xorriso", "-as", "mkisofs", "-J", "-R", "-V", "FAKEA71", "-o", iso_path, tree])
    if rc != 0:
        raise RuntimeError(f"xorriso mkisofs failed: {out[-500:]}")
    return iso_path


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


ESP_SECTORS = 1048576             # builder ESP_SECTORS (512 MiB)
PE_SECTORS = 1638332              # future pe, inside userdata (builder PE_SECTORS)
MIN_USERDATA_SECTORS = 2048
TAIL_SECTORS = 34


def builder_args(iso_path, out_path):
    """Current make-production-image.py CLI (L93-105): --iso/--out/--size-bytes/
    --execute/--allow-small-iso/--force. Size = builder minimum total for this ISO
    (mixture: 34 front + ESP + Windows ceil(ISO/512) + userdata incl future pe + tail)."""
    iso_size = Path(iso_path).stat().st_size
    win_sectors = (iso_size + SECTOR - 1) // SECTOR
    total_bytes = (34 + ESP_SECTORS + win_sectors + PE_SECTORS + MIN_USERDATA_SECTORS + TAIL_SECTORS) * SECTOR
    return (["--iso", str(iso_path), "--out", str(out_path), "--execute",
             "--allow-small-iso", "--size-bytes", str(total_bytes), "--force"], total_bytes)


def expected_slice_sha(iso_path):
    """sha256 of the Windows slice on success: whole ISO + zero pad to sector capacity."""
    h = hashlib.sha256()
    size = Path(iso_path).stat().st_size
    cap = ((size + SECTOR - 1) // SECTOR) * SECTOR
    with open(iso_path, "rb") as f:
        h.update(f.read())
    if cap - size:
        h.update(b"\0" * (cap - size))
    return h.hexdigest()


def slice_sha(img, first, sectors):
    h = hashlib.sha256()
    with open(img, "rb") as f:
        f.seek(first * SECTOR)
        left = sectors * SECTOR
        while left:
            chunk = f.read(min(1 << 20, left))
            if not chunk:
                break
            h.update(chunk)
            left -= len(chunk)
    return h.hexdigest()


def assert_builder_image(img, iso_path, total_bytes, label):
    """Current-contract image asserts: GPT ESP+Windows+userdata (no pe), ESP marker,
    Windows slice == whole ISO window, userdata zeroed incl. future pe region."""
    check(f"{label}-image-exists", Path(img).is_file(), str(img))
    if not Path(img).is_file():
        return None
    check(f"{label}-image-size-minimum", Path(img).stat().st_size == total_bytes,
          f"{Path(img).stat().st_size} B == {total_bytes} B")
    parts, _total = parse_gpt(img)
    by_name = {p["name"]: p for p in parts}
    check(f"{label}-gpt-parts-esp-windows-userdata",
          [p["name"] for p in parts] == ["ESP", "Windows", "userdata"],
          str([p["name"] for p in parts]))
    check(f"{label}-gpt-no-pe-entry", "pe" not in by_name, str(sorted(by_name)))
    esp, win, ud = by_name.get("ESP"), by_name.get("Windows"), by_name.get("userdata")
    if esp:
        check(f"{label}-gpt-esp-type-lba-size",
              esp["type"] == ESP_TYPE and esp["first"] == 34 and (esp["last"] - esp["first"] + 1) == ESP_SECTORS,
              str(esp))
    if win and esp and ud:
        check(f"{label}-gpt-windows-after-esp", win["first"] == esp["last"] + 1,
              f"win={win['first']} esp_last={esp['last']}")
        ud_sectors = ud["last"] - ud["first"] + 1
        check(f"{label}-gpt-userdata-covers-future-pe",
              ud["first"] == win["last"] + 1 and ud_sectors >= PE_SECTORS + MIN_USERDATA_SECTORS and ud["type"] == WIN_TYPE,
              f"ud_first={ud['first']} sectors={ud_sectors}")
    if esp:
        with open(img, "rb") as f:
            f.seek(esp["first"] * SECTOR)
            marker = f.read(64)
        check(f"{label}-esp-placeholder-marker",
              marker.startswith(b"A71PRODIMG1 PLACEHOLDER partition=ESP"), repr(marker[:40]))
    if win:
        got = slice_sha(img, win["first"], win["last"] - win["first"] + 1)
        exp = expected_slice_sha(iso_path)
        check(f"{label}-windows-slice-sha-eq-iso", got == exp, f"slice={got[:16]}... iso-window={exp[:16]}...")
    if ud:
        ok = True
        with open(img, "rb") as f:
            f.seek(ud["first"] * SECTOR)
            left = (ud["last"] - ud["first"] + 1) * SECTOR
            while left:
                chunk = f.read(min(4 * 1024 * 1024, left))
                if not chunk or chunk.strip(b"\0"):
                    ok = False
                    break
                left -= len(chunk)
        check(f"{label}-userdata-zeroed-incl-future-pe", ok,
              f"ud sectors={ud['last'] - ud['first'] + 1}")
    return parts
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
    missing = [t for t in ("xorriso", "wimlib-imagex") if not shutil.which(t)]
    if missing:
        check(f"tool-present-{','.join(missing)}", False, f"missing {', '.join(missing)}; FAIL honestly, never skip-pass")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1
    for tool in ("xorriso", "wimlib-imagex"):
        print(f"TOOL  {tool}: {shutil.which(tool) or 'MISSING'}")

    # --- snapshots at start: builder + stage script (FD not consumed by current builder) ---
    stage_script = ROOT / "scripts" / "stage-drivers.py"
    print(f"SNAP  make-production-image.py sha256={sha256(ROOT / 'scripts' / 'make-production-image.py')}")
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
    iso_sha = sha256(iso)

    # --- seed segment (shared helper) ---
    def run_seed():
        seed_iso = WORK / "fake-win11arm-e2e-seed.iso"
        data = bytearray(iso.read_bytes())
        data[10000] ^= 0xFF
        seed_iso.write_bytes(bytes(data))
        check("seed-corruption-applied", sha256(seed_iso) != iso_sha, f"{seed_iso} byte10000 flipped vs {iso}")
        seed_img = WORK / "seed-e2e.img"
        args, total_bytes = builder_args(seed_iso, seed_img)
        rc, out = run_builder(args)
        check("seed-build-exit0", rc == 0, f"exit={rc}")
        check("seed-log-slice-verify", "slice-verify=OK" in out)
        parts = assert_builder_image(seed_img, seed_iso, total_bytes, "seed")
        if parts:
            win = {p["name"]: p for p in parts}.get("Windows")
            if win:
                got = slice_sha(seed_img, win["first"], win["last"] - win["first"] + 1)
                exp = expected_slice_sha(iso)
                check("seed-slice-ne-original-iso", got != exp,
                      f"slice={got[:16]}... orig-iso-window={exp[:16]}... (hash assert vs original FAILs = seed PASS)")
    if SEED_ONLY:
        run_seed()
        print(f"SNAP-END stage-drivers.py sha256={sha256(stage_script)}")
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

    # --- main builder run: fake ISO via current builder CLI ---
    img = WORK / "prod-e2e.img"
    args, total_bytes = builder_args(iso, img)
    rc, out = run_builder(args)
    check("builder-exit0", rc == 0, f"exit={rc}")
    check("builder-log-slice-verify", "slice-verify=OK" in out and "PAYLOAD windows offset=" in out)
    check("builder-log-no-pe-entry", "no pe GPT entry created by this tool" in out)
    check("builder-log-raw-payload-limit", "LIMIT raw-payload-only" in out)
    check("builder-log-done-execute", "DONE execute:" in out)
    assert_builder_image(img, iso, total_bytes, "builder")
    # --- seed segment (full run) ---
    run_seed()

    # --- nested regressions dropped (SUITEFIX2): test-production-image.py is a
    # pre-PRODIMG1 rich-builder harness and test-wim-stage.py dead-ends in its
    # regression leg (both fail live on the removed CLI; named follow-ups
    # outside this lane's 3-harness scope). wim-stage exercised via preinj. ---
    print("INFO  nested regressions dropped: test-production-image/test-wim-stage rich-builder legs dead since PRODIMG1 (see SUITEFIX2-AUDIT.md)")
    print(f"SNAP-END stage-drivers.py sha256={sha256(stage_script)}")
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        rc = main()
    except Exception as e:
        print(f"FAIL  harness exception: {e}")
        print(f"\nFAILURES: {', '.join(FAILS + [str(e)])}")
        rc = 1
    shutil.rmtree(WORK, ignore_errors=True)
    try:
        WORK.parent.rmdir()
    except OSError:
        pass
    sys.exit(rc)
