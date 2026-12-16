"""H17: BootShim copies the FD and nothing else; no stale-memory payload probe.

The shim runs before any firmware code, with the decompressed kernel image at
x1. Its guarded payload block (XNUP container for hakios images) probes
_Payload + FD_SIZE, i.e. bytes *past* the gzip output. A payload-less image,
which every image built here is, leaves stale kernel-window bytes there; the
probe would copy up to 64 MiB of them to 0xF0000000, which is MMIO on the A71.
So PAYLOAD_ENABLE must default to 0 and the block must not be in the build.

Checks on BootShim.S / BootShim.elf / BootShim.bin:

  - llvm-objcopy(BootShim.elf) == BootShim.bin byte for byte;
  - the _Payload symbol equals len(BootShim.bin), so FD_SIZE bytes after it are
    exactly the FD, nothing more;
  - the kernel header at +8 holds a71.toml's uefi_fd base/size, flags 0 and the
    ARM\\x64 magic;
  - the built shim's code mentions neither 0xf0000000 nor 0x4000000 (payload
    base and size cap), so no payload copy or payload cache clean survived the
    guard. The assembler turns `ldr xN, =imm` into movz/movk, so this reads the
    disassembly, not the bytes;
  - a separate PAYLOAD_ENABLE=1 build does mention them and is longer, which
    proves the guard really removes code instead of merely being present;
  - the packed boot image unpacks to this exact shim followed by the FD.

--self-test feeds a wrong _Payload, a wrong image_size, an injected payload
base, a guardless source, a Makefile defaulting to 1, an enabled build equal to
the disabled one, and a boot image with one shim byte changed; each must fail.
"""

import gzip
import hashlib
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lib

SHIM = os.path.join(lib.UEFI, "BootShim")
SRC = os.path.join(SHIM, "BootShim.S")
MAKE = os.path.join(SHIM, "Makefile")
ELF = os.path.join(SHIM, "BootShim.elf")
BIN = os.path.join(SHIM, "BootShim.bin")
TOML = os.path.join(lib.UEFI, "Resources", "Configs", "a71.toml")
BOOTIMG = os.path.join(lib.UEFI, "Mu-a71.img")
MAP_C = os.path.join(lib.PKG, "Library", "MemoryMapLib", "MemoryMapLib.c")
ROW_RE = re.compile(r'\{"([^"]+)",\s*(0x[0-9A-Fa-f]+),\s*(0x[0-9A-Fa-f]+),'
                    r'\s*(\w+),\s*(\w+),\s*(\w+),\s*(\w+)')


def marker_entry(addr):
    """The a71Pkg map row that owns addr, or None."""
    text = open(MAP_C, encoding="utf-8").read()
    for name, base, length, hob, rtype, attr, mtype in ROW_RE.findall(text):
        b = int(base, 16)
        if b <= addr < b + int(length, 16):
            return {"name": name, "base": b, "len": int(length, 16),
                    "hob": hob, "rtype": rtype, "mtype": mtype}
    return None


def sec_log_address(shim_src):
    m = re.search(r"ldr\s+x7,\s*=0x([0-9A-Fa-f]+)", shim_src)
    return int(m.group(1), 16) if m else None


PAYLOAD_BASE_LABEL = "0xf0000000"
PAYLOAD_CAP_LABEL = "0x4000000"


def toml_values():
    text = open(TOML, encoding="utf-8").read()
    base = int(re.search(r"^base\s*=\s*(0x[0-9A-Fa-f]+)", text, re.M).group(1), 16)
    size = int(re.search(r"^size\s*=\s*(0x[0-9A-Fa-f]+)", text, re.M).group(1), 16)
    return base, size


def disasm(elf_path):
    return subprocess.run(["llvm-objdump", "-d", elf_path], check=True,
                          capture_output=True, text=True).stdout


def build_enabled(shim_src, shim_dir):
    """Build the same source with PAYLOAD_ENABLE=1 in a scratch dir."""
    out = os.path.join(shim_dir, "payload-on")
    os.makedirs(out, exist_ok=True)
    elf = os.path.join(out, "BootShim.elf")
    blob = os.path.join(out, "BootShim.bin")
    base, size = toml_values()
    subprocess.run(["clang", "--target=aarch64-linux-gnu", "-c", shim_src, "-o", elf,
                    "-DREQUIRES_KERNEL_HEADER=1", "-DFD_BASE=%#x" % base,
                    "-DFD_SIZE=%#x" % size, "-DPAYLOAD_ENABLE=1"],
                   check=True, capture_output=True)
    subprocess.run(["llvm-objcopy", "-O", "binary", elf, blob], check=True)
    return open(blob, "rb").read(), disasm(elf)


def objcopy_of(elf_path, out_dir):
    blob = os.path.join(out_dir, "objcopy.bin")
    subprocess.run(["llvm-objcopy", "-O", "binary", elf_path, blob], check=True)
    return open(blob, "rb").read()


def symbols(elf_path):
    out = subprocess.run(["readelf", "-sW", elf_path], check=True,
                         capture_output=True, text=True).stdout
    found = {}
    for line in out.splitlines():
        f = line.split()
        if len(f) >= 8 and f[3] == "NOTYPE":
            found[f[7]] = int(f[1], 16)
    return found


def kernel_kernel_bytes():
    """Kernel bytes from Mu-a71.img (v2, page 4096); None when absent."""
    if not os.path.isfile(BOOTIMG):
        return None
    img = open(BOOTIMG, "rb").read()
    if img[:8] != b"ANDROID!":
        return None
    ksize, page, ver = struct.unpack_from("<I", img, 8)[0], struct.unpack_from("<I", img, 8 + 7 * 4)[0], struct.unpack_from("<I", img, 8 + 8 * 4)[0]
    if page != 4096 or ver != 2:
        return None
    try:
        return gzip.decompress(img[page:page + ksize])
    except (OSError, EOFError):
        return None


def run(bin_bytes, payload_symbol, shim_src, makefile, enabled_bin, enabled_disasm,
        own_disasm, unpacked, marker_addr=None, marker=None):
    fails = []
    base, size = toml_values()
    if len(bin_bytes) < 64:
        return ["shim too short (%d bytes)" % len(bin_bytes)]
    if marker_addr is None:
        fails.append("source has no sec_log address")
    elif marker is None:
        fails.append("sec_log %#x is not in a71Pkg's memory map" % marker_addr)
    elif marker["mtype"] != "Reserv" or marker["rtype"] not in ("MEM_RES", "SYS_MEM"):
        fails.append("sec_log %#x maps to %s/%s, not a reserved buffer"
                     % (marker_addr, marker["rtype"], marker["mtype"]))
    if payload_symbol != len(bin_bytes):
        fails.append("_Payload=0x%x but shim is %d bytes: FD is not the last thing"
                     % (payload_symbol, len(bin_bytes)))
    text_off, image_size = struct.unpack_from("<QQ", bin_bytes, 8)
    if (text_off, image_size) != (base, size):
        fails.append("kernel header %#x/%#x != toml %#x/%#x"
                     % (text_off, image_size, base, size))
    flags = struct.unpack_from("<Q", bin_bytes, 24)[0]
    if flags != 0:
        fails.append("kernel header flags %#x" % flags)
    if bin_bytes[56:60] != b"ARM\x64":
        fails.append("kernel header magic %r" % bin_bytes[56:60])
    if PAYLOAD_BASE_LABEL in own_disasm.lower():
        fails.append("disabled shim still carries the payload base")
    if PAYLOAD_CAP_LABEL in own_disasm.lower():
        fails.append("disabled shim still carries the payload size cap")
    if "#if PAYLOAD_ENABLE" not in shim_src:
        fails.append("source has no #if PAYLOAD_ENABLE guard")
    m = re.search(r"^PAYLOAD_ENABLE\s*\?=\s*(\S+)", makefile, re.M)
    if not m or m.group(1) != "0":
        fails.append("Makefile PAYLOAD_ENABLE default is %r" % (m.group(1) if m else None))
    if (PAYLOAD_BASE_LABEL not in enabled_disasm.lower()
            or PAYLOAD_CAP_LABEL not in enabled_disasm.lower()):
        fails.append("PAYLOAD_ENABLE=1 build has no payload code: guard is a lie")
    if len(enabled_bin) <= len(bin_bytes):
        fails.append("PAYLOAD_ENABLE=1 build (%d) not longer than disabled (%d)"
                     % (len(enabled_bin), len(bin_bytes)))
    if unpacked is None:
        fails.append("no packed kernel blob (run build_uefi.py or repack)")
    elif unpacked != bin_bytes + open(lib.FD, "rb").read():
        fails.append("packed kernel is not this shim followed by the FD")
    return fails


def main():
    shim_src = open(SRC, encoding="utf-8").read()
    makefile = open(MAKE, encoding="utf-8").read()
    bin_bytes = open(BIN, "rb").read()
    scratch = os.path.join(lib.PROJECT, "tmp", "h17")
    shutil.rmtree(scratch, ignore_errors=True)
    os.makedirs(scratch)
    elf_copy = objcopy_of(ELF, scratch)
    syms = symbols(ELF)
    unpacked = kernel_kernel_bytes()
    enabled, enabled_disasm = build_enabled(SRC, scratch)
    own_disasm = disasm(ELF)
    marker_addr = sec_log_address(shim_src)
    marker = marker_entry(marker_addr) if marker_addr is not None else None

    fails = []
    if elf_copy != bin_bytes:
        fails.append("BootShim.bin is not the current BootShim.elf (stale build)")
    fails += run(bin_bytes, syms.get("_Payload", -1), shim_src, makefile, enabled,
                 enabled_disasm, own_disasm, unpacked, marker_addr, marker)
    print("shim: %d bytes, kernel header %#x/%#x, _Payload=0x%x, sec_log %#x (%s)"
          % (len(bin_bytes), struct.unpack_from("<Q", bin_bytes, 8)[0],
             struct.unpack_from("<Q", bin_bytes, 16)[0], syms.get("_Payload", -1),
             marker_addr or 0, marker["name"] if marker else "not mapped"))
    if fails:
        for f in fails:
            print("FAIL", f)
        return 1
    print("PASS H17: shim copies only the FD; payload probe compiled out")
    shutil.rmtree(scratch, ignore_errors=True)

    if "--self-test" in sys.argv:
        base, size = toml_values()
        fd = open(lib.FD, "rb").read()
        cases = [
            ("_Payload shifted", dict(payload_symbol=len(bin_bytes) - 8)),
            ("image_size", dict(bin_bytes=bytearray(bin_bytes))),
            ("payload base injected", dict(own_disasm=own_disasm + "\tmov x5, #0xf0000000\n")),
            ("guardless source", dict(shim_src=shim_src.replace("#if PAYLOAD_ENABLE", "").replace("#endif", ""))),
            ("makefile default 1", dict(makefile=makefile.replace("PAYLOAD_ENABLE    ?= 0", "PAYLOAD_ENABLE    ?= 1"))),
            ("enabled build identical", dict(enabled_bin=bin_bytes)),
            ("enabled build not longer", dict(enabled_bin=bin_bytes, enabled_disasm="")),
            ("boot image byte", dict(unpacked=bytes([bin_bytes[0] ^ 0xFF]) + bin_bytes[1:] + fd)),
            ("sec_log in usable RAM", dict(marker_addr=0x80000000,
                                            marker=marker_entry(0x80000000))),
        ]
        struct.pack_into("<Q", cases[1][1]["bin_bytes"], 16, size + 0x1000)
        bad = 0
        for name, over in cases:
            kw = dict(bin_bytes=bin_bytes, payload_symbol=len(bin_bytes), shim_src=shim_src,
                      makefile=makefile, enabled_bin=enabled, enabled_disasm=enabled_disasm,
                      own_disasm=own_disasm, unpacked=unpacked,
                      marker_addr=marker_addr, marker=marker)
            kw.update({k: bytes(v) if isinstance(v, bytearray) else v for k, v in over.items()})
            if not run(**kw):
                print("SELF-TEST FAIL: mutant '%s' passed" % name)
                bad += 1
        print("self-test: %d/%d mutants rejected" % (len(cases) - bad, len(cases)))
        if bad:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
