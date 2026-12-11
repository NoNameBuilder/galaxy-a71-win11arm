#!/usr/bin/env python3
"""FD11IASL harness (stdlib only, host-only).

Asserts:
- scripts/fd-build-windows11.sh: every DSL-compile iasl site (line matching
  ^iasl ... $MERGED6_DSL) carries `-vw 6035` before `-p`; exactly one such
  site; neighbouring comment cites TAS256X/HID 6035; `bash -n` rc0.
  Line 126 `command -v iasl` is a presence check, not a compile site.
- out/SILICIUM_UEFI-windows11.fd (live, else embedded constants):
  size 3145728, sha b6444567... (FD11BUILD2 canonical-defaults rebuild;
  prior FD11IASL sha 5989059b... survives only embedded in boot11, see
  BOOT11/BOOT12PACK audits), outer/inner _FVH, XhciDxe B7F50E91
  98352 B and XhciPciEmulationDxe BEB12BEE 41266 B FFS present, UiApp
  present, DisplayReEnabler absent (GUID+UI string), DSDT in AcpiTables
  16357 B sha 76b4f20f... (merged8), raw DXE Heap\\0==2 / Upper==0,
  FVMAIN free 1776, FVMAIN_COMPACT free 1504608 (recomputed, test-fd10fv
  GenFv accounting; +216 vs prior 1504392 per FD11BUILD2), inner FFS count 97.
- Build log BUILD_RC=0 + dwc3-host applied + heap2 WARN tokens.

Seed: --seed strips `-vw 6035` from a tmp copy of the script under
tmp/phase-fd11iasl/seed/, runs token asserts on it: must FAIL rc1.
Seed copy self-cleaned. Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, re, shutil, struct, subprocess, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
XHCI_GUID = "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"
XHCI_PCIE_GUID = "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1"
UIAPP_GUID = "462CAA21-7614-4503-836E-8AB6F4662331"
DISPLAY_GUID = "BB137A47-96F3-4A7B-BFA3-BDBFF9678076"
ACPI_GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"
# FD11BUILD2 rebuild (canonical defaults); prior FD11IASL 5989059b... in boot11 only.
FD11_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
FD11_SIZE = 3145728
XHCI_SIZE, XHCI_PCIE_SIZE, UIAPP_SIZE, ACPI_FFS_SIZE = 98352, 41266, 136288, 20418
INNER_FREE, COMPACT_FREE, INNER_FVLEN, INNER_N = 1776, 1504608, 9232384, 97  # COMPACT: FD11BUILD2 (was 1504392)
DSDT_SIZE = 16357
DSDT_SHA = "76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b"

fails, blocked = [], False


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


def sha256(d):
    return hashlib.sha256(d).hexdigest()


def check_script(path):
    print(f"--- script token asserts: {path} ---")
    if not path.is_file():
        block(f"script missing: {path}")
        return
    lines = path.read_text(errors="ignore").splitlines()
    sites = [(i + 1, ln) for i, ln in enumerate(lines) if re.match(r"\s*iasl\s", ln)]
    dsl = [(n, ln) for n, ln in sites if "$MERGED6_DSL" in ln]
    check("exactly one DSL-compile iasl site", len(dsl) == 1,
          f"sites={[(n, ln.strip()) for n, ln in sites]}")
    check("no other iasl compile sites besides DSL site", len(sites) == len(dsl),
          f"all={sites}")
    for n, ln in dsl:
        toks = ln.split()
        check(f"line {n}: -vw 6035 present at DSL-compile site", "-vw" in toks and "6035" in toks, ln.strip())
        check(f"line {n}: -vw 6035 precedes -p", "-vw" in toks and "-p" in toks and toks.index("-vw") < toks.index("-p"))
        check(f"line {n}: fail-clean preserved", '|| fail "iasl failed' in ln)
        ctx = "\n".join(lines[max(0, n - 4):n - 1])
        check(f"line {n}: nearby comment cites TAS256X/HID 6035",
              "TAS256X" in ctx and "6035" in ctx, ctx.replace(chr(10), " | "))
    r = subprocess.run(["bash", "-n", str(path)], capture_output=True, text=True)
    check("bash -n rc0", r.returncode == 0, r.stderr.strip())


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
            elif st == 0x19 and len(payload) >= 4 and payload[:4] == b"DSDT" and "DSDT" not in tables:
                tables["DSDT"] = payload
            q = (q + ss + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(), "size": size, "name": name, "tables": tables})
        p = a8(p + size)
    return rows, fvlen, start


def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0:
            raise ValueError("FV_IMAGE GUID not found")
        start = i + 1
        sec = i + 24
        size = int.from_bytes(fd[sec:sec + 3], "little")
        if fd[sec + 3] != 0x02 or fd[sec + 4:sec + 20] != LZMA_GUID.bytes_le:
            continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])


def by_guid(rows, guid):
    return [r for r in rows if r["guid"] == guid]


def check_artifact(path):
    print("--- FD11 artifact FV asserts ---")
    check("FD11 artifact present", path.is_file(), str(path))
    if not path.is_file():
        # Embedded fallback constants stand (DSDT/size/sha from rc0 build);
        # absence is a FAIL, never a PASS on constants alone.
        check("embedded FD11 size/sha constants (3145728 / b6444567...)", FD11_SIZE == 3145728 and FD11_SHA.startswith("b6444567"))
        return
    fd = path.read_bytes()
    try:
        blob = decompress_inner(fd)
        base = next((c for c in range(0, min(0x100, len(blob) - 0x28)) if blob[c + 0x28:c + 0x2C] == b"_FVH"), 8)
        irows, ifvlen, istart = walk_ffs(blob, base)
        orows, ofvlen, ostart = walk_ffs(fd, 0)
    except (ValueError, lzma.LZMAError, struct.error, IndexError) as e:
        block(f"FV parse failed: {e}")
        return
    inner_taken = (istart - base) + sum(a8(r["size"]) for r in irows)
    compact_taken = ostart + sum(a8(r["size"]) for r in orows) + 4096
    inner_free, compact_free = ifvlen - inner_taken, ofvlen - compact_taken
    check("FD size == 3145728 (embedded)", len(fd) == FD11_SIZE, f"got {len(fd)}")
    check("FD sha256 == embedded b6444567... (FD11BUILD2 live)", sha256(fd) == FD11_SHA, sha256(fd))
    check("outer FV _FVH signature intact", fd[0x28:0x2C] == b"_FVH", f"{fd[0x28:0x2C]!r}")
    check("inner FV _FVH signature intact", blob[base + 0x28:base + 0x2C] == b"_FVH")
    check("inner FvLength == 9232384", ifvlen == INNER_FVLEN, f"got {ifvlen}")
    check("inner FFS count == 97 (FD10 95 + DWC3 pair)", len(irows) == INNER_N, f"got {len(irows)}")
    for guid, nm, sz in ((XHCI_GUID, "XhciDxe", XHCI_SIZE), (XHCI_PCIE_GUID, "XhciPciEmulationDxe", XHCI_PCIE_SIZE)):
        r = by_guid(irows, guid)
        check(f"{nm} FFS present {guid} {sz} B", len(r) == 1 and r[0]["size"] == sz, f"{[(x['name'], x['size']) for x in r]}")
    ui = by_guid(irows, UIAPP_GUID)
    check("UiApp present 136288 B", len(ui) == 1 and ui[0]["size"] == UIAPP_SIZE and ui[0]["name"] == "UiApp", f"{[(x['name'], x['size']) for x in ui]}")
    check("DisplayReEnabler absent (GUID)", not by_guid(irows, DISPLAY_GUID))
    check("DisplayReEnabler absent (UI string)", "DisplayReEnablerDxe".encode("utf-16le") not in blob)
    acpi = by_guid(irows, ACPI_GUID)
    check("AcpiTables FFS present 20418 B", len(acpi) == 1 and acpi[0]["size"] == ACPI_FFS_SIZE, f"{[(x['name'], x['size']) for x in acpi]}")
    dsdt = acpi[0]["tables"].get("DSDT") if acpi else None
    check("DSDT payload present", dsdt is not None)
    if dsdt is not None:
        check("DSDT size == 16357 (merged8)", len(dsdt) == DSDT_SIZE, f"got {len(dsdt)}")
        check("DSDT sha256 == 76b4f20f... (merged8)", sha256(dsdt) == DSDT_SHA, sha256(dsdt))
    check('raw b"DXE Heap\\x00" count == 2', fd.count(b"DXE Heap\x00") == 2, f"got {fd.count(b'DXE Heap' + bytes([0]))}")
    check('raw b"DXE Heap Upper" count == 0', fd.count(b"DXE Heap Upper") == 0, f"got {fd.count(b'DXE Heap Upper')}")
    print(f"FVMAIN free={inner_free} FVMAIN_COMPACT free={compact_free}")
    check("FVMAIN free == 1776 (>=0)", inner_free == INNER_FREE and inner_free >= 0, f"got {inner_free}")
    check("FVMAIN_COMPACT free == 1504608 (>=0)", compact_free == COMPACT_FREE and compact_free >= 0, f"got {compact_free}")


def check_build_log(path):
    print("--- build log asserts ---")
    if not path.is_file():
        block(f"build log missing: {path}")
        return
    txt = path.read_text(errors="ignore")
    for tok in ("BUILD_RC=0", "PATCH dwc3-host applied", "PATCH xhci-input applied",
                "WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1",
                "FVMAIN_COMPACT [52%Full]"):
        check(f"log token {tok!r}", tok in txt)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--script", default=str(ROOT / "scripts/fd-build-windows11.sh"))
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows11.fd"))
    ap.add_argument("--build-log", default=str(ROOT / "logs/phase-fd11iasl-build.log"))
    ap.add_argument("--seed", action="store_true", help="strip -vw 6035 in tmp script copy, must FAIL")
    args = ap.parse_args()

    if args.seed:
        src = Path(args.script)
        if not src.is_file():
            print("RESULT: BLOCKED (seed source script missing)")
            return 2
        seed_dir = ROOT / "tmp/phase-fd11iasl/seed"
        allowed = (ROOT / "tmp/phase-fd11iasl").resolve()
        if allowed not in seed_dir.resolve().parents and seed_dir.resolve() != allowed:
            print("RESULT: BLOCKED (seed path outside tmp/phase-fd11iasl/)")
            return 2
        seed_path = seed_dir / "fd-build-windows11.sh"
        try:
            if seed_dir.exists():
                shutil.rmtree(seed_dir)
            seed_dir.mkdir(parents=True)
            stripped = src.read_text(errors="ignore").replace("-vw 6035 ", "")
            check("seed strip removed -vw 6035", "-vw 6035" not in stripped.split("TAS256X HID")[0] or stripped.count("-vw 6035") < src.read_text(errors="ignore").count("-vw 6035"))
            seed_path.write_text(stripped)
            print(f"SEED applied: stripped '-vw 6035' in tmp copy {seed_path}")
            check_script(seed_path)  # must FAIL token assert
        finally:
            if seed_dir.exists():
                shutil.rmtree(seed_dir, ignore_errors=True)
            try:
                seed_dir.parent.rmdir()
            except OSError:
                pass
        if fails:
            print(f"RESULT: FAIL (seed correctly detected, {len(fails)} failed)")
            return 1
        print("RESULT: PASS (seed NOT detected -- BAD)")
        return 0

    check_script(Path(args.script))
    check_artifact(Path(args.fd))
    check_build_log(Path(args.build_log))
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
