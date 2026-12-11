#!/usr/bin/env python3
"""ASSERTSCAN harness (stdlib only, host-only, live file read).

Re-scans out/SILICIUM_UEFI-windows10.fd (and windows11.fd when present)
byte-wise for ASCII + UTF-16LE strings containing 'Length'/'length',
on two layers (patterns reused read-only from scripts/test-fd10fv.py):
  RAW   - the .fd bytes as-is (outer FV: SEC FFS uncompressed,
          FV_IMAGE FFS holds an LZMA-compressed inner FV, so DxeCore
          strings are NOT visible raw - raw hits are SEC-only).
  INNER - inner FVMAIN blob after FORMAT_ALONE LZMA decompress of the
          GUIDED section (EE4E5898); offsets below are absolute blob
          offsets, module attribution from the inner FFS walk.

Asserts (measured live in ASSERTSCAN lane, acpi/ASSERTSCAN-AUDIT.md):
- FD10 sha256/size, outer FFS count 2, inner FFS count 95 (FD11: 97).
- RAW length-hit count == 12, all inside the SEC FFS (FD10 and FD11).
- INNER length hits: ASCII 1377 / UTF-16 0 (FD10); 1420 / 0 (FD11).
- DxeCore (D6A2CB7F-..., 216112 B) region token checks:
  'Length >= MinimalMemorySizeNeeded' x1 @blob 0x1dbc4,
  '(*Length & 0xFFF) == 0' x1 @0x1e314, '(Length & 0x1) == 0' x1 @0x1e36c,
  file literals 'Gcd.c'/'MemoryProtectionSupport.c'/'CheckSum.c' x1 each,
  DEBUG_INFO format '  BaseAddress - 0x%lx Length - 0x%lx ...' x1,
  ASSERT format 'ASSERT [%a] %a(%d): %a' >=1,
  word-boundary 'Length != 0' count == 0 in the DxeCore region.
- FD11 diff (when FD11 present): DxeCore assert-like Length set identical
  to FD10; FD11-only modules exactly XhciDxe + XhciPciEmulation; all
  FD11-only Length strings belong to those two modules (BaseLib
  boilerplate + XhciDxe DEBUG print '(Xhc->CapLength != 0)').
- Other-module specific (non-boilerplate) Length asserts, revised ranking
  (acpi/ASSERTSCAN-AUDIT.md SS3-5; :529 demoted per acpi/MEMPROT-AUDIT.md):
  CheckSum16 '(Length & 0x1) == 0' x2 (DxeCore+PILDxe), PILDxe-only
  '(Length & 0x3) == 0'/'(Length & 0x7) == 0' x1 each,
  AcpiTableDxe '(NameLength != 0) && (NameLength <= 4)' x1,
  HiiDatabase 'Package->ImagePkgHdr.Header.Length == ...' x1,
  UiApp 'MaxLength != 0' x1 (word-boundary); boilerplate
  '(DestinationLength != ((void *) 0))' in 42 modules (FD10) / 44 (FD11).
  Inner FV HeaderLength (blob+8, offset 0x30) == 0x48 (even).

Seed: --seed (or ASSERTSCAN_SEED=1) copies FD10 to
tmp/phase-assertscan/seed.fd, decompresses the inner blob, zeroes the
'Length >= MinimalMemorySizeNeeded' hit region (blob offset found live),
recompresses FORMAT_ALONE, splices the new stream back into the tmp FD
copy (GUIDED section size + FV_IMAGE FFS size patched; zero-padded or
inserted so the outer FV length stays consistent), then re-runs all
checks on the seeded copy: sha + hit-count asserts must FAIL, exit 1.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (FD10 missing/unparseable).
"""
import argparse
import hashlib
import lzma
import os
import re
import struct
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"

FD10_SHA = "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd"
FD11_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
FD_SIZE = 3145728
DXECORE_SIZE = 216112

RAW_HITS = 12
FD10_INNER_ASCII, FD10_INNER_UTF16, FD10_INNER_N = 1377, 0, 95
FD11_INNER_ASCII, FD11_INNER_UTF16, FD11_INNER_N = 1420, 0, 97
FD11_ONLY_MODULES = {"XhciDxe", "XhciPciEmulation"}

# Top candidates: (binary literal, FD10 blob offset, source file:line)
TOP = [
    (b"(*Length & 0xFFF) == 0",          0x1E314, "MemoryProtectionSupport.c:529"),
    (b"Length >= MinimalMemorySizeNeeded", 0x1DBC4, "Gcd.c:2518 (binary immediate; 2791 = FD10-tree source numbering)"),
    (b"(Length & 0x1) == 0",             0x1E36C, "CheckSum.c:118 (BaseLib)"),
]
FILE_LITS = [(b"Gcd.c", 0x1D1B0), (b"MemoryProtectionSupport.c", 0x1DCC4),
             (b"CheckSum.c", 0x1DE6C)]
DEBUG_FMT = b"  BaseAddress - 0x%lx Length - 0x%lx MinimalMemorySizeNeeded - 0x%lx"
ASSERT_FMT = b"ASSERT [%a] %a(%d): %a"
CAPLEN_DEBUG = b"(Xhc->CapLength != 0)"  # FD11 XhciDxe DEBUG print, not ASSERT macro

# Other-module specific (non-boilerplate) Length asserts (pass-3 enumeration,
# acpi/ASSERTSCAN-AUDIT.md SS2-3): (literal, expected modules, FD10 blob offs)
HII_LIT = (b"Package->ImagePkgHdr.Header.Length == sizeof "
           b"(EFI_HII_IMAGE_PACKAGE_HDR) + Package->ImageBlockSize "
           b"+ Package->PaletteInfoSize")
SPECIFIC = [
    (b"(Length & 0x1) == 0", {"DxeCore", "PILDxe"}, [0x1E36C, 0x62AE03]),
    (b"(Length & 0x3) == 0", {"PILDxe"}, [0x62AE33]),
    (b"(Length & 0x7) == 0", {"PILDxe"}, [0x62AE63]),
    (b"(NameLength != 0) && (NameLength <= 4)", {"AcpiTableDxe"}, [0x683E44]),
    (HII_LIT, {"HiiDatabase"}, [0x1EFA8C]),
    (b"MaxLength != 0", {"UiApp"}, [0x604B28]),
]
DESTLEN_LIT = b"(DestinationLength != ((void *) 0))"  # boilerplate, 42 mods FD10 / 44 FD11
FV_HEADERLEN = 0x48  # inner FVMAIN HeaderLength (even), blob base 8 + 0x30

RE_ASCII = re.compile(rb"[ -~]{4,}")
RE_UTF16 = re.compile(rb"(?:[ -~]\x00){4,}")
RE_CMP = re.compile(r"(==|!=|>=|<=)")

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
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        return fvlen, a8(ea + esz)
    return fvlen, a8(base + hlen)


def walk_ffs(blob, base):
    fvlen, start = fv_header_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name = ""
        q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            if st == 0x15:
                name = blob[q + 4:q + ss].decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "size": size, "name": name})
        p = a8(p + size)
    return rows, fvlen, start


def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            raise ValueError("FV_IMAGE GUID not found in FD")
        start = i + 1
        sec = i + 24
        size = int.from_bytes(fd[sec:sec + 3], "little")
        if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        comp = fd[sec + doff:sec + size]
        out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(comp)
        return out, {"fvimage_off": i, "guided_sec_off": sec, "guided_size": size,
                     "doff": doff, "comp_start": sec + doff, "comp_end": sec + size}


def length_hits(data):
    """(ascii_count, utf16_count, [(off, string)]) for Length/length strings."""
    rows = []
    na = nu = 0
    for m in RE_ASCII.finditer(data):
        s = m.group().decode("ascii", "ignore")
        if "length" in s.lower():
            na += 1
            rows.append((m.start(), s))
    for m in RE_UTF16.finditer(data):
        s = m.group().decode("utf-16-le", "ignore")
        if "length" in s.lower():
            nu += 1
            rows.append((m.start(), s))
    return na, nu, rows


def module_of(rows, off):
    for r in rows:
        if r["off"] <= off < r["off"] + r["size"]:
            return r
    return None


def assertlike_strings(region):
    """Unique assert-expression-like Length strings (comparison, no % fmt)."""
    out = set()
    for m in RE_ASCII.finditer(region):
        s = m.group().decode("ascii", "ignore")
        if "length" in s.lower() and "%" not in s and RE_CMP.search(s):
            out.add(s)
    return out


def analyze(path):
    """Parse one FD. Returns dict or None (blocked reported)."""
    if not path.is_file():
        block(f"FD missing: {path}")
        return None
    fd = path.read_bytes()
    try:
        blob, info = decompress_inner(fd)
        irows, ifvlen, istart = walk_ffs(blob, 8)
        orows, ofvlen, ostart = walk_ffs(fd, 0)
    except (ValueError, lzma.LZMAError, struct.error, IndexError) as e:
        block(f"FD parse failed for {path}: {e}")
        return None
    core = next((r for r in irows if r["guid"] == DXECORE_GUID), None)
    return {"path": path, "fd": fd, "blob": blob, "info": info,
            "irows": irows, "orows": orows, "core": core}


def region(blob, row):
    return blob[row["off"]:row["off"] + row["size"]]


def check_fd(tag, a, sha, inner_ascii, inner_utf16, inner_n, is10):
    print(f"--- {tag} layer counts + DxeCore tokens ---")
    check(f"{tag} size == {FD_SIZE}", len(a["fd"]) == FD_SIZE, f"got {len(a['fd'])}")
    check(f"{tag} sha256 == recorded", sha256(a["fd"]) == sha, sha256(a["fd"])[:16])
    check(f"{tag} outer FFS count == 2", len(a["orows"]) == 2, f"got {len(a['orows'])}")
    sec = next((r for r in a["orows"] if r["guid"] == SEC_GUID), None)
    check(f"{tag} SEC FFS present (outer)", sec is not None)
    check(f"{tag} inner FFS count == {inner_n}", len(a["irows"]) == inner_n, f"got {len(a['irows'])}")

    rna, rnu, raw_rows_list = length_hits(a["fd"])
    check(f"{tag} RAW length hits == {RAW_HITS} (SEC-only, LZMA hides DxeCore)",
          rna + rnu == RAW_HITS, f"ascii={rna} utf16={rnu}")
    raw_in_sec = all(module_of(a["orows"], off) is not None and
                     module_of(a["orows"], off)["guid"] == SEC_GUID
                     for off, _ in raw_rows_list)
    check(f"{tag} RAW hits all inside SEC FFS", raw_in_sec)

    ina, inu, _ = length_hits(a["blob"])
    check(f"{tag} INNER ASCII length hits == {inner_ascii}", ina == inner_ascii, f"got {ina}")
    check(f"{tag} INNER UTF16 length hits == {inner_utf16}", inu == inner_utf16, f"got {inu}")

    core = a["core"]
    check(f"{tag} DxeCore FFS present {DXECORE_SIZE} B",
          core is not None and core["size"] == DXECORE_SIZE and core["name"] == "DxeCore",
          f"{core}")
    if core is None:
        return None
    reg = region(a["blob"], core)
    ffs_rel = lambda off: off - core["off"]
    print(f"{tag} DxeCore blob off=0x{core['off']:x} size={core['size']} "
          f"guid={core['guid']}")
    for lit, off10, src in TOP:
        cnt = reg.count(lit)
        check(f"{tag} DxeCore token {lit.decode()!r} x1 [{src}]", cnt == 1, f"count={cnt}")
        if is10:
            at = a["blob"].find(lit)
            check(f"FD10 blob offset {lit.decode()!r} == 0x{off10:x}",
                  at == off10, f"got 0x{at:x} (FFS+0x{ffs_rel(at):x})" if at >= 0 else "got ABSENT")
    for lit, off10 in FILE_LITS:
        cnt = reg.count(lit)
        check(f"{tag} DxeCore file-literal {lit.decode()!r} x1", cnt == 1, f"count={cnt}")
        if is10:
            at = a["blob"].find(lit)
            check(f"FD10 blob offset file-literal {lit.decode()!r} == 0x{off10:x}",
                  at == off10, f"got 0x{at:x}")
    check(f"{tag} DxeCore DEBUG_FMT x1", reg.count(DEBUG_FMT) == 1,
          f"count={reg.count(DEBUG_FMT)}")
    check(f"{tag} DxeCore ASSERT_FMT present", reg.count(ASSERT_FMT) >= 1,
          f"count={reg.count(ASSERT_FMT)}")
    wb = 0
    st = 0
    while True:
        j = reg.find(b"Length != 0", st)
        if j < 0:
            break
        if j == 0 or not (65 <= reg[j - 1] <= 90 or 97 <= reg[j - 1] <= 122):
            wb += 1
        st = j + 1
    check(f"{tag} DxeCore word-boundary 'Length != 0' count == 0 (GCD #2/#3 dead)",
          wb == 0, f"count={wb}")
    check_other_modules(tag, a, is10)
    return assertlike_strings(reg)


def occ_offsets(blob, lit):
    out, st = [], 0
    while True:
        i = blob.find(lit, st)
        if i < 0:
            return out
        out.append(i)
        st = i + 1


def check_other_modules(tag, a, is10):
    """Pass-3 other-module enumeration: specific Length asserts + boilerplate
    DestinationLength count + inner FV HeaderLength (even -> CheckSum #1 input)."""
    blob = a["blob"]
    print(f"--- {tag} other-module specific Length asserts ---")
    for lit, mods, offs10 in SPECIFIC:
        occ = occ_offsets(blob, lit)
        got_mods = {(module_of(a["irows"], o) or {}).get("name", "?") for o in occ}
        check(f"{tag} {lit[:40]!r}... x{len(offs10)} in {sorted(mods)}",
              len(occ) == len(offs10) and got_mods == mods,
              f"count={len(occ)} mods={sorted(got_mods)}")
        if is10:
            check(f"FD10 offsets {lit[:24]!r}... == {[hex(x) for x in offs10]}",
                  occ == offs10, f"got {[hex(x) for x in occ]}")
    n_dest = len(occ_offsets(blob, DESTLEN_LIT))
    exp_dest = 42 if is10 else 44
    check(f"{tag} boilerplate '(DestinationLength != ((void *) 0))' x{exp_dest}",
          n_dest == exp_dest, f"count={n_dest}")
    hlen, = struct.unpack_from("<H", blob, 8 + 0x30)
    check(f"{tag} inner FV HeaderLength == 0x{FV_HEADERLEN:x} (even; DxeCore "
          f"CheckSum16 input is this flash field)", hlen == FV_HEADERLEN,
          f"got 0x{hlen:x}")


def check_diff(a10, a11, set10, set11):
    print("--- FD10 vs FD11 diff ---")
    check("FD11-only modules == {XhciDxe, XhciPciEmulation}",
          {r["name"] for r in a11["irows"]} - {r["name"] for r in a10["irows"]} == FD11_ONLY_MODULES,
          f"got {sorted({r['name'] for r in a11['irows']} - {r['name'] for r in a10['irows']})}")
    check("FD10-only modules == {} (none removed)",
          {r["name"] for r in a10["irows"]} - {r["name"] for r in a11["irows"]} == set())
    check("DxeCore assert-like Length set FD11 == FD10 (no new DxeCore asserts)",
          set10 == set11, f"fd10={len(set10)} fd11={len(set11)}")
    check("FD11 XhciDxe DEBUG '(Xhc->CapLength != 0)' present",
          CAPLEN_DEBUG in a11["blob"])
    check("FD10 blob has no '(Xhc->CapLength != 0)'", CAPLEN_DEBUG not in a10["blob"])
    # every FD11-only Length string lives in a new module
    _, _, h10 = length_hits(a10["blob"])
    _, _, h11 = length_hits(a11["blob"])
    s10 = {(module_of(a10["irows"], o)["name"] if module_of(a10["irows"], o) else "?", s) for o, s in h10}
    s11 = {(module_of(a11["irows"], o)["name"] if module_of(a11["irows"], o) else "?", s) for o, s in h11}
    only11 = s11 - s10
    check("all FD11-only Length strings in XhciDxe/XhciPciEmulation",
          all(m in FD11_ONLY_MODULES for m, _ in only11), f"n={len(only11)}")
    check("FD11-only Length strings == 43", len(only11) == 43, f"got {len(only11)}")


def apply_seed(args):
    """Zero TOP[1] hit region in a tmp FD copy (extract, zero, recompress, splice)."""
    src = resolve(args.fd)
    if not src.is_file():
        block(f"seed source FD missing: {src}")
        return None
    seed_path = Path(args.seed_fd)
    if not seed_path.is_absolute():
        seed_path = ROOT / seed_path
    allowed_roots = [(ROOT / "tmp/phase-assertscan").resolve(),
                     (ROOT / "tmp/phase-assertscanfix").resolve()]
    if not any(a in seed_path.resolve().parents or seed_path.resolve() == a
               for a in allowed_roots):
        block(f"seed path must be under tmp/phase-assertscan/: {seed_path}")
        return None
    fd = bytearray(src.read_bytes())
    try:
        blob, info = decompress_inner(bytes(fd))
    except (ValueError, lzma.LZMAError) as e:
        block(f"seed decompress failed: {e}")
        return None
    lit = TOP[1][0]
    hit = blob.find(lit)
    if hit < 0:
        block("seed target literal not found in inner blob")
        return None
    blob = bytearray(blob)
    blob[hit:hit + len(lit)] = b"\x00" * len(lit)
    new_comp = lzma.compress(bytes(blob), format=lzma.FORMAT_ALONE, preset=6)
    cs, ce = info["comp_start"], info["comp_end"]
    old_len = ce - cs
    if len(new_comp) <= old_len:
        fd[cs:cs + len(new_comp)] = new_comp
        fd[cs + len(new_comp):ce] = b"\x00" * (old_len - len(new_comp))
        delta = 0
    else:
        fd[cs:ce] = new_comp
        delta = len(new_comp) - old_len
    new_guided = info["doff"] + len(new_comp)
    sec = info["guided_sec_off"]
    fd[sec:sec + 3] = new_guided.to_bytes(3, "little")
    ffs = info["fvimage_off"]
    fd[ffs + 0x14:ffs + 0x17] = (24 + new_guided).to_bytes(3, "little")
    if delta:
        ofvlen, = struct.unpack_from("<Q", fd, 0x20)
        struct.pack_into("<Q", fd, 0x20, ofvlen + delta)
    seed_path.parent.mkdir(parents=True, exist_ok=True)
    seed_path.write_bytes(bytes(fd))
    print(f"SEED applied: zeroed {lit.decode()!r} region at blob offset 0x{hit:x} "
          f"({len(lit)} B) in tmp copy {seed_path}; recompressed "
          f"{old_len}->{len(new_comp)} B, GUIDED/FFS sizes patched")
    return seed_path


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows10.fd"))
    ap.add_argument("--fd11", default=str(ROOT / "out/SILICIUM_UEFI-windows11.fd"))
    ap.add_argument("--seed", action="store_true",
                    help="zero top-candidate hit region in tmp FD copy, must FAIL exit 1")
    ap.add_argument("--seed-fd", default=str(ROOT / "tmp/phase-assertscan/seed.fd"))
    args = ap.parse_args()
    if os.environ.get("ASSERTSCAN_SEED") == "1":
        args.seed = True

    if args.seed:
        seeded = apply_seed(args)
        if seeded is None:
            print("RESULT: BLOCKED (seed copy failed)")
            return 2
        args.fd = str(seeded)
        args.fd11 = ""  # diff baseline is the live FD10; seeded run must FAIL on FD10 checks

    print(f"FD10: {args.fd}")
    a10 = analyze(resolve(args.fd))
    if a10 is None:
        print("RESULT: BLOCKED (FD10 parse failed)")
        return 2
    set10 = check_fd("FD10", a10, FD10_SHA, FD10_INNER_ASCII, FD10_INNER_UTF16, FD10_INNER_N, True)

    fd11_path = resolve(args.fd11) if args.fd11 else None
    if fd11_path is not None and fd11_path.is_file():
        print(f"FD11: {fd11_path}")
        a11 = analyze(fd11_path)
        if a11 is None:
            print("RESULT: BLOCKED (FD11 parse failed)")
            return 2
        set11 = check_fd("FD11", a11, FD11_SHA, FD11_INNER_ASCII, FD11_INNER_UTF16, FD11_INNER_N, False)
        if set10 is not None and set11 is not None and not args.seed:
            check_diff(a10, a11, set10, set11)
    else:
        print(f"note: FD11 artifact absent ({fd11_path}); FD11 diff checks skipped")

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
