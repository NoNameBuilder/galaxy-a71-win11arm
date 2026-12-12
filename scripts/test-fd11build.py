#!/usr/bin/env python3
"""FD11BUILD harness (stdlib only, host-only).

Modes:
- Artifact present (out/SILICIUM_UEFI-windows11.fd): live FV parse
  (test-fd10fv.py patterns): XhciDxe B7F50E91 + XhciPciEmulationDxe
  BEB12BEE FFS present, UiApp present, DisplayReEnabler absent, DSDT.aml
  in AcpiTables == merged8 compiled (16357 B, sha 76b4f20f...),
  raw DXE Heap\\0 == 2 / Heap Upper == 0, FVMAIN + FVMAIN_COMPACT free >= 0,
  outer/inner _FVH signatures. Embedded FD11 sha/size constants below are
  the post-cleanup fallback (None sha = no FD11 artifact was ever built
  in the recorded run, so only live sha is reported, never invented).
- Artifact absent (recorded build rc=1): asserts failure-log tokens in
  logs/phase-fd11build-build.log (iasl Error 6035, BLOCKED iasl line,
  BUILD_RC=1, PATCH dwc3-host applied, WARN heap2-gate) and proves root
  cause by recompiling merged8 with `iasl -vw 6035` in
  tmp/phase-fd11build/harness (self-cleaned) == expected DSDT sha/size.
  PASS here means the failure audit is accurate, NOT that FD11 built.

Seed: --seed copies an FD to tmp/phase-fd11build/seed.fd, flips byte
0x28 (outer _FVH), parses it: signature (+sha/GUID/DSDT in fallback)
asserts must FAIL exit 1. Seed copy removed after the run. If the FD11
artifact is absent, seed source falls back to windows10.fd labelled
FALLBACK (only proves flip detection; asserts nothing about FD11).
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, os, shutil, struct, subprocess, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
XHCI_GUID = "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"
XHCI_PCIE_GUID = "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1"
UIAPP_GUID = "462CAA21-7614-4503-836E-8AB6F4662331"
DISPLAY_GUID = "BB137A47-96F3-4A7B-BFA3-BDBFF9678076"
ACPI_GUID = "7E374E25-8E01-4FEE-87F2-390C23C606CD"
# Embedded post-cleanup fallback. Recorded FD11 run FAILED at iasl before
# EDK2: no artifact, no sha exists to embed. Size = FD_SIZE 0x300000.
FD11_SHA = None
FD11_SIZE = 3145728
DSDT_SIZE = 16357
DSDT_SHA = "76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b"  # MERGE8-REPORT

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
            elif st == 0x19 and len(payload) >= 4:
                sig = payload[:4].decode("ascii", "ignore")
                if sig == "DSDT" and sig not in tables:
                    tables[sig] = payload
            q = (q + ss + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "size": size, "name": name, "tables": tables})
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


def analyze(path):
    if not path.is_file():
        block(f"FD missing: {path}")
        return None
    fd = path.read_bytes()
    try:
        blob = decompress_inner(fd)
        base = next((c for c in range(0, min(0x100, len(blob) - 0x28))
                     if blob[c + 0x28:c + 0x2C] == b"_FVH"), 8)
        irows, ifvlen, istart = walk_ffs(blob, base)
        orows, ofvlen, ostart = walk_ffs(fd, 0)
    except (ValueError, lzma.LZMAError, struct.error, IndexError) as e:
        block(f"FV parse failed {path}: {e}")
        return None
    inner_taken = (istart - base) + sum(a8(r["size"]) for r in irows)
    compact_taken = ostart + sum(a8(r["size"]) for r in orows) + 4096
    acpi = next((r for r in irows if r["guid"] == ACPI_GUID), None)
    return {"fd": fd, "blob": blob, "irows": irows, "ifvlen": ifvlen,
            "inner_free": ifvlen - inner_taken, "compact_free": ofvlen - compact_taken,
            "outer_sig": fd[0x28:0x2C], "inner_sig": blob[base + 0x28:base + 0x2C],
            "dsdt": acpi["tables"].get("DSDT") if acpi else None}


def by_guid(rows, guid):
    return [r for r in rows if r["guid"] == guid]


def check_artifact(a):
    print("--- FD11 artifact FV asserts (live) ---")
    check("FD size == 3145728 (FD_SIZE 0x300000)", len(a["fd"]) == FD11_SIZE, f"got {len(a['fd'])}")
    live = sha256(a["fd"])
    if FD11_SHA:
        check("FD sha256 == embedded", live == FD11_SHA, live)
    else:
        print(f"note: no embedded FD11 sha (recorded run built none); live sha256={live}")
    check("outer FV _FVH signature intact", a["outer_sig"] == b"_FVH", f"got {a['outer_sig']!r}")
    check("inner FV _FVH signature intact", a["inner_sig"] == b"_FVH", f"got {a['inner_sig']!r}")
    for guid, nm in ((XHCI_GUID, "XhciDxe"), (XHCI_PCIE_GUID, "XhciPciEmulationDxe")):
        r = by_guid(a["irows"], guid)
        check(f"{nm} FFS present ({guid})", len(r) == 1, f"{[(x['name'], x['size']) for x in r]}")
    ui = by_guid(a["irows"], UIAPP_GUID)
    check("UiApp present", len(ui) == 1, f"{[(x['name'], x['size']) for x in ui]}")
    check("DisplayReEnablerDxe absent (GUID)", not by_guid(a["irows"], DISPLAY_GUID))
    check("DisplayReEnablerDxe absent (UI string)",
          "DisplayReEnablerDxe".encode("utf-16le") not in a["blob"])
    check("DSDT payload present", a["dsdt"] is not None)
    if a["dsdt"] is not None:
        check("DSDT size == 16357 (merged8)", len(a["dsdt"]) == DSDT_SIZE, f"got {len(a['dsdt'])}")
        check("DSDT sha256 == 76b4f20f... (merged8)", sha256(a["dsdt"]) == DSDT_SHA, sha256(a["dsdt"]))
    _hc = a["fd"].count(b"DXE Heap\x00")
    check('raw b"DXE Heap\\x00" count == 2', _hc == 2, f"got {_hc}")
    check('raw b"DXE Heap Upper" count == 0', a["fd"].count(b"DXE Heap Upper") == 0,
          f"got {a['fd'].count(b'DXE Heap Upper')}")
    check("FVMAIN free >= 0", a["inner_free"] >= 0, f"free={a['inner_free']}")
    check("FVMAIN_COMPACT free >= 0", a["compact_free"] >= 0, f"free={a['compact_free']}")


def check_failure_log(logpath, artifact):
    print("--- FD11 absent: failure-log asserts (recorded rc=1 run) ---")
    check("FD11 artifact absent as stated", not artifact.is_file(), str(artifact))
    if not logpath.is_file():
        block(f"build log missing: {logpath}")
        return
    txt = logpath.read_text(errors="ignore")
    for tok in ("BUILD_RC=1",
                "Error    6035",
                "_HID suffix must be all hex digits",
                "Compilation failed. 1 Errors, 0 Warnings, 99 Remarks",
                "BLOCKED: iasl failed on MERGED8_DSDT/MERGED7_DSDT/MERGED6_DSDT=",
                "PATCH dwc3-host applied",
                "PATCH xhci-input applied",
                "WARN heap2-gate: memmap-heap2-fix.patch absent, FD11_ALLOW_NO_HEAP2=1",
                "heap2_at_start: ABSENT"):
        check(f"log token {tok!r}", tok in txt)
    check("log has NO EDK2 build invocation (failed pre-build at iasl)",
          "EDK2 build failed" not in txt and "build -p Platforms/Samsung/a71Pkg/a71.dsc" not in txt
          and "-b DEBUG" not in txt)
    # Root cause: merged8 DSL itself is valid with -vw 6035 (MERGE8-REPORT).
    dsl = ROOT / "acpi/merged8/a71-merged8.dsl"
    if not dsl.is_file() or not shutil.which("iasl"):
        print(f"note: -vw 6035 recompile skipped (dsl={dsl.is_file()} iasl={shutil.which('iasl')})")
        return
    work = ROOT / "tmp/phase-fd11build/harness"
    try:
        if work.exists():
            shutil.rmtree(work)
        work.mkdir(parents=True)
        r = subprocess.run(["iasl", "-vw", "6035", "-p", str(work / "DSDT"), str(dsl)],
                           capture_output=True, text=True, timeout=120)
        aml = work / "DSDT.aml"
        data = aml.read_bytes() if aml.is_file() else b""
        check("iasl -vw 6035 merged8 rc==0 and AML == 16357 B 76b4f20f...",
              r.returncode == 0 and len(data) == DSDT_SIZE and sha256(data) == DSDT_SHA,
              f"rc={r.returncode} len={len(data)} sha={sha256(data)[:16]}")
        print("method: plain iasl in fd-build-windows11.sh lacks -vw 6035; "
              "with it merged8 compiles to the expected AML (script fix NOT applied in this lane)")
    finally:
        if work.exists():
            shutil.rmtree(work, ignore_errors=True)
        try:
            work.parent.rmdir()
        except OSError:
            pass


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows11.fd"))
    ap.add_argument("--fallback-fd", default=str(ROOT / "out/SILICIUM_UEFI-windows10.fd"))
    ap.add_argument("--build-log", default=str(ROOT / "logs/phase-fd11build-build.log"))
    ap.add_argument("--seed", action="store_true", help="flip FV-header byte in tmp copy, must FAIL")
    args = ap.parse_args()

    if args.seed:
        src = Path(args.fd)
        tag = "FD11"
        if not src.is_file():
            src = Path(args.fallback_fd)
            tag = "FALLBACK windows10 (FD11 artifact absent)"
        if not src.is_file():
            print("RESULT: BLOCKED (seed source missing)")
            return 2
        seed_path = ROOT / "tmp/phase-fd11build/seed.fd"
        data = bytearray(src.read_bytes())
        if len(data) < 0x2C:
            print("RESULT: BLOCKED (seed source too short)")
            return 2
        data[0x28] ^= 0xFF
        seed_path.parent.mkdir(parents=True, exist_ok=True)
        seed_path.write_bytes(data)
        print(f"SEED applied: flipped byte 0x28 (outer _FVH) in tmp copy, source={tag} {src}")
        try:
            a = analyze(seed_path)
            if a is None:
                print("RESULT: BLOCKED (seeded parse failed)")
                return 2
            check_artifact(a)  # must FAIL on flipped signature/sha/DSDT/GUIDs
        finally:
            seed_path.unlink(missing_ok=True)
            try:
                seed_path.parent.rmdir()
            except OSError:
                pass
        if fails:
            print(f"RESULT: FAIL (seed correctly detected, {len(fails)} failed)")
            return 1
        print("RESULT: PASS (seed NOT detected -- BAD)")
        return 0

    artifact = Path(args.fd)
    print(f"FD11 harness: artifact={artifact}")
    if artifact.is_file():
        a = analyze(artifact)
        if a is None:
            print("RESULT: BLOCKED (FD11 parse failed)")
            return 2
        check_artifact(a)
    else:
        check_failure_log(Path(args.build_log), artifact)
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
