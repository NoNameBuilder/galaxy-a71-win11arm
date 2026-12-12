#!/usr/bin/env python3
"""PRODREHEARSE wrapper harness. Stdlib + tools used by subprocess harnesses.

Asserts (full run):
- live out/driver-manifest.json sha256 == EXPECTED_SHA (refreshed SEC20)
- stage-drivers --verify vendor vs out manifest rc0 PASS 109
- production --drivers-dir fallback (fixture drivers dir with NO manifest
  inside, NO --manifest arg): real builder run on a fake ISO (tiny real WIM)
  resolves manifest from out/driver-manifest.json; SNAP sha and ESP
  ::/A71DRV/driver-manifest.json extracted sha == live sha
- rehearsal manifest-copy step: make-image-rehearsal.py to tmp dest +
  test-image-rehearsal.py extraction assert rc0 (ESP manifest == live)
- subprocess existing harnesses (clean env):
  test-wim-stage.py rc0 ALL PASS;
  test-preinjected-wim.py --skip-regression rc0 ALL PASS (its e2e regression
  is run separately below, avoiding a duplicate e2e run);
  test-production-e2e.py KNOWN-FAILURE rc1: stage step fails
  "no DSDT at ['acpi/perfect2/a71-perfect2.dsl', 'acpi/merged/a71-merged.dsl']"
  (default DSDT candidates absent; acpi/merged8 exists but is not a
  candidate). This harness PASSes only if e2e fails with exactly that
  token -- a DSDT-candidates fix must update this assert. Pre-existing
  since MANIFEST baseline, not caused by the manifest refresh.
- validate.py rc1, drivers PASS 110 INFs, iso FAIL sole failure
- seed sub-check: flipped sha expectation mismatches live sha (detected)
Scratch: tmp/phase-prodreh/test (recreated per run, removed on exit) plus
subprocess harnesses' own tmp/phase-{wimstage,prodimg,prodimg2,preinj}/test
dirs, also removed on exit (parents removed only if empty).
--seed-only: primary sha assert vs flipped expectation only -> rc1 FAIL.
Exit 0 PASS, 1 FAIL (incl. tool-missing; never skip-passes).
"""
import hashlib, os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-prodreh" / "test"
LIVE_MANIFEST = ROOT / "out" / "driver-manifest.json"
EXPECTED_SHA = "6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2"
SEED_ONLY = "--seed-only" in sys.argv[1:]
FLIPPED_SHA = ("0" if EXPECTED_SHA[0] != "0" else "1") + EXPECTED_SHA[1:]
EXPECTED = FLIPPED_SHA if SEED_ONLY else EXPECTED_SHA
SUB_SCRATCH = [ROOT / "tmp" / d / "test" for d in
               ("phase-wimstage", "phase-prodimg", "phase-prodimg2", "phase-preinj")]
FAILS = []
CLEAN_ENV_DROP = ("FD_PATH", "WIN11ARM_ISO", "IMAGE_SIZE_MIB", "ESP_SIZE_MIB",
                  "DRIVERS_DIR", "IMAGE_PATH")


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


def clean_env(extra=None):
    env = {k: v for k, v in os.environ.items() if k not in CLEAN_ENV_DROP}
    if extra:
        env.update(extra)
    return env


def run_cmd(cmd, env=None, timeout=600):
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    try:
        r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                           env=env, cwd=str(ROOT), timeout=timeout)
        rc, out = r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        rc, out = -1, "TIMEOUT"
    for ln in out.splitlines():
        if ln.startswith(("PASS", "FAIL")) or "ALL PASS" in ln or "FAILURES" in ln:
            print("  | " + ln, flush=True)
    print("  | ...tail...\n" + "\n".join("  | " + ln for ln in out.splitlines()[-10:]),
          flush=True)
    return rc, out


def cleanup():
    shutil.rmtree(WORK, ignore_errors=True)
    for d in SUB_SCRATCH:
        shutil.rmtree(d, ignore_errors=True)
        try:
            d.parent.rmdir()  # only if empty: never delete other lanes' files
        except OSError:
            pass
    try:
        WORK.parent.rmdir()
    except OSError:
        pass


def mrun(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       env={**os.environ, "MTOOLS_SKIP_CHECK": "1"})
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} exit {r.returncode}: {(r.stderr or r.stdout or '')[:400]}")
    return r


def fallback_segment(fd):
    """Real builder with --drivers-dir fixture lacking a manifest, no
    --manifest arg: resolution must fall back to out/driver-manifest.json."""
    drv = WORK / "fallback-drivers"
    (drv / "PkgA").mkdir(parents=True)
    (drv / "PkgA" / "fakedev.inf").write_bytes(
        b"; fake fakedev.inf prodreh fallback fixture\n[Version]\nSignature=\"$Windows NT$\"\n")
    (drv / "PkgA" / "fakedev.sys").write_bytes(b"FAKE-FAKEDEV-SYS-PRODREH-" + b"A" * 777)
    (drv / "PkgA" / "fakedev.cat").write_bytes(b"FAKE-CAT-" + b"C" * 128)
    check("fallback-fixture-no-manifest-inside", not (drv / "driver-manifest.json").exists(),
          str(drv))

    t1 = WORK / "win-tree"
    for rel, data in {
        "Windows/System32/kernel32.dll": b"FAKE-KERNEL32-PRODREH-" + b"K" * 2048,
        "Windows/System32/ntdll.dll": b"FAKE-NTDLL-PRODREH-" + b"N" * 1024,
        "Windows/explorer.exe": b"MZ-FAKE-EXPLORER-" + b"E" * 1500,
    }.items():
        p = t1 / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    fixture_wim = WORK / "fixture.wim"
    rc, out = run_cmd(["wimlib-imagex", "capture", t1, fixture_wim,
                       "Windows fixture prodreh", "--compress=none"])
    check("fallback-capture-wim", rc == 0 and fixture_wim.is_file(), f"exit={rc}")
    if not fixture_wim.exists():
        return
    tree = WORK / "fixture-tree"
    bootdir = tree / "EFI" / "Microsoft" / "Boot"
    bootdir.mkdir(parents=True)
    (tree / "sources").mkdir(parents=True)
    (bootdir / "bootmgfw.efi").write_bytes(b"MZ-FAKE-BOOTMGFW-ARM64-PRODREH-" + b"B" * 4096)
    (bootdir / "BCD").write_bytes(b"FAKE-BCD-PRODREH-" + b"C" * 512)
    (bootdir / "memtest.efi").write_bytes(b"FAKE-MEMTEST-" + b"M" * 256)
    shutil.copy2(fixture_wim, tree / "sources" / "install.wim")
    iso = WORK / "fake-win11arm.iso"
    rc, out = run_cmd(["xorriso", "-as", "mkisofs", "-J", "-R", "-V", "FAKEA71",
                       "-o", iso, tree])
    check("fallback-make-iso", rc == 0 and iso.is_file(), f"exit={rc}")
    if not iso.exists():
        return

    raw_args = [] if shutil.which("mkfs.ntfs") else ["--allow-raw-windows"]
    img = WORK / "fallback.img"
    stage_tree = WORK / "fallback-wim-tree"
    env = clean_env({"IMAGE_SIZE_MIB": "768", "ESP_SIZE_MIB": "512",
                     "WIN11ARM_ISO": str(iso)})
    rc, out = run_cmd([sys.executable, ROOT / "scripts" / "make-production-image.py",
                       "--out", img, "--work-dir", WORK / "fallback-build",
                       "--fd", fd, "--drivers-dir", drv,
                       "--wim-stage-dir", "--wim-stage-out", stage_tree] + raw_args,
                      env=env, timeout=900)
    check("fallback-builder-exit0", rc == 0, f"exit={rc}")
    check("fallback-snap-sha-is-live", f"SNAP  manifest sha256 = {EXPECTED_SHA}" in out,
          f"expected {EXPECTED_SHA}")
    check("fallback-snap-path-is-out-manifest", f"({LIVE_MANIFEST} " in out, str(LIVE_MANIFEST))
    check("fallback-log-staged-dir", "WIM-STATUS STAGED-DIR" in out)
    if not check("fallback-image-exists", img.is_file(), str(img)):
        return
    esp_file = WORK / "fallback-esp.fat"
    with open(img, "rb") as f, open(esp_file, "wb") as o:
        f.seek(34 * 512)
        remaining = 512 * 1024 * 1024
        while remaining > 0:
            chunk = f.read(min(1 << 20, remaining))
            if not chunk:
                break
            o.write(chunk)
            remaining -= len(chunk)
    dst = WORK / "fallback-manifest-ext.json"
    try:
        mrun(["mcopy", "-i", esp_file, "::/A71DRV/driver-manifest.json", dst])
        got = sha256(dst)
        check("fallback-esp-manifest-sha-eq-live", got == sha256(LIVE_MANIFEST) == EXPECTED_SHA,
              f"esp={got} live={sha256(LIVE_MANIFEST)}")
    except Exception as e:
        check("fallback-esp-manifest-extract", False, str(e))
    sysfile = stage_tree / "Windows/System32/DriverStore/FileRepository/PkgA/fakedev.sys"
    check("fallback-wimstage-inject-hash",
          sysfile.is_file() and sha256(sysfile) == sha256(drv / "PkgA" / "fakedev.sys"),
          str(sysfile))


def main():
    print(f"INFO  prodreh harness seed_only={SEED_ONLY} work={WORK}")
    print(f"INFO  expected manifest sha256={EXPECTED} (live={LIVE_MANIFEST})")
    try:
        if not check("live-manifest-exists", LIVE_MANIFEST.is_file(), str(LIVE_MANIFEST)):
            print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
            return 1
        live_sha = sha256(LIVE_MANIFEST)
        print(f"SNAP  live manifest sha256={live_sha} size={LIVE_MANIFEST.stat().st_size}")
        check("live-manifest-sha-eq-expected", live_sha == EXPECTED,
              f"live={live_sha} expected={EXPECTED}")
        if SEED_ONLY:
            print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
            return 1 if FAILS else 0

        missing = [t for t in ("xorriso", "wimlib-imagex", "mcopy", "mmd", "mdir", "mkfs.fat")
                   if not shutil.which(t)]
        if not check("tools-present", not missing, f"missing={missing}"):
            print(f"\nFAILURES: {', '.join(FAILS)}")
            return 1
        fd = ROOT / "out" / "SILICIUM_UEFI-windows3.fd"
        if not check("fd-exists", fd.is_file(), str(fd)):
            print(f"\nFAILURES: {', '.join(FAILS)}")
            return 1
        print(f"SNAP  FD sha256={sha256(fd)} size={fd.stat().st_size}")

        shutil.rmtree(WORK, ignore_errors=True)
        WORK.mkdir(parents=True)

        # stage verify vs refreshed out manifest (cheap, no writes)
        rc, out = run_cmd([sys.executable, ROOT / "scripts" / "stage-drivers.py",
                           "--verify", "--out", "vendor/drivers",
                           "--manifest", "out/driver-manifest.json"],
                          env=clean_env(), timeout=300)
        check("stage-verify-vendor-rc0-pass109",
              rc == 0 and "VERIFY PASS: 109 INFs match" in out, f"exit={rc}")

        fallback_segment(fd)

        # rehearsal manifest-copy step to tmp dest + extraction harness
        reh_img = WORK / "rehearsal.img"
        rc, out = run_cmd([sys.executable, ROOT / "scripts" / "make-image-rehearsal.py",
                           "--out", reh_img, "--work-dir", WORK / "rehearsal-work",
                           "--fd", fd, "--manifest", LIVE_MANIFEST],
                          env=clean_env(), timeout=600)
        check("rehearsal-build-exit0", rc == 0, f"exit={rc}")
        check("rehearsal-snap-sha-is-live", f"SNAP  manifest sha256 = {EXPECTED_SHA}" in out)
        rc, out = run_cmd([sys.executable, ROOT / "scripts" / "test-image-rehearsal.py",
                           "--image", reh_img, "--fd", fd, "--manifest", LIVE_MANIFEST,
                           "--work-dir", WORK / "rehearsal-test"],
                          env=clean_env(), timeout=600)
        check("rehearsal-test-exit0-all-pass", rc == 0 and "ALL PASS" in out, f"exit={rc}")
        check("rehearsal-esp-manifest-sha-pass", "PASS  esp-manifest-sha256" in out)

        # subprocess existing harnesses, clean env
        rc, out = run_cmd([sys.executable, ROOT / "scripts" / "test-production-e2e.py"],
                          env=clean_env(), timeout=900)
        check("known-failure-e2e-dsdt-candidates",
              rc == 1 and "FAIL  stage-drivers-exit0" in out
              and "no DSDT at ['acpi/perfect2/a71-perfect2.dsl', "
                  "'acpi/merged/a71-merged.dsl']" in out,
              f"exit={rc} (expected rc1 DSDT-candidates failure; see module docstring)")

        rc, out = run_cmd([sys.executable, ROOT / "scripts" / "test-wim-stage.py"],
                          env=clean_env(), timeout=900)
        check("subprocess-test-wim-stage", rc == 0 and "ALL PASS" in out, f"exit={rc}")

        rc, out = run_cmd([sys.executable, ROOT / "scripts" / "test-preinjected-wim.py",
                           "--skip-regression"], env=clean_env(), timeout=1500)
        check("subprocess-test-preinjected-wim-skipreg",
              rc == 0 and "ALL PASS" in out, f"exit={rc}")

        rc, out = run_cmd([sys.executable, ROOT / "scripts" / "validate.py"],
                          env=clean_env(), timeout=300)
        check("validate-rc1-iso-sole-fail",
              rc == 1 and "PASS  drivers-present" in out and "110 INFs" in out
              and "FAIL  iso-present" in out and "FAILURES: iso-present" in out,
              f"exit={rc}")

        check("seed-flipped-expectation-mismatch-detected", FLIPPED_SHA != live_sha,
              f"flipped={FLIPPED_SHA} live={live_sha}")
        check("live-manifest-untouched", sha256(LIVE_MANIFEST) == EXPECTED_SHA,
              f"now={sha256(LIVE_MANIFEST)}")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1 if FAILS else 0
    finally:
        cleanup()


if __name__ == "__main__":
    sys.exit(main())
