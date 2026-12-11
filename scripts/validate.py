#!/usr/bin/env python3
"""Host validation: config presence, GPT CRCs, partition sizes, hashes.

Exit 1 on any failure. No device access, no network.
"""
import hashlib, struct, sys, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FAIL = []

def check(name, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")
    if not ok:
        FAIL.append(name)

def load_env():
    vals = {}
    env = ROOT / "config" / "a71.env"
    if env.exists():
        for line in env.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                vals[k.strip()] = v.strip()
    return vals

def main():
    vals = load_env()
    cfg = ROOT / "config" / "a71.env"
    check("config-exists", cfg.exists(), str(cfg) if cfg.exists() else "copy config/a71.env.example to config/a71.env")
    if not cfg.exists():
        vals = {}
        ex = ROOT / "config" / "a71.env.example"
        for line in ex.read_text().splitlines():
            if "=" in line and not line.strip().startswith("#"):
                k, v = line.split("=", 1)
                vals[k.strip()] = v.strip()
        print("INFO  using example defaults for size checks")

    try:
        size = int(vals.get("IMAGE_SIZE_MIB", "32768"))
        esp = int(vals.get("ESP_SIZE_MIB", "512"))
        check("partition-sizes", esp >= 256 and size > esp + 1024,
              f"ESP={esp} MiB IMAGE={size} MiB")
    except ValueError:
        check("partition-sizes", False, "non-integer size in config")

    iso = vals.get("WIN11ARM_ISO", "")
    check("iso-present", bool(iso) and Path(iso).exists(),
          iso or "WIN11ARM_ISO unset (expected until user supplies ISO)")

    drivers = vals.get("DRIVERS_DIR", "vendor/drivers")
    dp = ROOT / drivers if not Path(drivers).is_absolute() else Path(drivers)
    n_infs = len(list(dp.rglob("*.inf"))) if dp.exists() else 0
    check("drivers-present", dp.exists() and n_infs > 0,
          f"{dp}: {n_infs} INFs" if dp.exists() else f"{dp} missing")

    img = vals.get("IMAGE_PATH", "out/a71-win11arm.img")
    ip = ROOT / img if not Path(img).is_absolute() else Path(img)
    if ip.exists():
        data = ip.read_bytes()
        check("image-size", ip.stat().st_size == int(vals.get("IMAGE_SIZE_MIB", "32768")) * 1024 * 1024,
              f"{ip.stat().st_size} bytes")
        hdr = data[512:512 + 92]
        sig, _, hsz, hcrc = struct.unpack_from("<8sIII", hdr, 0)
        calc = zlib.crc32(hdr[:16] + b"\0\0\0\0" + hdr[20:]) & 0xFFFFFFFF
        check("gpt-header-sig", sig == b"EFI PART", repr(sig))
        check("gpt-header-crc", hcrc == calc, f"stored={hcrc:#x} calc={calc:#x}")
        ent_lba, n_ent, ent_sz, ent_crc = struct.unpack_from("<QIII", hdr, 72)
        ents = data[ent_lba * 512: ent_lba * 512 + n_ent * ent_sz]
        calc_e = zlib.crc32(ents) & 0xFFFFFFFF
        check("gpt-entries-crc", ent_crc == calc_e, f"stored={ent_crc:#x} calc={calc_e:#x}")
        check("gpt-entries", n_ent == 32 and ent_sz == 128, f"n={n_ent} sz={ent_sz}")
        print(f"INFO  sha256(image) = {hashlib.sha256(data).hexdigest()}")
    else:
        print(f"INFO  image absent ({ip}); run `make image` with ISO+drivers")

    for name in ("README.md", "INVENTORY.md", "RESEARCH.md"):
        p = ROOT / name
        check(f"doc-{name}", p.exists() and p.stat().st_size > 500,
              f"{p.stat().st_size} bytes" if p.exists() else "missing")

    print(f"\n{'ALL PASS' if not FAIL else 'FAILURES: ' + ', '.join(FAIL)}")
    return 1 if FAIL else 0

if __name__ == "__main__":
    sys.exit(main())
