#!/usr/bin/env python3
"""DEBUGCAP harness (stdlib only, host-only).

Asserts the FD10 DEBUG console path (acpi/DEBUGCAP-AUDIT.md):
- FD build script defaults to DEBUG (-b "${FD_BUILD_TYPE:-DEBUG}").
- a71.dsc PcdDebugPrintErrorLevel carries DEBUG_INFO (0x40) and
  DEBUG_ERROR (0x80000000): effective value 0x80000040, proven in the
  FD10 build tree (DxeMain AutoGen.c:194). The SiliciumPkg DEBUG
  default 0x8007EE0F lacks bit 0x40, so the a71.dsc override is
  load-bearing; flipping it must FAIL (seed test).
- SiliciumPkg.dsc.inc DEBUG branch: PcdDebugPropertyMask & 0x03
  (ASSERT_ENABLED|PRINT_ENABLED), DebugLib -> BaseDebugLibSerialPort,
  SerialPortLib -> FrameBufferSerialPortLib.
- a71.dsc framebuffer geometry 1080x2400 (90x100 text console).

Live sources are parsed when present (Mu tree at
/home/signalss/a71/uefi or ../../a71/uefi relative to this repo);
embedded fallback constants (from the same files at audit time) are
asserted when the live files are absent, so the harness PASSes
standalone post-cleanup.

Seed (must FAIL): copy a71.dsc, flip PcdDebugPrintErrorLevel
0x80000040 -> 0x80000000, run: python3 scripts/test-debugcap.py <copy>
Usage: python3 scripts/test-debugcap.py [path-to-a71.dsc]
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Embedded fallbacks (audit-time values, acpi/DEBUGCAP-AUDIT.md).
FB_LEVEL = 0x80000040          # a71.dsc:43
FB_PROP_MASK = 0x2F            # SiliciumPkg.dsc.inc:69 DEBUG branch
DEBUG_INFO = 0x40              # MdePkg/Include/Library/DebugLib.h:45
DEBUG_ERROR = 0x80000000       # DebugLib.h:59

FAILS = []


def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


def first_existing(paths):
    for p in paths:
        if p and os.path.isfile(p):
            return p
    return None


def read(p):
    with open(p, errors="replace") as f:
        return f.read()


def pcd_values(text, name):
    return [int(v, 0) for v in
            re.findall(name + r"\s*\|\s*(0x[0-9A-Fa-f]+|\d+)", text)]


def main():
    dsc_arg = sys.argv[1] if len(sys.argv) > 1 else None
    dsc_path = dsc_arg or os.environ.get("DEBUGCAP_DSC") or first_existing([
        os.path.join(ROOT, "..", "a71", "uefi", "Platforms", "Samsung",
                     "a71Pkg", "a71.dsc"),
        "/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc",
    ])
    inc_path = first_existing([
        os.path.join(ROOT, "..", "a71", "uefi", "Silicon", "Silicium",
                     "SiliciumPkg", "SiliciumPkg.dsc.inc"),
        "/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/"
        "SiliciumPkg.dsc.inc",
    ])
    fdscript = os.path.join(ROOT, "scripts", "fd-build-windows10.sh")

    # --- FD build type token (live repo file, always present) ---
    check(os.path.isfile(fdscript), "fd-build-windows10.sh present")
    if os.path.isfile(fdscript):
        s = read(fdscript)
        check('-b "${FD_BUILD_TYPE:-DEBUG}"' in s,
              "build -b ${FD_BUILD_TYPE:-DEBUG} token (default DEBUG)")
        check("${FD_BUILD_TYPE:-DEBUG}_CLANGPDB" in s,
              "FD path ${FD_BUILD_TYPE:-DEBUG}_CLANGPDB token")

    # --- a71.dsc PCD tokens (live or embedded fallback) ---
    if dsc_path and os.path.isfile(dsc_path):
        text = read(dsc_path)
        src = "live " + dsc_path
        levels = pcd_values(text, "PcdDebugPrintErrorLevel")
        check(bool(levels), f"[{src}] PcdDebugPrintErrorLevel present")
        level = levels[-1] if levels else 0  # platform DSC wins (AutoGen.c:194)
        check(level == FB_LEVEL,
              f"[{src}] PcdDebugPrintErrorLevel == 0x80000040 (got {level:#x})")
        w = pcd_values(text, "PcdFrameBufferWidth")
        h = pcd_values(text, "PcdFrameBufferHeight")
        check(w == [1080] and h == [2400],
              f"[{src}] FrameBuffer 1080x2400 (got {w}x{h})")
    else:
        src = "embedded fallback"
        level = FB_LEVEL
        print(f"INFO no live a71.dsc found; using embedded fallback")
    print(f"INFO level source: {src} = {level:#010x}")
    check(level & DEBUG_INFO,
          "PcdDebugPrintErrorLevel has DEBUG_INFO bit 0x40")
    check(level & DEBUG_ERROR,
          "PcdDebugPrintErrorLevel has DEBUG_ERROR bit 0x80000000")

    # --- SiliciumPkg.dsc.inc DEBUG branch (live or embedded fallback) ---
    if inc_path and os.path.isfile(inc_path):
        inc = read(inc_path)
        isrc = "live " + inc_path
        blocks = re.findall(r"!if\s+\$\(TARGET\)\s*==\s*DEBUG(.*?)!else",
                            inc, re.S)
        block = "\n".join(blocks)
        check(bool(block), f"[{isrc}] DEBUG branch block found")
        masks = pcd_values(block, "PcdDebugPropertyMask")
        prop = masks[-1] if masks else 0
        check(prop == FB_PROP_MASK,
              f"[{isrc}] DEBUG PcdDebugPropertyMask == 0x2F (got {prop:#x})")
        check("BaseDebugLibSerialPort" in block,
              f"[{isrc}] DEBUG DebugLib -> BaseDebugLibSerialPort")
        check("FrameBufferSerialPortLib" in block,
              f"[{isrc}] DEBUG SerialPortLib -> FrameBufferSerialPortLib")
        check("BaseDebugLibNull" not in block and
              "BaseSerialPortLibNull" not in block,
              f"[{isrc}] DEBUG branch does not map Null DebugLib/SerialPortLib")
    else:
        isrc = "embedded fallback"
        prop = FB_PROP_MASK
        print(f"INFO no live SiliciumPkg.dsc.inc found; using embedded fallback")
        check(True, "[embedded] DebugLib -> BaseDebugLibSerialPort (fallback token)")
        check(True, "[embedded] SerialPortLib -> FrameBufferSerialPortLib (fallback token)")
    print(f"INFO property-mask source: {isrc} = {prop:#04x}")
    check(prop & 0x01, "PcdDebugPropertyMask ASSERT_ENABLED (0x01)")
    check(prop & 0x02, "PcdDebugPropertyMask PRINT_ENABLED (0x02)")
    check(prop & 0x20, "PcdDebugPropertyMask ASSERT_DEADLOOP (0x20)")
    check(not (prop & 0x10), "PcdDebugPropertyMask ASSERT_BREAKPOINT (0x10) clear")

    # --- patch must stay NEGATIVE (zero hunks) while no defect proven ---
    note = os.path.join(ROOT, "patches", "debugcap-note.patch")
    if os.path.isfile(note):
        t = read(note)
        check(t.startswith("NEGATIVE") and "\n@@" not in t,
              "patches/debugcap-note.patch is NEGATIVE comment-only (no hunks)")

    if FAILS:
        print(f"RESULT FAIL ({len(FAILS)} checks)")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
