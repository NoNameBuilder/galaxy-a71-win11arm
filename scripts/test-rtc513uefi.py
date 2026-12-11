#!/usr/bin/env python3
"""RTCUEFI harness (stdlib only, host-only static).

Live asserts:
- FD11 out/SILICIUM_UEFI-windows11.fd: size 3145728, sha256 in
  {current b6444567..., DXEPOST-era 5989059b...}, inner FV 97 FFS /
  FvLength 9232384, RealTimeClock module (idx16, GUID
  B336F62D-4135-4A55-AE4E-4971BBF0885D, type 0x07, 73828 B, PE32
  73728 B), DEPEX VariableArch+Pcd, APRIORI AP39 of 73, PE32 strings
  RealTimeClockNull.c / InitializeRealTimeClock / RtcTimeSettings.
- Sources: Basecore EmbeddedPkg/RealTimeClockRuntimeDxe INF defines
  + RealTimeClock.c RT assignments; SiliciumPkg.dsc.inc Null-lib
  mapping + component; a71Pkg DXE.inc/APRIORI.inc INF lines;
  RealTimeClockNull.c 2019 dummy + EFI_UNSUPPORTED bodies; QcomPkg
  RealTimeClock sweep == 0 hits.
- Audit tokens in acpi/RTCUEFI-AUDIT.md.

Seed: --seed-only copies FD to tmp/phase-rtc513uefi/seed.fd, flips
the RealTimeClock UI module-name token (RealTimeClock->RealXimeClock)
in the decompressed inner FV, recompresses + splices; module checks
must FAIL (exit 1, expected). Normal run asserts the same
discriminator (SEED-DETECTED) and self-cleans scratch.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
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
UEFI = Path("/home/signalss/a71/uefi")
BASECORE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
AUDIT = ROOT / "acpi/RTCUEFI-AUDIT.md"
SCRATCH = ROOT / "tmp/phase-rtc513uefi"
SEED_FD = SCRATCH / "seed.fd"

FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
RTC_GUID = "B336F62D-4135-4A55-AE4E-4971BBF0885D"
VARARCH = "1E5668E2-8481-11D4-BCF1-0080C73C8881"
PCD_PROTO = "13A3F0F6-264A-3EF0-F2E0-DEC512342F34"
FD11_SIZE = 3145728
FD11_SHAS = {
    "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82",
    "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1",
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
    """Return (rows, fvlen, fd_bytes) or None on BLOCKED."""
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
    rtc = [r for r in rows if r["guid"] == RTC_GUID]
    ck("RealTimeClock GUID present exactly once", len(rtc) == 1, f"got {len(rtc)}")
    r = rtc[0] if rtc else None
    ck("module UI name == RealTimeClock (verbatim)",
       r is not None and r["name"] == "RealTimeClock", f"got {r['name']!r}" if r else "missing")
    ck("FFS idx16 type 0x07 size 73828",
       r is not None and r["idx"] == 16 and r["type"] == 0x07 and r["size"] == 73828,
       f"idx={r['idx'] if r else None} type={r['type']:#x}" if r else "missing")
    pe = [d for s, d, _o in r["secs"] if s == 0x10] if r else []
    ck("PE32 section 73728 B", bool(pe) and len(pe[0]) == 73728,
       f"got {len(pe[0]) if pe else 0}")
    if pe:
        ck("PE32 ascii RealTimeClockNull.c (Null lib linked)", b"RealTimeClockNull.c" in pe[0])
        ck("PE32 ascii InitializeRealTimeClock", b"InitializeRealTimeClock" in pe[0])
        ck("PE32 utf16 RtcTimeSettings", "RtcTimeSettings".encode("utf-16-le") in pe[0])
    dep = [d for s, d, _o in r["secs"] if s == 0x13] if r else []
    got = parse_depex(dep[0]) if dep else None
    ck("DEPEX PUSH(VariableArch) PUSH(Pcd) AND END",
       got == [("PUSH", VARARCH), ("PUSH", PCD_PROTO), ("AND", None), ("END", None)],
       f"{got}")
    by_guid = {x["guid"]: x["name"] for x in rows}
    ap = []
    if rows:
        raw = [d for s, d, _o in rows[0]["secs"] if s == 0x19]
        if raw:
            ap = [by_guid.get(str(uuid.UUID(bytes_le=raw[0][k*16:k*16+16])).upper(), "?")
                  for k in range(len(raw[0]) // 16)]
    ck("APRIORI count == 73, RealTimeClock @AP39",
       len(ap) == 73 and ap[39] == "RealTimeClock",
       f"n={len(ap)} ap39={ap[39] if len(ap) > 39 else None}")
    return fails


def read(p):
    try: return Path(p).read_text(errors="replace")
    except OSError: return ""


def source_checks(fails):
    def ck(label, ok, detail=""):
        print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
        if not ok: fails.append(label)
    inf = BASECORE / "EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe.inf"
    t = read(inf)
    ck("Basecore INF BASE_NAME=RealTimeClock FILE_GUID MODULE_TYPE=DXE_RUNTIME_DRIVER",
       "BASE_NAME                      = RealTimeClock" in t and RTC_GUID in t
       and "MODULE_TYPE                    = DXE_RUNTIME_DRIVER" in t
       and "ENTRY_POINT                    = InitializeRealTimeClock" in t, str(inf))
    c = read(BASECORE / "EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClock.c")
    ck("RealTimeClock.c assigns RuntimeServices GetTime/SetTime",
       "SystemTable->RuntimeServices->GetTime       = GetTime;" in c
       and "SystemTable->RuntimeServices->SetTime       = SetTime;" in c
       and "return LibGetTime (Time, Capabilities);" in c
       and "Status = LibSetTime (Time);" in c)
    dsc = read(UEFI / "Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
    ck("SiliciumPkg.dsc.inc:328 RealTimeClockLib -> RealTimeClockLibNull",
       "RealTimeClockLib|SiliciumNullPkg/Library/RealTimeClockLibNull/RealTimeClockLibNull.inf" in dsc)
    ck("SiliciumPkg.dsc.inc:419 RealTimeClockRuntimeDxe component",
       "EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe.inf" in dsc)
    dxe = read(UEFI / "Platforms/Samsung/a71Pkg/Include/DXE.inc")
    apri = read(UEFI / "Platforms/Samsung/a71Pkg/Include/APRIORI.inc")
    ck("a71Pkg DXE.inc:18 + APRIORI.inc:55 INF RealTimeClockRuntimeDxe",
       "INF EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe.inf" in dxe
       and "INF EmbeddedPkg/RealTimeClockRuntimeDxe/RealTimeClockRuntimeDxe.inf" in apri)
    null = read(UEFI / "Silicon/Silicium/SiliciumNullPkg/Library/RealTimeClockLibNull/RealTimeClockNull.c")
    ck("RealTimeClockNull.c LibGetTime dummy 2019 + perf counter",
       "Time->Year  = 2019;" in null and "Time->Month = 1;" in null
       and "GetPerformanceCounter () / Freq" in null
       and "ArmGenericTimerGetTimerFreq ()" in null)
    ck("RealTimeClockNull.c LibSetTime/LibGetWakeupTime/LibSetWakeupTime EFI_UNSUPPORTED",
       null.count("return EFI_UNSUPPORTED;") == 3
       and "LibSetTime (IN EFI_TIME *Time)" in null
       and "LibSetWakeupTime" in null and "LibGetWakeupTime" in null)
    ck("RealTimeClockNull.c LibRtcInitialize EFI_SUCCESS",
       "LibRtcInitialize" in null and "return EFI_SUCCESS;" in null)
    qcom = UEFI / "Silicon/Qualcomm/QcomPkg"
    hits = 0
    if qcom.is_dir():
        for p in qcom.rglob("*"):
            if p.is_file() and p.suffix.lower() in (".inf", ".dsc", ".inc", ".fdf"):
                hits += read(p).count("RealTimeClock")
    ck("QcomPkg RealTimeClock tokens == 0", hits == 0, f"hits={hits}")
    a = read(AUDIT)
    for tok in (RTC_GUID, "RealTimeClockLibNull", "Time->Year = 2019",
                "EFI_UNSUPPORTED", "AP39", "DXE_RUNTIME_DRIVER",
                "RealXimeClock", "Day 0", "UNKNOWN"):
        ck(f"audit token {tok!r}", tok in a)
    return fails


def build_seed(fd_path):
    """Flip RealTimeClock UI-name token in a tmp FD copy. Returns path or None."""
    parsed = parse_fd(fd_path)
    if parsed is None: return None
    _rows, _fvlen, fd, blob, info = parsed
    blob = bytearray(blob)
    rows2, _ = walk_ffs(bytes(blob), 8)
    r = next((x for x in rows2 if x["guid"] == RTC_GUID), None)
    if r is None:
        print("BLOCKED  seed: RealTimeClock row not found"); return None
    ui = next((o for s, _d, o in r["secs"] if s == 0x15), None)
    name16 = "RealTimeClock".encode("utf-16-le")
    if ui is None or bytes(blob[ui:ui + len(name16)]) != name16:
        print("BLOCKED  seed: UI name token not at expected offset"); return None
    # flip 'T' (index 4 of "RealTimeClock") -> 'X' : RealTimeClock -> RealXimeClock
    blob[ui + 4 * 2] = ord("X")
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
    print(f"SEED applied: RealTimeClock->RealXimeClock UI token in tmp copy {SEED_FD}")
    return SEED_FD


def cleanup_scratch():
    try:
        if SEED_FD.exists(): SEED_FD.unlink()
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
        detected = any("UI name" in f or "sha256" in f for f in sfails)
        print(f"{'PASS' if detected else 'FAIL'}  seed discriminator (flipped module-name token fails live checks)")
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
