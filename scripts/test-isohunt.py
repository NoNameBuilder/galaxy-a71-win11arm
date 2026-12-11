#!/usr/bin/env python3
"""ISOHUNT NEGATIVE harness. Stdlib only.

default  NEGATIVE: audit tokens + download spec; 5 big files re-stat
         (none name-plausible); arch/tools PVD re-read; validate.py
         sole FAIL iso-present; config/a71.env has no WIN11ARM_ISO.
argv[1]  audit path to check instead of ISOHUNT-AUDIT.md (seed copies).
Exit 0=PASS 1=FAIL.
"""
import subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "ISOHUNT-AUDIT.md"
BIG = [
    ("/home/signalss/Downloads/SAMFW.COM_SM-S931B_EUX_S931BXXUCDZIF_fac.zip", 28837725506),
    ("/home/signalss/Downloads/archlinux-x86_64.iso", 1317568512),
    ("/home/signalss/Archive/Archives/android-ndk-r27-linux.zip", 663957918),
    ("/home/signalss/Downloads/winpe_desktop_NODRIVERS.zip", 611718614),
    ("/home/signalss/work/src17/SM-S931B_17_Opensource.zip", 590087457),
]
TOKENS = ["win11", "windows", "arm64", "2441", "26100"]
fails = []


def check(cond, msg):
    print(("ok  " if cond else "FAIL") + " " + msg)
    if not cond:
        fails.append(msg)
    return cond


def parse_pvd(sector):
    if len(sector) < 2048 or sector[1:6] != b"CD001":
        raise ValueError(f"bad PVD id {sector[1:6]!r}")
    return sector[40:72].decode("ascii", "replace").strip()


def volid_of(path):
    with open(path, "rb") as f:
        f.seek(32768)
        return parse_pvd(f.read(2048))


def seed_check():
    blob = bytearray(2048)
    blob[0] = 1
    blob[1:6] = b"CD001"
    blob[40:72] = b"ARCH_202611".ljust(32, b" ")
    assert parse_pvd(bytes(blob)) == "ARCH_202611"
    blob[1] = 0x58
    try:
        parse_pvd(bytes(blob))
    except ValueError:
        print("ok   seed: flipped PVD id rejected")
        return
    check(False, "seed: flipped PVD id rejected")


def main():
    audit_path = Path(sys.argv[1]) if len(sys.argv) > 1 else AUDIT
    if not audit_path.is_absolute():
        audit_path = ROOT / audit_path
    try:
        seed_check()
        check(audit_path.exists(), f"audit present {audit_path}")
        t = audit_path.read_text() if audit_path.exists() else ""
        for needle in (
            "NEGATIVE — no plausible Windows 11 ARM64 ISO on host",
            "405", "11729", "25098", "49", "97",
            "plausible-by-name", "sha256 not taken",
            "28837725506", "1317568512", "663957918", "611718614", "590087457",
            "SAMFW.COM_SM-S931B", "archlinux-x86_64.iso",
            "android-ndk-r27-linux.zip", "winpe_desktop_NODRIVERS.zip",
            "SM-S931B_17_Opensource.zip", "ARCH_202611",
            "NikGapps-crdroid-official-arm64-16-20260223-signed.zip",
            "471229202", "Misc/tools.iso", "389120", "CDROM",
            "FAIL  iso-present", "WIN11ARM_ISO unset",
            # user download spec
            "Win11_ARM64.iso",
            "EFI/Microsoft/Boot/bootmgfw.efi", "sources/install.wim",
            "multi-GiB", "exact ISO size UNKNOWN",
            "export WIN11ARM_ISO=/home/signalss/Downloads/Win11_ARM64.iso",
            "config/a71.env", "python3 scripts/validate.py",
            "/home/signalss/Downloads/Win11_ARM64.iso",
        ):
            check(needle in t, f"audit records {needle[:70]}")

        # live: no big file is name-plausible (task filter tokens)
        for path, size in BIG:
            p = Path(path)
            check(p.exists() and p.stat().st_size == size,
                  f"big file size {size} {p.name}")
            check(not any(tok in p.name.lower() for tok in TOKENS),
                  f"not plausible by name {p.name}")

        arch = Path("/home/signalss/Downloads/archlinux-x86_64.iso")
        if arch.exists():
            check(volid_of(arch) == "ARCH_202611", "arch PVD volid ARCH_202611")
        tools = Path("/home/signalss/Downloads/Misc/tools.iso")
        if tools.exists():
            check(volid_of(tools) == "CDROM", "tools.iso PVD volid CDROM")

        cfg = (ROOT / "config" / "a71.env").read_text() if (ROOT / "config" / "a71.env").exists() else ""
        check("WIN11ARM_ISO" not in cfg, "config/a71.env has no WIN11ARM_ISO line")

        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate.py")],
                           capture_output=True, text=True, cwd=ROOT)
        check(r.returncode == 1 and "FAIL  iso-present" in r.stdout
              and "FAILURES: iso-present" in r.stdout,
              "validate.py sole FAIL iso-present (rc 1)")
    except Exception as e:
        print(f"FAIL exception: {e}")
        fails.append(str(e))
    print("PASS" if not fails else "FAIL")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main())
