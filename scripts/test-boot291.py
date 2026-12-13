#!/usr/bin/env python3
"""BOOT291 harness: just-built FD10 image verify, host-side, stdlib only.

Target: out/SILICIUM_UEFI-windows10.fd, 3145728 B,
sha256 e5e6ef1d12d653e0167149420b87abd003d2fcbd8406e6e8f9e982232b62ba2b.

Two evidence layers, never conflated:
  RAW-FD layer: bytes.count on the FD file as-saved (GUID bytes_le,
    ASCII name, UTF-16LE UI name). The inner FVMAIN is LZMA-compressed
    inside the outer GUIDED section, so every inner token counts 0 at
    this layer. A RAW 0 occurs identically for present and absent
    tokens: both are reported NOT-EVIDENCED-RAW, never read as
    present/absent.
  FV layer: stdlib lzma FORMAT_ALONE decompress of the GUIDED section
    (method of scripts/test-fd10fv.py), inner FFS walk. Expectations:
    UiApp present; AcpiTables GUID 7E374E25-8E01-4FEE-87F2-390C23C606CD
    present; DisplayReEnablerDxe absent; XhciDxe + XhciPciEmulationDxe
    absent (dwc3-host rejected); Moorea tables present inside the
    AcpiTables FFS RAW payloads (APIC DBG2 FACP FACS GTDT IORT PPTT).
    Absence here means: no FFS row by GUID or exact UI name, GUID
    count 0 and exact UTF-16LE name count 0 in the decompressed blob.
    DisplayDxe (different module) does not count as DisplayReEnablerDxe.
  Anything neither layer settles is printed NOT-EVIDENCED, not guessed.

Baseline: PASS rc0. --seed N: N in 1..10 runs N mutated scratch copies,
any other N is an RNG seed for 3 copies; each copy flips one byte
(Random(N)), must FAIL its checks, overall rc1, <=2s/case asserted.
Scratch only tmp/phase-boot-291/; removed and verified absent on exit
in every mode. No compiling, no device/flash/QEMU, no git ops.
"""
import argparse
import hashlib
import lzma
import random
import shutil
import struct
import sys
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FD_PATH = ROOT / "out/SILICIUM_UEFI-windows10.fd"
SCRATCH = ROOT / "tmp/phase-boot-291"
FD_SHA = "e5e6ef1d12d653e0167149420b87abd003d2fcbd8406e6e8f9e982232b62ba2b"
FD_SIZE = 3145728
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
TOKENS = [
    ("UiApp", "462CAA21-7614-4503-836E-8AB6F4662331"),
    ("AcpiTables", "7E374E25-8E01-4FEE-87F2-390C23C606CD"),
    ("DisplayReEnablerDxe", "BB137A47-96F3-4A7B-BFA3-BDBFF9678076"),
    ("XhciDxe", "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"),
    ("XhciPciEmulationDxe", "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1"),
]
MOOREA = ["APIC", "DBG2", "FACP", "FACS", "GTDT", "IORT", "PPTT"]
fails = []


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""), flush=True)
    if not ok:
        fails.append(label)
    return ok


def a8(x):
    return (x + 7) & ~7


def fv_start(blob, base):
    """(fvlen, first-file offset relative to blob) for FV header at base."""
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        return fvlen, a8(ea + esz)
    return fvlen, a8(base + hlen)


def walk_ffs(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end:
            break
        name, tables = "", {}
        q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            payload = blob[q + 4:q + ss]
            if st == 0x15:
                name = payload.decode("utf-16-le", "replace").rstrip("\x00")
            elif st == 0x19 and len(payload) >= 4:
                sig = payload[:4].decode("ascii", "ignore")
                if sig in ("APIC", "DBG2", "DSDT", "FACP", "FACS", "GTDT", "IORT", "PPTT", "SSDT", "CSRT", "MCFG") and sig not in tables:
                    tables[sig] = payload
            q = (q + ss + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "size": size, "name": name, "tables": tables})
        p = a8(p + size)
    return rows, fvlen


def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            raise ValueError("FV_IMAGE GUID not found")
        start = i + 1
        sec = i + 24
        if sec + 24 > len(fd):
            raise ValueError("GUIDED section header out of range")
        size = int.from_bytes(fd[sec:sec + 3], "little")
        if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        comp = fd[sec + doff:sec + size]
        out = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(comp)
        return out, {"fvimage_off": i, "guided_size": size, "comp_len": len(comp),
                     "lzma_usize": struct.unpack_from("<Q", comp, 5)[0]}


def counts(blob):
    return {name: (blob.count(uuid.UUID(g).bytes_le),
                   blob.count(name.encode()),
                   blob.count(name.encode("utf-16-le"))) for name, g in TOKENS}


def analyze(fd):
    """Returns dict; parse problems recorded in 'error', never raised."""
    a = {"size": len(fd), "sha": hashlib.sha256(fd).hexdigest(),
         "outer_sig": fd[0x28:0x2C] if len(fd) >= 0x2C else b"",
         "raw": counts(fd), "error": None, "rows": [], "blob": b"", "tables": {}, "info": {}}
    try:
        blob, info = decompress_inner(fd)
    except (ValueError, lzma.LZMAError, struct.error, IndexError) as e:
        a["error"] = f"LZMA/FV extract failed: {e}"
        return a
    a["blob"], a["info"] = blob, info
    base = 8
    for cand in range(0, min(0x100, max(0, len(blob) - 0x28))):
        if blob[cand + 0x28:cand + 0x2C] == b"_FVH":
            base = cand
            break
    a["inner_sig"] = blob[base + 0x28:base + 0x2C] if len(blob) >= base + 0x2C else b""
    try:
        rows, fvlen = walk_ffs(blob, base)
    except (struct.error, IndexError) as e:
        a["error"] = f"inner FV walk failed: {e}"
        return a
    a["rows"], a["fvlen"] = rows, fvlen
    a["blob_counts"] = counts(blob)
    acpi = next((r for r in rows if r["guid"] == TOKENS[1][1]), None)
    a["tables"] = dict(acpi["tables"]) if acpi else {}
    return a


def verify(fd, tag):
    """Append failures to global fails; return count of new failures."""
    t0 = time.time()
    before = len(fails)
    a = analyze(fd)
    print(f"[{tag}] size={a['size']} sha256={a['sha']}")
    check(f"{tag} size == {FD_SIZE}", a["size"] == FD_SIZE, f"got {a['size']}")
    check(f"{tag} sha256 == pinned FD10", a["sha"] == FD_SHA, a["sha"])
    check(f"{tag} outer _FVH at 0x28", a["outer_sig"] == b"_FVH", f"got {a['outer_sig']!r}")
    for name, g in TOKENS:
        gc, ac, uc = a["raw"][name]
        verdict = "NOT-EVIDENCED-RAW" if (gc, ac, uc) == (0, 0, 0) else "EVIDENCED-RAW"
        print(f"RAW {tag} {name}: guid={gc} ascii={ac} utf16={uc} verdict={verdict}")
    if a["error"]:
        check(f"{tag} FV parse", False, a["error"])
        print(f"[{tag}] FV layer NOT-EVIDENCED (parse failed)")
        return len(fails) - before, time.time() - t0
    check(f"{tag} inner _FVH", a.get("inner_sig") == b"_FVH", f"got {a.get('inner_sig')!r}")
    rows = a["rows"]
    print(f"FV {tag} inner_rows={len(rows)} fvlen={a['fvlen']} info={a['info']}")
    check(f"{tag} inner FFS count == 96", len(rows) == 96, f"got {len(rows)}")
    for name, g in TOKENS:
        bc = a["blob_counts"][name]
        by_guid = [r for r in rows if r["guid"] == g]
        by_name = [r for r in rows if r["name"] == name]
        want_present = name in ("UiApp", "AcpiTables")
        if want_present:
            ok = len(by_guid) == 1 and len(by_name) == 1 and bc[0] >= 1 and bc[2] >= 1
            check(f"{tag} FV {name} present (row guid+name, blob guid/utf16)",
                  ok, f"rows_guid={len(by_guid)} rows_name={len(by_name)} "
                      f"blob_guid/ascii/utf16={bc} "
                      f"row={[(r['guid'], r['size'], r['name']) for r in by_guid]}")
        else:
            ok = not by_guid and not by_name and bc[0] == 0 and bc[2] == 0
            check(f"{tag} FV {name} absent (no row, guid/utf16 zero)",
                  ok, f"rows_guid={len(by_guid)} rows_name={len(by_name)} "
                      f"blob_guid/ascii/utf16={bc}")
    disp = [r["name"] for r in rows if "Display" in r["name"]]
    print(f"FV {tag} Display-named rows={disp} (DisplayDxe is a different module, not counted)")
    tab = a["tables"]
    print(f"FV {tag} AcpiTables RAW payloads={ {k: len(v) for k, v in sorted(tab.items())} }")
    for sig in MOOREA:
        check(f"{tag} FV Moorea {sig} present in AcpiTables payloads",
              sig in tab and len(tab[sig]) > 0, f"len={len(tab.get(sig, b''))}")
    for sig in ("DSDT", "SSDT"):
        print(f"NOTE {tag} {sig} len={len(tab.get(sig, b''))} present={sig in tab}")
    check(f"{tag} FV CSRT/MCFG absent from AcpiTables payloads (moorea-fixed removals)",
          "CSRT" not in tab and "MCFG" not in tab,
          f"CSRT={'CSRT' in tab} MCFG={'MCFG' in tab}")
    return len(fails) - before, time.time() - t0


def cleanup_scratch():
    ok = True
    if SCRATCH.resolve().parent != (ROOT / "tmp").resolve() or SCRATCH.name != "phase-boot-291":
        print(f"SCRATCH-GUARD REFUSED {SCRATCH}")
        return False
    shutil.rmtree(SCRATCH, ignore_errors=True)
    absent = not SCRATCH.exists()
    print(f"SCRATCH {SCRATCH} absent_after_cleanup={absent}")
    return absent


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(FD_PATH))
    ap.add_argument("--seed", nargs="?", const=1, type=int, default=None,
                    help="fuzz scratch copies (N=1..10 cases, else RNG seed, 3 cases); must FAIL rc1")
    args = ap.parse_args(argv)
    print(f"FD {args.fd}")
    print(f"SCRATCH {SCRATCH}")
    fd_file = Path(args.fd)
    if not fd_file.is_file():
        print(f"BLOCKED FD missing: {fd_file}")
        cleanup_scratch()
        return 2
    try:
        if args.seed is None:
            new, dt = verify(fd_file.read_bytes(), "baseline")
            print(f"BASELINE elapsed_s={dt:.3f} new_fails={new}")
            if dt > 2:
                check("baseline <=2s", False, f"{dt:.3f}s")
            if fails:
                print(f"RESULT: FAIL rc1 fails={len(fails)}")
                return 1
            print("RESULT: PASS rc0 (FV layer evidenced; RAW layer NOT-EVIDENCED-RAW as printed)")
            return 0
        # Seed mode: mutated scratch copies must FAIL.
        n_cases = args.seed if 1 <= args.seed <= 10 else 3
        rng = random.Random(args.seed * 1000003 + 0xB291)
        original = fd_file.read_bytes()
        print(f"SEED N={args.seed} cases={n_cases} rng=Random({args.seed * 1000003 + 0xB291:#x})")
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_bad = 0
        for i in range(n_cases):
            mutated = bytearray(original)
            off = rng.randrange(len(mutated))
            mutated[off] ^= 0xFF
            case_path = SCRATCH / f"seed-{i}.fd"
            case_path.write_bytes(mutated)
            saved = list(fails)
            fails.clear()
            new, dt = verify(case_path.read_bytes(), f"seed{i}")
            case_fails = list(fails)
            fails[:] = saved
            if dt > 2:
                seed_bad += 1
                print(f"SEED-CASE {i} off={off} elapsed_s={dt:.3f} >2s VIOLATION")
            elif new == 0:
                seed_bad += 1
                print(f"SEED-CASE {i} off={off} elapsed_s={dt:.3f} UNEXPECTED-PASS (must FAIL)")
            else:
                print(f"SEED-CASE {i} off={off} elapsed_s={dt:.3f} fails={new} as_required=FAIL")
                for f in case_fails:
                    print(f"  seed-fail: {f}")
            case_path.unlink(missing_ok=True)
        if seed_bad:
            print(f"RESULT: FAIL rc1 (seed harness defect, bad_cases={seed_bad})")
            return 1
        print("RESULT: FAIL rc1 (all seeded copies failed their checks, as required)")
        return 1
    finally:
        if not cleanup_scratch():
            print("SCRATCH-CLEANUP FAILED")


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
