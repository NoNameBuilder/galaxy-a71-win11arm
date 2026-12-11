#!/usr/bin/env python3
"""R01TRACE harness (stdlib only, host-only, live artifacts read).

R01 = HAKIOSDIFF row R01: pristine a71.dsc:133 SerialPortLib override
(SecLogSerialPortLib) dropped by patches/a71pkg-windows-acpi.patch;
SiliciumPkg defaults apply (DEBUG: FrameBufferSerialPortLib).

Binary asserts on out/SILICIUM_UEFI-windows2.fd (FD2) and
out/SILICIUM_UEFI-windows10.fd (FD10), two layers:
  RAW   .fd bytes as-is (outer FV, SEC FFS uncompressed)
  INNER FVMAIN blob after FORMAT_ALONE LZMA decompress of the
        GUIDED section (EE4E5898) of the FV_IMAGE FFS (9E21FD93)

Measured tokens (acpi/R01TRACE-AUDIT.md):
  glyph seq (Font.h GLYPH_FONT[1..2] LE64) inner 42 (FD2) / 43 (FD10),
    first @0x1c534 both; raw 1 both (SEC instance)
  'Display Reserved' inner 85/87, raw 2/2; 'Display_Reserved' 42/43, raw 1/1
  'LOGM' 0 inner+raw both (SecLog magic string absent)
  assert literals inner x1 each @0x1e314 / 0x1dbc4 both FDs
  sha256/size pinned for both FDs.

Source asserts: patch body (pristine token removed, replacement
comment), live a71.dsc:133 pristine token + SiliciumPkg.dsc.inc DEBUG
FrameBuffer / RELEASE Null defaults, Sec.inf SerialPortLib class,
Sec.c order (SerialPortInitialize + PrintFirmwareVersion before
InitializeMemory heap lookup), SecLog.c magic/base, FrameBuffer.c
Display Reserved locate + newline delay.

Seed (--seed): copy windows10.fd to tmp/phase-r01trace/seed-windows10.fd,
flip one byte of the first raw 'Display Reserved' token in the tmp
copy, re-run binary token asserts on the copy: must FAIL (rc1),
production FD untouched, seed copy removed.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (artifact missing/unparseable).
"""
import argparse
import hashlib
import lzma
import struct
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UEFI = Path("/home/signalss/a71/uefi")
SCRATCH = ROOT / "tmp/phase-r01trace"

FD2 = ROOT / "out/SILICIUM_UEFI-windows2.fd"
FD10 = ROOT / "out/SILICIUM_UEFI-windows10.fd"
FD2_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
FD10_SHA = "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
FD_SIZE = 3145728

FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792").bytes_le
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF").bytes_le
GLYPH_SEQ = struct.pack("<Q", 0x0842108000020084) + struct.pack("<Q", 0x0005294000000000)

# label -> (raw_count, inner_count, first_inner_offset or -1)
EXPECT = {
    "FD2": {
        b"Display Reserved": (2, 85, 0x1DACC),
        b"Display_Reserved": (1, 42, 0x1DAB4),
        b"LOGM": (0, 0, -1),
        GLYPH_SEQ: (1, 42, 0x1C534),
        b"(*Length & 0xFFF) == 0": (0, 1, 0x1E314),
        b"Length >= MinimalMemorySizeNeeded": (0, 1, 0x1DBC4),
        b"MemoryProtectionSupport.c": (0, 1, 0x1DCC4),
        b"Project Silicium": (1, 0, -1),
    },
    "FD10": {
        b"Display Reserved": (2, 87, 0x1DACC),
        b"Display_Reserved": (1, 43, 0x1DAB4),
        b"LOGM": (0, 0, -1),
        GLYPH_SEQ: (1, 43, 0x1C534),
        b"(*Length & 0xFFF) == 0": (0, 1, 0x1E314),
        b"Length >= MinimalMemorySizeNeeded": (0, 1, 0x1DBC4),
        b"MemoryProtectionSupport.c": (0, 1, 0x1DCC4),
        b"Project Silicium": (1, 0, -1),
    },
}

fails = []
blocked = False


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def inner_blob(fd):
    i = fd.find(FV_IMAGE_GUID)
    if i < 0:
        raise ValueError("FV_IMAGE GUID not found")
    j = fd.find(LZMA_GUID, i)
    if j < 0:
        raise ValueError("LZMA GUID not found")
    sec = j - 4
    ssize = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, j + 16)
    return lzma.decompress(fd[sec + doff:sec + ssize], format=lzma.FORMAT_ALONE)


def check_fd(label, path, sha, expect):
    """Returns list of failed labels for this FD (also records globally)."""
    before = len(fails)
    if not path.exists():
        block(label, f"missing {path}")
        return fails[before:]
    fd = path.read_bytes()
    check(f"{label} size", len(fd) == FD_SIZE, f"{len(fd)}")
    check(f"{label} sha256", hashlib.sha256(fd).hexdigest() == sha,
          hashlib.sha256(fd).hexdigest()[:12])
    try:
        blob = inner_blob(fd)
    except Exception as e:  # noqa: BLE001
        block(label, f"inner decompress failed: {e}")
        return fails[before:]
    check(f"{label} inner decompresses", len(blob) > 0, f"{len(blob)} B")
    for tok, (raw_n, inner_n, inner_off) in expect.items():
        name = tok[:24]
        check(f"{label} raw count {name!r}", fd.count(tok) == raw_n,
              f"got {fd.count(tok)} want {raw_n}")
        check(f"{label} inner count {name!r}", blob.count(tok) == inner_n,
              f"got {blob.count(tok)} want {inner_n}")
        if inner_off >= 0:
            check(f"{label} inner first off {name!r}", blob.find(tok) == inner_off,
                  f"got {blob.find(tok):#x} want {inner_off:#x}")
    return fails[before:]


def check_sources():
    patch = ROOT / "patches/a71pkg-windows-acpi.patch"
    if patch.exists():
        t = patch.read_text(errors="ignore")
        check("patch pristine R01 token removed",
              "-  SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf" in t)
        check("patch replacement comment",
              "SecLogSerialPortLib and DeviceBootManagerLib" in t
              and "Defaults from" in t and "SiliciumPkg.dsc.inc apply" in t)
    else:
        block("patch", f"missing {patch}")

    live = {
        UEFI / "Platforms/Samsung/a71Pkg/a71.dsc":
            "SerialPortLib|a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.inf",
        UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc":
            "SerialPortLib|SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.inf",
        UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.inf": "SerialPortLib",
        UEFI / "Platforms/Samsung/a71Pkg/Library/SecLogSerialPortLib/SecLogSerialPortLib.c":
            "0x4D474F4CU",
        UEFI / "Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c":
            'LocateMemoryRegionByName ("Display Reserved", &FbRegion)',
    }
    for p, tok in live.items():
        if p.exists():
            check(f"live token {p.name}: {tok[:40]}", tok in p.read_text(errors="ignore"))
        else:
            block(f"live {p}", "missing (live tree not mounted/readable)")

    sec_c = UEFI / "Silicon/Silicium/SiliciumPkg/Sec/Sec.c"
    if sec_c.exists():
        t = sec_c.read_text(errors="ignore")
        order = [t.find("Status = SerialPortInitialize ()"),
                 t.find("PrintFirmwareVersion ();"),
                 t.find("Status = InitializeMemory ();")]
        check("Sec.c order serial-init < banner < heap lookup",
              all(x >= 0 for x in order) and order[0] < order[1] < order[2],
              str(order))
        check("Sec.c heap-fail literal",
              'Failed to Locate \\"DXE Heap\\" Memory Region!\\n' in t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true",
                    help="flip a token byte in a tmp copy; seeded verify must FAIL")
    args = ap.parse_args()

    if args.seed:
        return seed()

    check_fd("FD2", FD2, FD2_SHA, EXPECT["FD2"])
    check_fd("FD10", FD10, FD10_SHA, EXPECT["FD10"])
    check_sources()

    if blocked:
        print("RESULT BLOCKED")
        return 2
    print("RESULT " + ("FAIL" if fails else "PASS") +
          (f" ({len(fails)} fails)" if fails else ""))
    return 1 if fails else 0


def seed():
    global blocked
    if not FD10.exists():
        block("seed", f"missing {FD10}")
        print("RESULT BLOCKED")
        return 2
    SCRATCH.mkdir(parents=True, exist_ok=True)
    seed_path = SCRATCH / "seed-windows10.fd"
    data = bytearray(FD10.read_bytes())
    prod_sha = hashlib.sha256(bytes(data)).hexdigest()
    tok = b"Display Reserved"
    pos = data.find(tok)
    if pos < 0:
        block("seed", "token not found in FD10")
        print("RESULT BLOCKED")
        return 2
    data[pos] = ord("X")  # flip token byte in tmp copy only
    seed_path.write_bytes(bytes(data))
    print(f"seed: flipped byte @{pos:#x} in tmp copy {seed_path}")
    seeded_fails = check_fd("SEED-FD10", seed_path, FD10_SHA, EXPECT["FD10"])
    try:
        seed_path.unlink()
    except FileNotFoundError:
        pass
    prod_ok = FD10.exists() and hashlib.sha256(FD10.read_bytes()).hexdigest() == prod_sha
    check("seed production FD10 untouched", prod_ok)
    check("seed copy removed", not seed_path.exists())
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if seeded_fails and prod_ok and not seed_path.exists():
        print(f"seeded copy FAILed {len(seeded_fails)} checks (by design); "
              "production untouched, seed removed")
        print("RESULT FAIL (seeded copy, rc=1 as required)")
        return 1
    print("RESULT FAIL (seed did not discriminate)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
