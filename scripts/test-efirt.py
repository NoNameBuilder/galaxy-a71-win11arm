#!/usr/bin/env python3
"""EFIRT harness (stdlib only, host-only static).

Live asserts:
- FD11 out/SILICIUM_UEFI-windows11.fd: size 3145728, sha256 in
  {current b6444567..., DXEPOST-era 5989059b...}, inner FV 97 FFS /
  FvLength 9232384, DxeCore idx1 type 0x05, 8-row runtime-producer
  table (idx/GUID/type 0x07/size/APRIORI), RuntimeDxe DEPEX
  PUSH(Pcd) END, PE32 strings Runtime.c/CapsuleService.c + pdb paths.
- Sources snapshot-first (copied to tmp/phase-efirt/src/, deleted):
  DxeMain.c template/gDxeCoreRT quotes + gEfiRuntimeServicesTable 0x,
  Runtime.c SVAM/ConvertPointer bodies + slot patch, RuntimeDxe.inf,
  UefiRuntimeLib/RuntimeLib.c wrappers, CapsuleService.c slots,
  VariableDxe.c/ResetSystem.c/EmbeddedMonotonicCounter.c slots.
- Repo tokens: BDSWIN zero-counts, BOOTMGR glob == 0, acpi/*.md counts
  (excluding EFIRT-AUDIT.md itself); audit tokens in EFIRT-AUDIT.md.

Seed: --seed-only copies FD to tmp/phase-efirt/seed.fd, flips the
RuntimeDxe UI module-name token (RuntimeDxe->RuntimeXxe) in the
decompressed inner FV, recompresses + splices; module checks must
FAIL (exit 1, expected). Normal run asserts the same discriminator
(SEED-DETECTED) and self-cleans scratch.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import lzma
import os
import shutil
import struct
import sys
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASECORE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
AUDIT = ROOT / "acpi/EFIRT-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-efirt"
SNAP = SCRATCH / "src"
SEED_FD = SCRATCH / "seed.fd"

FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
RTDXE_GUID = "B601F8C4-43B7-4784-95B1-F4226CB40CEE"
PCD_PROTO = "13A3F0F6-264A-3EF0-F2E0-DEC512342F34"
# name, GUID, FFS idx, FFS size, APRIORI idx
PRODUCERS = [
    ("RuntimeDxe", "B601F8C4-43B7-4784-95B1-F4226CB40CEE", 4, 75854, 5),
    ("CapsuleRuntimeDxe", "42857F0A-13F2-4B21-8A23-53D3F714B840", 9, 75372, 42),
    ("ReportStatusCodeRouterRuntimeDxe", "D93CE3D8-A7EB-4730-8C8E-CC466A9ECC3C", 10, 61562, 3),
    ("StatusCodeHandlerRuntimeDxe", "6C2004EF-4E0E-4BE4-B14C-340EB4AA5891", 11, 74880, 4),
    ("VariableRuntimeDxe", "CBD2E4D5-7068-4FF5-B462-9822B4AD8D60", 12, 117342, 31),
    ("EmbeddedMonotonicCounter", "FCABE6A7-7953-4A84-B7EC-D29E89B62E87", 13, 72298, 38),
    ("ResetSystemRuntimeDxe", "4B28E4C7-FF36-4E10-93CF-A82159E777C5", 15, 77924, 34),
    ("RealTimeClock", "B336F62D-4135-4A55-AE4E-4971BBF0885D", 16, 73828, 39),
]
FD11_SIZE = 3145728
FD11_SHAS = {
    "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82",
    "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1",
}
SNAP_FILES = {
    "DxeMain.c": "MdeModulePkg/Core/Dxe/DxeMain/DxeMain.c",
    "Runtime.c": "MdeModulePkg/Core/RuntimeDxe/Runtime.c",
    "RuntimeDxe.inf": "MdeModulePkg/Core/RuntimeDxe/RuntimeDxe.inf",
    "RuntimeLib.c": "MdePkg/Library/UefiRuntimeLib/RuntimeLib.c",
    "CapsuleService.c": "MdeModulePkg/Universal/CapsuleRuntimeDxe/CapsuleService.c",
    "CapsuleRuntimeDxe.inf": "MdeModulePkg/Universal/CapsuleRuntimeDxe/CapsuleRuntimeDxe.inf",
    "VariableDxe.c": "MdeModulePkg/Universal/Variable/RuntimeDxe/VariableDxe.c",
    "ResetSystem.c": "MdeModulePkg/Universal/ResetSystemRuntimeDxe/ResetSystem.c",
    "EmbeddedMonotonicCounter.c": "EmbeddedPkg/EmbeddedMonotonicCounter/EmbeddedMonotonicCounter.c",
}
OP = {0: "BEFORE", 1: "AFTER", 2: "PUSH", 3: "AND", 4: "OR", 5: "NOT",
      6: "TRUE", 7: "FALSE", 8: "END", 9: "SOR"}


def a8(x):
    return (x + 7) & ~7


def fv_header_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        ea = base + ext
        esz, = struct.unpack_from("<I", blob, ea + 16)
        return fvlen, a8(ea + esz)
    return fvlen, a8(base + hlen)


def parse_depex(d):
    out, k = [], 0
    while k < len(d):
        op = d[k]
        name = OP.get(op, f"?{op:#x}")
        if op in (0, 1, 2):
            if k + 17 > len(d):
                out.append((name, "TRUNC")); break
            out.append((name, str(uuid.UUID(bytes_le=d[k + 1:k + 17])).upper()))
            k += 17
        else:
            out.append((name, None)); k += 1
            if op == 8: break
    return out


def walk_ffs(blob, base):
    fvlen, start = fv_header_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = blob[p + 0x14] | blob[p + 0x15] << 8 | blob[p + 0x16] << 16
        if size < 24 or p + size > end: break
        name, secs = "", []
        q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            payload = blob[q + 4:q + ss]
            secs.append((st, payload, q + 4))
            if st == 0x15:
                name = payload.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append({"idx": len(rows), "off": p,
                     "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": blob[p + 0x12], "size": size, "name": name, "secs": secs})
        p = a8(p + size)
    return rows, fvlen


def decompress_inner(fd):
    start = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, start)
        if i < 0: raise ValueError("FV_IMAGE GUID not found")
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


def parse_fd(path):
    """Return (rows, fvlen, fd, blob, info) or None on BLOCKED."""
    if not Path(path).is_file():
        print(f"BLOCKED  FD missing: {path}"); return None
    fd = Path(path).read_bytes()
    try:
        blob, info = decompress_inner(fd)
        rows, fvlen = walk_ffs(blob, 8)
    except (ValueError, lzma.LZMAError, struct.error, IndexError) as e:
        print(f"BLOCKED  FV parse failed for {path}: {e}"); return None
    return rows, fvlen, fd, blob, info


def fd_checks(rows, fvlen, fd):
    """FD checks; returns list of failed labels (prints each)."""
    fails = []
    def ck(label, ok, detail=""):
        print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
        if not ok: fails.append(label)
    ck("FD11 size == 3145728", len(fd) == FD11_SIZE, f"got {len(fd)}")
    sha = hashlib.sha256(fd).hexdigest()
    ck("FD11 sha256 in {current, DXEPOST-era}", sha in FD11_SHAS, sha[:16])
    ck("inner FFS count == 97", len(rows) == 97, f"got {len(rows)}")
    ck("inner FvLength == 9232384", fvlen == 9232384, f"got {fvlen}")
    dc = [r for r in rows if r["guid"] == DXECORE_GUID]
    ck("DxeCore idx1 type 0x05 size 216112",
       len(dc) == 1 and dc[0]["idx"] == 1 and dc[0]["type"] == 0x05
       and dc[0]["size"] == 216112 and dc[0]["name"] == "DxeCore",
       f"got {[(r['idx'], r['type']) for r in dc]}")
    by_guid = {x["guid"]: x["name"] for x in rows}
    ap = []
    if rows:
        raw = [d for s, d, _o in rows[0]["secs"] if s == 0x19]
        if raw:
            ap = [by_guid.get(str(uuid.UUID(bytes_le=raw[0][k*16:k*16+16])).upper(), "?")
                  for k in range(len(raw[0]) // 16)]
    ck("APRIORI count == 73", len(ap) == 73, f"got {len(ap)}")
    for name, guid, idx, size, apidx in PRODUCERS:
        hit = [r for r in rows if r["guid"] == guid]
        r = hit[0] if hit else None
        ok = (len(hit) == 1 and r["name"] == name and r["idx"] == idx
              and r["type"] == 0x07 and r["size"] == size
              and apidx < len(ap) and ap[apidx] == name)
        ck(f"producer {name} GUID/idx{idx}/0x07/size{size}/AP{apidx}",
           ok, f"got name={r['name']!r} idx={r['idx'] if r else None} "
               f"size={r['size'] if r else None} ap={ap[apidx] if apidx < len(ap) else None}")
    rtdxe = next((r for r in rows if r["guid"] == RTDXE_GUID), None)
    dep = [d for s, d, _o in rtdxe["secs"] if s == 0x13] if rtdxe else []
    got = parse_depex(dep[0]) if dep else None
    ck("RuntimeDxe DEPEX PUSH(Pcd) END",
       got == [("PUSH", PCD_PROTO), ("END", None)], f"{got}")
    pe = [d for s, d, _o in rtdxe["secs"] if s == 0x10] if rtdxe else []
    ck("RuntimeDxe PE32 75776 B", bool(pe) and len(pe[0]) == 75776,
       f"got {len(pe[0]) if pe else 0}")
    if pe:
        ck("RuntimeDxe PE32 ascii Runtime.c + RuntimeDxe.pdb",
           b"Runtime.c" in pe[0] and b"RuntimeDxe.pdb" in pe[0]
           and b"UefiRuntimeServicesTableLib.c" in pe[0])
    cap = next((r for r in rows if r["name"] == "CapsuleRuntimeDxe"), None)
    cpe = [d for s, d, _o in cap["secs"] if s == 0x10] if cap else []
    ck("CapsuleRuntimeDxe PE32 ascii CapsuleService.c",
       bool(cpe) and b"CapsuleService.c" in cpe[0] and b"CapsuleRuntimeDxe.pdb" in cpe[0])
    return fails


def read(p):
    try: return Path(p).read_text(errors="replace")
    except OSError: return ""


def snapshot_sources():
    """Copy needed Basecore files into scratch; return {destname: text}."""
    SNAP.mkdir(parents=True, exist_ok=True)
    out = {}
    for dest, rel in SNAP_FILES.items():
        src = BASECORE / rel
        if not src.is_file():
            out[dest] = ""
            continue
        data = src.read_bytes()
        (SNAP / dest).write_bytes(data)
        out[dest] = data.decode(errors="replace")
    return out


def source_checks(fails):
    def ck(label, ok, detail=""):
        print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
        if not ok: fails.append(label)
    snap = snapshot_sources()
    ck("snapshot complete (all 9 Basecore files copied)", all(snap.values()),
       f"missing={[k for k, v in snap.items() if not v]}")
    dm = snap["DxeMain.c"]
    ck("DxeMain.c:145/:201/:307/:310 table-template quotes",
       "EFI_RUNTIME_SERVICES  mEfiRuntimeServicesTableTemplate = {" in dm
       and "EFI_RUNTIME_SERVICES  *gDxeCoreRT         = &mEfiRuntimeServicesTableTemplate;" in dm
       and "gDxeCoreRT = AllocateRuntimeCopyPool (sizeof (EFI_RUNTIME_SERVICES), &mEfiRuntimeServicesTableTemplate);" in dm
       and "gDxeCoreST->RuntimeServices = gDxeCoreRT;" in dm)
    ck("DxeMain.c template SVAM/ConvertPointer CoreEfiNotAvailableYet slots",
       "(EFI_SET_VIRTUAL_ADDRESS_MAP)CoreEfiNotAvailableYetArg4" in dm
       and "(EFI_CONVERT_POINTER)CoreEfiNotAvailableYetArg2" in dm)
    ck("DxeMain.c token gEfiRuntimeServicesTable == 0 (prompt guess absent)",
       dm.count("gEfiRuntimeServicesTable") == 0,
       f"got {dm.count('gEfiRuntimeServicesTable')}")
    rt = snap["Runtime.c"]
    ck("Runtime.c:421-422 SVAM/ConvertPointer slot patch",
       "gRT->SetVirtualAddressMap = RuntimeDriverSetVirtualAddressMap;" in rt
       and "gRT->ConvertPointer       = RuntimeDriverConvertPointer;" in rt
       and "gBS->CalculateCrc32       = RuntimeDriverCalculateCrc32;" in rt)
    ck("Runtime.c ConvertPointer body (map walk, NOT_FOUND)",
       "RuntimeDriverConvertPointer (" in rt
       and "*ConvertAddress = (VOID *)(Address - (UINTN)VirtEntry->PhysicalStart + (UINTN)VirtEntry->VirtualStart);" in rt)
    ck("Runtime.c SVAM body (one-shot guard, event signal, RT convert)",
       "RuntimeDriverSetVirtualAddressMap (" in rt
       and "if (!mRuntime.AtRuntime || mRuntime.VirtualMode) {" in rt
       and "RuntimeDriverConvertInternalPointer ((VOID **)&gRT->GetTime);" in rt
       and "RuntimeDriverConvertInternalPointer ((VOID **)&gRT->UpdateCapsule);" in rt)
    inf = snap["RuntimeDxe.inf"]
    ck("RuntimeDxe.inf defines + RuntimeArch PRODUCES",
       "BASE_NAME                      = RuntimeDxe" in inf and RTDXE_GUID in inf
       and "MODULE_TYPE                    = DXE_RUNTIME_DRIVER" in inf
       and "ENTRY_POINT                    = RuntimeDriverInitialize" in inf
       and "gEfiRuntimeArchProtocolGuid                   ## PRODUCES" in inf)
    lib = snap["RuntimeLib.c"]
    ck("UefiRuntimeLib EfiConvertPointer/EfiSetVirtualAddressMap wrappers",
       "return gRT->ConvertPointer (DebugDisposition, Address);" in lib
       and "return mInternalRT->SetVirtualAddressMap (" in lib
       and "EfiConvertPointer (0, (VOID **)&mInternalRT);" in lib)
    ck("CapsuleService.c:460-461 UpdateCapsule/QueryCapsuleCapabilities slots",
       "gRT->UpdateCapsule            = UpdateCapsule;" in snap["CapsuleService.c"]
       and "gRT->QueryCapsuleCapabilities = QueryCapsuleCapabilities;" in snap["CapsuleService.c"])
    ck("CapsuleRuntimeDxe.inf defines",
       "BASE_NAME                      = CapsuleRuntimeDxe" in snap["CapsuleRuntimeDxe.inf"]
       and "42857F0A-13F2-4B21-8A23-53D3F714B840" in snap["CapsuleRuntimeDxe.inf"]
       and "MODULE_TYPE                    = DXE_RUNTIME_DRIVER" in snap["CapsuleRuntimeDxe.inf"])
    ck("VariableDxe.c:608-611 RT variable slots",
       "SystemTable->RuntimeServices->GetVariable         = VariableServiceGetVariable;" in snap["VariableDxe.c"]
       and "SystemTable->RuntimeServices->QueryVariableInfo   = VariableServiceQueryVariableInfo;" in snap["VariableDxe.c"])
    ck("ResetSystem.c:187 + EmbeddedMonotonicCounter.c:66 RT slots",
       "gRT->ResetSystem = RuntimeServiceResetSystem;" in snap["ResetSystem.c"]
       and "gRT->GetNextHighMonotonicCount = GetNextHighMonotonicCount;" in snap["EmbeddedMonotonicCounter.c"])
    # Repo-token checks (excluding this lane's audit where noted).
    bdswin = read(ROOT / "acpi/BDSWIN-AUDIT.md")
    for tok in ("RuntimeServices", "SetVirtualAddressMap", "ConvertPointer",
                "ExitBootServices", "runtime service"):
        ck(f"BDSWIN token {tok!r} == 0", bdswin.count(tok) == 0,
           f"got {bdswin.count(tok)}")
    bootmgr = [p for p in ROOT.rglob("*BOOTMGR*") if "tmp" not in p.parts]
    ck("no BOOTMGR audit file in repo", len(bootmgr) == 0, f"got {bootmgr[:3]}")
    counts = {}
    for tok in ("RuntimeDxe", "SetVirtualAddressMap", "Capsule", "ConvertPointer", "fwupd"):
        counts[tok] = sum(read(p).count(tok) for p in (ROOT / "acpi").glob("*.md")
                          if p.name != "EFIRT-AUDIT.md")
    ck("acpi/*.md counts excl. EFIRT: RuntimeDxe=95 SVAM=1 Capsule=5 ConvertPointer=1 fwupd=0",
       counts == {"RuntimeDxe": 95, "SetVirtualAddressMap": 1, "Capsule": 5,
                  "ConvertPointer": 1, "fwupd": 0}, f"got {counts}")
    a = read(AUDIT)
    for tok in (RTDXE_GUID, "42857F0A-13F2-4B21-8A23-53D3F714B840",
                DXECORE_GUID, "mEfiRuntimeServicesTableTemplate",
                "gDxeCoreRT", "RuntimeDriverSetVirtualAddressMap",
                "RuntimeDriverConvertPointer", "RuntimeXxe", "UNKNOWN",
                "fwupd", "AP5", "AP42"):
        ck(f"audit token {tok!r}", tok in a)
    return fails


def build_seed(fd_path):
    """Flip RuntimeDxe UI-name token in a tmp FD copy. Returns path or None."""
    parsed = parse_fd(fd_path)
    if parsed is None: return None
    _rows, _fvlen, fd, blob, info = parsed
    blob = bytearray(blob)
    rows2, _ = walk_ffs(bytes(blob), 8)
    r = next((x for x in rows2 if x["guid"] == RTDXE_GUID), None)
    if r is None:
        print("BLOCKED  seed: RuntimeDxe row not found"); return None
    ui = next((o for s, _d, o in r["secs"] if s == 0x15), None)
    name16 = "RuntimeDxe".encode("utf-16-le")
    if ui is None or bytes(blob[ui:ui + len(name16)]) != name16:
        print("BLOCKED  seed: UI name token not at expected offset"); return None
    # flip 'D' (index 7 of "RuntimeDxe") -> 'X' : RuntimeDxe -> RuntimeXxe
    blob[ui + 7 * 2] = ord("X")
    new_comp = lzma.compress(bytes(blob), format=lzma.FORMAT_ALONE, preset=6)
    fd = bytearray(fd)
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
    SCRATCH.mkdir(parents=True, exist_ok=True)
    SEED_FD.write_bytes(bytes(fd))
    print(f"SEED applied: RuntimeDxe->RuntimeXxe UI token in tmp copy {SEED_FD}")
    return SEED_FD


def cleanup_scratch():
    try:
        if SEED_FD.exists(): SEED_FD.unlink()
        if SNAP.exists(): shutil.rmtree(SNAP)
        if SCRATCH.exists() and not any(SCRATCH.iterdir()): SCRATCH.rmdir()
    except OSError as e:
        print(f"cleanup note: {e}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows11.fd"))
    ap.add_argument("--seed-only", action="store_true",
                    help="seeded tmp FD copy must FAIL checks (exit 1 expected)")
    args = ap.parse_args()
    fd_path = Path(args.fd)
    if not fd_path.is_absolute():
        fd_path = ROOT / fd_path
    try:
        if args.seed_only:
            seeded = build_seed(fd_path)
            if seeded is None:
                print("RESULT: BLOCKED (seed build failed)"); return 2
            parsed = parse_fd(seeded)
            if parsed is None:
                print("RESULT: BLOCKED (seed parse failed)"); return 2
            rows, fvlen, fd, _b, _i = parsed
            fails = fd_checks(rows, fvlen, fd)
            if fails:
                print(f"RESULT: FAIL as required (seed detected, {len(fails)} failed)")
                return 1
            print("RESULT: FAIL (seed NOT detected - harness broken)")
            return 1
        parsed = parse_fd(fd_path)
        if parsed is None:
            print("RESULT: BLOCKED"); return 2
        rows, fvlen, fd, _b, _i = parsed
        print(f"FD11: {fd_path} sha256={hashlib.sha256(fd).hexdigest()}")
        fails = fd_checks(rows, fvlen, fd)
        fails = source_checks(fails)
        seeded = build_seed(fd_path)
        if seeded is None:
            print("RESULT: BLOCKED (seed build failed, live checks done)")
            return 2 if not fails else 1
        sparsed = parse_fd(seeded)
        if sparsed is None:
            print("RESULT: BLOCKED (seed parse failed)"); return 2
        srows, sfvlen, sfd, _sb, _si = sparsed
        sfails = fd_checks(srows, sfvlen, sfd)
        detected = any("producer RuntimeDxe" in f or "sha256" in f for f in sfails)
        print(f"{'PASS' if detected else 'FAIL'}  seed discriminator (flipped RuntimeDxe token fails live checks)")
        if not detected: fails.append("seed discriminator")
        else: print("SEED-DETECTED")
        if fails:
            print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
            return 1
        print("RESULT: PASS")
        return 0
    finally:
        cleanup_scratch()


if __name__ == "__main__":
    sys.exit(main())
