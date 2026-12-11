#!/usr/bin/env python3
"""WINIMG readiness harness (stdlib + mtools/mkfs.fat via builder).

Asserts core builders exist + tokens (pe layout, --fd, --wim-index),
builds own fake PE fixture in tmp/phase-winimg/test, runs
scripts/make-winpe-image.py, re-verifies output vs embedded manifest
(GPT names/types/LBAs + FAT hash equality on ESP and pe). Seed segment:
renaming the fixture pe-tree dir away (and missing boot.wim) must make
builder exit 1 -- detected = PASS. Production builder must fail clean
naming WIN11ARM_ISO when unset. Missing optional refs (wim-stage.py,
test-production-*.py, make-gpt.py, stage-drivers.py) print NOTE-GAP,
not FAIL: production builder falls back for GPT and gates wim-stage.
Exit 0 PASS, 1 FAIL. Usage: full | --seed-only
"""
import hashlib, os, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "tmp" / "phase-winimg" / "test"
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
PE_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
FAILURES = []
SEED_ONLY = "--seed-only" in sys.argv[1:]

FIXTURE = {
    "EFI/Microsoft/Boot/bootmgfw.efi": b"MZ-WINIMG-FIXTURE-BOOTMGFW-" + b"B" * 4096,
    "EFI/Microsoft/Boot/BCD": b"WINIMG-FIXTURE-BCD-" + b"C" * 512,
    "EFI/Microsoft/Boot/boot.sdi": b"WINIMG-FIXTURE-SDI-" + b"S" * 1024,
    "EFI/Microsoft/Boot/winload.efi": b"MZ-WINIMG-FIXTURE-WINLOAD-" + b"W" * 2048,
    "sources/boot.wim": b"WINIMG-FAKE-BOOTWIM-" + b"P" * 3000,
    "boot/boot.sdi": b"WINIMG-FIXTURE-SDI-" + b"S" * 1024,
}
# embedded manifest: rel -> sha256(data); BOOTAA64 synthesized == bootmgfw
MANIFEST = {rel: hashlib.sha256(d).hexdigest() for rel, d in FIXTURE.items()}
MANIFEST["EFI/BOOT/BOOTAA64.EFI"] = MANIFEST["EFI/Microsoft/Boot/bootmgfw.efi"]


def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}", flush=True)
    if not ok:
        FAILURES.append(name)
    return ok


def note(msg):
    print(f"NOTE-GAP  {msg}", flush=True)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def run_cmd(cmd, env=None, timeout=120):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       cwd=str(ROOT), env=env, timeout=timeout)
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def build_fixture(tree, with_wim=True):
    if tree.exists():
        shutil.rmtree(tree)
    for rel, data in FIXTURE.items():
        if rel == "sources/boot.wim" and not with_wim:
            continue
        p = tree / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    return tree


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
        calc = (zlib.crc32(h[:16] + b"\0\0\0\0" + h[20:20 + hsz - 20]) & 0xFFFFFFFF) if 92 <= hsz <= 512 else None
        ent_lba, n_ent, ent_sz, ent_crc = struct.unpack_from("<QIII", h, 72)
        ents = read_at(ent_lba * SECTOR, n_ent * ent_sz)
        return sig, hcrc, calc, n_ent, ent_sz, ent_crc, ents

    sig, hcrc, calc, n_ent, ent_sz, ent_crc, ents = hdr(1)
    check("gpt-primary-sig-crc", sig == b"EFI PART" and hcrc == calc)
    check("gpt-entries-crc-shape", ent_crc == (zlib.crc32(ents) & 0xFFFFFFFF) and n_ent == 32 and ent_sz == 128,
          f"n={n_ent} sz={ent_sz}")
    sig2, hcrc2, calc2 = hdr(total - 1)[:3]
    check("gpt-backup-sig-crc", sig2 == b"EFI PART" and hcrc2 == calc2)
    mbr = read_at(0, SECTOR)
    check("protective-mbr", mbr[510:512] == b"\x55\xaa" and mbr[450] == 0xEE)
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
        rem = size
        while rem > 0:
            chunk = f.read(min(1 << 20, rem))
            if not chunk:
                break
            o.write(chunk)
            rem -= len(chunk)


def mrun(cmd):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True,
                       env={**os.environ, "MTOOLS_SKIP_CHECK": "1"}, cwd=str(ROOT))
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} exit {r.returncode}: {(r.stderr or r.stdout or '')[:300]}")
    return r


def run_seed():
    # Seed A: rename pe-tree dir away -> builder must refuse (rc 1, no image)
    tree = WORK / "seed-pe-tree"
    build_fixture(tree, with_wim=True)
    renamed = WORK / "seed-pe-tree-renamed"
    if renamed.exists():
        shutil.rmtree(renamed)
    tree.rename(renamed)  # pe dir renamed in tmp fixture
    img = WORK / "seed-renamed.img"
    img.unlink(missing_ok=True)
    rc, out = run_cmd([sys.executable, ROOT / "scripts/make-winpe-image.py",
                       "--pe-dir", tree, "--out", img, "--size-mib", "64",
                       "--work-dir", WORK / "build-seed-a"])
    check("seed-renamed-pe-exit1", rc == 1, f"exit={rc}")
    check("seed-renamed-pe-no-image", not img.exists())
    if rc == 1 and not img.exists():
        print("SEED-DETECTED renamed pe dir -> builder refused, wrote nothing")
    # Seed B: tree present but sources/boot.wim missing -> rc 1 naming it
    tree2 = WORK / "seed-pe-nowim"
    build_fixture(tree2, with_wim=False)
    img2 = WORK / "seed-nowim.img"
    img2.unlink(missing_ok=True)
    rc, out = run_cmd([sys.executable, ROOT / "scripts/make-winpe-image.py",
                       "--pe-dir", tree2, "--out", img2, "--size-mib", "64",
                       "--work-dir", WORK / "build-seed-b"])
    check("seed-nowim-exit1", rc == 1, f"exit={rc}")
    check("seed-nowim-names-file", "missing required PE file: sources/boot.wim" in out)
    check("seed-nowim-no-image", not img2.exists())
    if rc == 1 and not img2.exists():
        print("SEED-DETECTED missing boot.wim -> builder refused, wrote nothing")


def main():
    print(f"INFO  winimg harness seed_only={SEED_ONLY} work={WORK}")
    winpe = ROOT / "scripts/make-winpe-image.py"
    prod = ROOT / "scripts/make-production-image.py"
    check("builder-winpe-exists", winpe.is_file(), str(winpe))
    check("builder-prod-exists", prod.is_file(), str(prod))
    wt = winpe.read_text() if winpe.is_file() else ""
    pt = prod.read_text() if prod.is_file() else ""
    for tok in ("--pe-dir", "--fd", "--size-mib", "--esp-mib", "EFI/Microsoft/Boot/bootmgfw.efi",
                "sources/boot.wim", "PE_TYPE", "ESP_TYPE", '"pe"', "BOOTAA64"):
        check(f"winpe-token-{tok}", tok in wt)
    for tok in ("--iso", "WIN11ARM_ISO", "--fd", "FD_PATH", "--wim-index", "--wim-stage-dir",
                "--drivers-dir", "/SOURCES/INSTALL.WIM", "WIM-STATUS", "--apply-wim"):
        check(f"prod-token-{tok}", tok in pt)
    print(f"SNAP  make-winpe-image.py sha256={sha256(winpe) if winpe.is_file() else 'MISSING'} size={winpe.stat().st_size if winpe.is_file() else '-'}")
    print(f"SNAP  make-production-image.py sha256={sha256(prod) if prod.is_file() else 'MISSING'} size={prod.stat().st_size if prod.is_file() else '-'}")
    for rel in ("scripts/wim-stage.py", "scripts/test-wim-stage.py", "scripts/test-production-image.py",
                "scripts/test-production-e2e.py", "scripts/make-gpt.py", "scripts/stage-drivers.py",
                "scripts/validate.py", "config/a71.env.example"):
        p = ROOT / rel
        if p.is_file():
            print(f"SNAP  {rel} present sha256={sha256(p)} size={p.stat().st_size}")
            if rel.endswith("wim-stage.py"):
                t = p.read_text(errors="replace")
                for tok in ("apply", "inject", "update"):
                    check(f"wimstage-token-{tok}", tok in t)
        else:
            note(f"{rel} absent (see WINIMG-AUDIT.md gaps); gated paths naming it fail clean")
    iso_env = os.environ.get("WIN11ARM_ISO")
    note(f"WIN11ARM_ISO env {'set to ' + iso_env if iso_env else 'unset'}; real ISO presence checked by user spec, not harness gate")

    if WORK.exists():
        shutil.rmtree(WORK)
    WORK.mkdir(parents=True)

    if SEED_ONLY:
        run_seed()
        print(f"\n{'ALL PASS' if not FAILURES else 'FAILURES: ' + ', '.join(FAILURES)}")
        return 1 if FAILURES else 0

    missing = [t for t in ("mkfs.fat", "mcopy", "mmd", "mdir") if not shutil.which(t)]
    check("host-tools-present", not missing, f"missing={missing or 'none'}")
    if missing:
        print(f"\nFAILURES: {', '.join(FAILURES)}")
        return 1

    tree = WORK / "pe-tree"
    build_fixture(tree, with_wim=True)
    for rel, want in MANIFEST.items():
        if rel == "EFI/BOOT/BOOTAA64.EFI":
            continue
        got = sha256(tree / rel)
        check(f"fixture-manifest-{rel}", got == want, f"{got[:16]}...")

    fd = ROOT / "out/SILICIUM_UEFI-windows8.fd"
    use_fd = fd.is_file()
    if not use_fd:
        note("out/SILICIUM_UEFI-windows8.fd absent; running builder without --fd")
    img = WORK / "winimg.img"
    args = [sys.executable, winpe, "--pe-dir", tree, "--out", img,
            "--size-mib", "64", "--esp-mib", "32", "--work-dir", WORK / "build"]
    if use_fd:
        args += ["--fd", fd]
    rc, out = run_cmd(args, timeout=300)
    check("builder-exit0", rc == 0, f"exit={rc}")
    check("builder-synth-bootaa64", "SYNTH EFI/BOOT/BOOTAA64.EFI" in out)
    check("image-exists-64mib", img.is_file() and img.stat().st_size == 64 * 1024 * 1024,
          str(img.stat().st_size if img.is_file() else "absent"))
    if FAILURES:
        run_seed()
        print(f"\nFAILURES: {', '.join(FAILURES)}")
        return 1
    print(f"SNAP  image sha256={sha256(img)}")

    parts, total = parse_gpt(img)
    by = {p["name"]: p for p in parts}
    esp, pe = by.get("ESP"), by.get("pe")
    check("gpt-partition-count-2", len(parts) == 2, str([(p["name"], str(p["type"])) for p in parts]))
    check("gpt-esp-layout", bool(esp) and esp["type"] == ESP_TYPE and esp["first"] == 34 and esp["last"] == 65569, str(esp))
    check("gpt-pe-layout", bool(pe and esp) and pe["type"] == PE_TYPE and pe["first"] == esp["last"] + 1 and pe["last"] == total - 35,
          str(pe))

    xt = WORK / "extract"
    xt.mkdir(exist_ok=True)
    for part, label, want_fd in ((esp, "ESP", use_fd), (pe, "pe", False)):
        if not part:
            continue
        fat = WORK / f"{label.lower()}.fat"
        extract_slice(img, part["first"] * SECTOR, (part["last"] - part["first"] + 1) * SECTOR, fat)
        try:
            up = mrun(["mdir", "-i", fat, "-/"]).stdout.upper()
            for needle in ("BOOTMGFW", "BCD", "BOOTWIM", "BOOTAA64", "WINLOAD"):
                check(f"{label}-mdir-{needle}", needle in "".join(c for c in up if c.isalnum()) or needle in up)
            check(f"{label}-mdir-fd-iff", (("SILICIUM_UEFI" in up) or ("SILICI~1" in up)) == want_fd)
            for rel in ("EFI/Microsoft/Boot/bootmgfw.efi", "EFI/Microsoft/Boot/BCD", "sources/boot.wim", "EFI/BOOT/BOOTAA64.EFI"):
                dst = xt / f"{label}-{Path(rel).name}"
                mrun(["mcopy", "-i", fat, f"::/{rel}", dst])
                check(f"{label}-hash-{Path(rel).name}", sha256(dst) == MANIFEST[rel],
                      f"got={sha256(dst)[:16]}... want={MANIFEST[rel][:16]}...")
            if want_fd:
                dst = xt / "ESP-SILICIUM_UEFI.fd"
                mrun(["mcopy", "-i", fat, "::/EFI/BOOT/SILICIUM_UEFI.fd", dst])
                check("ESP-fd-hash", sha256(dst) == sha256(fd))
        except Exception as e:
            check(f"{label}-extract", False, str(e))

    # production builder clean gate: no ISO env -> rc 1 naming WIN11ARM_ISO
    env = {k: v for k, v in os.environ.items() if k not in ("WIN11ARM_ISO", "FD_PATH")}
    prod_out = WORK / "prodgate.img"
    rc, out = run_cmd([sys.executable, prod, "--work-dir", WORK / "prodgate", "--out", prod_out], env=env, timeout=60)
    check("prod-gate-noiso-exit1", rc == 1, f"exit={rc}")
    check("prod-gate-names-env", "WIN11ARM_ISO" in out)
    check("prod-gate-no-image", not prod_out.exists(), str(prod_out))

    run_seed()
    print(f"\n{'ALL PASS' if not FAILURES else 'FAILURES: ' + ', '.join(FAILURES)}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as e:
        print(f"FAIL  harness exception: {e}")
        print(f"\nFAILURES: {', '.join(FAILURES + [str(e)])}")
        sys.exit(1)
