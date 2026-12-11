#!/usr/bin/env python3
"""Harness: bootmgfw.efi synthesis from BOOTAA64.EFI (WINPESYNTH lane).

Stdlib + wimlib-imagex + mtools/mkfs.fat + patch(1). Rebuilds the patched
builder from the LIVE scripts/make-winpe-image.py (read-only) plus
patches/winpe-bootmgfw-synth.patch in tmp scratch, then runs it on tiny
fixture PE trees (real boot.wim via wimlib capture, mirroring
scripts/test-winpe-image.py):
  A bootaa64-only (no bootmgfw.efi)  -> rc 0, SYNTH bootmgfw line,
     parse-back bootmgfw hash == bootaa64 hash on ESP.
  B both bootmgfw+bootaa64 absent    -> rc 1 naming both files, no image.
  C bootmgfw-only (no bootaa64)      -> rc 0, SYNTH BOOTAA64 (regression).
Seed: patched copy with the bootmgfw synth block removed must FAIL case A
(rc 1 naming bootmgfw.efi, no image) -> SEED-DETECTED.
Scratch: tmp/phase-winpesynth/test, removed by this harness at exit.
Exit 0 PASS, 1 FAIL (incl. tool-missing; never skip-pass).
"""
import hashlib, os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-winpesynth" / "test"
LIVE = ROOT / "scripts" / "make-winpe-image.py"
PATCH = ROOT / "patches" / "winpe-bootmgfw-synth.patch"
SIZE_MIB, ESP_MIB = 64, 32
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


def run_cmd(cmd, cwd=None):
    print("+ " + " ".join(str(c) for c in cmd), flush=True)
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, cwd=str(cwd) if cwd else None)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def run_builder(builder, tree, out_img, work_dir):
    cmd = [sys.executable, str(builder), "--pe-dir", str(tree), "--out", str(out_img),
           "--size-mib", str(SIZE_MIB), "--esp-mib", str(ESP_MIB), "--work-dir", str(work_dir)]
    print("+ " + " ".join(cmd), flush=True)
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
        rc, out = r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.TimeoutExpired:
        rc, out = -1, "TIMEOUT builder"
    for ln in out.splitlines():
        if any(t in ln for t in ("FAIL", "MISSING", "SYNTH", "PE-FILE", "OUT ", "DONE")):
            print("  | " + ln, flush=True)
    return rc, out


def build_fixture(tree, kind):
    """kind: aa64only | bothabsent | mgfwonly. Real tiny boot.wim capture."""
    bootdir = tree / "EFI" / "Microsoft" / "Boot"
    bootdir.mkdir(parents=True)
    (tree / "sources").mkdir(parents=True)
    aa64_data = b"MZ-FAKE-BOOTMGFW-ARM64-A71WINPE-" + b"B" * 4096
    if kind in ("aa64only",):
        d = tree / "EFI" / "BOOT"
        d.mkdir(parents=True)
        (d / "BOOTAA64.EFI").write_bytes(aa64_data)
    if kind in ("mgfwonly",):
        (bootdir / "bootmgfw.efi").write_bytes(aa64_data)
    (bootdir / "BCD").write_bytes(b"FAKE-BCD-HIVE-A71WINPE-" + b"C" * 512)
    wimsrc = tree.parent / (tree.name + "-wimsrc")
    for rel, data in (("Windows/System32/winpeshl.ini", b"[LaunchApps]\n"),
                      ("Windows/System32/test.txt", b"winpe fixture " + b"T" * 512)):
        p = wimsrc / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    wim = tree / "sources" / "boot.wim"
    rc, out = run_cmd(["wimlib-imagex", "capture", wimsrc, wim, "Windows PE fixture", "--compress=none"])
    if rc != 0 or not wim.is_file():
        raise RuntimeError(f"wimlib capture failed rc={rc}: {out[-500:]}")
    return tree


def fresh_tree(kind):
    tree = WORK / f"pe-{kind}"
    if tree.exists():
        shutil.rmtree(tree)
    return build_fixture(tree, kind)


def extract_esp_file(img, fat_path, dest_mtools_path):
    """Slice ESP (LBA 34, ESP_MIB) out of GPT image, mcopy one file back."""
    fat = WORK / "esp-check.fat"
    with open(img, "rb") as f, open(fat, "wb") as o:
        f.seek(34 * 512)
        remaining = ESP_MIB * 1024 * 1024
        while remaining > 0:
            chunk = f.read(min(1 << 20, remaining))
            if not chunk:
                break
            o.write(chunk)
            remaining -= len(chunk)
    env = {**os.environ, "MTOOLS_SKIP_CHECK": "1"}
    r = subprocess.run(["mcopy", "-i", str(fat), dest_mtools_path, str(fat_path)],
                       capture_output=True, text=True, env=env)
    if r.returncode != 0:
        raise RuntimeError(f"mcopy {dest_mtools_path} rc={r.returncode}: {(r.stderr or r.stdout or '')[:300]}")


def main():
    print(f"INFO  winpesynth harness work={WORK}", flush=True)
    missing = [t for t in ("mkfs.fat", "mcopy", "mmd", "mdir", "wimlib-imagex", "patch") if not shutil.which(t)]
    if missing:
        check(f"tool-present-{','.join(missing)}", False, "missing tools; FAIL honestly, never skip-pass")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}", flush=True)
        return 1
    if not check("live-builder-exists", LIVE.is_file(), str(LIVE)):
        return 1
    if not check("patch-exists", PATCH.is_file(), str(PATCH)):
        return 1
    live_sha_before = sha256(LIVE)
    print(f"SNAP  live builder sha256={live_sha_before} (patch base)", flush=True)

    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    try:
        # --- rebuild patched builder from live (read-only) + patch ---
        patched_root = WORK / "patched"
        (patched_root / "scripts").mkdir(parents=True)
        patched = patched_root / "scripts" / "make-winpe-image.py"
        shutil.copy2(LIVE, patched)
        gpt_src = ROOT / "scripts" / "make-gpt.py"
        if gpt_src.is_file():
            shutil.copy2(gpt_src, patched_root / "scripts" / "make-gpt.py")
        rc, out = run_cmd(["patch", "-p1", "-i", str(PATCH)], cwd=patched_root)
        check("patch-apply-rc0", rc == 0, f"rc={rc} {out.strip()[:200]}")
        if rc != 0:
            return 1
        ptext = patched.read_text(errors="replace")
        check("patched-has-reverse-synth", "if bootmgfw is None and boot_aa64 is not None:" in ptext
              and "shutil.copy2(boot_aa64, dest)" in ptext)
        check("patched-differs-from-live", sha256(patched) != live_sha_before,
              f"patched sha256={sha256(patched)}")
        print(f"SNAP  patched builder sha256={sha256(patched)}", flush=True)

        # --- A: bootaa64-only -> synth bootmgfw, rc 0, parse-back hash ---
        tree_a = fresh_tree("aa64only")
        aa64_sha = sha256(tree_a / "EFI" / "BOOT" / "BOOTAA64.EFI")
        img_a = WORK / "aa64only.img"
        rc, out = run_builder(patched, tree_a, img_a, WORK / "build-a")
        check("A-aa64only-exit0", rc == 0, f"exit={rc}")
        check("A-synth-bootmgfw-logged", "SYNTH EFI/Microsoft/Boot/bootmgfw.efi copied from" in out)
        check("A-input-tree-untouched", not (tree_a / "EFI" / "Microsoft" / "Boot" / "bootmgfw.efi").exists())
        if check("A-image-exists", img_a.is_file(), str(img_a)):
            try:
                dst = WORK / "esp-bootmgfw.efi"
                extract_esp_file(img_a, dst, "::/EFI/Microsoft/Boot/bootmgfw.efi")
                check("A-esp-bootmgfw-sha256-eq-aa64", sha256(dst) == aa64_sha,
                      f"extracted={sha256(dst)[:16]}... bootaa64={aa64_sha[:16]}...")
            except Exception as e:
                check("A-esp-bootmgfw-extract", False, str(e))

        # --- B: both absent -> rc 1 naming both, no image ---
        tree_b = fresh_tree("bothabsent")
        img_b = WORK / "bothabsent.img"
        rc, out = run_builder(patched, tree_b, img_b, WORK / "build-b")
        check("B-bothabsent-exit1", rc == 1, f"exit={rc}")
        check("B-names-bootmgfw", "missing required PE file: EFI/Microsoft/Boot/bootmgfw.efi" in out)
        check("B-names-bootaa64-source", "EFI/BOOT/BOOTAA64.EFI also absent" in out)
        check("B-no-image", not img_b.exists(), str(img_b))

        # --- C: bootmgfw-only -> rc 0, forward synth preserved ---
        tree_c = fresh_tree("mgfwonly")
        img_c = WORK / "mgfwonly.img"
        rc, out = run_builder(patched, tree_c, img_c, WORK / "build-c")
        check("C-mgfwonly-exit0", rc == 0, f"exit={rc}")
        check("C-synth-bootaa64-logged", "SYNTH EFI/BOOT/BOOTAA64.EFI copied from" in out)

        # --- seed: remove synth block from tmp copy -> case A must FAIL ---
        lines = ptext.splitlines(keepends=True)
        start = next((i for i, ln in enumerate(lines)
                      if "if bootmgfw is None and boot_aa64 is not None:" in ln), None)
        end = next((i for i in range(start, len(lines)) if lines[i].strip() == "bootmgfw = dest"), None) \
            if start is not None else None
        check("seed-block-located", start is not None and end is not None, f"start={start} end={end}")
        if start is not None and end is not None:
            seed_root = WORK / "seed"
            (seed_root / "scripts").mkdir(parents=True)
            seed_builder = seed_root / "scripts" / "make-winpe-image.py"
            seed_builder.write_text("".join(lines[:start] + lines[end + 1:]))
            check("seed-block-removed", "shutil.copy2(boot_aa64, dest)" not in seed_builder.read_text(errors="replace"))
            rc, out = run_builder(seed_builder, fresh_tree("aa64only"), WORK / "seed.img", WORK / "build-seed")
            ok = rc == 1 and "missing required PE file: EFI/Microsoft/Boot/bootmgfw.efi" in out \
                and not (WORK / "seed.img").exists()
            check("seed-aa64only-fails-without-synth", ok, f"exit={rc}")
            if ok:
                print("SEED-DETECTED patched copy minus bootmgfw synth block FAILS bootaa64-only fixture (rc 1, names bootmgfw.efi, no image)", flush=True)
    finally:
        shutil.rmtree(WORK, ignore_errors=True)
        try:
            WORK.parent.rmdir()  # only removes tmp/phase-winpesynth if empty
        except OSError:
            pass
        print(f"CLEAN removed scratch {WORK}", flush=True)
    check("live-builder-unchanged", sha256(LIVE) == live_sha_before, f"sha256={sha256(LIVE)}")
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}", flush=True)
    return 1 if FAILS else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}", flush=True)
        print(f"\nFAILURES: {FAILS + [str(e)]}", flush=True)
        sys.exit(1)
