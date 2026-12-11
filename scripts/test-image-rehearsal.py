#!/usr/bin/env python3
"""Harness for the rehearsal GPT/ESP image. Stdlib + mtools (required).

Checks: protective MBR, GPT header CRC (primary+backup), entries CRC,
partition offsets/types/sizes vs spec (ESP 512 MiB @LBA34, Windows
placeholder 256 MiB after it), Windows placeholder marker, and ESP
contents via mtools (mdir listing + mcopy-out of FD/manifest/README,
sha256 vs inputs). `--seed` copies the image to tmp/phase-image/,
flips one byte inside the FD bytes in the ESP region, and re-extracts:
the FD hash must then mismatch (SEED-DETECTED printed; run exits 1 by
repo convention -- an undetected seed also exits 1, without the marker).

Exit: 0 PASS, 1 FAIL (incl. tool-missing; never skip-pass).
"""
import argparse, hashlib, shutil, struct, subprocess, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECTOR = 512
ESP_TYPE = uuid.UUID("C12A7328-F81F-11D2-BA4B-00A0C93EC93B")
WIN_TYPE = uuid.UUID("EBD0A0A2-B9E5-4433-87C0-68B6B6B644A7")
FAILS = []
SEED_DETECTED = False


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


def sha256_bytes(b):
    return hashlib.sha256(b).hexdigest()


def parse_header(data, lba, label):
    off = lba * SECTOR
    hdr = data[off:off + 512]
    sig, _rev, hsz, hcrc = struct.unpack_from("<8sIII", hdr, 0)
    calc = zlib.crc32(hdr[:16] + b"\0\0\0\0" + hdr[20:20 + hsz - 20]) & 0xFFFFFFFF \
        if 92 <= hsz <= 512 else None
    check(f"{label}-sig", sig == b"EFI PART", repr(sig))
    check(f"{label}-crc", hcrc == calc, f"stored={hcrc:#x} calc={calc:#x}" if calc is not None else f"bad hsz={hsz}")
    my_lba, alt_lba = struct.unpack_from("<QQ", hdr, 24)
    first_usable, last_usable = struct.unpack_from("<QQ", hdr, 40)
    ent_lba, n_ent, ent_sz, ent_crc = struct.unpack_from("<QIII", hdr, 72)
    ents = data[ent_lba * SECTOR: ent_lba * SECTOR + n_ent * ent_sz]
    calc_e = zlib.crc32(ents) & 0xFFFFFFFF
    check(f"{label}-entries-crc", ent_crc == calc_e, f"stored={ent_crc:#x} calc={calc_e:#x}")
    check(f"{label}-entries-shape", n_ent == 32 and ent_sz == 128, f"n={n_ent} sz={ent_sz}")
    return {"my": my_lba, "alt": alt_lba, "first_usable": first_usable,
            "last_usable": last_usable, "ent_lba": ent_lba, "ents": ents}


def parse_entries(ents):
    out = []
    for i in range(len(ents) // 128):
        e = ents[i * 128:(i + 1) * 128]
        typ = uuid.UUID(bytes_le=e[0:16])
        if typ == uuid.UUID(int=0):
            continue
        uniq = uuid.UUID(bytes_le=e[16:32])
        first, last, attrs = struct.unpack_from("<QQQ", e, 32)
        name = e[56:128].decode("utf-16-le", "replace").rstrip("\0")
        out.append({"i": i, "type": typ, "uniq": uniq, "first": first,
                    "last": last, "attrs": attrs, "name": name})
    return out


def mrun(cmd, capture=False):
    r = subprocess.run([str(c) for c in cmd], capture_output=capture, text=True,
                       env={**__import__("os").environ, "MTOOLS_SKIP_CHECK": "1"})
    if r.returncode != 0:
        raise RuntimeError(f"{cmd[0]} exit {r.returncode}: {(r.stderr or r.stdout or '')[:400]}")
    return r


def esp_checks(img_path, esp_off, esp_size, fd, manifest, extract_dir, seeded=False):
    """Extract ESP slice to tmp, mdir it, mcopy files out, hash-compare."""
    global SEED_DETECTED
    work = extract_dir.parent
    esp_file = work / ("esp-seed.fat" if seeded else "esp.fat")
    extract_dir.mkdir(parents=True, exist_ok=True)
    with open(img_path, "rb") as f:
        f.seek(esp_off)
        data = f.read(esp_size)
    check("esp-slice-read", len(data) == esp_size, f"{len(data)} B from {img_path}")
    esp_file.write_bytes(data)

    r = mrun(["mdir", "-i", esp_file, "-/"], capture=True)
    listing = r.stdout
    print("MDIR (recursive)\n" + listing)
    up = listing.upper()
    for needle, alts in (("SILICIUM_UEFI.FD", ("SILICIUM_UEFI.FD", "SILICI~1 FD")),
                         ("DRIVER-MANIFEST.JSON", ("DRIVER-MANIFEST.JSON", "DRIVER~1 JSO")),
                         ("README.TXT", ("README.TXT", "README   TXT"))):
        check(f"mdir-has-{needle}", any(a in up for a in alts))
    check("mdir-no-bootmgfw", "BOOTMGFW" not in up, "rehearsal must not contain bootmgfw.efi")

    got = {}
    for src, name in ((r"::/EFI/BOOT/SILICIUM_UEFI.fd", "SILICIUM_UEFI.fd"),
                      (r"::/A71DRV/driver-manifest.json", "driver-manifest.json"),
                      (r"::/A71DRV/README.txt", "README.txt")):
        dest = extract_dir / name
        mrun(["mcopy", "-i", esp_file, src, dest])
        got[name] = dest

    fd_ok = sha256(got["SILICIUM_UEFI.fd"]) == sha256(fd)
    man_ok = sha256(got["driver-manifest.json"]) == sha256(manifest)
    if seeded:
        if not (fd_ok and man_ok):
            SEED_DETECTED = True
            print("SEED-DETECTED extract hashes mismatch seeded copy as expected "
                  f"(FD match={fd_ok} manifest match={man_ok})")
        check("seed-fd-hash-mismatch", not fd_ok, "flipped ESP byte must corrupt extracted FD hash")
        check("seed-manifest-untouched", man_ok, "seed flips FD bytes only; manifest still matches")
    else:
        check("esp-fd-sha256", fd_ok, f"extracted={sha256(got['SILICIUM_UEFI.fd'])} input={sha256(fd)}")
        check("esp-manifest-sha256", man_ok,
              f"extracted={sha256(got['driver-manifest.json'])} input={sha256(manifest)}")
        txt = got["README.txt"].read_text(errors="replace")
        for needle in ("NOT BOOTABLE", "WIN11ARM_ISO", "bootmgfw.efi", "make image"):
            check(f"readme-has-{needle}", needle in txt)
        readme_fd = next((ln.split()[-1] for ln in txt.splitlines()
                          if ln.startswith("  SILICIUM_UEFI-windows3.fd")), "")
        check("readme-fd-snapshot-hash", readme_fd == sha256(fd),
              f"embedded={readme_fd[:16]}... input={sha256(fd)[:16]}...")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--image", default="out/a71-esp-rehearsal.img")
    ap.add_argument("--fd", default="out/SILICIUM_UEFI-windows3.fd")
    ap.add_argument("--manifest", default="out/driver-manifest.json")
    ap.add_argument("--esp-mib", type=int, default=512)
    ap.add_argument("--win-mib", type=int, default=256)
    ap.add_argument("--work-dir", default="tmp/phase-image")
    ap.add_argument("--seed", action="store_true",
                    help="copy image to tmp scratch, flip one byte in ESP FD region, expect detection")
    a = ap.parse_args()

    def rp(p):
        p = Path(p)
        return p if p.is_absolute() else ROOT / p

    img, fd, manifest, work = rp(a.image), rp(a.fd), rp(a.manifest), rp(a.work_dir)
    print(f"INFO  image={img} seed={a.seed}")

    missing = [t for t in ("mcopy", "mdir") if not shutil.which(t)]
    if missing:
        check(f"tool-present-{','.join(missing)}", False,
              f"missing mtools ({', '.join(missing)}); harness FAILs, never skip-passes")
        print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
        return 1
    v = subprocess.run(["mcopy", "--version"], capture_output=True, text=True)
    print("TOOL  mcopy: " + ((v.stdout + v.stderr).strip().splitlines() or [""])[0])

    for p, label in ((img, "image"), (fd, "FD"), (manifest, "manifest")):
        if not check(f"{label}-exists", p.exists(), str(p)):
            print(f"\nFAILURES: {', '.join(FAILS)}")
            return 1

    esp_sectors, win_sectors = a.esp_mib * 2048, a.win_mib * 2048
    exp_total = 34 + esp_sectors + win_sectors + 33
    exp_esp = (34, 34 + esp_sectors - 1)
    exp_win = (exp_esp[1] + 1, exp_esp[1] + win_sectors)
    esp_off, esp_size = exp_esp[0] * SECTOR, esp_sectors * SECTOR

    target = img
    seeded_note = ""
    if a.seed:
        work.mkdir(parents=True, exist_ok=True)
        target = work / "seed-image.img"
        shutil.copy2(img, target)
        print(f"SEED  copy -> {target}")
        fd_bytes = fd.read_bytes()
        chunk = fd_bytes[1024 * 1024:1024 * 1024 + 4096]
        data = target.read_bytes()
        pos = data.find(chunk)
        if not check("seed-fd-chunk-found-in-esp", pos >= esp_off and pos < esp_off + esp_size,
                     f"chunk at byte {pos}, ESP [{esp_off},{esp_off + esp_size})"):
            print(f"\nFAILURES: {', '.join(FAILS)}")
            return 1
        flip_at = pos + 100
        with open(target, "r+b") as f:
            f.seek(flip_at)
            orig = f.read(1)
            f.seek(flip_at)
            f.write(bytes([orig[0] ^ 0xFF]))
        seeded_note = f" flipped byte at image offset {flip_at} ({orig.hex()}->{orig[0] ^ 0xFF:#04x})"
        print("SEED " + seeded_note)

    data = target.read_bytes()
    check("image-size", len(data) == exp_total * SECTOR,
          f"{len(data)} B expected {exp_total * SECTOR} ({exp_total} sectors)")
    check("protective-mbr", data[510:512] == b"\x55\xaa" and data[450] == 0xEE,
          f"sig={data[510:512].hex()} typebyte={data[450]:#x}")
    print(f"INFO  sha256(target)={sha256_bytes(data)}")

    prim = parse_header(data, 1, "gpt-primary")
    check("gpt-primary-lba", prim["my"] == 1 and prim["alt"] == exp_total - 1,
          f"my={prim['my']} alt={prim['alt']}")
    check("gpt-usable-range", prim["first_usable"] == 34 and prim["last_usable"] == exp_total - 34,
          f"[{prim['first_usable']},{prim['last_usable']}]")
    back = parse_header(data, exp_total - 1, "gpt-backup")
    check("gpt-backup-entries-match", back["ents"] == prim["ents"], "backup entries == primary entries")

    parts = parse_entries(prim["ents"])
    check("partition-count", len(parts) == 2, f"{len(parts)} entries: {[(p['name'], p['first'], p['last']) for p in parts]}")
    by_name = {p["name"]: p for p in parts}
    esp = by_name.get("ESP")
    win = by_name.get("Windows")
    check("esp-partition", bool(esp), "entry named ESP present")
    check("windows-partition", bool(win), "entry named Windows present")
    if esp:
        check("esp-type-guid", esp["type"] == ESP_TYPE, str(esp["type"]))
        check("esp-lba-range", (esp["first"], esp["last"]) == exp_esp, f"[{esp['first']},{esp['last']}] expected {exp_esp}")
        check("esp-size", (esp["last"] - esp["first"] + 1) * SECTOR == esp_size,
              f"{(esp['last'] - esp['first'] + 1) * SECTOR} B")
    if win:
        check("windows-type-guid", win["type"] == WIN_TYPE, str(win["type"]))
        check("windows-lba-range", (win["first"], win["last"]) == exp_win,
              f"[{win['first']},{win['last']}] expected {exp_win}")
        check("windows-size", (win["last"] - win["first"] + 1) * SECTOR == win_sectors * SECTOR,
              f"{(win['last'] - win['first'] + 1) * SECTOR} B (placeholder)")
        marker = data[win["first"] * SECTOR: win["first"] * SECTOR + 4096]
        check("windows-placeholder-marker", b"REHEARSAL PLACEHOLDER" in marker and b"NOT BOOTABLE" in marker)
        check("windows-not-ntfs", marker[:8] not in (b"NTFS    ",), f"first8={marker[:8]!r}")

    extract_dir = work / ("test-seed-extract" if a.seed else "test-extract")
    try:
        esp_checks(target, esp_off, esp_size, fd, manifest, extract_dir, seeded=a.seed)
    except Exception as e:
        check("esp-extract", False, str(e))

    if a.seed:
        # Repo convention: seed run FAILs. Marker distinguishes detected vs not.
        print(f"SEED-RESULT {'DETECTED' if SEED_DETECTED else 'UNDETECTED'}{seeded_note}")
        if SEED_DETECTED:
            print("\nSEED EXPECTED-FAIL (detection works; pristine run must PASS)")
            return 1
        FAILS.append("seed-undetected")
        print(f"\nFAILURES: {', '.join(FAILS)}")
        return 1
    print(f"\n{'ALL PASS' if not FAILS else 'FAILURES: ' + ', '.join(FAILS)}")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
