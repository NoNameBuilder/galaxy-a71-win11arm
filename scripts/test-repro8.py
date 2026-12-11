#!/usr/bin/env python3
"""REPRO8 harness (stdlib only, host-only).

Re-extracts embedded FDs from out/Mu-a71-boot11.img (OLD FD 5989059b...)
and out/Mu-a71-boot12.img (NEW FD b6444567...), decompresses the inner
FVMAIN_COMPACT FV from the FV_IMAGE (LZMA) FFS in each, and asserts:
inner diff count == 8, offsets 247560..247567, single run in PcdDxe
FFS PE32 section, RSDS/PDB70 GUID field identification (COFF ts == 0,
PE CheckSum == 0, debug entry ts == 0, GUID tail == b"LLD PDB.").

--seed: flips one byte in a tmp copy of the NEW inner FV under
tmp/phase-repro8/seed/ (offset 248560), then runs the inner diff
asserts: count != 8 must FAIL (exit 1, expected). Seed copy self-cleans.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse
import hashlib
import lzma
import re
import struct
import sys
import uuid
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HDR = struct.Struct("<8sIIIIIIIIII16s512s32s1024sIQI")  # Android boot v1, 1648 B
BOOT11_SHA = "592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17"
BOOT12_SHA = "81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5"
OLD_FD_SHA = "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1"
NEW_FD_SHA = "b6444567515dec196b9ff4b470385e938053e1e95f454dacd1640df720132a82"
FD_LEN = 3145728
BOOTSHIM_LEN = 464
GZIP_OLD, GZIP_NEW = 1171173, 1170907
INNER_LEN = 9232392
INNER_OLD_SHA = "5b0613884a70e8cb14299e4149aa15e41726210a2d32517e4a505ec6f7ae3efd"
INNER_NEW_SHA = "e6b6c0edc6638b0a7a1f1fe66749e8a49c2d0b1b02fec4642c97c40b6df70bba"
DIFF_OFFS = list(range(247560, 247568))
OLD8 = "e5ded2d05b228bc9"
NEW8 = "b8685d35b6636f2b"
OLD_GUID = "d0d2dee5-225b-c98b-4c4c-44205044422e"
NEW_GUID = "355d68b8-63b6-2b6f-4c4c-44205044422e"
PCD_GUID = "80CF7257-87AB-47F9-A3FE-D50B76D89541"
PCD_OFF, PCD_SIZE = 217440, 91426
PE_SEC_OFF, PE_SEC_SIZE = 217708, 91140
PE_PAYLOAD_OFF = PE_SEC_OFF + 4
RSDS_INNER_OFF = 247556
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
SEED_FLIP_OFF = 248560
FAILS = []
CHECKS = 0


def check(name, ok, detail=""):
    global CHECKS
    CHECKS += 1
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))
    if not ok:
        FAILS.append(name)
    return ok


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def sha256_file(p):
    h = hashlib.sha256()
    with p.open("rb") as f:
        for c in iter(lambda: f.read(1 << 20), b""):
            h.update(c)
    return h.hexdigest()


def a8(x):
    return (x + 7) & ~7


def extract_fd(img: Path):
    data = img.read_bytes()
    vals = HDR.unpack_from(data)
    magic, ksize, _ka, _rs, _ra, _ss, _sa, _tg, pagesize = vals[:9]
    kernel = data[pagesize:pagesize + ksize]
    d = zlib.decompressobj(31)
    plain = d.decompress(kernel) + d.flush()
    consumed = len(kernel) - len(d.unused_data)
    return {
        "data": data, "magic": magic, "ksize": ksize, "pagesize": pagesize,
        "gzip_consumed": consumed, "gzip_eof": d.eof, "plain": plain,
        "fd": plain[BOOTSHIM_LEN:], "shim_sha": sha256(plain[:BOOTSHIM_LEN]),
    }


def decompress_inner(fd: bytes):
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
        blob = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
        return blob, {"ffs_off": i, "ffs_size": int.from_bytes(fd[i + 20:i + 23], "little"),
                      "ffs_type": fd[i + 18], "sec_off": sec, "sec_size": size,
                      "sec_type": fd[sec + 3], "doff": doff}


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
            if st == 0x15:
                name = blob[q + 4:q + ss].decode("utf-16-le", "replace").rstrip("\x00")
            secs.append((q, ss, st))
            q = (q + ss + 3) & ~3
        rows.append({"off": p, "guid": str(uuid.UUID(bytes_le=g)).upper(), "size": size,
                     "type": blob[p + 18], "name": name, "secs": secs})
        p = a8(p + size)
    return rows, fvlen, start


def parse_pcd_pe(blob):
    """PE32+ info for PcdDxe PE32 section payload; assumes layout constants."""
    pe = blob[PE_PAYLOAD_OFF:PE_SEC_OFF + PE_SEC_SIZE]
    elfanew, = struct.unpack_from("<I", pe, 0x3C)
    coff = elfanew + 4
    machine, nsec, cts, _ps, _ns, opth, _ch = struct.unpack_from("<HHIIIHH", pe, coff)
    opt = coff + 20
    magic, = struct.unpack_from("<H", pe, opt)
    csum, = struct.unpack_from("<I", pe, opt + 64)
    dd = opt + 112
    dirs = [struct.unpack_from("<II", pe, dd + i * 8) for i in range(16)]
    sectab = opt + opth
    secs = []
    for si in range(nsec):
        soff = sectab + si * 40
        nm = pe[soff:soff + 8].rstrip(b"\x00").decode()
        vsz, va, rawsz, rawptr = struct.unpack_from("<IIII", pe, soff + 8)
        secs.append((nm, va, vsz, rawptr, rawsz))

    def rva2off(rva):
        for nm, va, vsz, rawptr, rawsz in secs:
            if va <= rva < va + max(vsz, rawsz):
                return rawptr + (rva - va), nm
        return None, None

    dva, dsz = dirs[6]
    doff, _sn = rva2off(dva)
    entry = struct.unpack_from("<IIHHIIII", pe, doff)
    raw = pe[entry[7]:entry[7] + entry[5]]
    return {"machine": machine, "nsec": nsec, "coff_ts": cts, "opt_magic": magic,
            "checksum": csum, "checksum_off": opt + 64, "dirs": dirs,
            "debug_rva": dva, "debug_size": dsz, "debug_fileoff": doff,
            "dbg_char": entry[0], "dbg_ts": entry[1], "dbg_type": entry[4],
            "dbg_sizedata": entry[5], "dbg_addrraw": entry[6], "dbg_ptrraw": entry[7],
            "raw": raw, "secs": secs}


def verify(old_ex, new_ex, live_fd, old_inner, new_inner, old_meta, new_meta):
    check("boot11 image sha256 == audit", sha256(old_ex["data"]) == BOOT11_SHA, sha256(old_ex["data"]))
    check("boot12 image sha256 == audit", sha256(new_ex["data"]) == BOOT12_SHA, sha256(new_ex["data"]))
    check("boot11 gzip consumed == 1171173, plain == BootShim+FD",
          old_ex["gzip_consumed"] == GZIP_OLD and old_ex["gzip_eof"] and len(old_ex["plain"]) == BOOTSHIM_LEN + FD_LEN)
    check("boot12 gzip consumed == 1170907, plain == BootShim+FD",
          new_ex["gzip_consumed"] == GZIP_NEW and new_ex["gzip_eof"] and len(new_ex["plain"]) == BOOTSHIM_LEN + FD_LEN)
    check("embedded OLD FD sha256 == 5989059b...", sha256(old_ex["fd"]) == OLD_FD_SHA, sha256(old_ex["fd"]))
    check("embedded NEW FD sha256 == b6444567...", sha256(new_ex["fd"]) == NEW_FD_SHA, sha256(new_ex["fd"]))
    check("boot12 embedded FD == live out/SILICIUM_UEFI-windows11.fd", new_ex["fd"] == live_fd)
    check("outer FV _FVH intact (both FDs)", old_ex["fd"][0x28:0x2C] == b"_FVH" and new_ex["fd"][0x28:0x2C] == b"_FVH")
    check("outer FV_IMAGE FFS off 499712 type 0x0B, sec type 0x02 LZMA doff 24 (both)",
          old_meta["ffs_off"] == new_meta["ffs_off"] == 499712
          and old_meta["ffs_type"] == new_meta["ffs_type"] == 0x0B
          and old_meta["sec_type"] == new_meta["sec_type"] == 0x02 and old_meta["doff"] == new_meta["doff"] == 24)
    check("outer FV_IMAGE FFS size old 1137523 -> new 1137306 (-217)",
          old_meta["ffs_size"] == 1137523 and new_meta["ffs_size"] == 1137306,
          f"{old_meta['ffs_size']}->{new_meta['ffs_size']}")
    raw_diffs = [i for i, (a, b) in enumerate(zip(old_ex["fd"], new_ex["fd"])) if a != b]
    check("raw FD diff count == 1057976, first offset 8413 (byte 8414 1-based)",
          len(raw_diffs) == 1057976 and raw_diffs[:1] == [8413], f"n={len(raw_diffs)} first={raw_diffs[:1]}")

    check("inner FV len == 9232392 (both)", len(old_inner) == len(new_inner) == INNER_LEN)
    check("inner FV sha old == 5b061388...", sha256(old_inner) == INNER_OLD_SHA, sha256(old_inner))
    check("inner FV sha new == e6b6c0ed...", sha256(new_inner) == INNER_NEW_SHA, sha256(new_inner))
    in_base = 8
    check("inner FV _FVH at base 8 (both)", old_inner[in_base + 0x28:in_base + 0x2C] == b"_FVH"
          and new_inner[in_base + 0x28:in_base + 0x2C] == b"_FVH")
    irows_o, ifvlen_o, _ = walk_ffs(old_inner, in_base)
    irows_n, ifvlen_n, _ = walk_ffs(new_inner, in_base)
    sig_o = [(r["off"], r["guid"], r["name"], r["size"], r["type"]) for r in irows_o]
    sig_n = [(r["off"], r["guid"], r["name"], r["size"], r["type"]) for r in irows_n]
    check("inner FvLength == 9232384, FFS count == 97 (both)", ifvlen_o == ifvlen_n == 9232384 and len(irows_o) == len(irows_n) == 97)
    check("inner FFS table identical old vs new (off/guid/name/size/type)", sig_o == sig_n)

    diffs = [i for i, (a, b) in enumerate(zip(old_inner, new_inner)) if a != b]
    check("inner diff count == 8", len(diffs) == 8, f"count={len(diffs)}")
    check("inner diff offsets == 247560..247567", diffs == DIFF_OFFS, f"{diffs[:20]}")
    check("inner diff single run [247560,247567]", diffs == list(range(diffs[0], diffs[0] + 8)) if diffs else False)

    pcd_o = [r for r in irows_o if r["guid"] == PCD_GUID]
    pcd = pcd_o[0] if len(pcd_o) == 1 else None
    check("owning FFS PcdDxe 80CF7257... off 217440 size 91426 type 7",
          pcd is not None and pcd["off"] == PCD_OFF and pcd["size"] == PCD_SIZE and pcd["type"] == 0x07 and pcd["name"] == "PcdDxe",
          f"{pcd_o}")
    if pcd is not None:
        check("diff rel to FFS start == 30120 (0x7598)", DIFF_OFFS[0] - pcd["off"] == 30120)
        pe_sec = [s for s in pcd["secs"] if s[2] == 0x10]
        check("owning section PE32 (0x10) off 217708 size 91140; payload rel diff 29848 (0x7498)",
              len(pe_sec) == 1 and pe_sec[0][0] == PE_SEC_OFF and pe_sec[0][1] == PE_SEC_SIZE
              and DIFF_OFFS[0] - PE_PAYLOAD_OFF == 29848)

    check("old 8B == e5ded2d05b228bc9", old_inner[247560:247568].hex() == OLD8, old_inner[247560:247568].hex())
    check("new 8B == b8685d35b6636f2b", new_inner[247560:247568].hex() == NEW8, new_inner[247560:247568].hex())
    check("RSDS sig at inner 247556 (both)", old_inner[RSDS_INNER_OFF:RSDS_INNER_OFF + 4] == b"RSDS"
          and new_inner[RSDS_INNER_OFF:RSDS_INNER_OFF + 4] == b"RSDS")
    check("full PDB GUID old == d0d2dee5-225b-c98b-4c4c-44205044422e",
          str(uuid.UUID(bytes_le=old_inner[247560:247576])) == OLD_GUID)
    check("full PDB GUID new == 355d68b8-63b6-2b6f-4c4c-44205044422e",
          str(uuid.UUID(bytes_le=new_inner[247560:247576])) == NEW_GUID)
    check("GUID tail8 identical == b'LLD PDB.' (both)",
          old_inner[247568:247576] == new_inner[247568:247576] == b"LLD PDB.")
    check("CodeView Age == 1 at inner 247576 (both)",
          struct.unpack_from("<I", old_inner, 247576)[0] == struct.unpack_from("<I", new_inner, 247576)[0] == 1)
    path_o = old_inner[247580:247580 + 143]
    check("PDB path 143B incl NUL ends PcdDxe.pdb (both, identical)",
          path_o == new_inner[247580:247580 + 143] and path_o.endswith(b"PcdDxe.pdb\x00"))

    for lbl, blob in (("old", old_inner), ("new", new_inner)):
        pe = parse_pcd_pe(blob)
        rdata = [s for s in pe["secs"] if s[0] == ".rdata"]
        check(f"{lbl} PE COFF TimeDateStamp == 0, CheckSum == 0 (opt 0x20B, machine 0xAA64, nsec 105)",
              pe["coff_ts"] == 0 and pe["checksum"] == 0 and pe["opt_magic"] == 0x20B and pe["machine"] == 0xAA64 and pe["nsec"] == 105,
              f"ts={pe['coff_ts']:#x} csum={pe['checksum']:#x}")
        check(f"{lbl} PE debug dir6 RVA 0x8678 size 0x1C -> .rdata fileoff 0x7478",
              pe["debug_rva"] == 0x8678 and pe["debug_size"] == 0x1C and pe["debug_fileoff"] == 0x7478
              and len(rdata) == 1 and rdata[0][1] == 0x7000 and rdata[0][3] == 0x5E00)
        check(f"{lbl} debug entry Type=2 CODEVIEW ts=0 SizeOfData=167 AddrRaw=0x8694 PtrRaw=0x7494",
              pe["dbg_type"] == 2 and pe["dbg_ts"] == 0 and pe["dbg_sizedata"] == 167
              and pe["dbg_addrraw"] == 0x8694 and pe["dbg_ptrraw"] == 0x7494)
        check(f"{lbl} diff RVA 0x8698 = .rdata+0x1698, CodeView+4 (GUID start)",
              pe["dbg_ptrraw"] + 4 == 0x7498 and 0x7000 + (0x7498 - 0x5E00) == 0x8698)

    def rsds_list(blob):
        return [(m.start(), blob[m.start() + 4:m.start() + 20].hex()) for m in re.finditer(b"RSDS", blob)]

    ro, rn = rsds_list(old_inner), rsds_list(new_inner)
    check("RSDS records == 45 (both), 44 with 'LLD PDB.' tail",
          len(ro) == len(rn) == 45 and sum(1 for _p, g in ro if g.endswith("4c4c44205044422e")) == 44)
    check("only differing RSDS record is at 247556 (PcdDxe)",
          [(a, b) for a, b in zip(ro, rn) if a != b] ==
          [((RSDS_INNER_OFF, OLD8 + "4c4c44205044422e"), (RSDS_INNER_OFF, NEW8 + "4c4c44205044422e"))])


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true", help="flip byte in tmp inner copy; inner diff must FAIL")
    args = ap.parse_args()
    boot11 = ROOT / "out" / "Mu-a71-boot11.img"
    boot12 = ROOT / "out" / "Mu-a71-boot12.img"
    live_fd_path = ROOT / "out" / "SILICIUM_UEFI-windows11.fd"
    missing = [p for p in (boot11, boot12, live_fd_path) if not p.is_file()]
    if missing:
        for p in missing:
            print(f"MISSING: {p}", file=sys.stderr)
        return 2
    prod_before = {p: sha256_file(p) for p in (boot11, boot12, live_fd_path)}
    try:
        old_ex = extract_fd(boot11)
        new_ex = extract_fd(boot12)
        old_inner, old_meta = decompress_inner(old_ex["fd"])
        new_inner, new_meta = decompress_inner(new_ex["fd"])
    except (ValueError, lzma.LZMAError, struct.error, IndexError, zlib.error) as e:
        print(f"FAIL extract/decompress: {e}")
        return 1
    live_fd = live_fd_path.read_bytes()

    if args.seed:
        scratch = (ROOT / "tmp" / "phase-repro8").resolve()
        if ROOT.resolve() not in scratch.parents:
            print(f"BLOCKED: seed dir escapes project: {scratch}", file=sys.stderr)
            return 2
        seed_dir = scratch / "seed"
        seed_path = seed_dir / "inner-new-seed.bin"
        try:
            seed_dir.mkdir(parents=True, exist_ok=True)
            seeded = bytearray(new_inner)
            seeded[SEED_FLIP_OFF] ^= 0xFF
            seed_path.write_bytes(bytes(seeded))
            print(f"seed: flipped byte at inner offset {SEED_FLIP_OFF} in tmp copy {seed_path}")
            verify(old_ex, new_ex, live_fd, old_inner, seed_path.read_bytes(), old_meta, new_meta)
        finally:
            try:
                if seed_path.is_file():
                    seed_path.unlink()
                if seed_dir.is_dir():
                    seed_dir.rmdir()
                if scratch.is_dir():
                    scratch.rmdir()
            except OSError:
                pass
        prod_after = {p: sha256_file(p) for p in (boot11, boot12, live_fd_path)}
        prod_ok = prod_after == prod_before
        check("production artifacts untouched by seed", prod_ok)
        detected = ("inner diff count == 8" in FAILS or "inner diff offsets == 247560..247567" in FAILS
                    or "inner FV sha new == e6b6c0ed..." in FAILS)
        if detected and prod_ok:
            print("RESULT FAIL (seed, expected): tmp inner byte flip made count != 8 / offsets mismatch; production untouched")
        elif not detected:
            print("RESULT FAIL (seed): byte flip NOT detected")
        else:
            print("RESULT FAIL (seed): production artifact changed")
        return 1

    verify(old_ex, new_ex, live_fd, old_inner, new_inner, old_meta, new_meta)
    print(f"RESULT {'PASS' if not FAILS else 'FAIL'}: {len(FAILS)} failure(s), {CHECKS} checks")
    return 0 if not FAILS else 1


if __name__ == "__main__":
    sys.exit(main())
