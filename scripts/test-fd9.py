#!/usr/bin/env python3
"""Verify Windows FD v9: FD8 stack + merged6 DSDT + mu-sister-sync/fv-trim/xhci-input.

Adapted from scripts/test-fd8.py (read-only; pattern kept). Part (a)
tables: locate FVMAIN_COMPACT's GUIDED LZMA section, decompress,
find AcpiTables FFS, walk RAW sections, compare all 9 tables (DSDT
recompiled on demand from acpi/merged6/a71-merged6.dsl to tmp if
absent, other 8 == FD8 inputs), CSRT/MCFG absent. Fallback accepted
only with --expect-sha256 tie, as in test-fd8.py. Discrimination:
running against the FD8 artifact must FAIL on DSDT size+sha256 AND
on the new-module asserts below (DisplayReEnablerDxe/UiApp absent).

Part (a2) new FV modules (FD9 delta): in the decompressed FV blob,
scan FFS GUIDs BB137A47-96F3-4A7B-BFA3-BDBFF9678076 (DisplayReEnablerDxe)
and 462CAA21-7614-4503-836E-8AB6F4662331 (UiApp); log FFS sizes from
the FFS headers; also require UiApp UI-name string (UTF-16LE) in blob.
Fallback build-tree FFS files accepted only on the same
--expect-sha256 tie as tables.

Part (b) memmap (stack reconstruction, stdlib only): copy pristine
MemoryMapLib.c from the Mu source tree, apply patches/a71pkg-memmap-msa
-> patches/a71pkg-memmap-fwregions -> patches/a71pkg-memmap-reserved ->
patches/a71pkg-memmap-reserved2 (plus a71pkg-fd9-stackfix if present) in
tmp, parse gMemoryDescriptor[] ranges, assert descriptor count == 89
(75 FD4-era -> 78 reserved -> 89 reserved2, <=128), the DXE heap
partition (5 MEMMAP-FW segments, with the 5th Conv tail carved into
PIL IPA FW / PIL IPA GSI / PIL GPU + reduced DXE Heap Upper), the 6
reserved2 Reserv carves exact, the modem range inside the stock PIL
Reserved entry (no Conv cover), and DT classification: SPLIT-NEEDED
== 0 against the 31-node runtime DT reserved-memory set. DT parse +
classify logic copied from scripts/test-memmap-reserved2.py (lane AZ,
read-only; its checks are reused, not re-derived). The modem
comment-only patch changes no descriptor and is not applied here.
--memmap-c PATH parses an explicit C file instead of building the tmp
stack. --seed (or FD9_SEED=1) corrupts one reserved2 carve base
(CDSP SEC +0x1000) and GIC Virt 19->27 in tmp copies; must FAIL.

Part (d) PCDs: temp-apply windows-acpi -> mu-sister-sync ->
moorea-fixed-acpi -> gic-timer-fix (build order subset touching
a71.dsc chain) to copied a71.dsc etc.; assert a71.dsc cites
PcdPlatformBootTimeOut|3 / PcdImageLargeAddressLoad|TRUE with no
active |0/|FALSE override, effective Boot=3 (SiliciumPkg.dsc.inc)
and Large=TRUE (MdeModulePkg.dec), and effective timer PCDs
Virt=19/Hyp=16/Sec=17/Intr=18 (DB method, scripts/test-fd9-stack.py).

Mu source resolution (standalone; config values never printed):
--mu-src arg, else env MU_SILICIUM_SRC, else config/a71.env
MU_SILICIUM_SRC, else default /home/signalss/a71/uefi.

Exit: 0 PASS, 1 FAIL (any assert failed), 2 BLOCKED (missing input /
patch-apply / parse failure with no assert failure).
"""
import argparse
import hashlib
import lzma
import os
import re
import shutil
import struct
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ACPI_TABLES_GUID = uuid.UUID("7E374E25-8E01-4FEE-87F2-390C23C606CD")
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
FIXED_TABLES = ["APIC", "DBG2", "FACP", "FACS", "GTDT", "IORT", "PPTT"]
DROPPED_TABLES = ["CSRT", "MCFG"]
EXPECTED_SIGS = {"DSDT", "SSDT", "APIC", "DBG2", "FACP", "FACS", "GTDT", "IORT", "PPTT"}
KNOWN_SIGS = EXPECTED_SIGS | {"CSRT", "MCFG"}
RAW_SECTION = 0x19

MEMMAP_REL = "Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c"
PATCH_MSA = ROOT / "patches/a71pkg-memmap-msa.patch"
PATCH_FW = ROOT / "patches/a71pkg-memmap-fwregions.patch"
PATCH_RES = ROOT / "patches/a71pkg-memmap-reserved.patch"
PATCH_RES2 = ROOT / "patches/a71pkg-memmap-reserved2.patch"
PATCH_FD9_STACKFIX = ROOT / "patches/a71pkg-fd9-stackfix.patch"
PATCH_WIN = ROOT / "patches/a71pkg-windows-acpi.patch"
PATCH_MU = ROOT / "patches/a71pkg-mu-sister-sync.patch"
PATCH_MOOREA = ROOT / "patches/a71pkg-moorea-fixed-acpi.patch"
PATCH_GIC = ROOT / "patches/a71pkg-gic-timer-fix.patch"
DISPLAY_REENABLER_GUID = uuid.UUID("BB137A47-96F3-4A7B-BFA3-BDBFF9678076")
UIAPP_GUID = uuid.UUID("462CAA21-7614-4503-836E-8AB6F4662331")
NEW_MODULES = [("DisplayReEnablerDxe", DISPLAY_REENABLER_GUID, "DisplayReEnablerDxe"),
               ("UiApp", UIAPP_GUID, "UiApp")]
GIC_DSC_REL = "Platforms/Samsung/a71Pkg/a71.dsc"
GIC_FDF_REL = "Platforms/Samsung/a71Pkg/a71.fdf"
GIC_INF_REL = "Silicium-ACPI/Platforms/Samsung/a71/AcpiTables.inf"
MOOREA_INC_REL = "Silicon/Qualcomm/MooreaPkg/MooreaPkg.dsc.inc"
ARM_DEC_REL = "Mu_Basecore/ArmPkg/ArmPkg.dec"
SILICIUM_DSC_REL = "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc"
MDE_DEC_REL = "Mu_Basecore/MdeModulePkg/MdeModulePkg.dec"
EXPECTED_TIMER_PCDS = {"PcdArmArchTimerVirtIntrNum": 19, "PcdArmArchTimerHypIntrNum": 16,
                       "PcdArmArchTimerSecIntrNum": 17, "PcdArmArchTimerIntrNum": 18}
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")

# DT reserved-memory sources (same paths as scripts/test-memmap-reserved2.py).
QCOM = "/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom"
SAMSUNG = "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/samsung"
STOCKDIR = "/home/signalss/a71-mainline/linux-android/arch/arm64/boot/dts/qcom"
DT_MAINLINE = Path(QCOM) / "sm7150.dtsi"
DT_A71 = Path(QCOM) / "sm7150-samsung-a71.dts"
DT_STOCK = Path(STOCKDIR) / "sdmmagpie.dtsi"
DT_OVERLAY = Path(SAMSUNG) / "sm7150-sec-a71-eur-overlay-r07.dts"
DRAM_BASE = 0x80000000
DRAM_TOP = 0x1FCB00000  # end of last DRAM descriptor (DRAM Above Payload)
EXPECTED_RUNTIME_NODES = 31
EXPECTED_CLASS_COUNTS = {"RESERV-OK": 21, "NO-CONV-SAFE": 9,
                         "SPLIT-NEEDED": 0, "OUTSIDE-DRAM": 1}
# reserved2 targeted DT nodes (canon labels): full-Conv pre, full-Reserv post.
TARGETED2 = ["cdsp_sec_mem", "tima_region", "rkp_region",
             "modem_shared_mem_region", "camera_mem_region",
             "sec_debug_rdx_bootdev"]

HEAP_BASE, HEAP_SIZE = 0x97700000, 0x04500000
HEAP_END = HEAP_BASE + HEAP_SIZE
FD_BASE, FD_SIZE = 0x9FC00000, 0x00300000
DISP_BASE, DISP_SIZE = 0x9C000000, 0x01800000
PILRES_BASE, PILRES_SIZE = 0x8AB00000, 0x0CB00000
MODEM_BASE, MODEM_SIZE = 0x8D000000, 0x08C00000
MAX_DESCRIPTORS = 128

# Heap partition post memmap-reserved (acpi/MEMMAP-RESERVED-AUDIT.md §4;
# HEAP_SEGS_POST in scripts/test-memmap-reserved2.py): the 5 MEMMAP-FW
# segments with the 5th (DXE Heap Upper Conv tail) carved into the IPA/GPU
# Reserv segments + reduced Conv tail. (name, base, size, hob, rtype, mtype)
EXPECTED_HEAP = [
    ("PIL CDSP Heap Tail", 0x97700000, 0x00800000, "AddMem", "MEM_RES", "Reserv"),
    ("PIL ADSP",           0x97F00000, 0x02800000, "AddMem", "MEM_RES", "Reserv"),
    ("WLAN MSA",           0x9A700000, 0x00180000, "AddMem", "MEM_RES", "Reserv"),
    ("PIL NPU",            0x9A880000, 0x00080000, "AddMem", "MEM_RES", "Reserv"),
    ("PIL IPA FW",         0x9A900000, 0x00010000, "AddMem", "MEM_RES", "Reserv"),
    ("PIL IPA GSI",        0x9A910000, 0x00005000, "AddMem", "MEM_RES", "Reserv"),
    ("PIL GPU",            0x9A915000, 0x00002000, "AddMem", "MEM_RES", "Reserv"),
    ("DXE Heap Upper",     0x9A917000, 0x012E9000, "AddMem", "SYS_MEM", "Conv"),
]
# IPA/GPU carves from memmap-reserved patch1 (subset of EXPECTED_HEAP).
EXPECTED_IPA_GPU = EXPECTED_HEAP[4:7]
# reserved2 carves (acpi/MEMMAP-RESERVED2-AUDIT.md §3): (name, base, size,
# hob, rtype, mtype). 5 inside DRAM Above Kernel, 1 in DRAM Above Payload.
EXPECTED_RESERVED2 = [
    ("CDSP SEC",      0xA4000000, 0x00C00000, "AddMem", "MEM_RES", "Reserv"),
    ("TIMA Region",   0xB0100000, 0x00100000, "AddMem", "MEM_RES", "Reserv"),
    ("RKP Region",    0xB0200000, 0x00200000, "AddMem", "MEM_RES", "Reserv"),
    ("Modem Shared",  0xBA000000, 0x06000000, "AddMem", "MEM_RES", "Reserv"),
    ("Camera Mem",    0xC2000000, 0x25800000, "AddMem", "MEM_RES", "Reserv"),
    ("SEC DEBUG RDX", 0x100000000, 0x05900000, "AddMem", "MEM_RES", "Reserv"),
]
MSA_BASE, MSA_SIZE = 0x9A700000, 0x00180000
# Verified firmware-region heap intersections (base, size) expected Reserv.
VERIFIED_INTERSECTIONS = [
    ("CDSP heap tail", 0x97700000, 0x00800000),
    ("ADSP",           0x97F00000, 0x02800000),
    ("WLAN MSA",       MSA_BASE,   MSA_SIZE),
    ("NPU",            0x9A880000, 0x00080000),
]

DESC_RE = re.compile(
    r'\{\s*"([^"]+)"\s*,\s*(0x[0-9a-fA-F]+)\s*,\s*(0x[0-9a-fA-F]+)\s*,'
    r'\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*,\s*(\w+)\s*\}')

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
    print(f"BLOCKED  {label}" + (f"  {detail}" if detail else ""))


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def resolve(p):
    p = Path(p)
    return p if p.is_absolute() else (Path.cwd() / p if (Path.cwd() / p).exists() or not (ROOT / p).exists() else ROOT / p)


def env_from_config(key):
    if os.environ.get(key):
        return os.environ[key]
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text().splitlines():
            s = line.strip()
            if s.startswith(key + "="):
                return s.split("=", 1)[1].strip()
    return ""


def resolve_mu_src(arg):
    """Return (path, source-label). Source value is never printed for env/config."""
    if arg:
        return Path(arg), "--mu-src"
    if os.environ.get("MU_SILICIUM_SRC"):
        return Path(os.environ["MU_SILICIUM_SRC"]), "env MU_SILICIUM_SRC"
    cfg = env_from_config("MU_SILICIUM_SRC")
    if cfg:
        return Path(cfg), "config/a71.env MU_SILICIUM_SRC"
    return DEFAULT_MU_SRC, "default /home/signalss/a71/uefi"


# ---------------- Part (a): tables (from test-fd2.py) ----------------

def merged_dsdt_aml(args):
    aml = resolve(args.dsdt_aml)
    if aml.is_file():
        return aml, aml.read_bytes()
    dsl = resolve(args.merged_dsl)
    if not dsl.is_file():
        return aml, None
    if not shutil.which("iasl"):
        print(f"BLOCKED  merged DSDT.aml missing ({aml}) and iasl unavailable to build it from {dsl}")
        return aml, None
    aml.parent.mkdir(parents=True, exist_ok=True)
    prefix = str(aml)[:-4] if aml.name.endswith(".aml") else str(aml)
    r = subprocess.run(["iasl", "-p", prefix, str(dsl)], capture_output=True, text=True)
    for line in (r.stdout + r.stderr).strip().splitlines()[-3:]:
        print(f"iasl: {line}")
    if r.returncode != 0 or not aml.is_file():
        print(f"BLOCKED  iasl failed on {dsl} (exit {r.returncode})")
        return aml, None
    return aml, aml.read_bytes()


def try_lzma_extract(fd_bytes):
    reasons = []
    start = 0
    needle = FV_IMAGE_GUID.bytes_le
    while True:
        i = fd_bytes.find(needle, start)
        if i < 0:
            break
        start = i + 1
        sec = i + 24
        if sec + 24 > len(fd_bytes):
            continue
        size = int.from_bytes(fd_bytes[sec:sec + 3], "little")
        if fd_bytes[sec + 3] != 0x02 or size < 28:
            reasons.append(f"@{i:#x}: guided-section header mismatch (type {fd_bytes[sec+3]:#x})")
            continue
        if fd_bytes[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            reasons.append(f"@{i:#x}:not LZMA GUID")
            continue
        data_off, = struct.unpack_from("<H", fd_bytes, sec + 20)
        if data_off != 24 or sec + size > len(fd_bytes):
            reasons.append(f"@{i:#x}:bad DataOffset/size")
            continue
        comp = fd_bytes[sec + data_off:sec + size]
        try:
            out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(comp)
        except Exception as e:  # noqa: BLE001
            reasons.append(f"@{i:#x}:lzma: {e}")
            continue
        if out.find(b"_FVH") >= 0:
            return out
        reasons.append(f"@{i:#x}:decompressed blob has no _FVH")
    raise ValueError("LZMA FVMAIN extraction failed: " + ("; ".join(reasons[:3]) or "FV_IMAGE GUID not found"))


def tables_from_fv(blob):
    needle = ACPI_TABLES_GUID.bytes_le
    best, start = {}, 0
    while True:
        i = blob.find(needle, start)
        if i < 0:
            break
        start = i + 1
        tables, q = {}, i + 24
        while q + 4 <= len(blob):
            ssize = int.from_bytes(blob[q:q + 3], "little")
            stype = blob[q + 3]
            if ssize < 4 or q + ssize > len(blob):
                break
            if stype != RAW_SECTION:
                break
            payload = blob[q + 4:q + ssize]
            sig = payload[:4].decode("ascii", "ignore")
            if sig not in KNOWN_SIGS or sig in tables:
                break
            tables[sig] = payload
            q = (q + ssize + 3) & ~3
        if len(tables) > len(best):
            best = tables
    return best


def tables_from_build_dir(build_dir):
    root = Path(build_dir)
    if not root.is_dir():
        return {}
    for d in root.rglob("*AcpiTables*"):
        if not d.is_dir():
            continue
        tables = {}
        for f in sorted(d.rglob("*")):
            if not f.is_file():
                continue
            data = f.read_bytes()
            for payload in (data[4:] if len(data) > 4 else data, data):
                sig = payload[:4].decode("ascii", "ignore")
                if sig in KNOWN_SIGS and sig not in tables:
                    tables[sig] = payload
                    break
        if tables:
            return tables
    return {}


def ffs_sizes_in_blob(blob, guid):
    """FFS header sizes for guid in blob: header is GUID(16)+integ(2)+type(1)+attr(1)+size(3)+state(1)."""
    out, start, needle = [], 0, guid.bytes_le
    while True:
        i = blob.find(needle, start)
        if i < 0:
            break
        start = i + 1
        if i + 24 <= len(blob):
            size = int.from_bytes(blob[i + 20:i + 23], "little")
            # Real FFS: 8-byte aligned, file type <= 0x0d (spurious GUID bytes fail both).
            if 24 <= size <= len(blob) - i and i % 8 == 0 and blob[i + 18] <= 0x0D:
                out.append((i, size, blob[i + 18]))
    return out


def check_new_modules(blob, build_dir):
    print("--- new modules part (a2) ---")
    for label, guid, ui_name in NEW_MODULES:
        if blob is not None:
            hits = ffs_sizes_in_blob(blob, guid)
            check(f"{label} FFS GUID {guid} present in FV", len(hits) >= 1,
                  f"hits={len(hits)}" + (f" sizes={[s for _, s, _ in hits]} offsets={[hex(o) for o, _, _ in hits]}" if hits else ""))
            ui = ui_name.encode("utf-16le")
            check(f"{label} UI name string present in FV", ui in blob,
                  f"utf16le {ui_name!r} {'found' if ui in blob else 'absent'}")
        else:
            # Fallback: build-tree .ffs files named by GUID (only reached on tied fallback).
            found = []
            root = Path(build_dir) if build_dir else None
            if root is not None and root.is_dir():
                found = [p for p in root.rglob(f"{guid}.ffs") if p.is_file()]
            check(f"{label} FFS GUID {guid} present in FV (fallback build-tree)", len(found) >= 1,
                  f"files={[(str(p), p.stat().st_size) for p in found]}")


def check_tables(args, mu_src):
    fd_path = resolve(args.fd)
    if not fd_path.is_file():
        print(f"BLOCKED  FD missing: {fd_path}")
        return 1
    fd_bytes = fd_path.read_bytes()
    fd_sha = sha256(fd_bytes)
    print(f"FD: {fd_path}")
    print(f"sha256 {fd_sha}")
    print(f"size {len(fd_bytes)}")
    if args.expect_size:
        check(f"FD size == {args.expect_size}", len(fd_bytes) == args.expect_size, f"got {len(fd_bytes)}")
    if args.expect_sha256:
        check("FD sha256 == --expect-sha256", fd_sha == args.expect_sha256.lower())

    aml_path, aml_bytes = merged_dsdt_aml(args)
    check("merged DSDT AML available", aml_bytes is not None, str(aml_path))
    fixed = {}
    fixed_dir = resolve(args.moorea_fixed_dir)
    for t in FIXED_TABLES:
        p = fixed_dir / f"{t}.aml"
        if p.is_file():
            fixed[t] = (p, p.read_bytes())
        else:
            check(f"moorea-fixed {t}.aml present", False, f"missing {p}")
    ssdt_path = Path(args.ssdt_aml) if args.ssdt_aml else mu_src / "Silicium-ACPI/Common/SSDT.aml"
    ssdt_bytes = ssdt_path.read_bytes() if ssdt_path.is_file() else None
    check("Common/SSDT.aml input locatable", ssdt_bytes is not None, "present" if ssdt_bytes is not None else "missing")

    method = ""
    tables = {}
    blob = None
    try:
        blob = try_lzma_extract(fd_bytes)
        tables = tables_from_fv(blob)
        if len(tables) >= 5:
            method = "primary: stdlib-lzma decompress of FVMAIN_COMPACT guided section in FD, AcpiTables FFS RAW-section walk"
        else:
            n = len(tables)
            tables = {}
            raise ValueError(f"only {n} ACPI tables in AcpiTables FFS")
    except ValueError as e:
        print(f"note: {e}")
    if not tables:
        build_dir = args.build_dir or str(ROOT / "tmp/phase-fd9/uefi/Build")
        tables = tables_from_build_dir(build_dir)
        if tables and args.expect_sha256 and fd_sha == args.expect_sha256.lower():
            method = ("fallback: EDK2 build-tree FFS sections, tied to FD only via "
                      "--expect-sha256 matching the recorded FD hash (FD bytes not decompressed)")
        elif tables:
            print("note: build-tree FFS tables found but FD hash is not tied via --expect-sha256; refusing to trust them for this FD")
            tables = {}
    if not tables:
        print(f"RESULT: FAIL  no trustworthy table extraction (method: none succeeded; see notes above)")
        return 1
    print(f"method: {method}")
    for sig in sorted(tables):
        print(f"TABLE {sig} size={len(tables[sig])} sha256={sha256(tables[sig])}")
    check("FD table set == expected 9", set(tables) == EXPECTED_SIGS,
          f"got {sorted(tables)}")

    if aml_bytes is not None:
        got = tables.get("DSDT")
        check("DSDT present", got is not None)
        if got is not None:
            check("DSDT size == merged AML size", len(got) == len(aml_bytes), f"fd {len(got)}B vs merged {len(aml_bytes)}B")
            check("DSDT sha256 == merged AML sha256", sha256(got) == sha256(aml_bytes),
                  f"fd {sha256(got)[:16]} vs merged {sha256(aml_bytes)[:16]}")
    for t in FIXED_TABLES:
        if t not in fixed:
            continue
        p, want = fixed[t]
        got = tables.get(t)
        check(f"{t} present", got is not None)
        if got is not None:
            check(f"{t} size == moorea-fixed size", len(got) == len(want), f"fd {len(got)}B vs fixed {len(want)}B ({p.name})")
            check(f"{t} sha256 == moorea-fixed sha256", sha256(got) == sha256(want),
                  f"fd {sha256(got)[:16]} vs fixed {sha256(want)[:16]}")
    for t in DROPPED_TABLES:
        check(f"{t} absent from FD AcpiTables", t not in tables,
              f"present size {len(tables[t])}B" if t in tables else "")
    if ssdt_bytes is not None:
        got = tables.get("SSDT")
        check("SSDT present", got is not None)
        if got is not None:
            check("SSDT sha256 == Common/SSDT.aml sha256", sha256(got) == sha256(ssdt_bytes),
                  f"fd {sha256(got)[:16]} vs src {sha256(ssdt_bytes)[:16]}")
    check_new_modules(blob, args.build_dir or str(ROOT / "tmp/phase-fd9/uefi/Build"))
    return 0


# ---------------- Part (b): memmap stack ----------------

def overlap(a_base, a_size, b_base, b_size):
    return max(0, min(a_base + a_size, b_base + b_size) - max(a_base, b_base))


def parse_descriptors(text):
    out = []
    for lineno, line in enumerate(text.splitlines(), 1):
        m = DESC_RE.search(line)
        if m:
            name, addr, size, hob, rtype, rattr, mtype, arm = m.groups()
            out.append({
                "name": name, "base": int(addr, 16), "size": int(size, 16),
                "hob": hob, "rtype": rtype, "rattr": rattr, "mtype": mtype,
                "arm": arm, "line": lineno,
            })
    return out


# ---------------- DT classification (copied from test-memmap-reserved2.py) --
# strip_comments/brace_match/parse_ints/reg_of/children_of/block_children/
# overlay_fragment/parse_dt/classify/union_bytes: logic reused verbatim
# from lane AZ harness (DT sources, merge rule overlay-override >
# overlay-add > stock > mainline, classes RESERV-OK / SPLIT-NEEDED /
# NO-CONV-SAFE / OUTSIDE-DRAM). Seed branch dropped: FD5 seed corrupts
# the C text, not the DT parse.

def union_bytes(spans, base, size):
    total, cur = 0, None
    for s, e in sorted(spans):
        if cur is None or s > cur:
            total += e - s
            cur = e
        elif e > cur:
            total += e - cur
            cur = e
    return total


def strip_comments(text):
    """Blank /* */ and // comments (same length, newlines kept)."""
    out, i, n = [], 0, len(text)
    while i < n:
        if text.startswith("/*", i):
            j = text.find("*/", i)
            j = n if j < 0 else j + 2
            out.append("".join("\n" if c == "\n" else " " for c in text[i:j]))
            i = j
        elif text.startswith("//", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i))
            i = j
        elif text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 1
            out.append(text[i:j + 1])
            i = j + 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def brace_match(text, open_idx):
    depth, i = 0, open_idx
    while i < len(text):
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    raise ValueError("unbalanced braces")


def parse_ints(s):
    return [int(t, 0) for t in re.split(r"[,\s]+", s.strip()) if t]


def reg_of(body):
    m = re.search(r"(?<![\w-])reg\s*=\s*<([^>]*)>", body)
    if not m:
        return None
    vals = parse_ints(m.group(1))
    if len(vals) >= 4:
        return (vals[0] << 32) | vals[1], (vals[2] << 32) | vals[3]
    if len(vals) == 2:
        return vals[0], vals[1]
    return None


def children_of(inner, inner_off, full):
    """Direct child nodes of a block body. inner_off = offset in full."""
    out, pos = [], 0
    while True:
        idx = inner.find("{", pos)
        if idx < 0:
            break
        raw = inner[pos:idx]
        header = raw.strip().strip(";").strip()
        end = brace_match(inner, idx)
        body = inner[idx + 1:end]
        if header:
            labels = re.findall(r"([A-Za-z_][\w-]*)\s*:", header)
            name = header.split(":")[-1].strip().split()[0].rstrip(";")
            lm = re.search(r"[A-Za-z_][\w-]*\s*:", raw)
            tok = lm.start() if lm else len(raw) - len(raw.lstrip(" \t\r\n;"))
            if not lm:
                tok = len(raw) - len(raw.lstrip(" \t\r\n;"))
            line = full.count("\n", 0, inner_off + pos + tok) + 1
            reg = reg_of(body)
            sm = re.search(r"(?:^|[;\s])size\s*=\s*<([^>]*)>", body)
            out.append({"labels": labels, "name": name,
                        "base": reg[0] if reg else None,
                        "size": reg[1] if reg else None,
                        "size_prop": parse_ints(sm.group(1))[1] if sm and len(parse_ints(sm.group(1))) >= 2 else None,
                        "line": line, "body": body})
        pos = end + 1
    return out


def block_children(path, marker):
    text = path.read_text(errors="ignore")
    clean = strip_comments(text)
    m = re.search(marker, clean)
    if not m:
        return [], text, clean
    open_idx = clean.find("{", m.start())
    close_idx = brace_match(clean, open_idx)
    kids = children_of(clean[open_idx + 1:close_idx], open_idx + 1, clean)
    return kids, text, clean


def overlay_fragment(clean, frag_no):
    m = re.search(rf"fragment@{frag_no}\s*\{{", clean)
    if not m:
        return None
    open_idx = clean.find("{", m.start())
    close_idx = brace_match(clean, open_idx)
    block = clean[open_idx + 1:close_idx]
    om = re.search(r"__overlay__\s*\{", block)
    if not om:
        return None
    o_open = block.find("{", om.start())
    o_close = brace_match(block, o_open)
    line = clean.count("\n", 0, open_idx + 1 + om.start()) + 1
    return {"name": "__overlay__", "labels": [], "body": block[o_open + 1:o_close],
            "line": line}


def parse_dt():
    for p in [DT_MAINLINE, DT_A71, DT_STOCK, DT_OVERLAY]:
        if not p.exists():
            raise FileNotFoundError(f"DT source missing: {p}")
    entries, excluded = [], []

    def add(kids, origin, srcpath, tag=""):
        for k in kids:
            e = {"labels": k["labels"], "name": k["name"], "base": k["base"],
                 "size": k["size"], "line": k["line"], "origin": origin,
                 "path": srcpath, "tag": tag}
            if k["base"] is None or (k["size"] or 0) == 0:
                excluded.append({**e, "reason": "no-reg/zero-size placeholder"})
            else:
                entries.append(e)

    ml, _, _ = block_children(DT_MAINLINE, r"reserved-memory\s*\{")
    add(ml, "mainline", str(DT_MAINLINE))
    print(f"DT mainline sm7150.dtsi reserved nodes={len(ml)}")
    n_a71_res = DT_A71.read_text(errors="ignore").count("reserved-memory")
    print(f"DT a71 sm7150-samsung-a71.dts reserved-memory hits={n_a71_res} (0 = inherits sm7150.dtsi)")
    st, _, _ = block_children(DT_STOCK, r"reserved-memory\s*\{")
    add(st, "stock", str(DT_STOCK))
    print(f"DT stock sdmmagpie.dtsi reserved nodes={len(st)}")

    ov_text = DT_OVERLAY.read_text(errors="ignore")
    ov_clean = strip_comments(ov_text)
    sym = {}
    for m in re.finditer(r'^\s*(\w+)\s*=\s*"/fragment@(\d+):target:0"', ov_text, re.M):
        sym[int(m.group(2))] = m.group(1)
    for frag_no in (50, 97):
        ov = overlay_fragment(ov_clean, frag_no)
        if ov is None:
            raise RuntimeError(f"overlay fragment@{frag_no} not found")
        kids = children_of(ov["body"], 0, ov_text)
        frag_off = ov_text.find(f"fragment@{frag_no}")
        for k in kids:
            hit = re.search(rf"{re.escape(k['name'].split('@')[0])}[@\s{{]",
                            ov_text[frag_off:])
            k["line"] = ov_text.count("\n", 0, frag_off + hit.start()) + 1 if hit else ov["line"]
        add(kids, "overlay-add", str(DT_OVERLAY), tag=f"frag@{frag_no}")
        print(f"DT overlay frag@{frag_no} additions={len(kids)}")
    for frag_no in range(52, 65):
        ov = overlay_fragment(ov_clean, frag_no)
        if ov is None:
            raise RuntimeError(f"overlay fragment@{frag_no} not found")
        reg = reg_of(ov["body"])
        label = sym.get(frag_no, f"frag{frag_no}")
        hit = re.search(rf"fragment@{frag_no}\s*\{{.*?reg\s*=", ov_clean, re.S)
        line = ov_clean.count("\n", 0, hit.end()) + 1 if hit else ov["line"]
        entries.append({"labels": [label], "name": label,
                        "base": reg[0] if reg else None,
                        "size": reg[1] if reg else None, "line": line,
                        "origin": "overlay-override", "path": str(DT_OVERLAY),
                        "tag": f"frag@{frag_no}"})
    print(f"DT overlay frag@52-64 overrides={len([e for e in entries if e['origin'] == 'overlay-override'])}")

    parent = list(range(len(entries)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for i in range(len(entries)):
        for j in range(i + 1, len(entries)):
            a, b = entries[i], entries[j]
            if set(a["labels"]) & set(b["labels"]):
                union(i, j)
            elif (a["origin"] != b["origin"] and a["base"] == b["base"]
                  and a["size"] == b["size"]):
                union(i, j)
    clusters = {}
    for i, e in enumerate(entries):
        clusters.setdefault(find(i), []).append(e)
    prio = {"overlay-override": 0, "overlay-add": 1, "stock": 2, "mainline": 3}
    nodes = []
    for cl in clusters.values():
        cl_sorted = sorted(cl, key=lambda e: prio[e["origin"]])
        rt = cl_sorted[0]
        labels = sorted({lab for e in cl for lab in e["labels"]})
        canon = rt["labels"][0] if rt["labels"] else rt["name"].split("@")[0]
        variants = [e for e in cl if e is not rt]
        nodes.append({"canon": canon, "labels": labels, "base": rt["base"],
                      "size": rt["size"], "rt": rt, "variants": variants})
    nodes.sort(key=lambda nd: nd["base"])
    return nodes, excluded, entries


def classify(base, size, descs):
    def spans(pred):
        return [(max(d["base"], base), min(d["base"] + d["size"], base + size))
                for d in descs if pred(d) and overlap(d["base"], d["size"], base, size)]

    conv_sp = spans(lambda d: d["mtype"] == "Conv" and d["hob"] == "AddMem")
    res_sp = spans(lambda d: d["mtype"] == "Reserv" and d["hob"] == "AddMem")
    any_sp = spans(lambda d: d["hob"] == "AddMem")
    conv = union_bytes(conv_sp, base, size)
    reserv = union_bytes(res_sp, base, size)
    covered = union_bytes(any_sp, base, size)
    outside = base + size <= DRAM_BASE or base >= DRAM_TOP
    if outside:
        cls = "OUTSIDE-DRAM"
    elif conv > 0:
        cls = "SPLIT-NEEDED"
    elif reserv == size:
        cls = "RESERV-OK"
    else:
        cls = "NO-CONV-SAFE"
    return {"class": cls, "conv": conv, "reserv": reserv,
            "covered": covered, "gap": size - covered}


def check_classification(descs):
    print("--- DT classification (31 runtime nodes vs parsed descriptors) ---")
    try:
        nodes, excluded, _entries = parse_dt()
    except Exception as e:  # noqa: BLE001
        block(f"DT parse failed: {e}")
        return
    if not nodes:
        block("DT parse returned no runtime nodes")
        return
    check("DT runtime node count == 31", len(nodes) == EXPECTED_RUNTIME_NODES,
          f"runtime_fixed_nodes={len(nodes)} excluded_placeholders={len(excluded)}")
    cls_post = {nd["canon"]: classify(nd["base"], nd["size"], descs) for nd in nodes}
    by_canon = {nd["canon"]: nd for nd in nodes}
    for nd in nodes:
        c = cls_post[nd["canon"]]
        print(f"NODE {nd['canon']:24s} 0x{nd['base']:08X}+0x{nd['size']:07X} "
              f"{c['class']:13s} conv=0x{c['conv']:X} reserv=0x{c['reserv']:X} gap=0x{c['gap']:X}")
    counts = {}
    for c in cls_post.values():
        counts[c["class"]] = counts.get(c["class"], 0) + 1
    for k in EXPECTED_CLASS_COUNTS:
        counts.setdefault(k, 0)
    print(f"CLASS-COUNTS {counts}")
    split_post = sorted(n for n, c in cls_post.items() if c["class"] == "SPLIT-NEEDED")
    check("SPLIT-NEEDED == 0 (all DT nodes)", counts["SPLIT-NEEDED"] == 0 and not split_post,
          f"split_needed={split_post}")
    check("DT classification counts exact {21 RESERV-OK, 9 NO-CONV-SAFE, 0 SPLIT, 1 OUTSIDE}",
          counts == EXPECTED_CLASS_COUNTS, f"got={counts}")
    ok_tg2, tg2_detail = True, []
    for canon in TARGETED2:
        nd = by_canon.get(canon)
        if nd is None:
            ok_tg2 = False
            tg2_detail.append(f"{canon} MISSING")
            continue
        c = cls_post[canon]
        good = c["conv"] == 0 and c["reserv"] == nd["size"]
        ok_tg2 = ok_tg2 and good
        tg2_detail.append(f"{canon} conv=0x{c['conv']:X} reserv=0x{c['reserv']:X} size=0x{nd['size']:X}")
    check("reserved2 six DT nodes full-Reserv, zero Conv", ok_tg2, "; ".join(tg2_detail))


def apply_seed(text):
    # Corrupt one reserved2 carve base (+0x1000): CDSP SEC descriptor no
    # longer exactly covers cdsp_sec_mem -> classification must FAIL.
    old, new = '"CDSP SEC", 0xA4000000', '"CDSP SEC", 0xA4001000'
    if text.count(old) != 1:
        block(f"seed target found {text.count(old)}x, want 1")
        return text
    print("SEED applied: CDSP SEC base 0xA4000000 -> 0xA4001000")
    return text.replace(old, new)


def build_memmap_text(args, mu_src):
    """Return (text, mode-label) or (None, reason)."""
    if args.memmap_c:
        p = resolve(args.memmap_c)
        if not p.is_file():
            block(f"explicit MemoryMapLib.c missing: {p}")
            return None, "missing explicit C file"
        text = p.read_text(errors="ignore")
        if args.seed:
            text = apply_seed(text)
            if blocked:
                return None, "seed target missing in explicit C file"
        return text, f"C-FILE {p} sha256={sha256(text.encode())}"
    src_c = mu_src / MEMMAP_REL
    if not src_c.is_file():
        block("pristine MemoryMapLib.c not locatable under MU source (see mu-src source line)")
        return None, "pristine C missing"
    patches = [PATCH_MSA, PATCH_FW, PATCH_RES, PATCH_RES2]
    if PATCH_FD9_STACKFIX.is_file():
        patches.append(PATCH_FD9_STACKFIX)
    for pf in patches:
        if not pf.is_file():
            block(f"memmap patch missing: {pf.name}")
            return None, "patch missing"
    work = Path(args.memmap_workdir)
    if not work.is_absolute():
        work = ROOT / work
    if work.resolve() in (ROOT.resolve(), Path("/").resolve()):
        block(f"unsafe memmap workdir: {work}")
        return None, "unsafe workdir"
    if work.exists():
        shutil.rmtree(work)
    dest = work / MEMMAP_REL
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src_c, dest)
    print(f"memmap stack copy: pristine MemoryMapLib.c -> tmp (sha256={sha256(dest.read_bytes())[:16]}...)")
    for pf in patches:
        r = subprocess.run(["patch", "--batch", "-p1", "-i", str(pf)],
                           cwd=str(work), capture_output=True, text=True, timeout=60)
        print(f"PATCH-STEP {pf.name} exit={r.returncode} out={r.stdout.strip()!r} err={r.stderr.strip()!r}")
        if r.returncode != 0:
            block(f"applying {pf.name} failed (see PATCH-STEP above)")
            return None, "patch apply failed"
    text = dest.read_text(errors="ignore")
    if args.seed:
        text = apply_seed(text)
        dest.write_text(text)
        if blocked:
            return None, "seed target missing"
    return text, f"TMP-STACK {dest} sha256={sha256(text.encode())}"


def check_memmap(args, mu_src):
    print("--- memmap part (b) ---")
    text, mode = build_memmap_text(args, mu_src)
    if text is None:
        return
    descs = parse_descriptors(text)
    if not descs:
        block("no gMemoryDescriptor entries parsed")
        return
    print(f"memmap mode: {mode}")
    print(f"DESCRIPTORS parsed={len(descs)}")
    check("descriptor count == 89 and <= 128", len(descs) == 89 and len(descs) <= MAX_DESCRIPTORS,
          f"count={len(descs)} limit={MAX_DESCRIPTORS} (75 FD4-era -> 78 reserved -> 89 reserved2)")

    heap_segs = sorted(
        [d for d in descs if overlap(d["base"], d["size"], HEAP_BASE, HEAP_SIZE)],
        key=lambda d: d["base"])
    for d in heap_segs:
        print(f"HEAPSEG {d['name']!r} 0x{d['base']:08X}+0x{d['size']:08X}..0x{d['base']+d['size']:08X} "
              f"hob={d['hob']} rtype={d['rtype']} mtype={d['mtype']} line={d['line']}")
    part_ok, why = True, []
    if not heap_segs:
        part_ok, why = False, ["no descriptors overlap heap"]
    else:
        if heap_segs[0]["base"] != HEAP_BASE:
            part_ok = False
            why.append(f"first base 0x{heap_segs[0]['base']:08X} != 0x{HEAP_BASE:08X}")
        if heap_segs[-1]["base"] + heap_segs[-1]["size"] != HEAP_END:
            part_ok = False
            why.append(f"last end 0x{heap_segs[-1]['base'] + heap_segs[-1]['size']:08X} != 0x{HEAP_END:08X}")
        for d in heap_segs:
            if d["base"] < HEAP_BASE or d["base"] + d["size"] > HEAP_END:
                part_ok = False
                why.append(f"{d['name']} extends outside heap")
        for prev, cur in zip(heap_segs, heap_segs[1:]):
            pend = prev["base"] + prev["size"]
            if cur["base"] > pend:
                part_ok = False
                why.append(f"gap 0x{pend:08X}..0x{cur['base']:08X} ({prev['name']} -> {cur['name']})")
            elif cur["base"] < pend:
                part_ok = False
                why.append(f"overlap at 0x{cur['base']:08X} ({prev['name']} -> {cur['name']})")
        total = sum(overlap(d["base"], d["size"], HEAP_BASE, HEAP_SIZE) for d in heap_segs)
        if total != HEAP_SIZE:
            part_ok = False
            why.append(f"covered 0x{total:08X} != heap 0x{HEAP_SIZE:08X}")
    check("heap partition exact (0x97700000+0x4500000 contiguous)", part_ok,
          "; ".join(why) if why else "contiguous cover")
    check("heap segment count == 8 (5 FW segs, 5th carved by IPA/GPU)",
          len(heap_segs) == 8, f"count={len(heap_segs)}")

    for name, base, size, hob, rtype, mtype in EXPECTED_HEAP:
        got = [d for d in descs if d["name"] == name and d["base"] == base and d["size"] == size
               and d["hob"] == hob and d["rtype"] == rtype and d["mtype"] == mtype]
        check(f"heap segment {name} exact", len(got) == 1,
              f"want 0x{base:08X}+0x{size:08X} {hob}/{rtype}/{mtype} found={len(got)}")

    msa = [d for d in descs if d["name"] == "WLAN MSA" and d["base"] == MSA_BASE and d["size"] == MSA_SIZE
           and d["mtype"] == "Reserv" and d["rtype"] == "MEM_RES" and d["hob"] == "AddMem"]
    check("WLAN MSA Reserv subrange present", len(msa) == 1, f"found={len(msa)}")

    conv_segs = [(d["base"], d["size"]) for d in heap_segs if d["mtype"] == "Conv"]
    reserv_segs = [(d["base"], d["size"]) for d in heap_segs if d["mtype"] == "Reserv"]
    for label, ibase, isize in VERIFIED_INTERSECTIONS:
        exact = [d for d in heap_segs if d["base"] == ibase and d["size"] == isize
                 and d["mtype"] == "Reserv" and d["rtype"] == "MEM_RES" and d["hob"] == "AddMem"]
        conv_ov = sum(overlap(ibase, isize, b, s) for b, s in conv_segs)
        reserv_ov = sum(overlap(ibase, isize, b, s) for b, s in reserv_segs)
        check(f"{label} heap intersection Reserv-covered, zero Conv",
              len(exact) == 1 and conv_ov == 0 and reserv_ov == isize,
              f"intersection 0x{ibase:08X}+0x{isize:08X} conv=0x{conv_ov:X} reserv=0x{reserv_ov:X}")

    # Modem: winner range inside stock PIL Reserved, zero Conv cover.
    pil = [d for d in descs if d["name"] == "PIL Reserved"]
    pil_exact = [d for d in pil if d["base"] == PILRES_BASE and d["size"] == PILRES_SIZE
                 and d["mtype"] == "Reserv" and d["rtype"] == "MEM_RES" and d["hob"] == "AddMem"]
    check("PIL Reserved descriptor exact", len(pil_exact) == 1,
          f"want 0x{PILRES_BASE:08X}+0x{PILRES_SIZE:08X} Reserv/MEM_RES/AddMem found={len(pil_exact)}")
    modem_end = MODEM_BASE + MODEM_SIZE
    inside = (len(pil_exact) == 1 and pil_exact[0]["base"] <= MODEM_BASE
              and modem_end <= pil_exact[0]["base"] + pil_exact[0]["size"])
    conv_descs = [d for d in descs if d["mtype"] == "Conv"]
    modem_conv_ov = sum(overlap(MODEM_BASE, MODEM_SIZE, d["base"], d["size"]) for d in conv_descs)
    check("modem range inside PIL Reserved entry, zero Conv overlap",
          inside and modem_conv_ov == 0,
          f"modem 0x{MODEM_BASE:08X}+0x{MODEM_SIZE:08X}..0x{modem_end:08X} inside={inside} conv_overlap=0x{modem_conv_ov:X}")

    # IPA/GPU carves (memmap-reserved patch1) present exact. Already in
    # EXPECTED_HEAP loop above; asserted here by name for the FD5 report.
    for name, base, size, hob, rtype, mtype in EXPECTED_IPA_GPU:
        got = [d for d in descs if d["name"] == name and d["base"] == base and d["size"] == size
               and d["hob"] == hob and d["rtype"] == rtype and d["mtype"] == mtype]
        check(f"IPA/GPU carve {name} exact", len(got) == 1,
              f"want 0x{base:08X}+0x{size:08X} {hob}/{rtype}/{mtype} found={len(got)}")

    # reserved2 carves present exact.
    for name, base, size, hob, rtype, mtype in EXPECTED_RESERVED2:
        got = [d for d in descs if d["name"] == name and d["base"] == base and d["size"] == size
               and d["hob"] == hob and d["rtype"] == rtype and d["mtype"] == mtype]
        check(f"reserved2 carve {name} exact", len(got) == 1,
              f"want 0x{base:08X}+0x{size:08X} {hob}/{rtype}/{mtype} found={len(got)}")

    def exact_desc(name, base, size, mtype):
        got = [d for d in descs if d["name"] == name and d["base"] == base and d["size"] == size and d["mtype"] == mtype]
        return len(got) == 1

    check("UEFI FD descriptor unchanged", exact_desc("UEFI FD", FD_BASE, FD_SIZE, "BsData"),
          f"want 0x{FD_BASE:08X}+0x{FD_SIZE:08X} BsData")
    check("Display Reserved descriptor unchanged", exact_desc("Display Reserved", DISP_BASE, DISP_SIZE, "Reserv"),
          f"want 0x{DISP_BASE:08X}+0x{DISP_SIZE:08X} Reserv")
    fd_ov = sum(overlap(d["base"], d["size"], FD_BASE, FD_SIZE) for d in heap_segs)
    disp_ov = sum(overlap(d["base"], d["size"], DISP_BASE, DISP_SIZE) for d in heap_segs)
    check("no heap segment overlaps FD/display", fd_ov == 0 and disp_ov == 0,
          f"fd_overlap=0x{fd_ov:X} display_overlap=0x{disp_ov:X}")

    check_classification(descs)


# ---------------- Part (d): GIC + Mu PCDs (tmp stack, gic patch LAST) -----

def parse_dec_defaults(text):
    out = {}
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r'\b(Pcd\w+)\|([^|]+)\|[^|]+\|', line)
        if m:
            out[m.group(1)] = (m.group(2).strip(), i)
    return out


def active_override_values(text, pcd_name):
    vals = []
    for i, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        if s.startswith("#"):
            continue
        m = re.search(r'\b' + re.escape(pcd_name) + r'\|([^\s|#]+)', s)
        if m:
            vals.append((m.group(1), i))
    return vals


def parse_pcd_overrides(text):
    out = {}
    for i, line in enumerate(text.splitlines(), 1):
        m = re.search(r'\b(Pcd\w+)\|([^\s|#]+)', line)
        if m:
            out[m.group(1)] = (m.group(2), i)
    return out


def check_gic(args, mu_src):
    print("--- GIC/Mu PCD part (d) ---")
    # AcpiTables.inf is created by the windows-acpi patch (no pristine a71
    # dir in the Mu tree), so it is copied only when present.
    rels = [GIC_DSC_REL, GIC_FDF_REL, MOOREA_INC_REL, ARM_DEC_REL, SILICIUM_DSC_REL, MDE_DEC_REL]
    for rel in rels:
        if not (mu_src / rel).is_file():
            block(f"pristine GIC input missing: {rel} under MU source")
            return
    if (mu_src / GIC_INF_REL).is_file():
        rels.append(GIC_INF_REL)
    for pf in (PATCH_WIN, PATCH_MU, PATCH_MOOREA, PATCH_GIC):
        if not pf.is_file():
            block(f"GIC stack patch missing: {pf.name}")
            return
    work = Path(args.gic_workdir)
    if not work.is_absolute():
        work = ROOT / work
    if work.resolve() in (ROOT.resolve(), Path("/").resolve()):
        block(f"unsafe gic workdir: {work}")
        return
    src = work / "src"
    if src.exists():
        shutil.rmtree(src)
    copies = {}
    for rel in rels:
        dst = src / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(mu_src / rel, dst)
        copies[rel] = dst
    # Full a71.dsc-relevant stack in build order, gic patch LAST.
    for pf in (PATCH_WIN, PATCH_MU, PATCH_MOOREA, PATCH_GIC):
        r = subprocess.run(["patch", "--batch", "-p1", "-d", str(src), "-i", str(pf)],
                           capture_output=True, text=True, timeout=60)
        print(f"GIC-PATCH-STEP {pf.name} exit={r.returncode} out={r.stdout.strip()!r} err={r.stderr.strip()!r}")
        if r.returncode != 0:
            block(f"GIC stack apply failed at {pf.name} (see GIC-PATCH-STEP above)")
            return
    if args.seed:
        dsc = copies[GIC_DSC_REL].read_text(errors="ignore")
        old = "gArmTokenSpaceGuid.PcdArmArchTimerVirtIntrNum|19"
        if dsc.count(old) != 1:
            block(f"GIC seed target found {dsc.count(old)}x, want 1")
            return
        copies[GIC_DSC_REL].write_text(dsc.replace(old, "gArmTokenSpaceGuid.PcdArmArchTimerVirtIntrNum|27"))
        print("SEED applied: PcdArmArchTimerVirtIntrNum 19 -> 27 (ArmPkg.dec generic default) in tmp a71.dsc copy")
    # Effective resolution: ArmPkg.dec defaults <- MooreaPkg.dsc.inc <- a71.dsc
    # (a71.dsc !includes MooreaPkg.dsc.inc; gic patch lands in a71.dsc after it).
    eff, effsrc = {}, {}
    for label, rel in (("ArmPkg.dec", ARM_DEC_REL), ("MooreaPkg.dsc.inc", MOOREA_INC_REL), ("a71.dsc", GIC_DSC_REL)):
        for name, (val, ln) in parse_pcd_overrides(copies[rel].read_text(errors="ignore")).items():
            eff[name] = val
            effsrc[name] = f"{label}:{ln}"
    for name, exp in EXPECTED_TIMER_PCDS.items():
        raw = eff.get(name)
        try:
            got = int(raw, 0) if raw is not None else None
        except ValueError:
            got = None
        check(f"effective {name} == {exp}", got == exp,
              f"got={raw!r} src={effsrc.get(name, '?')} (Virt19/Hyp16/Sec17/Intr18 per GIC-AUDIT)")
    # Mu sister-sync effective asserts (DB method).
    dtxt = copies[GIC_DSC_REL].read_text(errors="ignore")
    check("a71.dsc cites PcdPlatformBootTimeOut|3 (effective 3)", "PcdPlatformBootTimeOut|3" in dtxt)
    check("a71.dsc cites PcdImageLargeAddressLoad|TRUE (effective TRUE)", "PcdImageLargeAddressLoad|TRUE" in dtxt)
    boot_active = active_override_values(dtxt, "PcdPlatformBootTimeOut")
    large_active = active_override_values(dtxt, "PcdImageLargeAddressLoad")
    check("a71.dsc: no active PcdPlatformBootTimeOut|0 override",
          all(v != "0" for v, _ in boot_active), f"active={boot_active!r}")
    check("a71.dsc: no active PcdImageLargeAddressLoad|FALSE override",
          all(v.upper() != "FALSE" for v, _ in large_active), f"active={large_active!r}")
    check("a71.dsc: no active Boot/Large override at all (inherit sister defaults)",
          not boot_active and not large_active, f"boot={boot_active!r} large={large_active!r}")
    sv = parse_pcd_overrides(copies[SILICIUM_DSC_REL].read_text(errors="ignore")).get("PcdPlatformBootTimeOut")
    check("effective PcdPlatformBootTimeOut == 3 (SiliciumPkg.dsc.inc)",
          bool(sv) and sv[0] == "3", f"got={sv!r}")
    dv = parse_dec_defaults(copies[MDE_DEC_REL].read_text(errors="ignore")).get("PcdImageLargeAddressLoad")
    check("effective PcdImageLargeAddressLoad == TRUE (MdeModulePkg.dec)",
          bool(dv) and dv[0].upper() == "TRUE", f"got={dv!r}")
    a71p = parse_pcd_overrides(dtxt)
    for name, exp in (("PcdArmArchTimerVirtIntrNum", 19), ("PcdArmArchTimerHypIntrNum", 16)):
        v = a71p.get(name)
        check(f"a71.dsc sets {name} == {exp}", bool(v) and v[0] == str(exp),
              f"a71.dsc={v!r} line={v[1] if v else None}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows9.fd"))
    ap.add_argument("--dsdt-aml", default=str(ROOT / "tmp/phase-fd9/DSDT.aml"))
    ap.add_argument("--merged-dsl", default=str(ROOT / "acpi/merged6/a71-merged6.dsl"))
    ap.add_argument("--moorea-fixed-dir", default=str(ROOT / "acpi/moorea-fixed"))
    ap.add_argument("--build-dir", default="", help="EDK2 Build dir (fallback method only)")
    ap.add_argument("--ssdt-aml", default="", help="expected Common/SSDT.aml (default: from MU source)")
    ap.add_argument("--expect-sha256", default="", help="expected FD sha256 (required for fallback method)")
    ap.add_argument("--expect-size", type=int, default=3145728)
    ap.add_argument("--mu-src", default="", help="Mu source tree (default: env MU_SILICIUM_SRC, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--memmap-c", default="", help="explicit MemoryMapLib.c to parse (default: build tmp stack from pristine + patches)")
    ap.add_argument("--memmap-workdir", default=str(ROOT / "tmp/phase-fd9/memmap-harness"))
    ap.add_argument("--seed", action="store_true", help="corrupt CDSP SEC carve base +0x1000 in tmp copy (must FAIL)")
    ap.add_argument("--skip-memmap", action="store_true", help="tables+memmap parts only (skip GIC too)")
    ap.add_argument("--skip-gic", action="store_true", help="skip GIC/Mu PCD part (d)")
    ap.add_argument("--gic-workdir", default=str(ROOT / "tmp/phase-fd9/gic-harness"))
    args = ap.parse_args()
    if os.environ.get("FD9_SEED") == "1":
        args.seed = True

    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (locatable: {'yes' if (mu_src / MEMMAP_REL).is_file() else 'no'})")
    print("--- tables part (a) ---")
    rc = check_tables(args, mu_src)
    if rc != 0:
        # Table part failed hard (e.g. FD missing); still report memmap unless skipping.
        if not args.skip_memmap:
            check_memmap(args, mu_src)
        if not args.skip_memmap and not args.skip_gic:
            check_gic(args, mu_src)
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if not args.skip_memmap:
        check_memmap(args, mu_src)
    if not args.skip_memmap and not args.skip_gic:
        check_gic(args, mu_src)
    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED (no assert failures, but memmap stack could not be built/parsed)")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
