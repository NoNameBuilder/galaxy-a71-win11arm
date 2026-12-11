#!/usr/bin/env python3
"""FD10 firmware-volume audit harness (stdlib only, host-only).

Parses out/SILICIUM_UEFI-windows10.fd (3145728 B, sha256 in constants)
independently from bytes: outer FVMAIN_COMPACT header + 2 outer FFS,
GUIDED LZMA section (EE4E5898, FORMAT_ALONE) decompress, inner FVMAIN
header + FFS walk (GUID, size, sections, UI name, AcpiTables RAW
payloads). GenFv accounting reproduced as in scripts/test-fvsize.py:
  inner taken   = inner header len + sum(align8(FFS size))
  inner free    = FvLength - inner taken     (NumBlocks=0 slack, 0..4095)
  compact taken = outer header len + sum(align8(outer FFS size)) + 4096

Asserts (FD10 live):
- FD10 sha/size, outer+inner FV headers (_FVH sig, lengths), FVMAIN
  used/free and FVMAIN_COMPACT used/free exact (constants below),
  inner FFS count 95 and full module list printed.
- Delta vs FD9: DisplayReEnablerDxe BB137A47-96F3-4A7B-BFA3-BDBFF9678076
  GONE (fv-trim-fix), UiApp 462CAA21-7614-4503-836E-8AB6F4662331 present
  136288 B, DxeCore D6A2CB7F-6A18-4E2F-B43B-9920A733700A present 216112 B,
  and the ONLY size changes vs a parsed FD9 (or embedded FD9 constants
  when the FD9 file is absent): AcpiTables 19850->20234 B and first FFS
  FC510EE7-FFDC-11D4-BD41-0080C73C8881 1180->1164 B. No other anomaly.
- Raw-FD heap descriptors (FD10-REPORT.md method): b"DXE Heap\\x00" == 2
  and b"DXE Heap Upper" == 0 in the raw FD bytes. Permanent check.
  (Third substring hit for b"DXE Heap" is the SEC log string
  'Failed to Locate "DXE Heap" Memory Region!' — not counted above.)
- DSDT payload inside AcpiTables FFS == 16173 B sha256 a27d8bb2...:
  primary proof is iasl recompile of acpi/merged7/a71-merged7.dsl into
  tmp/phase-fd10fv/iasl-harness (cleaned up by this harness after the
  compare); tmp/phase-fd10/DSDT.aml snapshot compared when present;
  embedded size+sha asserted always (post-cleanup standalone PASS).
- FD11 headroom: FVMAIN_COMPACT free 1534496 B vs DWC3 host pair
  98304+40960=139264 B uncompressed worst case (acpi/DWC3-AUDIT.md);
  remaining 1395232 B > 0. patches/fd10fv-note.patch asserted NEGATIVE
  (zero hunks) citing these numbers.
- _FVH signature asserts on outer (offset 0x28) and inner FV headers.

FD9 file parsed + asserted exactly when present
(out/SILICIUM_UEFI-windows9.fd); when absent, embedded FD9 constants
(from FD9-REPORT.md / acpi/FVSIZE-AUDIT.md, re-verified against the
live file in this lane) are used for the delta arithmetic and the
absence is noted, not blocked.

Seed: --seed (or FD10FV_SEED=1) copies the FD to
tmp/phase-fd10fv/seed.fd, flips one byte at offset 0x28 (outer FV
header '_FVH' signature), then parses that seeded copy: sha256 and
_FVH signature asserts must FAIL, exit 1. Running --fd on any seeded
copy (e.g. a hand-flipped tmp copy) likewise FAILs exit 1.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (FD10 missing / unparseable).
"""
import argparse
import hashlib
import lzma
import os
import shutil
import struct
import subprocess
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
DISPLAY_GUID = "BB137A47-96F3-4A7B-BFA3-BDBFF9678076"
UIAPP_GUID = "462CAA21-7614-4503-836E-8AB6F4662331"
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
ACPI_GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"
FIRST_GUID = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"

FD10_SHA = "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
FD10_SIZE = 3145728
FD10_INNER_FVLEN, FD10_INNER_TAKEN, FD10_INNER_FREE = 9093120, 9090768, 2352
FD10_INNER_HDR, FD10_INNER_N, FD10_INNER_SUM = 120, 95, 9090361
FD10_COMPACT_TAKEN, FD10_COMPACT_FREE = 1611232, 1534496
FD10_OUTER_HDR, FD10_OUTER_N = 72, 2
FD10_SEC_SIZE, FD10_FVIMAGE_SIZE = 499640, 1107423
FD10_GUIDED_SIZE, FD10_COMP_LEN, FD10_BLOB_LEN, FD10_BLOB_BASE = 1107399, 1107375, 9093128, 8
FD10_UIAPP_SIZE, FD10_DXECORE_SIZE = 136288, 216112
FD10_ACPI_FFS, FD9_ACPI_FFS = 20234, 19850
FD10_FIRST_FFS, FD9_FIRST_FFS = 1164, 1180
FD10_DSDT_SIZE = 16173
FD10_DSDT_SHA = "a27d8bb262258dada2512dc43ba871367981fd6ac5b7a1acb5a9a7dd469aa56e"

# Embedded FD9 constants (fallback when FD9 file absent; FD9-REPORT.md +
# acpi/FVSIZE-AUDIT.md, live-parsed in this lane when file present).
FD9_SHA = "4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc"
FD9_INNER_FVLEN, FD9_INNER_TAKEN, FD9_INNER_FREE = 9162752, 9162688, 64
FD9_INNER_N, FD9_INNER_SUM = 96, 9162281
FD9_COMPACT_TAKEN, FD9_COMPACT_FREE = 1611776, 1533952
FD9_DISPLAY_SIZE = 72288
FD9_DSDT_SIZE = 15792
FD9_DSDT_SHA = "dab10e0d0b205f36834ebc421869f905921fdc60d5c06770a677113ca3f4eeb6"

DWC3_PAIR = 98304 + 40960  # 139264 B, acpi/DWC3-AUDIT.md Rennell pair PE sizes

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


def a8(x):
    return (x + 7) & ~7


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def resolve(p):
    p = Path(p)
    return p if p.is_absolute() else (Path.cwd() / p if (Path.cwd() / p).exists() or not (ROOT / p).exists() else ROOT / p)


def fv_header_start(blob, base):
    """(fvlen, first-file offset) from an FV header at base."""
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        return fvlen, a8(ea + esz)
    return fvlen, a8(base + hlen)


def walk_ffs(blob, base):
    """Walk FFS files in the FV at base (test-fvsize.py pattern)."""
    fvlen, start = fv_header_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name, secs, tables = "", [], {}
        q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            secs.append((st, ss))
            payload = blob[q + 4:q + ss]
            if st == 0x15:
                name = payload.decode("utf-16-le", "replace").rstrip("\x00")
            elif st == 0x19 and len(payload) >= 4:
                sig = payload[:4].decode("ascii", "ignore")
                if sig in ("APIC", "DBG2", "DSDT", "FACP", "FACS", "GTDT", "IORT", "PPTT", "SSDT", "CSRT", "MCFG") and sig not in tables:
                    tables[sig] = payload
            q = (q + ss + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "size": size, "name": name, "secs": secs, "tables": tables})
        p = a8(p + size)
    return rows, fvlen, start


def decompress_inner(fd_bytes):
    start = 0
    while True:
        i = fd_bytes.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            raise ValueError("FV_IMAGE GUID not found in FD")
        start = i + 1
        sec = i + 24
        size = int.from_bytes(fd_bytes[sec:sec + 3], "little")
        if fd_bytes[sec + 3] != 0x02 or fd_bytes[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        doff, = struct.unpack_from("<H", fd_bytes, sec + 20)
        comp = fd_bytes[sec + doff:sec + size]
        out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(comp)
        if out.find(b"_FVH") < 0 and b"_FVH" not in out[0:0x40]:
            # signature may itself be the seeded flip on inner copies;
            # accept decompressed blob anyway, signature assert decides.
            if len(out) < 0x40:
                continue
        return out, {"fvimage_off": i, "guided_size": size, "comp_len": len(comp),
                     "lzma_usize": struct.unpack_from("<Q", comp, 5)[0]}
    raise ValueError("unreachable")


def analyze(path):
    """Parse one FD. Returns dict or None (blocked reported)."""
    if not path.is_file():
        block(f"FD missing: {path}")
        return None
    fd = path.read_bytes()
    try:
        blob, info = decompress_inner(fd)
    except (ValueError, lzma.LZMAError, struct.error) as e:
        block(f"LZMA/FV extract failed for {path}: {e}")
        return None
    # Inner base: FV header starts 0x28 before its _FVH signature.
    # Locate via a plausible header instead of blind find so a flipped
    # signature still parses (and FAILs the signature assert below).
    base = None
    for cand in range(0, min(0x100, len(blob) - 0x28)):
        if blob[cand + 0x28:cand + 0x2C] == b"_FVH":
            base = cand
            break
    if base is None:
        base = 8  # known layout; signature assert will FAIL on seeded copy
    try:
        irows, ifvlen, istart = walk_ffs(blob, base)
        orows, ofvlen, ostart = walk_ffs(fd, 0)
    except (struct.error, IndexError) as e:
        block(f"FV header parse failed for {path}: {e}")
        return None
    inner_taken = (istart - base) + sum(a8(r["size"]) for r in irows)
    compact_taken = ostart + sum(a8(r["size"]) for r in orows) + 4096
    acpi = next((r for r in irows if r["guid"] == ACPI_GUID), None)
    return {"path": path, "fd": fd, "blob": blob, "info": info, "base": base,
            "irows": irows, "orows": orows, "ifvlen": ifvlen,
            "istart_rel": istart - base, "ostart": ostart, "ofvlen": ofvlen,
            "inner_taken": inner_taken, "inner_free": ifvlen - inner_taken,
            "compact_taken": compact_taken, "compact_free": ofvlen - compact_taken,
            "inner_sum": sum(r["size"] for r in irows),
            "outer_sig": fd[0x28:0x2C], "inner_sig": blob[base + 0x28:base + 0x2C],
            "acpi_tables": acpi["tables"] if acpi else {},
            "acpi_row": acpi}


def by_guid(rows, guid):
    return [r for r in rows if r["guid"] == guid]


def heap_counts(data):
    return data.count(b"DXE Heap\x00"), data.count(b"DXE Heap Upper")


def check_fd9(a9):
    print("--- FD9 embedded/live cross-check ---")
    check("FD9 sha256 == embedded", sha256(a9["fd"]) == FD9_SHA, sha256(a9["fd"])[:16])
    check("FD9 inner FvLength/taken/free == 9162752/9162688/64",
          (a9["ifvlen"], a9["inner_taken"], a9["inner_free"]) == (FD9_INNER_FVLEN, FD9_INNER_TAKEN, FD9_INNER_FREE),
          f"got {a9['ifvlen']}/{a9['inner_taken']}/{a9['inner_free']}")
    check("FD9 inner FFS count/sum == 96/9162281",
          len(a9["irows"]) == FD9_INNER_N and a9["inner_sum"] == FD9_INNER_SUM,
          f"got {len(a9['irows'])}/{a9['inner_sum']}")
    check("FD9 compact taken/free == 1611776/1533952",
          (a9["compact_taken"], a9["compact_free"]) == (FD9_COMPACT_TAKEN, FD9_COMPACT_FREE),
          f"got {a9['compact_taken']}/{a9['compact_free']}")
    disp = by_guid(a9["irows"], DISPLAY_GUID)
    check("FD9 DisplayReEnablerDxe present 72288 B (delta baseline)",
          len(disp) == 1 and disp[0]["size"] == FD9_DISPLAY_SIZE and disp[0]["name"] == "DisplayReEnablerDxe",
          f"{[(r['name'], r['size']) for r in disp]}")
    check("FD9 DSDT payload 15792 B sha dab10e0d...",
          len(a9["acpi_tables"].get("DSDT", b"")) == FD9_DSDT_SIZE
          and sha256(a9["acpi_tables"].get("DSDT", b"")) == FD9_DSDT_SHA)
    h0, hu = heap_counts(a9["fd"])
    check("FD9 raw heap counts DXE Heap\\0/DXE Heap Upper == 1/1 (method discriminates)",
          (h0, hu) == (1, 1), f"got {h0}/{hu}")


def check_fd10(a, a9):
    print("--- FD10 FVMAIN / FVMAIN_COMPACT (recomputed from bytes) ---")
    check("FD10 size == 3145728", len(a["fd"]) == FD10_SIZE, f"got {len(a['fd'])}")
    check("FD10 sha256 == recorded 11e99730...", sha256(a["fd"]) == FD10_SHA, sha256(a["fd"]))
    check("outer FV _FVH signature intact (offset 0x28)", a["outer_sig"] == b"_FVH", f"got {a['outer_sig']!r}")
    check("inner FV _FVH signature intact", a["inner_sig"] == b"_FVH", f"got {a['inner_sig']!r}")
    check("outer FV length == FD size", a["ofvlen"] == FD10_SIZE, f"got {a['ofvlen']}")
    check("outer header len == 72, outer FFS count == 2", a["ostart"] == FD10_OUTER_HDR and len(a["orows"]) == FD10_OUTER_N,
          f"hdr {a['ostart']} n {len(a['orows'])}")
    sec = by_guid(a["orows"], SEC_GUID)
    fvi = by_guid(a["orows"], str(FV_IMAGE_GUID).upper())
    check("SEC FFS 499640 B exact", len(sec) == 1 and sec[0]["size"] == FD10_SEC_SIZE,
          f"{[(r['guid'], r['size']) for r in sec]}")
    check("FV_IMAGE FFS 1107423 B exact", len(fvi) == 1 and fvi[0]["size"] == FD10_FVIMAGE_SIZE,
          f"{[(r['guid'], r['size']) for r in fvi]}")
    check("GUIDED size/comp len == 1107399/1107375",
          a["info"]["guided_size"] == FD10_GUIDED_SIZE and a["info"]["comp_len"] == FD10_COMP_LEN,
          f"got {a['info']['guided_size']}/{a['info']['comp_len']}")
    check("LZMA usize == blob len == 9093128",
          a["info"]["lzma_usize"] == len(a["blob"]) == FD10_BLOB_LEN,
          f"hdr {a['info']['lzma_usize']} blob {len(a['blob'])}")
    check("inner FV base == 8", a["base"] == FD10_BLOB_BASE, f"got {a['base']}")
    print(f"FD10-INNER fvlen={a['ifvlen']} hdr={a['istart_rel']} n={len(a['irows'])} sum={a['inner_sum']} taken={a['inner_taken']} free={a['inner_free']}")
    print(f"FD10-COMPACT fvlen={a['ofvlen']} taken_genfv={a['compact_taken']} free={a['compact_free']} (hdr+sum_align8+4096)")
    check("inner FvLength/header == 9093120/120", a["ifvlen"] == FD10_INNER_FVLEN and a["istart_rel"] == FD10_INNER_HDR,
          f"got {a['ifvlen']}/{a['istart_rel']}")
    check("inner FFS count == 95", len(a["irows"]) == FD10_INNER_N, f"got {len(a['irows'])}")
    check("inner FFS raw sum == 9090361", a["inner_sum"] == FD10_INNER_SUM, f"got {a['inner_sum']}")
    check("FVMAIN taken == 9090768, free == 2352", a["inner_taken"] == FD10_INNER_TAKEN and a["inner_free"] == FD10_INNER_FREE,
          f"taken {a['inner_taken']} free {a['inner_free']}")
    check("FVMAIN_COMPACT taken == 1611232, free == 1534496",
          a["compact_taken"] == FD10_COMPACT_TAKEN and a["compact_free"] == FD10_COMPACT_FREE,
          f"taken {a['compact_taken']} free {a['compact_free']}")
    aligned = all(r["off"] % 8 == 0 for r in a["irows"]) and all(r["size"] >= 24 for r in a["irows"])
    check("all inner FFS 8-aligned offsets, size>=24 (no walk anomalies)", aligned)
    print("--- FD10 inner FFS list (95) ---")
    for r in a["irows"]:
        print(f"FFS {r['guid']} {r['size']:8d} {r['name']!r} off={r['off']:#x}")

    print("--- FD10 module asserts / delta vs FD9 ---")
    check("DisplayReEnablerDxe GONE in FD10 (GUID absent from FFS walk)",
          not by_guid(a["irows"], DISPLAY_GUID))
    check("DisplayReEnablerDxe UI string absent in decompressed FV blob",
          "DisplayReEnablerDxe".encode("utf-16le") not in a["blob"])
    ui = by_guid(a["irows"], UIAPP_GUID)
    check("UiApp present exact 136288 B", len(ui) == 1 and ui[0]["size"] == FD10_UIAPP_SIZE and ui[0]["name"] == "UiApp",
          f"{[(r['name'], r['size']) for r in ui]}")
    core = by_guid(a["irows"], DXECORE_GUID)
    check("DxeCore present GUID D6A2CB7F-... 216112 B", len(core) == 1 and core[0]["size"] == FD10_DXECORE_SIZE and core[0]["name"] == "DxeCore",
          f"{[(r['name'], r['size']) for r in core]}")
    acpi = by_guid(a["irows"], ACPI_GUID)
    check("AcpiTables FFS 20234 B exact", len(acpi) == 1 and acpi[0]["size"] == FD10_ACPI_FFS and acpi[0]["name"] == "AcpiTables",
          f"{[(r['name'], r['size']) for r in acpi]}")
    first = by_guid(a["irows"], FIRST_GUID)
    check("first FFS FC510EE7-... 1164 B exact (FD9 1180 B)", len(first) == 1 and first[0]["size"] == FD10_FIRST_FFS,
          f"{[(r['name'], r['size']) for r in first]}")

    if a9 is not None:
        d9 = {r["guid"]: r for r in a9["irows"]}
        d10 = {r["guid"]: r for r in a["irows"]}
        check("FD10-only modules == {} (none added)", set(d10) - set(d9) == set(),
              f"got {sorted(set(d10) - set(d9))}")
        check("FD9-only modules == {DisplayReEnablerDxe} exactly",
              set(d9) - set(d10) == {DISPLAY_GUID},
              f"got {sorted(set(d9) - set(d10))}")
        changed = {g: (d9[g]["size"], d10[g]["size"]) for g in d9.keys() & d10.keys() if d9[g]["size"] != d10[g]["size"]}
        check("size-changed modules exactly {AcpiTables 19850->20234, FC510EE7 1180->1164}",
              changed == {ACPI_GUID: (FD9_ACPI_FFS, FD10_ACPI_FFS), FIRST_GUID: (FD9_FIRST_FFS, FD10_FIRST_FFS)},
              f"got {changed}")
        renamed = [g for g in d9.keys() & d10.keys() if d9[g]["name"] != d10[g]["name"]]
        check("no module renamed vs FD9", renamed == [], f"got {renamed}")
        t9, t10 = a9["acpi_tables"], a["acpi_tables"]
        check("ACPI table set FD10 == FD9 (9 sigs)", set(t10) == set(t9) == {"APIC", "DBG2", "DSDT", "FACP", "FACS", "GTDT", "IORT", "PPTT", "SSDT"},
              f"fd10 {sorted(t10)} fd9 {sorted(t9)}")
        diff = sorted(s for s in t9.keys() & t10.keys() if t9[s] != t10[s])
        check("ACPI tables byte-identical except DSDT vs FD9", diff == ["DSDT"], f"diff {diff}")
    else:
        print("note: FD9 artifact absent; delta uses embedded FD9 constants (fallback)")
        check("embedded delta arithmetic: 9162688-72288+384-16 == FD10 taken 9090768",
              FD9_INNER_TAKEN - FD9_DISPLAY_SIZE + (FD10_ACPI_FFS - FD9_ACPI_FFS) + (FD10_FIRST_FFS - FD9_FIRST_FFS) == a["inner_taken"] == FD10_INNER_TAKEN)
        check("embedded FD9 delta: count 96-1(Display) == FD10 95", FD9_INNER_N - 1 == len(a["irows"]))

    print("--- heap descriptors (raw FD, FD10-REPORT method) ---")
    h0, hu = heap_counts(a["fd"])
    check('raw FD b"DXE Heap\\x00" count == 2', h0 == 2, f"got {h0}")
    check('raw FD b"DXE Heap Upper" count == 0', hu == 0, f"got {hu}")
    return a["acpi_tables"].get("DSDT")


def check_dsdt(args, dsdt):
    print("--- DSDT proof (merged7) ---")
    check("DSDT payload present in FD10 AcpiTables", dsdt is not None)
    if dsdt is None:
        return
    check("DSDT size == 16173", len(dsdt) == FD10_DSDT_SIZE, f"got {len(dsdt)}")
    check("DSDT sha256 == a27d8bb2... (embedded)", sha256(dsdt) == FD10_DSDT_SHA, sha256(dsdt))
    snap = resolve(args.dsdt_snapshot)
    if snap.is_file():
        sb = snap.read_bytes()
        check("DSDT == tmp/phase-fd10/DSDT.aml snapshot (16173 B)", sb == dsdt,
              f"snapshot {len(sb)}B sha={sha256(sb)[:16]} vs fd {sha256(dsdt)[:16]}")
    else:
        print(f"note: DSDT snapshot absent ({snap}); embedded+iasl proof stands")
    # Primary living proof: recompile merged7 DSL; clean workdir after.
    dsl = resolve(args.merged7_dsl)
    if args.skip_iasl or not dsl.is_file() or not shutil.which("iasl"):
        print(f"note: iasl recompile skipped (skip={args.skip_iasl} dsl_present={dsl.is_file()} iasl={shutil.which('iasl')}); embedded sha + snapshot (if any) stand")
        return
    work = Path(args.iasl_workdir)
    if not work.is_absolute():
        work = ROOT / work
    # ponytail: iasl needs a real prefix path; compile, compare, delete.
    try:
        if work.exists():
            shutil.rmtree(work)
        work.mkdir(parents=True, exist_ok=True)
        r = subprocess.run(["iasl", "-p", str(work / "DSDT"), str(dsl)],
                           capture_output=True, text=True, timeout=120)
        aml = work / "DSDT.aml"
        if r.returncode == 0 and aml.is_file():
            compiled = aml.read_bytes()
            check("iasl(acpi/merged7/a71-merged7.dsl) == FD10 DSDT payload (16173 B)",
                  compiled == dsdt, f"compiled {len(compiled)}B sha={sha256(compiled)[:16]}")
            print("method: DSDT proof = iasl recompile of merged7 DSL in tmp/phase-fd10fv/iasl-harness "
                  "(removed after compare) == FD payload; snapshot compared above when present; embedded sha always asserted")
        else:
            block(f"iasl merged7 compile failed rc={r.returncode}")
    finally:
        if work.exists():
            shutil.rmtree(work, ignore_errors=True)
        # leave tmp/phase-fd10fv absent when empty (post-cleanup PASS stays clean)
        try:
            work.parent.rmdir()
        except OSError:
            pass


def check_headroom(args, a):
    print("--- FD11 headroom (DWC3 host pair) ---")
    check("FVMAIN_COMPACT free == 1534496", a["compact_free"] == FD10_COMPACT_FREE, f"got {a['compact_free']}")
    check("DWC3 pair worst case 98304+40960 == 139264", DWC3_PAIR == 139264)
    check("compact free - pair == 1395232 > 0 (uncompressed worst case fits)",
          a["compact_free"] - DWC3_PAIR == 1395232 and a["compact_free"] - DWC3_PAIR > 0,
          f"free {a['compact_free']} pair {DWC3_PAIR} remaining {a['compact_free'] - DWC3_PAIR}")
    check("inner free 2352 is auto-size slack only (0<=free<4096)",
          0 <= a["inner_free"] < 4096, f"free {a['inner_free']} (FVMAIN total auto-grows, NumBlocks=0)")
    # Optional FDF rule check when Mu tree locatable (note-only otherwise).
    mu_src = resolve_mu_src(args.mu_src)
    fdf = mu_src / "Platforms/Samsung/a71Pkg/a71.fdf"
    if fdf.is_file():
        txt = fdf.read_text(errors="ignore")
        check("a71.fdf FVMAIN NumBlocks=0 auto-size rule present",
              "BlockSize          = 0x1000" in txt and "NumBlocks          = 0" in txt)
    else:
        print(f"note: a71.fdf not locatable under Mu source ({mu_src}); auto-size rule from acpi/FVSIZE-AUDIT.md stands")
    p = resolve(args.patch)
    if not p.is_file():
        block(f"patch missing: {p}")
        return
    txt = p.read_text(errors="ignore")
    check("patch fd10fv-note.patch is NEGATIVE zero-hunk",
          "NEGATIVE" in txt and "--- a/" not in txt and "+++ b/" not in txt and "@@" not in txt)
    for tok in ("1534496", "139264", "1395232", "9090768", "2352"):
        check(f"patch cites {tok}", tok in txt)


def resolve_mu_src(arg):
    if arg:
        return Path(arg)
    if os.environ.get("MU_SILICIUM_SRC"):
        return Path(os.environ["MU_SILICIUM_SRC"])
    cfg = ROOT / "config/a71.env"
    if cfg.is_file():
        for line in cfg.read_text().splitlines():
            s = line.strip()
            if s.startswith("MU_SILICIUM_SRC="):
                return Path(s.split("=", 1)[1].strip())
    return Path("/home/signalss/a71/uefi")


def apply_seed(args):
    """Copy FD to tmp/phase-fd10fv/seed.fd, flip outer FV header byte. Returns seeded path or None."""
    src = resolve(args.fd)
    if not src.is_file():
        block(f"seed source FD missing: {src}")
        return None
    seed_path = Path(args.seed_fd)
    if not seed_path.is_absolute():
        seed_path = ROOT / seed_path
    allowed = (ROOT / "tmp/phase-fd10fv").resolve()
    if allowed not in seed_path.resolve().parents and seed_path.resolve() != allowed:
        block(f"seed path must be under tmp/phase-fd10fv/: {seed_path}")
        return None
    data = bytearray(src.read_bytes())
    if len(data) < 0x2C:
        block("FD too short to seed")
        return None
    data[0x28] ^= 0xFF  # '_' of outer FV _FVH signature at 0x28
    seed_path.parent.mkdir(parents=True, exist_ok=True)
    seed_path.write_bytes(data)
    print(f"SEED applied: flipped byte at offset 0x28 (outer FV header _FVH signature) in tmp copy {seed_path}")
    return seed_path


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows10.fd"))
    ap.add_argument("--fd9", default=str(ROOT / "out/SILICIUM_UEFI-windows9.fd"))
    ap.add_argument("--skip-fd9", action="store_true", help="force embedded FD9 fallback")
    ap.add_argument("--merged7-dsl", default=str(ROOT / "acpi/merged7/a71-merged7.dsl"))
    ap.add_argument("--dsdt-snapshot", default=str(ROOT / "tmp/phase-fd10/DSDT.aml"))
    ap.add_argument("--patch", default=str(ROOT / "patches/fd10fv-note.patch"))
    ap.add_argument("--skip-iasl", action="store_true")
    ap.add_argument("--iasl-workdir", default=str(ROOT / "tmp/phase-fd10fv/iasl-harness"))
    ap.add_argument("--mu-src", default="")
    ap.add_argument("--seed", action="store_true", help="flip byte in tmp FD copy FV header, must FAIL exit 1")
    ap.add_argument("--seed-fd", default=str(ROOT / "tmp/phase-fd10fv/seed.fd"))
    args = ap.parse_args()
    if os.environ.get("FD10FV_SEED") == "1":
        args.seed = True

    if args.seed:
        seeded = apply_seed(args)
        if seeded is None:
            print("RESULT: BLOCKED (seed copy failed)")
            return 2
        args.fd = str(seeded)

    print(f"FD10: {args.fd}")
    a = analyze(resolve(args.fd))
    if a is None:
        print("RESULT: BLOCKED (FD10 parse failed)")
        return 2

    a9 = None
    fd9_path = resolve(args.fd9)
    if args.skip_fd9:
        print("note: FD9 live parse skipped (--skip-fd9); embedded FD9 fallback")
    elif fd9_path.is_file():
        a9 = analyze(fd9_path)
        if a9 is not None:
            check_fd9(a9)
    else:
        print(f"note: FD9 artifact absent ({fd9_path}); embedded FD9 constants fallback")

    dsdt = check_fd10(a, a9)
    check_dsdt(args, dsdt)
    check_headroom(args, a)

    if fails:
        print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
        return 1
    if blocked:
        print("RESULT: BLOCKED (no assert failures, missing input)")
        return 2
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
