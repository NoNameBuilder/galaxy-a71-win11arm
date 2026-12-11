#!/usr/bin/env python3
"""DXEPOST harness (stdlib only, host-only).

Parses out/SILICIUM_UEFI-windows11.fd (FD11, 3145728 B): outer FV +
GUIDED LZMA inner FVMAIN, FFS walk (GUID, FFS type, UI name, DEPEX
section), APRIORI file (first FFS RAW payload GUID list), and PE32
section Length-string scan for candidate modules only.

Asserts (FD11 live):
- FD11 sha256/size, inner _FVH, inner FFS count == 97.
- First 20 DXE_DRIVER (FFS type 0x07) in FV order: names + key GUIDs.
- DxeCore at FFS idx1 type 0x05; APRIORI at idx0 type 0x02.
- APRIORI payload: 73 GUIDs, order tokens (Pcd, Env, ReportStatus,
  StatusCodeHandler, Runtime, ArmCpuDxe@AP6, Xhci pair @AP53/54,
  ConSplitter@AP71, GraphicsConsole@AP72 last).
- DEPEX (opcode byte + GUID): PcdDxe/ArmCpuDxe/RuntimeDxe/Variable
  PUSH gEfiPcdProtocol; EnvDxe TRUE; StatusCodeHandler PUSH RSC+Pcd;
  ConSplitter/GraphicsConsole/XhciDxe NO_DEPEX section.
- Length assert-like counts per candidate PE32 (exact, see audit):
  EnvDxe 23, XhciDxe 22, XhciPciEmulation 16, VariableRuntimeDxe 9,
  SecurityStubDxe 7, PcdDxe 6, ConSplitterDxe 5, ArmCpuDxe 4,
  GraphicsConsoleDxe 4, RuntimeDxe 3, StatusCodeHandlerRuntimeDxe 3,
  ArmGicDxe 2, MetronomeDxe 2, ArmTimerDxe 2,
  ReportStatusCodeRouterRuntimeDxe 0. None contains the two DxeCore
  literals `Length >= MinimalMemorySizeNeeded` / `(*Length & 0xFFF) == 0`.

Seed: --seed (or DXEPOST_SEED=1) copies FD to tmp/phase-dxepost/seed.fd,
flips first byte of ArmCpuDxe file GUID in the decompressed inner blob,
recompresses FORMAT_ALONE, splices back patching GUIDED + FV_IMAGE FFS
sizes (+outer FV length on delta). Checks on seeded copy must FAIL exit 1.

Exit: 0 PASS, 1 FAIL, 2 BLOCKED (FD missing/unparseable).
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

FD11_SHA = "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1"
FD11_SIZE = 3145728
INNER_N = 97
INNER_FVLEN = 9232384
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
APRIORI_GUID = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
ARMCPU_GUID = "B8D9777E-D72A-451F-9BDB-BAFB52A68415"
PCD_GUID = "80CF7257-87AB-47F9-A3FE-D50B76D89541"
PCD_PROTO = "13A3F0F6-264A-3EF0-F2E0-DEC512342F34"  # gEfiPcdProtocolGuid
RSC_PROTO = "86212936-0E76-41C8-A03A-2AF2FC1C39E2"  # gEfiRscHandlerProtocolGuid

FIRST20_DXE = ["PcdDxe", "ArmCpuDxe", "RuntimeDxe", "SecurityStubDxe", "ScmDxe",
               "TzDxe", "WatchdogTimer", "CapsuleRuntimeDxe",
               "ReportStatusCodeRouterRuntimeDxe", "StatusCodeHandlerRuntimeDxe",
               "VariableRuntimeDxe", "EmbeddedMonotonicCounter",
               "SimpleTextInOutSerial", "ResetSystemRuntimeDxe", "RealTimeClock",
               "MetronomeDxe", "PrintDxe", "DevicePathDxe", "ConPlatformDxe",
               "ConSplitterDxe"]
FIRST8_AP = ["PcdDxe", "EnvDxe", "ReportStatusCodeRouterRuntimeDxe",
             "StatusCodeHandlerRuntimeDxe", "RuntimeDxe", "ArmCpuDxe",
             "ArmGicDxe", "MetronomeDxe"]
# assert-like: comparison op ==/!=/>=/<= present, no % format (ASSERTSCAN defn)
LENGTH_COUNTS = {"PcdDxe": 6, "EnvDxe": 23, "ReportStatusCodeRouterRuntimeDxe": 0,
                 "StatusCodeHandlerRuntimeDxe": 3, "RuntimeDxe": 3, "ArmCpuDxe": 4,
                 "ArmGicDxe": 2, "MetronomeDxe": 2, "ArmTimerDxe": 2,
                 "SecurityStubDxe": 7, "VariableRuntimeDxe": 9, "ConSplitterDxe": 5,
                 "GraphicsConsoleDxe": 4, "XhciPciEmulation": 16, "XhciDxe": 22}

OP = {0: "BEFORE", 1: "AFTER", 2: "PUSH", 3: "AND", 4: "OR", 5: "NOT",
      6: "TRUE", 7: "FALSE", 8: "END", 9: "SOR"}
RE_ASCII = re.compile(rb"[ -~]{4,}")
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


def sha256(d):
    return hashlib.sha256(d).hexdigest()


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


def parse_depex(d):
    out, k = [], 0
    while k < len(d):
        op = d[k]
        name = OP.get(op, f"?{op:#x}")
        if op in (0, 1, 2):
            if k + 17 > len(d):
                out.append((name, "TRUNC"))
                break
            out.append((name, str(uuid.UUID(bytes_le=d[k + 1:k + 17])).upper()))
            k += 17
        else:
            out.append((name, None))
            k += 1
            if op == 8:
                break
    return out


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
        name, secs = "", []
        q = p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            payload = blob[q + 4:q + ss]
            secs.append((st, payload))
            if st == 0x15:
                name = payload.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append({"idx": len(rows), "off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(),
                     "type": blob[p + 0x12], "size": size, "name": name, "secs": secs})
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


def analyze(path):
    if not path.is_file():
        block(f"FD missing: {path}")
        return None
    fd = path.read_bytes()
    sha = sha256(fd)
    # sha/size recorded (not blocked) so seeded copy yields FAIL, not BLOCKED
    check("FD11 size == 3145728", len(fd) == FD11_SIZE, f"got {len(fd)}")
    check("FD11 sha256 == recorded", sha == FD11_SHA, sha[:16])
    try:
        blob, info = decompress_inner(fd)
    except (ValueError, lzma.LZMAError, struct.error) as e:
        block(f"LZMA/FV extract failed for {path}: {e}")
        return None
    base = 8 if blob[8 + 0x28:8 + 0x2C] == b"_FVH" else None
    if base is None:
        for cand in range(0, min(0x100, len(blob) - 0x28)):
            if blob[cand + 0x28:cand + 0x2C] == b"_FVH":
                base = cand
                break
    if base is None:
        base = 8
    check("inner FV _FVH signature intact", blob[base + 0x28:base + 0x2C] == b"_FVH")
    try:
        rows, fvlen, start = walk_ffs(blob, base)
    except (struct.error, IndexError) as e:
        block(f"FV header parse failed for {path}: {e}")
        return None
    return {"fd": fd, "blob": blob, "info": info, "base": base, "rows": rows, "fvlen": fvlen}


def by_name(rows, name):
    return next((r for r in rows if r["name"] == name), None)


def assert_like_count(data):
    n = 0
    for m in RE_ASCII.finditer(data):
        s = m.group().decode("ascii", "ignore")
        if "length" in s.lower() and RE_CMP.search(s) and "%" not in s:
            n += 1
    return n


def apply_seed(args):
    src = resolve(args.fd)
    if not src.is_file():
        block(f"seed source FD missing: {src}")
        return None
    seed_path = Path(args.seed_fd)
    if not seed_path.is_absolute():
        seed_path = ROOT / seed_path
    allowed = (ROOT / "tmp/phase-dxepost").resolve()
    if allowed not in seed_path.resolve().parents and seed_path.resolve() != allowed:
        block(f"seed path must be under tmp/phase-dxepost/: {seed_path}")
        return None
    fd = bytearray(src.read_bytes())
    try:
        blob, info = decompress_inner(bytes(fd))
    except (ValueError, lzma.LZMAError) as e:
        block(f"seed decompress failed: {e}")
        return None
    target = uuid.UUID(ARMCPU_GUID).bytes_le
    # flip the FFS header GUID (not the earlier APRIORI payload copy)
    try:
        srows, _, _ = walk_ffs(blob, 8)
    except Exception:
        srows = []
    cpu_row = next((r for r in srows if r["guid"] == ARMCPU_GUID), None)
    hit = cpu_row["off"] if cpu_row else blob.find(target)
    if hit < 0 or blob[hit:hit + 16] != target:
        block("seed target ArmCpuDxe GUID not found in inner blob")
        return None
    blob = bytearray(blob)
    blob[hit] ^= 0xFF  # flip first GUID byte in tmp copy only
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
    print(f"SEED applied: flipped first byte of ArmCpuDxe GUID at blob offset 0x{hit:x} "
          f"in tmp copy {seed_path}; recompressed {old_len}->{len(new_comp)} B, sizes patched")
    return seed_path


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd", default=str(ROOT / "out/SILICIUM_UEFI-windows11.fd"))
    ap.add_argument("--seed", action="store_true", help="flip ArmCpuDxe GUID byte in tmp FD copy, must FAIL exit 1")
    ap.add_argument("--seed-fd", default=str(ROOT / "tmp/phase-dxepost/seed.fd"))
    args = ap.parse_args()
    if os.environ.get("DXEPOST_SEED") == "1":
        args.seed = True
    if args.seed:
        seeded = apply_seed(args)
        if seeded is None:
            print("RESULT: BLOCKED (seed copy failed)")
            return 2
        args.fd = str(seeded)

    print(f"FD11: {args.fd}")
    a = analyze(resolve(args.fd))
    if a is None:
        # seeded sha FAIL already recorded takes precedence over BLOCKED
        if fails:
            print(f"RESULT: FAIL ({len(fails)} failed: {', '.join(fails)})")
            return 1
        print("RESULT: BLOCKED (FD11 parse failed)")
        return 2
    rows = a["rows"]
    check("inner FFS count == 97", len(rows) == INNER_N, f"got {len(rows)}")
    check("inner FvLength == 9232384", a["fvlen"] == INNER_FVLEN, f"got {a['fvlen']}")
    if len(rows) >= 2:
        check("FFS#0 APRIORI FC510EE7 type 0x02", rows[0]["guid"] == APRIORI_GUID and rows[0]["type"] == 0x02,
              f"got {rows[0]['guid']} type={rows[0]['type']:#x} size={rows[0]['size']}")
        check("FFS#1 DxeCore type 0x05", rows[1]["guid"] == DXECORE_GUID and rows[1]["type"] == 0x05 and rows[1]["name"] == "DxeCore",
              f"got {rows[1]['guid']} type={rows[1]['type']:#x} name={rows[1]['name']!r}")

    dxe = [r for r in rows if r["type"] == 0x07]
    first20 = [r["name"] for r in dxe[:20]]
    check("first 20 DXE_DRIVER (type 0x07) FV order names", first20 == FIRST20_DXE, f"got {first20}")
    check("first DXE driver FV idx == 2 (PcdDxe)", len(dxe) > 0 and dxe[0]["idx"] == 2 and dxe[0]["guid"] == PCD_GUID,
          f"got idx={dxe[0]['idx'] if dxe else None} guid={dxe[0]['guid'] if dxe else None} name={dxe[0]['name'] if dxe else None}")
    cpu = by_name(rows, "ArmCpuDxe")
    check("ArmCpuDxe present GUID B8D9777E idx 3", cpu is not None and cpu["guid"] == ARMCPU_GUID and cpu["idx"] == 3,
          f"got {cpu['guid'] if cpu else None} idx={cpu['idx'] if cpu else None}")
    for nm, guid in (("XhciDxe", "B7F50E91-A759-412C-ADE4-DCD03E7F7C28"),
                     ("XhciPciEmulation", "BEB12BEE-F6E1-11E1-9FB8-6C626DE4AEB1"),
                     ("ConSplitterDxe", "408EDCEC-CF6D-477C-A5A8-B4844E3DE281"),
                     ("GraphicsConsoleDxe", "CCCB0C28-4B24-11D5-9A5A-0090273FC14D")):
        r = by_name(rows, nm)
        check(f"{nm} present {guid}", r is not None and r["guid"] == guid, f"got {r['guid'] if r else None} idx={r['idx'] if r else None}")

    # APRIORI payload (first FFS RAW section GUID list)
    by_guid = {r["guid"]: r["name"] for r in rows}
    ap_names = []
    if rows:
        raw = [d for s, d in rows[0]["secs"] if s == 0x19]
        if raw:
            pay = raw[0]
            ap_names = [by_guid.get(str(uuid.UUID(bytes_le=pay[k * 16:k * 16 + 16])).upper(), "?")
                        for k in range(len(pay) // 16)]
    check("APRIORI count == 73", len(ap_names) == 73, f"got {len(ap_names)}")
    check("APRIORI[0] == DxeCore, [1:9] == first-8 dispatched names",
          len(ap_names) >= 9 and ap_names[0] == "DxeCore" and ap_names[1:9] == FIRST8_AP,
          f"got {ap_names[:9]}")
    check("APRIORI ArmCpuDxe @AP6", len(ap_names) > 6 and ap_names[6] == "ArmCpuDxe", f"got {ap_names[:8]}")
    check("APRIORI XhciPciEmulation@AP53 XhciDxe@AP54",
          len(ap_names) > 54 and ap_names[53] == "XhciPciEmulation" and ap_names[54] == "XhciDxe",
          f"got AP53={ap_names[53] if len(ap_names)>53 else None} AP54={ap_names[54] if len(ap_names)>54 else None}")
    check("APRIORI ConSplitter@AP71 GraphicsConsole@AP72 (last)",
          len(ap_names) == 73 and ap_names[71] == "ConSplitterDxe" and ap_names[72] == "GraphicsConsoleDxe",
          f"got tail {ap_names[-3:] if ap_names else []}")

    def depex(name):
        r = by_name(rows, name)
        if r is None:
            return None
        d = [pay for s, pay in r["secs"] if s == 0x13]
        return parse_depex(d[0]) if d else None

    check("DEPEX PcdDxe PUSH(PcdProto) END", depex("PcdDxe") == [("PUSH", PCD_PROTO), ("END", None)], f"{depex('PcdDxe')}")
    check("DEPEX ArmCpuDxe PUSH(PcdProto) END", depex("ArmCpuDxe") == [("PUSH", PCD_PROTO), ("END", None)], f"{depex('ArmCpuDxe')}")
    check("DEPEX RuntimeDxe PUSH(PcdProto) END", depex("RuntimeDxe") == [("PUSH", PCD_PROTO), ("END", None)], f"{depex('RuntimeDxe')}")
    check("DEPEX VariableRuntimeDxe PUSH(PcdProto) END", depex("VariableRuntimeDxe") == [("PUSH", PCD_PROTO), ("END", None)], f"{depex('VariableRuntimeDxe')}")
    check("DEPEX EnvDxe TRUE END", depex("EnvDxe") == [("TRUE", None), ("END", None)], f"{depex('EnvDxe')}")
    check("DEPEX StatusCodeHandler PUSH(RSC) PUSH(Pcd) AND END",
          depex("StatusCodeHandlerRuntimeDxe") == [("PUSH", RSC_PROTO), ("PUSH", PCD_PROTO), ("AND", None), ("END", None)],
          f"{depex('StatusCodeHandlerRuntimeDxe')}")
    for nm in ("ConSplitterDxe", "GraphicsConsoleDxe", "XhciDxe"):
        check(f"DEPEX {nm} NO_DEPEX section (NULL)", depex(nm) is None, f"{depex(nm)}")

    print("--- Length assert-like counts (PE32 of candidates only) ---")
    for nm, want in LENGTH_COUNTS.items():
        r = by_name(rows, nm)
        if r is None:
            check(f"length-count {nm} == {want}", False, "module missing")
            continue
        pe = [d for s, d in r["secs"] if s == 0x10]
        data = pe[0] if pe else b""
        got = assert_like_count(data)
        check(f"length-count {nm} == {want}", got == want, f"got {got} pe32={len(data)}")
        check(f"{nm} PE32 has no DxeCore Length literals",
              b"Length >= MinimalMemorySizeNeeded" not in data and b"(*Length & 0xFFF) == 0" not in data)
    xh = by_name(rows, "XhciDxe")
    if xh:
        pe = [d for s, d in xh["secs"] if s == 0x10][0]
        check("XhciDxe CapLength DEBUG string present", b"(Xhc->CapLength != 0)" in pe)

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
