#!/usr/bin/env python3
"""DWC3-host DXE vendor harness (lane DWC3VENDOR, host-only, stdlib).

Asserts on live vendor tree vendor/dwc3-host/ (mirrors $UEFI-relative
Binaries/a71/QcomPkg/Drivers/... paths FD11 script checks):
  - exact 5-file set, per-file size + sha256 vs embedded EXPECT
  - .efi: PE32+ (magic 0x20B), e_machine 0xAA64, subsystem 11,
    FILE_GUID bytes_le present, module-name string (UTF-16LE or ASCII)
  - .inf: FILE_GUID / BASE_NAME / MODULE_TYPE match expected pair GUIDs
    (XhciPciEmulationDxe BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1,
     XhciDxe B7F50E91-A759-412C-ADE4-DCD03E7F7C28), Binaries refs resolve
  - .depex: 13 PUSH-GUID opcodes parse cleanly, ends END opcode
Fallback: if a vendor file is missing (vendor cleaned), its embedded
size/sha256 is instead checked against acpi/DWC3VENDOR-AUDIT.md table
strings (DEGRADED mode, reported explicitly).
--seed: copy vendor tree to tmp seed dir, flip 1 byte of the emulation
.efi FILE_GUID bytes in the copy; sha+GUID asserts must FAIL (exit 1).
Seed dir is removed by the harness. Normal mode creates no scratch.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import re
import shutil
import struct
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VENDOR = ROOT / "vendor/dwc3-host"
AUDIT = ROOT / "acpi/DWC3VENDOR-AUDIT.md"
SEED_DIR = ROOT / "tmp/phase-dwc3vendor-seed"

EMU_GUID = "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1"
XHCI_GUID = "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"
XHCI_DIR = "Binaries/a71/QcomPkg/Drivers/XhciDxe"
EMU_DIR = "Binaries/a71/QcomPkg/Drivers/XhciPciEmulationDxe"

# relpath -> (size, sha256, kind)
EXPECT = {
    f"{XHCI_DIR}/XhciDxe.inf": (503, "bc720084a34742bb500f800a4ce2e1adeadaad8e73fdddcca0729062e75f5a81", "xhci-inf"),
    f"{XHCI_DIR}/XhciDxe.efi": (98304, "63cc92a03b6274ea7f0afa21b5eb7c16d7d252fa4cf15fff8c59b613c95b2b95", "xhci-efi"),
    f"{EMU_DIR}/XhciPciEmulationDxe.inf": (620, "5e3adf2c31ebb45cce696eaa3cc53e73d778b17ce6a8ff8173e5c51fc271593a", "emu-inf"),
    f"{EMU_DIR}/XhciPciEmulationDxe.efi": (40960, "2b6b7290b9ddadd6c8c7e62a4e238ec445e37d992d31ca3a6f8743aaf8918ba6", "emu-efi"),
    f"{EMU_DIR}/XhciPciEmulationDxe.depex": (234, "6e3f02198c4fa8c831cff254f5913e1cb682ffa122066be8813f9937cd9b64d2", "depex"),
}
INF_EXPECT = {  # kind -> (FILE_GUID, BASE_NAME, [Binaries tokens])
    "xhci-inf": (XHCI_GUID, "XhciDxe", ["PE32|XhciDxe.efi"]),
    "emu-inf": (EMU_GUID, "XhciPciEmulation",
                ["PE32|XhciPciEmulationDxe.efi", "DXE_DEPEX|XhciPciEmulationDxe.depex"]),
}
EFI_EXPECT = {"xhci-efi": (XHCI_GUID, b"XhciDxe"), "emu-efi": (EMU_GUID, b"XhciPciEmulation")}

fails = []
blocked = False
fallback_used = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def pe_info(data):
    if len(data) < 0x40 or data[:2] != b"MZ":
        return None
    pe = struct.unpack_from("<I", data, 0x3C)[0]
    if data[pe:pe + 4] != b"PE\x00\x00":
        return None
    mach = struct.unpack_from("<H", data, pe + 4)[0]
    magic = struct.unpack_from("<H", data, pe + 24)[0]
    subsys = struct.unpack_from("<H", data, pe + 24 + 68)[0] if magic == 0x20B else -1
    return mach, magic, subsys


def inf_field(text, key):
    m = re.search(rf"^\s*{key}\s*=\s*(\S+)\s*$", text, re.M)
    return m.group(1) if m else ""


def depex_guids(data):
    """EDK2 depex: 0x02 PUSH+16B GUID, 0x03 AND, 0x08 END. Return (guids, ok)."""
    out, i = [], 0
    while i < len(data):
        op = data[i]
        i += 1
        if op == 0x02:
            if i + 16 > len(data):
                return out, False
            out.append(str(uuid.UUID(bytes_le=data[i:i + 16])).upper())
            i += 16
        elif op == 0x03:
            pass
        elif op == 0x08:
            return out, i == len(data)
        else:
            return out, False
    return out, False


def verify_tree(base, audit_text):
    global fallback_used
    actual = sorted(str(p.relative_to(base)) for p in base.rglob("*") if p.is_file()) if base.is_dir() else []
    check("vendor file set == expected 5 files", actual == sorted(EXPECT),
          f"actual={actual}")
    for rel, (size, sha, kind) in EXPECT.items():
        p = base / rel
        if not p.is_file():
            # embedded-sha fallback: expected sha/size must appear in audit
            fallback_used = True
            ok = sha in audit_text and str(size) in audit_text
            check(f"{rel} vendor-cleaned FALLBACK embedded sha in audit table", ok,
                  f"size={size} sha256={sha[:16]}...")
            continue
        data = p.read_bytes()
        got = hashlib.sha256(data).hexdigest()
        check(f"{rel} size+sha256", len(data) == size and got == sha,
              f"size={len(data)} sha256={got[:16]}...")
        if kind in EFI_EXPECT:
            guid, modname = EFI_EXPECT[kind]
            info = pe_info(data)
            check(f"{rel} PE32+ AArch64 EFI-driver (mach=AA64 magic=20B subsys=11)",
                  info == (0xAA64, 0x20B, 11), f"pe={info}")
            off = data.find(uuid.UUID(guid).bytes_le)
            check(f"{rel} FILE_GUID bytes_le present in .efi", off >= 0,
                  f"guid={guid} offset={off}")
            named = data.find(modname) >= 0 or data.find(modname.decode().encode("utf-16le")) >= 0
            check(f"{rel} module-name string present (ASCII or UTF16LE)", named,
                  f"name={modname.decode()}")
        elif kind in INF_EXPECT:
            guid, base_name, tokens = INF_EXPECT[kind]
            text = data.decode("utf-8", "ignore")
            check(f"{rel} INF FILE_GUID", inf_field(text, "FILE_GUID").upper() == guid,
                  f"inf={inf_field(text, 'FILE_GUID')}")
            check(f"{rel} INF BASE_NAME", inf_field(text, "BASE_NAME") == base_name,
                  f"inf={inf_field(text, 'BASE_NAME')}")
            check(f"{rel} INF MODULE_TYPE=DXE_DRIVER",
                  inf_field(text, "MODULE_TYPE") == "DXE_DRIVER")
            check(f"{rel} INF Binaries refs", all(t in text for t in tokens), f"tokens={tokens}")
        elif kind == "depex":
            guids, ok = depex_guids(data)
            check(f"{rel} depex parses clean (13 PUSH GUIDs, ANDs, END)",
                  ok and len(guids) == 13, f"guids={len(guids)} parse_ok={ok}")
            check(f"{rel} depex GUIDs unique", len(set(guids)) == len(guids))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true",
                    help="flip GUID byte in tmp copy of emulation .efi (must FAIL)")
    args = ap.parse_args()

    audit_text = AUDIT.read_text(errors="ignore") if AUDIT.is_file() else ""
    if not audit_text:
        block(f"audit missing for embedded-sha fallback: {AUDIT}")

    base = VENDOR
    if args.seed:
        if not (VENDOR / f"{EMU_DIR}/XhciPciEmulationDxe.efi").is_file():
            block(f"seed needs live vendor .efi at {VENDOR}")
        else:
            if SEED_DIR.exists():
                shutil.rmtree(SEED_DIR)
            staged = SEED_DIR / "vendor"
            shutil.copytree(VENDOR, staged)
            target = staged / f"{EMU_DIR}/XhciPciEmulationDxe.efi"
            data = bytearray(target.read_bytes())
            off = data.find(uuid.UUID(EMU_GUID).bytes_le)
            if off < 0:
                off = 0
            data[off] ^= 0xFF
            target.write_bytes(data)
            print(f"SEED applied: flipped byte at emulation .efi GUID offset={off} "
                  f"in tmp copy {target} (sha+GUID asserts must FAIL)")
            base = staged
    try:
        if base.is_dir():
            verify_tree(base, audit_text)
        else:
            block(f"vendor tree missing: {base}")
    finally:
        if args.seed and SEED_DIR.exists():
            shutil.rmtree(SEED_DIR, ignore_errors=True)
            print(f"SEED cleanup: removed {SEED_DIR}")

    if fallback_used:
        print("MODE: DEGRADED fallback (vendor cleaned; embedded sha checked vs audit)")
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
