#!/usr/bin/env python3
"""FV size audit harness: independently recompute FD8 FVMAIN /
FVMAIN_COMPACT free bytes from FD bytes (stdlib only, own parser).

Method (adapted from scripts/test-fd8.py, not imported): locate the
FV_IMAGE FFS (9E21FD93-9C72-4C15-8C4B-E77F1DB2D792) in the outer
FVMAIN_COMPACT FV, take its GUIDED section (EE4E5898 LZMA), decompress
with stdlib lzma FORMAT_ALONE, walk inner FVMAIN FFS headers (GUID,
size, UI/PE32/DEPEX/RAW sections, 8-aligned starts). GenFv accounting
reproduced from bytes:
  inner taken  = FV header length + sum(align8(FFS size))
  inner free   = FvLength - taken            (NumBlocks=0 auto-size slack)
  compact taken= outer header length + sum(align8(outer FFS size)) + 4096
  compact free = FD size - compact taken
(the +4096 compact term is the constant GenFv-taken offset verified
against FD5..FD9 build logs; physical last-file end is printed too).

Asserts FD8 size/sha, recomputed used/free at both levels, 94 inner
FFS, the 5 UNUSED-BLOAT files by exact GUID+name+size (total
1282624 B), DisplayReEnablerDxe absent in FD8, no DEPEX section in
FD8 references a bloat GUID or FormBrowser2/Ex2, FDF NumBlocks=0
auto-size rule, merged5->merged6 DSDT delta (+294 B, from FD8/FD9
AcpiTables RAW payloads), and the NEGATIVE reclaim patch headroom
math. When out/SILICIUM_UEFI-windows9.fd is present it is parsed and
asserted exactly (DisplayReEnablerDxe FFS 72288 B, FVMAIN total
9162752 B used 9162688 B free 64 B, compact taken 1611776 B free
1533952 B) — empirical proof the addition fits with no reclaim.

--seed flips one byte of the SetupBrowser FFS GUID in the
decompressed FD8 blob (in memory only); the bloat GUID assert must
FAIL. Exit: 0 PASS, 1 FAIL, 2 BLOCKED (missing input).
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
ACPI_GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"
FORMBROWSER2 = uuid.UUID("B9D4C360-BCFB-4F9B-9298-53C136982258").bytes_le
FORMBROWSEREX2 = uuid.UUID("A770C357-B693-4E6D-A6CF-D21C72550B0B").bytes_le

FD8_SHA = "eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4"
FD8_SIZE = 3145728
FD8_INNER_FVLEN, FD8_INNER_TAKEN, FD8_INNER_FREE = 8953856, 8952776, 1080
FD8_INNER_HDR, FD8_INNER_N, FD8_INNER_SUM = 120, 94, 8952373
FD8_COMPACT_TAKEN, FD8_COMPACT_FREE = 1597000, 1548728
FD8_OUTER_HDR = 72
FD8_SECFILE, FD8_SEC_SIZE = "9AFFB503-E643-4141-8B90-17E8588B1D35", 499640
FD8_FVIMAGE_SIZE, FD8_GUIDED_SIZE, FD8_COMP_LEN = 1093191, 1093167, 1093143
FD8_BLOB_LEN, FD8_BLOB_BASE = 8953864, 8
BLOAT = [
    ("EBF342FE-B1D3-4EF8-957C-8048606FF671", "SetupBrowser", 162438),
    ("CC680C97-94CE-4C09-A377-4BED5E6E9CB9", "UFPLoader", 75316),
    ("643D4788-63C8-40D2-BD7A-6842E66850D1", "ufpdevicefw", 443974),
    ("FB14ECD8-9432-48B8-A692-AE4BC19D568B", "MassStorage", 349752),
    ("1201F964-E3D0-C840-AED1-C46C3391DC43", "MassStorage.bmp", 251144),
]
BLOAT_TOTAL, BLOAT_ALIGN8 = 1282624, 1282632
FD8_DSDT_SIZE = 15498
FD8_DSDT_SHA = "99ba947dcae27e08d530cfeadd4c98036ffb0cfb5fa9c932f02b66869e2e9e37"
FD8_ACPI_FFS = 19558

FD9_SHA = "4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc"
FD9_INNER_FVLEN, FD9_INNER_TAKEN, FD9_INNER_FREE = 9162752, 9162688, 64
FD9_INNER_N = 96
FD9_COMPACT_TAKEN, FD9_COMPACT_FREE = 1611776, 1533952
FD9_DISPLAY_SIZE, FD9_DISPLAY_PE = 72288, 72192
FD9_UIAPP_GUID, FD9_UIAPP_SIZE = "462CAA21-7614-4503-836E-8AB6F4662331", 136288
FD9_DSDT_SIZE = 15792
FD9_DSDT_SHA = "dab10e0d0b205f36834ebc421869f905921fdc60d5c06770a677113ca3f4eeb6"
FD9_ACPI_FFS = 19850
DSDT_DELTA = 294
MERGED5_DSL_SHA, MERGED5_DSL_SIZE = "7aca8f76d80cb08890f60eb1edaf2b4041c58982dfbd397250dcbd180ca1044a", 143804
MERGED6_DSL_SHA, MERGED6_DSL_SIZE = "428b5937c2ab305560e42d3512bdaffc411da2c9237eb7b1d0cfca12c3b142f8", 150023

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
    """Walk FFS files in the FV at base. Returns (rows, fvlen, start)."""
    fvlen, start = fv_header_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name, secs, depex, dsdt = "", [], b"", None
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
            elif st == 0x13:
                depex = payload
            elif st == 0x19 and payload[:4] == b"DSDT":
                dsdt = payload
            q = (q + ss + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "size": size, "name": name, "secs": secs,
                     "depex": depex, "dsdt": dsdt})
        p = a8(p + size)
    return rows, fvlen, start


def decompress_inner(fd_bytes):
    """Return (inner_blob, info-dict) via the FV_IMAGE GUIDED LZMA section."""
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
        if out.find(b"_FVH") < 0:
            continue
        return out, {"fvimage_off": i, "guided_size": size,
                     "data_off": doff, "comp_len": len(comp),
                     "lzma_usize": struct.unpack_from("<Q", comp, 5)[0]}


def analyze(path, seed=False):
    """Parse one FD. Returns dict or None (blocked already reported)."""
    if not path.is_file():
        block(f"FD missing: {path}")
        return None
    fd = path.read_bytes()
    try:
        blob, info = decompress_inner(fd)
    except (ValueError, lzma.LZMAError) as e:
        block(f"LZMA/FV extract failed for {path}: {e}")
        return None
    if seed:
        # GUID byte-flip: corrupt first byte of the SetupBrowser FFS
        # GUID in the in-memory blob. The exact-GUID bloat assert
        # below must then FAIL (harness discrimination proof).
        needle = uuid.UUID(BLOAT[0][0]).bytes_le
        j = blob.find(needle)
        if j < 0:
            block("seed target SetupBrowser GUID not found in blob")
            return None
        blob = bytearray(blob)
        blob[j] ^= 0xFF
        blob = bytes(blob)
        print(f"SEED applied: byte-flip at SetupBrowser GUID blob offset {j:#x}")
    base = blob.find(b"_FVH") - 0x28
    irows, ifvlen, istart = walk_ffs(blob, base)
    orows, ofvlen, ostart = walk_ffs(fd, 0)
    inner_taken = (istart - base) + sum(a8(r["size"]) for r in irows)
    compact_taken = ostart + sum(a8(r["size"]) for r in orows) + 4096
    return {"path": path, "fd": fd, "blob": blob, "info": info, "base": base,
            "irows": irows, "orows": orows, "ifvlen": ifvlen,
            "istart_rel": istart - base, "ostart": ostart, "ofvlen": ofvlen,
            "inner_taken": inner_taken, "inner_free": ifvlen - inner_taken,
            "compact_taken": compact_taken, "compact_free": ofvlen - compact_taken,
            "inner_sum": sum(r["size"] for r in irows)}


def by_guid(rows, guid):
    return [r for r in rows if r["guid"] == guid]


def check_fd8(a, args):
    print("--- FD8 recomputation (from FD bytes) ---")
    check("FD8 size == 3145728", len(a["fd"]) == FD8_SIZE, f"got {len(a['fd'])}")
    check("FD8 sha256 == recorded", sha256(a["fd"]) == FD8_SHA, sha256(a["fd"]))
    check("outer FV length == FD size", a["ofvlen"] == FD8_SIZE, f"got {a['ofvlen']}")
    check("outer header len == 72", a["ostart"] == FD8_OUTER_HDR, f"got {a['ostart']}")
    check("outer FFS count == 2 (SEC + FV_IMAGE)", len(a["orows"]) == 2,
          f"got {len(a['orows'])}")
    sec = by_guid(a["orows"], FD8_SECFILE)
    check("SEC FFS exact", len(sec) == 1 and sec[0]["size"] == FD8_SEC_SIZE,
          f"{[(r['guid'], r['size']) for r in sec]}")
    fvi = by_guid(a["orows"], str(FV_IMAGE_GUID).upper())
    check("FV_IMAGE FFS size == 1093191", len(fvi) == 1 and fvi[0]["size"] == FD8_FVIMAGE_SIZE,
          f"{[(r['guid'], r['size']) for r in fvi]}")
    check("GUIDED section size == 1093167", a["info"]["guided_size"] == FD8_GUIDED_SIZE,
          f"got {a['info']['guided_size']}")
    check("LZMA compressed len == 1093143", a["info"]["comp_len"] == FD8_COMP_LEN,
          f"got {a['info']['comp_len']}")
    check("LZMA header usize == blob len == 8953864",
          a["info"]["lzma_usize"] == len(a["blob"]) == FD8_BLOB_LEN,
          f"hdr {a['info']['lzma_usize']} blob {len(a['blob'])}")
    check("inner FV base == 8 (8B prefix before FV header)", a["base"] == FD8_BLOB_BASE,
          f"got {a['base']}")
    print(f"FD8-INNER fvlen={a['ifvlen']} hdr={a['istart_rel']} n={len(a['irows'])} "
          f"sum={a['inner_sum']} taken={a['inner_taken']} free={a['inner_free']}")
    print(f"FD8-COMPACT fvlen={a['ofvlen']} taken_genfv={a['compact_taken']} "
          f"free={a['compact_free']} (hdr+sum_align8+4096)")
    check("inner FvLength == 8953856", a["ifvlen"] == FD8_INNER_FVLEN, f"got {a['ifvlen']}")
    check("inner header len == 120", a["istart_rel"] == FD8_INNER_HDR, f"got {a['istart_rel']}")
    check("inner FFS count == 94", len(a["irows"]) == FD8_INNER_N, f"got {len(a['irows'])}")
    check("inner FFS raw sum == 8952373", a["inner_sum"] == FD8_INNER_SUM, f"got {a['inner_sum']}")
    check("inner taken (recomputed) == 8952776", a["inner_taken"] == FD8_INNER_TAKEN,
          f"got {a['inner_taken']}")
    check("inner free (recomputed) == 1080", a["inner_free"] == FD8_INNER_FREE,
          f"got {a['inner_free']}")
    check("compact taken (recomputed) == 1597000", a["compact_taken"] == FD8_COMPACT_TAKEN,
          f"got {a['compact_taken']}")
    check("compact free (recomputed) == 1548728", a["compact_free"] == FD8_COMPACT_FREE,
          f"got {a['compact_free']}")

    print("--- FD8 UNUSED-BLOAT (exact GUID+name+size) ---")
    total = atotal = 0
    for guid, name, size in BLOAT:
        hit = by_guid(a["irows"], guid)
        ok = len(hit) == 1 and hit[0]["name"] == name and hit[0]["size"] == size
        check(f"bloat {name} {guid} {size}B present", ok,
              f"got {[(r['name'], r['size']) for r in hit]}")
        if hit:
            total += hit[0]["size"]
            atotal += a8(hit[0]["size"])
    check("bloat raw total == 1282624", total == BLOAT_TOTAL, f"got {total}")
    check("bloat 8-aligned total == 1282632", atotal == BLOAT_ALIGN8, f"got {atotal}")
    check("DisplayReEnablerDxe absent in FD8", not by_guid(a["irows"], DISPLAY_GUID))

    bloat_guid_bytes = [uuid.UUID(g).bytes_le for g, _, _ in BLOAT]
    depex_hits = []
    for r in a["irows"]:
        if FORMBROWSER2 in r["depex"] or FORMBROWSEREX2 in r["depex"]:
            depex_hits.append((r["name"], "FormBrowser"))
        for gb in bloat_guid_bytes:
            if gb in r["depex"]:
                depex_hits.append((r["name"], "bloatGUID"))
    check("FD8 DEPEX scan: zero FormBrowser2/Ex2 or bloat-GUID references",
          not depex_hits, f"hits={depex_hits}")

    acpi = by_guid(a["irows"], ACPI_GUID)
    ok = len(acpi) == 1 and acpi[0]["size"] == FD8_ACPI_FFS and acpi[0]["dsdt"] is not None \
        and len(acpi[0]["dsdt"]) == FD8_DSDT_SIZE and sha256(acpi[0]["dsdt"]) == FD8_DSDT_SHA
    check("FD8 AcpiTables FFS + DSDT payload exact (19558 B / DSDT 15498 B)",
          ok, f"{[(r['size'], len(r['dsdt']) if r['dsdt'] else None) for r in acpi]}")
    return acpi[0]["dsdt"] if acpi else None


def check_fdf_autosize(mu_src):
    print("--- FDF auto-size rule (pristine Mu tree, read-only) ---")
    fdf = mu_src / "Platforms/Samsung/a71Pkg/a71.fdf"
    if not fdf.is_file():
        block(f"a71.fdf not locatable under Mu source: {fdf}")
        return
    txt = fdf.read_text(errors="ignore")
    check("FVMAIN BlockSize=0x1000 + NumBlocks=0 (auto-sized)",
          "BlockSize          = 0x1000" in txt and "NumBlocks          = 0" in txt
          and "This FV gets compressed so make it just big enough" in txt)
    check("FD region fixed at $(FD_SIZE) = FVMAIN_COMPACT cap",
          "0x00000000|$(FD_SIZE)" in txt and "FV = FVMAIN_COMPACT" in txt)
    check("FVMAIN_COMPACT carries FVMAIN as LZMA GUIDED section",
          "SECTION GUIDED EE4E5898-3914-4259-9D6E-DC7BD79403CF" in txt
          and "SECTION FV_IMAGE = FVMAIN" in txt)


def check_merged6(args, fd8_dsdt, fd9_dsdt):
    print("--- merged5 -> merged6 DSDT growth ---")
    dsl6 = None
    for label, rel, sha, size in [
            ("merged5", "acpi/merged5/a71-merged5.dsl", MERGED5_DSL_SHA, MERGED5_DSL_SIZE),
            ("merged6", "acpi/merged6/a71-merged6.dsl", MERGED6_DSL_SHA, MERGED6_DSL_SIZE)]:
        p = ROOT / rel
        if not p.is_file():
            # DSL trees were removed from acpi/ by a later lane after
            # FD8/FD9 were built; the FD payload asserts above remain
            # authoritative. Absence is noted, not blocked.
            print(f"note: {label} DSL absent ({rel}); FD payload asserts stand")
            continue
        d = p.read_bytes()
        if label == "merged6":
            dsl6 = p
        check(f"{label} DSL size+sha exact", len(d) == size and sha256(d) == sha,
              f"{len(d)}B sha={sha256(d)[:16]}")
    if fd8_dsdt is not None and fd9_dsdt is not None:
        check("DSDT delta FD9(merged6) - FD8(merged5) == +294 B",
              len(fd9_dsdt) - len(fd8_dsdt) == DSDT_DELTA,
              f"{len(fd8_dsdt)} -> {len(fd9_dsdt)}")
    # Optional: recompile merged6 DSL with iasl and compare to FD9 payload.
    if fd9_dsdt is None or dsl6 is None or args.skip_iasl or not shutil.which("iasl"):
        print("note: iasl recompile skipped (no FD9 DSDT / no merged6 DSL / --skip-iasl / no iasl)")
        return
    work = ROOT / "tmp/phase-fvsize/merged6-harness"
    work.mkdir(parents=True, exist_ok=True)
    r = subprocess.run(["iasl", "-p", str(work / "DSDT"), str(dsl6)],
                       capture_output=True, text=True, timeout=120)
    aml = work / "DSDT.aml"
    if r.returncode == 0 and aml.is_file():
        d = aml.read_bytes()
        check("iasl(merged6 DSL) == FD9 DSDT payload (15792 B)",
              d == fd9_dsdt, f"{len(d)}B sha={sha256(d)[:16]}")
    else:
        block(f"iasl merged6 compile failed rc={r.returncode}")


def check_fd9(a):
    print("--- FD9 cross-check (empirical fits-without-reclaim proof) ---")
    fd9_dsdt = None
    check("FD9 sha256 == recorded", sha256(a["fd"]) == FD9_SHA, sha256(a["fd"])[:16])
    print(f"FD9-INNER fvlen={a['ifvlen']} taken={a['inner_taken']} free={a['inner_free']} n={len(a['irows'])}")
    print(f"FD9-COMPACT taken_genfv={a['compact_taken']} free={a['compact_free']}")
    check("FD9 inner FvLength == 9162752 (auto-grew from 8953856)",
          a["ifvlen"] == FD9_INNER_FVLEN, f"got {a['ifvlen']}")
    check("FD9 inner taken == 9162688, free == 64",
          a["inner_taken"] == FD9_INNER_TAKEN and a["inner_free"] == FD9_INNER_FREE,
          f"taken {a['inner_taken']} free {a['inner_free']}")
    check("FD9 inner FFS count == 96", len(a["irows"]) == FD9_INNER_N, f"got {len(a['irows'])}")
    check("FD9 compact taken == 1611776, free == 1533952",
          a["compact_taken"] == FD9_COMPACT_TAKEN and a["compact_free"] == FD9_COMPACT_FREE,
          f"taken {a['compact_taken']} free {a['compact_free']}")
    disp = by_guid(a["irows"], DISPLAY_GUID)
    pe = [ss - 4 for st, ss in disp[0]["secs"] if st == 0x10] if disp else []
    check("FD9 DisplayReEnablerDxe FFS == 72288 B (PE32 payload 72192 B)",
          len(disp) == 1 and disp[0]["name"] == "DisplayReEnablerDxe"
          and disp[0]["size"] == FD9_DISPLAY_SIZE and pe == [FD9_DISPLAY_PE],
          f"{[(r['name'], r['size'], r['secs']) for r in disp]}")
    ui = by_guid(a["irows"], FD9_UIAPP_GUID)
    check("FD9 UiApp FFS == 136288 B present",
          len(ui) == 1 and ui[0]["size"] == FD9_UIAPP_SIZE,
          f"{[(r['name'], r['size']) for r in ui]}")
    acpi = by_guid(a["irows"], ACPI_GUID)
    if acpi:
        fd9_dsdt = acpi[0]["dsdt"]
    ok = len(acpi) == 1 and acpi[0]["size"] == FD9_ACPI_FFS and fd9_dsdt is not None \
        and len(fd9_dsdt) == FD9_DSDT_SIZE and sha256(fd9_dsdt) == FD9_DSDT_SHA
    check("FD9 AcpiTables FFS + merged6 DSDT payload exact (19850 B / 15792 B)",
          ok, f"{[(r['size'], len(r['dsdt']) if r['dsdt'] else None) for r in acpi]}")
    return fd9_dsdt


def check_patch_negative(a8data, a9data):
    print("--- reclaim patch: NEGATIVE + headroom math ---")
    p = ROOT / "patches/a71pkg-fv-reclaim.patch"
    if not p.is_file():
        block(f"patch missing: {p}")
        return
    txt = p.read_text(errors="ignore")
    check("patch file is NEGATIVE (declared no-op, zero diff hunks)",
          "NEGATIVE" in txt and "--- a/" not in txt and "+++ b/" not in txt
          and "@@" not in txt)
    for tok in ("72288", "1080", "1548728", "1282624", "1476146", "NumBlocks"):
        check(f"patch cites {tok}", tok in txt)
    # Headroom math from recomputed values (worst case = uncompressed).
    disp = FD9_DISPLAY_SIZE
    check("worst-case compact headroom after DisplayReEnabler: 1548728-72288=1476440 > 0",
          a8data["compact_free"] - disp == 1476440 and a8data["compact_free"] - disp > 0,
          f"recomputed free {a8data['compact_free']}")
    check("worst-case incl. merged6 DSDT delta: 1476440-294=1476146 > 0",
          a8data["compact_free"] - disp - DSDT_DELTA == 1476146,
          f"recomputed {a8data['compact_free'] - disp - DSDT_DELTA}")
    check("FVMAIN 1080 B is block slack only (0<=1080<4096, NumBlocks=0 grows total)",
          0 <= a8data["inner_free"] < 4096)
    if a9data is not None:
        check("FD9 empirical: compact free still 1533952 > 0 after all additions",
              a9data["compact_free"] == FD9_COMPACT_FREE and a9data["compact_free"] > 0)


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


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd8", default=str(ROOT / "out/SILICIUM_UEFI-windows8.fd"))
    ap.add_argument("--fd9", default=str(ROOT / "out/SILICIUM_UEFI-windows9.fd"))
    ap.add_argument("--skip-fd9", action="store_true")
    ap.add_argument("--skip-iasl", action="store_true")
    ap.add_argument("--mu-src", default="")
    ap.add_argument("--seed", action="store_true",
                    help="byte-flip SetupBrowser GUID in decompressed FD8 blob (must FAIL)")
    args = ap.parse_args()
    if os.environ.get("FVSIZE_SEED") == "1":
        args.seed = True

    a8data = analyze(Path(args.fd8), seed=args.seed)
    if a8data is None:
        print("RESULT: BLOCKED (FD8 parse failed)")
        return 2
    fd8_dsdt = check_fd8(a8data, args)

    a9data = fd9_dsdt = None
    fd9_path = Path(args.fd9)
    if args.skip_fd9:
        print("note: FD9 cross-check skipped (--skip-fd9)")
    elif not fd9_path.is_file():
        print(f"note: FD9 artifact absent ({fd9_path}); empirical cross-check skipped, "
              "worst-case bound asserts still apply")
    else:
        a9data = analyze(fd9_path)
        if a9data is not None:
            fd9_dsdt = check_fd9(a9data)

    check_fdf_autosize(resolve_mu_src(args.mu_src))
    check_merged6(args, fd8_dsdt, fd9_dsdt)
    check_patch_negative(a8data, a9data)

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
