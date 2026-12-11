#!/usr/bin/env python3
"""ENVDXE harness (stdlib only, host-only).

Identity: vendor binary-only EnvDxe (FILE_GUID 90A49AFD-422F-08AE-9611-
E788D3804845, ENTRY_POINT EfiEntry, DEPEX TRUE) under
/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/EnvDxe/.
No EnvDxe/QcomEnv source in mu_basecore feed.

Asserts:
- vendor .inf tokens (BASE_NAME/FILE_GUID/MODULE_TYPE/ENTRY_POINT/[Depex] TRUE)
  and .depex bytes == 06 08 (TRUE END).
- vendor PE: 65536 B, machine AARCH64, entry RVA 0x1000, sha256 recorded;
  .data GUIDs at VA==fileoff slots (own GUID x2, CpuArch, TimerArch,
  DXE_SERVICES, QcomEnv DC241E53); entry branch encodings
  (0x1000: b 0x1040; 0x1490: b 0x236c; 0x24d4: b . self-loop after
  InfoBlkPtr assert).
- FD10 + FD11 inner-FV EnvDxe PE32 byte-identical to vendor PE
  (same module version shipped in both); FFS GUID/type/UI, DEPEX
  TRUE END, APRIORI position AP2 (FD11).
- Length assert-like strings in PE32: exactly the enumerated 23,
  categories overflow(PcdMaximum-free 0xFFFF..ULL)=4, all rest
  BaseLib boilerplate (PcdMaximum/SafeString 13 incl. StrnLenS forms,
  MemLibGuid align 1, DevicePath 1, String overlap 1); no DxeCore
  Length literals.
- EnvDxe-own strings present (InfoBlkPtr, CPU Vectors 0x9FF8C000,
  convert-to-runtime, QcomEnv install, runtime debug table alloc).
- Basecore source tokens for boilerplate literals (SafeString.c,
  String.c, MemLibGuid.c, wrappers, PrintLibInternal.c) and
  PiDxeCis.h DXE_SERVICES offsets (AddMemorySpace 1st after Hdr,
  SetMemorySpaceAttributes after GetMemorySpaceDescriptor);
  Gcd.c RUNTIME alignment guard token.

Seed: --seed (or ENVDXE_SEED=1) copies FD11 to tmp/phase-envdxe/seed.fd,
flips first byte of EnvDxe FFS-header GUID in decompressed inner blob,
recompresses FORMAT_ALONE, patches GUIDED/FV_IMAGE sizes. Checks FAIL.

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
VENDOR_DIR = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/EnvDxe")
BASECORE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
ENV_GUID = "90A49AFD-422F-08AE-9611-E788D3804845"
PE_SHA = "10bb9c6c30444f27c609fd84330a5c46d87fa10f4663b73f618fb116af6f9839"
PE_SIZE = 65536
# .data VA slots (VA == file offset in this PE: .data VA 0xe000 raw 0xe000)
DATA_GUIDS = {0xE000: ENV_GUID, 0xE0B0: ENV_GUID,
              0xE0E0: "05AD34BA-6F02-4214-952E-4DA0398E2BB9",
              0xE0F0: "26BACCB1-6F42-11D4-BCE7-0080C73C8881",
              0xE100: "26BACCB3-6F42-11D4-BCE7-0080C73C8881",
              0xE120: "DC241E53-498B-3B59-AD17-C8B29E6B36A8"}
EXPECTED23 = [
    "((Length & 0x00000001) == 0)",
    "(AsciiStrnLenS (Format, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))",
    "(AsciiStrnLenS (String, (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))",
    "(BufferSize <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))",
    "(BufferSize <= (_gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength) * sizeof (CHAR16) + 1)",
    "(BufferSize <= (_gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength))",
    "(DestMax <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))",
    "(DestMax <= (_gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength))",
    "(DestinationLength != ((void *) 0))",
    "(Length & (sizeof (*GuidPtr) - 1)) == 0",
    "(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer)",
    "(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)DestinationBuffer)",
    "(Length - 1) <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)SourceBuffer)",
    "(Length <= (_gPcd_FixedAtBuild_PcdMaximumAsciiStringLength))",
    "(Length <= (_gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength))",
    "(Length >= sizeof (EFI_DEVICE_PATH_PROTOCOL)) && (Length < 0x00010000)",
    "(MaxBufferSize >= Length / 2)",
    "(StrnLenS ((CHAR16 *)Format, (_gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength))",
    "(StrnLenS (String, (_gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength) + 1) <= (_gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength))",
    "(UINTN)(Source - Destination) >= Length",
    "Length <= (0xFFFFFFFFFFFFFFFFULL - (UINTN)Buffer + 1)",
    "Length <= _gPcd_FixedAtBuild_PcdMaximumAsciiStringLength",
    "Length <= _gPcd_FixedAtBuild_PcdMaximumUnicodeStringLength",
]
OWN_STRINGS = [b"EnvDxe.c", b"InfoBlkPtr != ((void *) 0)",
               b"0x9FF8C000ULL == MemRegion.MemBase",
               b"Error: Unable to convert memory to runtime",
               b"Error: Unable to install QcomEnv protocol",
               b"unable to allocate memory for runtime debug table",
               b"Error: Unable to init runtime debug table",
               b"CPU Vectors"]
RE_ASCII = re.compile(rb"[ -~]{4,}")
RE_CMP = re.compile(r"(==|!=|>=|<=)")
OP = {0: "BEFORE", 1: "AFTER", 2: "PUSH", 3: "AND", 4: "OR", 5: "NOT",
      6: "TRUE", 7: "FALSE", 8: "END", 9: "SOR"}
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
            raise ValueError("FV_IMAGE GUID not found")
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


def parse_depex(d):
    out, k = [], 0
    while k < len(d):
        op = d[k]
        name = OP.get(op, f"?{op:#x}")
        if op in (0, 1, 2):
            if k + 17 > len(d):
                out.append((name, "TRUNC")); break
            out.append((name, str(uuid.UUID(bytes_le=d[k + 1:k + 17])).upper())); k += 17
        else:
            out.append((name, None)); k += 1
            if op == 8:
                break
    return out


def assert_like(data):
    out = []
    for m in RE_ASCII.finditer(data):
        s = m.group().decode("ascii", "ignore")
        if "length" in s.lower() and RE_CMP.search(s) and "%" not in s:
            out.append(s)
    return out


def apply_seed(args):
    src = resolve(args.fd11)
    if not src.is_file():
        block(f"seed source FD missing: {src}"); return None
    seed_path = Path(args.seed_fd)
    if not seed_path.is_absolute():
        seed_path = ROOT / seed_path
    allowed = (ROOT / "tmp/phase-envdxe").resolve()
    if allowed not in seed_path.resolve().parents and seed_path.resolve() != allowed:
        block(f"seed path must be under tmp/phase-envdxe/: {seed_path}"); return None
    fd = bytearray(src.read_bytes())
    try:
        blob, info = decompress_inner(bytes(fd))
    except (ValueError, lzma.LZMAError) as e:
        block(f"seed decompress failed: {e}"); return None
    try:
        srows, _, _ = walk_ffs(blob, 8)
    except Exception:
        srows = []
    row = next((r for r in srows if r["guid"] == ENV_GUID), None)
    hit = row["off"] if row else blob.find(uuid.UUID(ENV_GUID).bytes_le)
    if hit < 0 or blob[hit:hit + 16] != uuid.UUID(ENV_GUID).bytes_le:
        block("seed target EnvDxe GUID not found in inner blob"); return None
    blob = bytearray(blob)
    blob[hit] ^= 0xFF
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
    print(f"SEED applied: flipped first byte of EnvDxe GUID at blob offset 0x{hit:x} "
          f"in tmp copy {seed_path}; recompressed {old_len}->{len(new_comp)} B, sizes patched")
    return seed_path


def fd_rows(path):
    if not path.is_file():
        block(f"FD missing: {path}"); return None, None
    fd = path.read_bytes()
    try:
        blob, info = decompress_inner(fd)
        rows, fvlen, _ = walk_ffs(blob, 8)
    except (ValueError, lzma.LZMAError, struct.error) as e:
        block(f"FD parse failed {path}: {e}"); return None, None
    return rows, info


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--fd11", default=str(ROOT / "out/SILICIUM_UEFI-windows11.fd"))
    ap.add_argument("--fd10", default=str(ROOT / "out/SILICIUM_UEFI-windows10.fd"))
    ap.add_argument("--seed", action="store_true", help="flip EnvDxe GUID byte in tmp FD11 copy, must FAIL exit 1")
    ap.add_argument("--seed-fd", default=str(ROOT / "tmp/phase-envdxe/seed.fd"))
    args = ap.parse_args()
    if os.environ.get("ENVDXE_SEED") == "1":
        args.seed = True
    if args.seed:
        seeded = apply_seed(args)
        if seeded is None:
            print("RESULT: BLOCKED (seed copy failed)"); return 2
        args.fd11 = str(seeded)
        args.fd10 = str(seeded)  # seeded copy is FD11-derived; both slots must fail GUID check

    # --- vendor identity ---
    inf_p = VENDOR_DIR / "EnvDxe.inf"
    pe_p = VENDOR_DIR / "EnvDxe.efi"
    depex_p = VENDOR_DIR / "EnvDxe.depex"
    if not (inf_p.is_file() and pe_p.is_file() and depex_p.is_file()):
        block(f"vendor EnvDxe files missing under {VENDOR_DIR}")
        print("RESULT: BLOCKED"); return 2
    inf = inf_p.read_text(errors="ignore")
    for tok in ("BASE_NAME                      = EnvDxe",
                f"FILE_GUID                      = {ENV_GUID}",
                "MODULE_TYPE                    = DXE_DRIVER",
                "VERSION_STRING                 = 1.0",
                "ENTRY_POINT                    = EfiEntry",
                "PE32|EnvDxe.efi|*"):
        check(f"inf token {tok!r}", tok in inf)
    check("inf [Depex] TRUE", "TRUE" in inf.split("[Depex]")[-1])
    check("depex bytes == TRUE END (06 08)", depex_p.read_bytes() == b"\x06\x08",
          depex_p.read_bytes().hex())
    # no module source in basecore feed
    named = list(BASECORE.rglob("*EnvDxe*")) if BASECORE.exists() else []
    check("no *EnvDxe* path in mu_basecore feed", BASECORE.exists() and len(named) == 0,
          f"feed={BASECORE.exists()} hits={len(named)}")

    pe = pe_p.read_bytes()
    check("vendor PE size == 65536", len(pe) == PE_SIZE, f"got {len(pe)}")
    check("vendor PE sha256 == recorded", hashlib.sha256(pe).hexdigest() == PE_SHA)
    e_lfanew, = struct.unpack_from("<I", pe, 0x3C)
    machine, nsec = struct.unpack_from("<HH", pe, e_lfanew + 4)
    optsz, = struct.unpack_from("<H", pe, e_lfanew + 4 + 16)
    entry_rva, = struct.unpack_from("<I", pe, e_lfanew + 4 + 20 + 16)
    check("PE machine AARCH64 (0xAA64)", machine == 0xAA64, f"got {machine:#x}")
    check("PE entry RVA == 0x1000", entry_rva == 0x1000, f"got {entry_rva:#x}")
    check("PE entry insn @0x1000: b 0x1040", pe[0x1000:0x1004] == struct.pack("<I", 0x14000010))
    check("EfiEntry branch @0x1490: b 0x236c", pe[0x1490:0x1494] == struct.pack("<I", 0x140003B7))
    check("self-loop @0x24d4: b . (InfoBlk assert)", pe[0x24D4:0x24D8] == struct.pack("<I", 0x14000000))
    for va, guid in DATA_GUIDS.items():
        got = str(uuid.UUID(bytes_le=pe[va:va + 16])).upper()
        check(f".data GUID @0x{va:x} == {guid}", got == guid, f"got {got}")
    for s in OWN_STRINGS:
        check(f"PE own string {s[:40]!r}", s in pe)
    check("PE has no DxeCore Length literals",
          b"Length >= MinimalMemorySizeNeeded" not in pe and b"(*Length & 0xFFF) == 0" not in pe)

    # --- 23 Length strings ---
    got23 = assert_like(pe)
    check("assert-like Length count == 23", len(got23) == 23, f"got {len(got23)}")
    check("23 set == enumerated boilerplate set", sorted(got23) == sorted(EXPECTED23),
          f"extra={sorted(set(got23)-set(EXPECTED23))} missing={sorted(set(EXPECTED23)-set(got23))}")
    overflow = [s for s in got23 if "0xFFFFFFFFFFFFFFFFULL" in s]
    pcdmax = [s for s in got23 if "PcdMaximum" in s]
    check("category overflow 0xFFFF..ULL == 4", len(overflow) == 4, f"got {len(overflow)}")
    check("category PcdMaximum == 13", len(pcdmax) == 13, f"got {len(pcdmax)}")
    check("category MemLibGuid align == 1",
          sum(1 for s in got23 if "sizeof (*GuidPtr)" in s) == 1)
    check("category DevicePath == 1",
          sum(1 for s in got23 if "EFI_DEVICE_PATH_PROTOCOL" in s) == 1)

    # --- basecore source tokens ---
    def read_src(rel):
        p = BASECORE / rel
        return p.read_text(errors="ignore") if p.is_file() else ""

    safe = read_src("MdePkg/Library/BaseLib/SafeString.c")
    for tok in ("MaxBufferSize >= Length / 2", "DestinationLength",
                "PcdMaximumAsciiStringLength", "PcdMaximumUnicodeStringLength",
                "StrnLenS", "SAFE_STRING_CONSTRAINT_CHECK"):
        check(f"SafeString.c token {tok!r}", tok in safe)
    check("String.c PcdMaximum token",
          "PcdMaximumAsciiStringLength" in read_src("MdePkg/Library/BaseLib/String.c"))
    check("MemLibGuid.c sizeof(*GuidPtr) token",
          "sizeof (*GuidPtr)" in read_src("MdePkg/Library/BaseMemoryLib/MemLibGuid.c"))
    check("SetMemWrapper.c overflow token",
          "(Length - 1) <=" in read_src("MdePkg/Library/BaseMemoryLib/SetMemWrapper.c"))
    check("PrintLibInternal.c BufferSize/PcdMaximum token",
          "BufferSize <=" in read_src("MdePkg/Library/BasePrintLib/PrintLibInternal.c"))
    pis = read_src("MdePkg/Include/Pi/PiDxeCis.h")
    struct_at = pis.find("EFI_TABLE_HEADER                     Hdr;")
    seg = pis[struct_at:] if struct_at >= 0 else ""
    hdr_i, add_i = 0, seg.find("AddMemorySpace;")
    get_i, set_i = seg.find("GetMemorySpaceDescriptor;"), seg.find("SetMemorySpaceAttributes;")
    check("PiDxeCis DXE_SERVICES order Hdr<AddMemorySpace<GetDesc<SetAttrs(0x18/0x38/0x40)",
          struct_at >= 0 and hdr_i == 0 and 0 < add_i < get_i < set_i)
    gcd = read_src("MdeModulePkg/Core/Dxe/Gcd/Gcd.c")
    check("Gcd.c RUNTIME alignment guard token",
          "EFI_INVALID_PARAMETER" in gcd and "(Attributes & EFI_MEMORY_RUNTIME) != 0" in gcd
          and "BaseAddress & EFI_PAGE_MASK" in gcd)
    dmain = read_src("MdeModulePkg/Core/Dxe/Dispatcher/Dispatcher.c")
    check("Dispatcher APRIORI bypass token",
          "Apriori" in dmain and "RESULT = TRUE" in dmain)

    # --- FD10/FD11 binary match ---
    for label, path in (("FD11", resolve(args.fd11)), ("FD10", resolve(args.fd10))):
        rows, _info = fd_rows(path)
        if rows is None:
            continue
        r = next((x for x in rows if x["guid"] == ENV_GUID), None)
        check(f"{label} EnvDxe FFS present GUID {ENV_GUID}", r is not None,
              f"got {r['guid'] if r else None}")
        if r is None:
            continue
        check(f"{label} EnvDxe type 0x07 UI name EnvDxe",
              r["type"] == 0x07 and r["name"] == "EnvDxe",
              f"type={r['type']:#x} name={r['name']!r} idx={r['idx']}")
        pe_secs = [d for s, d in r["secs"] if s == 0x10]
        check(f"{label} EnvDxe PE32 == vendor PE (sha)",
              len(pe_secs) == 1 and hashlib.sha256(pe_secs[0]).hexdigest() == PE_SHA,
              f"secs={len(pe_secs)}")
        dep = [d for s, d in r["secs"] if s == 0x13]
        parsed = parse_depex(dep[0]) if dep else None
        check(f"{label} EnvDxe DEPEX TRUE END", parsed == [("TRUE", None), ("END", None)],
              f"{parsed}")
        if label == "FD11" and rows:
            by_guid = {x["guid"]: x["name"] for x in rows}
            raw = [d for s, d in rows[0]["secs"] if s == 0x19]
            ap = []
            if raw:
                pay = raw[0]
                ap = [by_guid.get(str(uuid.UUID(bytes_le=pay[k * 16:k * 16 + 16])).upper(), "?")
                      for k in range(len(pay) // 16)]
            check("FD11 APRIORI[2] == EnvDxe (AP2, after DxeCore/PcdDxe)",
                  len(ap) > 2 and ap[0] == "DxeCore" and ap[1] == "PcdDxe" and ap[2] == "EnvDxe",
                  f"got {ap[:4]}")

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
