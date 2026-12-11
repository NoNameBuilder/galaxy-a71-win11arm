#!/usr/bin/env python3
"""Harness for scripts/make-production-image.py. Stdlib + xorriso/mtools/mkfs.fat.

Builds FAKE ISO fixtures in tmp/phase-prodimg/test with xorriso (dummy
bootmgfw.efi/BCD/memtest.efi + dummy NOT-valid sources/install.wim), runs the
builder at IMAGE_SIZE_MIB=768 via env with a small fake drivers dir, and asserts:
ESP bootmgfw.efi + BCD hashes == fixture, SILICIUM_UEFI.fd + driver-manifest
present and hash-equal, default mode claims WIM NOT-APPLIED (never APPLIED),
--apply-wim gate fails clean naming the missing tool (ntfs-3g on this host) or
the invalid dummy wim, WIN11ARM_ISO-unset fails naming the env, and a seed ISO
lacking EFI/Microsoft fails clean with no image left. Exit 0 PASS, 1 FAIL
(incl. tool-missing: never skip-passes).
"""
import hashlib, os, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-prodimg" / "test"
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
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


def run_builder(env_extra, args, env_drop=()):
    env = {k: v for k, v in os.environ.items() if k not in env_drop}
    env.update(env_extra)
    cmd = [sys.executable, str(ROOT / "scripts" / "make-production-image.py")] + [str(x) for x in args]
    print("+ " + " ".join(cmd) + f"  env={env_extra} drop={env_drop}", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True, env=env, cwd=str(ROOT))
    out = (r.stdout or "") + (r.stderr or "")
    for ln in out.splitlines():
        if any(t in ln for t in ("FAIL", "WIM-", "NEXT-STEP", "ISO-FILE", "OUT ", "DONE", "WARNING")):
            print("  | " + ln)
    return r.returncode, out


def make_iso(tree, iso_path):
    r = subprocess.run(["xorriso", "-as", "mkisofs", "-J", "-R", "-V", "FAKEA71",
                        "-o", str(iso_path), str(tree)], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"xorriso mkisofs failed: {(r.stdout + r.stderr)[-500:]}")
    return iso_path


def mrun(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       env={**os.environ, "MTOOLS_SKIP_CHECK": "1"})
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} exit {r.returncode}: {(r.stderr or r.stdout or '')[:400]}")
    return r


def parse_gpt(data):
    def hdr(lba):
        h = data[lba * SECTOR:lba * SECTOR + 512]
        sig, _rev, hsz, hcrc = struct.unpack_from("<8sIII", h, 0)
        calc = zlib.crc32(h[:16] + b"\0\0\0\0" + h[20:20 + hsz - 20]) & 0xFFFFFFFF if 92 <= hsz <= 512 else None
        return sig, hcrc, calc, struct.unpack_from("<QIII", h, 72)
    total_hint = len(data) // SECTOR
    sig, hcrc, calc, (ent_lba, n_ent, ent_sz, ent_crc) = hdr(1)
    check("gpt-primary-sig", sig == b"EFI PART", repr(sig))
    check("gpt-primary-crc", hcrc == calc)
    ents = data[ent_lba * SECTOR:ent_lba * SECTOR + n_ent * ent_sz]
    check("gpt-entries-crc", ent_crc == (zlib.crc32(ents) & 0xFFFFFFFF))
    check("gpt-entries-shape", n_ent == 32 and ent_sz == 128, f"n={n_ent} sz={ent_sz}")
    sig2, hcrc2, calc2, (ent_lba2, _n, _s, _c) = hdr(total_hint - 1)
    check("gpt-backup-sig-crc", sig2 == b"EFI PART" and hcrc2 == calc2)
    parts = []
    for i in range(len(ents) // 128):
        e = ents[i * 128:(i + 1) * 128]
        typ = uuid.UUID(bytes_le=e[0:16])
        if typ == uuid.UUID(int=0):
            continue
        first, last, _a = struct.unpack_from("<QQQ", e, 32)
        name = e[56:128].decode("utf-16-le", "replace").rstrip("\0")
        parts.append({"type": typ, "first": first, "last": last, "name": name})
    return parts


def main():
    print(f"INFO  test work={WORK}")
    missing = [t for t in ("xorriso", "mcopy", "mmd", "mdir", "mkfs.fat") if not shutil.which(t)]
    if missing:
        check(f"tool-present-{','.join(missing)}", False,
              f"missing {', '.join(missing)}; harness FAILs tool-missing honestly, never skip-passes")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1
    v = subprocess.run(["xorriso", "--version"], capture_output=True, text=True)
    print("TOOL  xorriso: " + ((v.stdout + v.stderr).strip().splitlines() or [""])[0])
    print("TOOL  mkfs.ntfs: " + (shutil.which("mkfs.ntfs") or "MISSING"))
    print("TOOL  ntfs-3g: " + (shutil.which("ntfs-3g") or shutil.which("mount.ntfs-3g") or "MISSING"))
    fd = ROOT / "out" / "SILICIUM_UEFI-windows3.fd"
    if not check("fd-exists", fd.exists(), str(fd)):
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1

    shutil.rmtree(WORK, ignore_errors=True)
    tree = WORK / "fixture-tree"
    bootdir = tree / "EFI" / "Microsoft" / "Boot"
    bootdir.mkdir(parents=True)
    (tree / "sources").mkdir(parents=True)
    bootmgfw = bootdir / "bootmgfw.efi"
    bootmgfw.write_bytes(b"MZ-FAKE-BOOTMGFW-ARM64-A71-" + b"B" * 4096)
    bcd = bootdir / "BCD"
    bcd.write_bytes(b"FAKE-BCD-HIVE-A71-" + b"C" * 512)
    (bootdir / "memtest.efi").write_bytes(b"FAKE-MEMTEST-" + b"M" * 256)
    (tree / "sources" / "install.wim").write_bytes(b"NOT-A-VALID-WIM-A71")
    iso = make_iso(tree, WORK / "fake-win11arm.iso")
    print(f"INFO  fake ISO {iso} {iso.stat().st_size} B bootmgfw sha256={sha256(bootmgfw)}")

    drv = WORK / "fake-drivers"
    (drv / "FakeDev").mkdir(parents=True)
    (drv / "FakeDev" / "fakedev.inf").write_bytes(b"; fake inf fixture\n")
    (drv / "FakeDev" / "fakedev.sys").write_bytes(b"FAKE-SYS")
    manifest = drv / "driver-manifest.json"
    manifest.write_text('{"fake_fixture": true, "infs": []}\n')

    base_env = {"IMAGE_SIZE_MIB": "768", "ESP_SIZE_MIB": "512"}
    raw_args = [] if shutil.which("mkfs.ntfs") else ["--allow-raw-windows"]
    img = WORK / "prod-test.img"
    args = ["--out", img, "--work-dir", WORK / "build-good", "--drivers-dir", drv] + raw_args

    # 1. WIN11ARM_ISO unset (+no --iso) must fail naming the env, no image.
    rc, out = run_builder(base_env, args, env_drop=("WIN11ARM_ISO",))
    check("unset-iso-fails", rc != 0, f"exit={rc}")
    check("unset-iso-names-env", "WIN11ARM_ISO" in out)
    check("unset-iso-no-image", not img.exists())

    # 2. Good fake ISO, default mode: ESP built, WIM NOT applied, clean exit 0.
    rc, out = run_builder({**base_env, "WIN11ARM_ISO": str(iso)}, args, env_drop=())
    check("good-build-exit0", rc == 0, f"exit={rc}")
    check("good-log-wim-not-applied", "WIM-STATUS NOT-APPLIED" in out)
    check("good-log-no-wim-applied-claim", "WIM-STATUS APPLIED" not in out)
    check("good-log-next-step", "NEXT-STEP" in out and "--apply-wim" in out)
    check("good-log-wim-presence-size", "WIM-PRESENCE sources/install.wim size=19" in out)
    check("good-log-iso-file-hashes",
          f"ISO-FILE EFI/Microsoft/Boot/bootmgfw.efi" in out and sha256(bootmgfw) in out)
    if not img.exists():
        check("good-image-exists", False, str(img))
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    check("good-image-exists", True, f"{img} {img.stat().st_size} B")
    check("good-image-size-768mib", img.stat().st_size == 768 * 1024 * 1024, str(img.stat().st_size))

    data = img.read_bytes()
    check("protective-mbr", data[510:512] == b"\x55\xaa" and data[450] == 0xEE)
    parts = parse_gpt(data)
    by_name = {p["name"]: p for p in parts}
    esp_part, win_part = by_name.get("ESP"), by_name.get("Windows")
    check("gpt-esp-partition", bool(esp_part) and esp_part["type"] == ESP_TYPE, str(esp_part))
    check("gpt-windows-partition", bool(win_part) and win_part["type"] == WIN_TYPE, str(win_part))
    if win_part:
        woff = win_part["first"] * SECTOR
        marker = data[woff:woff + 11]
        if shutil.which("mkfs.ntfs"):
            check("windows-ntfs-bytes", marker[3:11] == b"NTFS    ", repr(marker))
        else:
            check("windows-raw-zeros", marker == b"\0" * 11, repr(marker))
    if esp_part:
        esp_off, esp_size = esp_part["first"] * SECTOR, (esp_part["last"] - esp_part["first"] + 1) * SECTOR
        esp_file = WORK / "esp-extract.fat"
        esp_file.write_bytes(data[esp_off:esp_off + esp_size])
        try:
            listing = mrun(["mdir", "-i", esp_file, "-/"]).stdout
            print("MDIR (recursive)\n" + listing)
            up = listing.upper()
            for needle, alts in (("BOOTMGFW.EFI", ("BOOTMGFW.EFI", "BOOTMGFW EFI")),
                                 ("BCD", ("BCD",)),
                                 ("SILICIUM_UEFI.FD", ("SILICIUM_UEFI.FD", "SILICI~1 FD")),
                                 ("DRIVER-MANIFEST.JSON", ("DRIVER-MANIFEST.JSON", "DRIVER~1 JSO")),
                                 ("README.TXT", ("README.TXT", "README   TXT")),
                                 ("FAKEDEV.INF", ("FAKEDEV.INF", "FAKEDEV  INF"))):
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
            mrun(["mcopy", "-i", esp_file, r"::/A71DRV/README.txt", xt / "README.txt"])
            txt = (xt / "README.txt").read_text(errors="replace")
            check("esp-readme-wim-not-applied", "WIM-STATUS NOT-APPLIED" in txt)
        except Exception as e:
            check("esp-extract", False, str(e))

    # 3. --apply-wim gate: dummy wim must never be reported applied.
    apply_img = WORK / "apply-test.img"
    apply_args = ["--out", apply_img, "--work-dir", WORK / "build-apply",
                  "--drivers-dir", drv] + raw_args + ["--apply-wim"]
    rc, out = run_builder({**base_env, "WIN11ARM_ISO": str(iso)}, apply_args)
    check("apply-wim-dummy-fails", rc != 0, f"exit={rc}")
    check("apply-wim-no-image", not apply_img.exists())
    check("apply-wim-no-applied-claim", "WIM-STATUS APPLIED" not in out)
    if not (shutil.which("ntfs-3g") or shutil.which("mount.ntfs-3g")):
        check("apply-wim-gate-names-ntfs-3g", "ntfs-3g" in out)
        check("apply-wim-gate-after-esp", "ESP built and retained" in out)
    else:
        check("apply-wim-fails-on-invalid-wim", "failed" in out.lower() or "FAIL" in out)

    # 4. Seed: ISO without EFI/Microsoft must fail clean, no image left.
    seed_tree = WORK / "seed-tree"
    (seed_tree / "sources").mkdir(parents=True)
    (seed_tree / "sources" / "install.wim").write_bytes(b"NOT-A-VALID-WIM-A71")
    seed_iso = make_iso(seed_tree, WORK / "seed-no-efi.iso")
    seed_img = WORK / "seed-test.img"
    rc, out = run_builder({**base_env, "WIN11ARM_ISO": str(seed_iso)},
                          ["--out", seed_img, "--work-dir", WORK / "build-seed",
                           "--drivers-dir", drv] + raw_args)
    check("seed-exit-fails", rc != 0, f"exit={rc}")
    check("seed-names-bootmgfw", "bootmgfw.efi" in out)
    check("seed-no-image", not seed_img.exists())
    check("seed-no-applied-claim", "WIM-STATUS APPLIED" not in out)

    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
