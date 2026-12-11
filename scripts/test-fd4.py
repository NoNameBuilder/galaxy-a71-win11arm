#!/usr/bin/env python3
"""Verify Windows FD v4: FD3 stack + merged2 DSDT.

Part (a) tables (adapted from scripts/test-fd3.py, primary method):
locate FVMAIN_COMPACT's GUIDED LZMA section in the FD (FV_IMAGE GUID
9E21FD93-..., EE4E5898 LZMA GUID), decompress with stdlib lzma, find the
AcpiTables FFS (GUID 7E374E25-8E01-4FEE-87F2-390C23C606CD), walk RAW
sections keyed by ACPI signature, compare size+sha256 of all 9 tables
(DSDT recompiled on demand from acpi/merged2/a71-merged2.dsl to tmp if
absent, moorea-fixed APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT, Common/SSDT.aml
from the Mu source tree) against the FD payloads. CSRT/MCFG must be
absent. Fallback (build-tree FFS sections) accepted only when
--expect-sha256 ties it to the FD hash, as in test-fd3.py. Running
against FD3/FD2 artifacts must FAIL the DSDT checks (merged v1 there).

Part (b) memmap (stack reconstruction, stdlib only): copy pristine
MemoryMapLib.c from the Mu source tree, apply patches/a71pkg-memmap-msa
then patches/a71pkg-memmap-fwregions (plus a71pkg-memmap-stackfix if
present) in tmp, parse gMemoryDescriptor[] ranges, assert the DXE heap
partition is exactly the MEMMAP-FW 5 segments with the WLAN MSA Reserv
subrange present, and the modem range sits inside the stock PIL Reserved
entry (no Conv cover). The modem comment-only patch changes no
descriptor and is not applied here. --memmap-c PATH parses an explicit
C file instead of building the tmp stack. --seed (or FD4_SEED=1)
corrupts the PIL ADSP segment base (+0x1000) in the tmp-patched copy;
part (b) must FAIL.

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
PATCH_STACKFIX = ROOT / "patches/a71pkg-memmap-stackfix.patch"
PATCH_FD4_STACKFIX = ROOT / "patches/a71pkg-fd4-stackfix.patch"
DEFAULT_MU_SRC = Path("/home/signalss/a71/uefi")

HEAP_BASE, HEAP_SIZE = 0x97700000, 0x04500000
HEAP_END = HEAP_BASE + HEAP_SIZE
FD_BASE, FD_SIZE = 0x9FC00000, 0x00300000
DISP_BASE, DISP_SIZE = 0x9C000000, 0x01800000
PILRES_BASE, PILRES_SIZE = 0x8AB00000, 0x0CB00000
MODEM_BASE, MODEM_SIZE = 0x8D000000, 0x08C00000
MAX_DESCRIPTORS = 128

# MEMMAP-FW final heap partition (acpi/MEMMAP-FW-AUDIT.md section 2):
# (name, base, size, hob, rtype, mtype)
EXPECTED_HEAP = [
    ("PIL CDSP Heap Tail", 0x97700000, 0x00800000, "AddMem", "MEM_RES", "Reserv"),
    ("PIL ADSP",           0x97F00000, 0x02800000, "AddMem", "MEM_RES", "Reserv"),
    ("WLAN MSA",           0x9A700000, 0x00180000, "AddMem", "MEM_RES", "Reserv"),
    ("PIL NPU",            0x9A880000, 0x00080000, "AddMem", "MEM_RES", "Reserv"),
    ("DXE Heap Upper",     0x9A900000, 0x01300000, "AddMem", "SYS_MEM", "Conv"),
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
        build_dir = args.build_dir or str(ROOT / "tmp/phase-fd4/uefi/Build")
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


def apply_seed(text):
    old, new = '"PIL ADSP", 0x97F00000', '"PIL ADSP", 0x97F01000'
    if text.count(old) != 1:
        block(f"seed target found {text.count(old)}x, want 1")
        return text
    print("SEED applied: PIL ADSP base 0x97F00000 -> 0x97F01000")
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
    patches = [PATCH_MSA, PATCH_FW]
    if PATCH_STACKFIX.is_file():
        patches.append(PATCH_STACKFIX)
    if PATCH_FD4_STACKFIX.is_file():
        patches.append(PATCH_FD4_STACKFIX)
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
    check("descriptor count == 75 and <= 128", len(descs) == 75 and len(descs) <= MAX_DESCRIPTORS,
          f"count={len(descs)} limit={MAX_DESCRIPTORS}")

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
    check("heap segment count == 5", len(heap_segs) == 5, f"count={len(heap_segs)}")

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


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows4.fd"))
    ap.add_argument("--dsdt-aml", default=str(ROOT / "tmp/phase-fd4/DSDT.aml"))
    ap.add_argument("--merged-dsl", default=str(ROOT / "acpi/merged2/a71-merged2.dsl"))
    ap.add_argument("--moorea-fixed-dir", default=str(ROOT / "acpi/moorea-fixed"))
    ap.add_argument("--build-dir", default="", help="EDK2 Build dir (fallback method only)")
    ap.add_argument("--ssdt-aml", default="", help="expected Common/SSDT.aml (default: from MU source)")
    ap.add_argument("--expect-sha256", default="", help="expected FD sha256 (required for fallback method)")
    ap.add_argument("--expect-size", type=int, default=3145728)
    ap.add_argument("--mu-src", default="", help="Mu source tree (default: env MU_SILICIUM_SRC, else config, else /home/signalss/a71/uefi)")
    ap.add_argument("--memmap-c", default="", help="explicit MemoryMapLib.c to parse (default: build tmp stack from pristine + patches)")
    ap.add_argument("--memmap-workdir", default=str(ROOT / "tmp/phase-fd4/memmap-harness"))
    ap.add_argument("--seed", action="store_true", help="corrupt PIL ADSP segment base +0x1000 in tmp copy (must FAIL)")
    ap.add_argument("--skip-memmap", action="store_true", help="tables part only")
    args = ap.parse_args()
    if os.environ.get("FD4_SEED") == "1":
        args.seed = True

    mu_src, mu_label = resolve_mu_src(args.mu_src)
    print(f"mu-src source: {mu_label} (locatable: {'yes' if (mu_src / MEMMAP_REL).is_file() else 'no'})")
    print("--- tables part (a) ---")
    rc = check_tables(args, mu_src)
    if rc != 0:
        # Table part failed hard (e.g. FD missing); still report memmap unless skipping.
        if not args.skip_memmap:
            check_memmap(args, mu_src)
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if not args.skip_memmap:
        check_memmap(args, mu_src)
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
