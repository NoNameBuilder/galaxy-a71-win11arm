#!/usr/bin/env python3
"""PCDGUID1 harness (stdlib only, read-only on out/ + trees).

Live re-extract FD17 embedded FD from out/Mu-hakios-fd17.img (FD17BIN1
method: kernel size @img+8, gzip@2048 via zlib.decompressobj(31) stopping
at gzip EOF; plain = 464B BootShim + FD; inner FV = LZMA FORMAT_ALONE of
FV_IMAGE GUID_DEFINED section; FFS walk base 8) -> GraphicsConsoleDxe PE32
section. Build token-space GUID byte patterns from DEC GUID strings
(mixed-endian UEFI: first three fields LE = uuid bytes_le; bytes_be =
control). Search MdeModulePkg GUID (shared by PcdVideoHorizontal-
Resolution token 0x40000009 + PcdVideoVerticalResolution token
0x4000000a) and Silicium GUID (control, PcdFrameBufferWidth) in GC PE,
GC FFS raw, tree DisplayDxe.efi. Positive controls: whole inner FV +
named modules where patterns are present.
Seed (--seed): flip verdict token in a scratch audit copy
(tmp/phase-pcdguid1/) -> token check FAIL rc1; scratch self-cleaned.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-pcdguid1"
AUDIT = ROOT / "PCDGUID1-AUDIT.md"
IMG = ROOT / "out/Mu-hakios-fd17.img"
DISP_TREE = Path("/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi")
MDE_DEC = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
SIL_DEC = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dec")
IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
GC_GUID = "CCCB0C28-4B24-11D5-9A5A-0090273FC14D"
GC_FFS_SIZE, GC_PE_SIZE = 88134, 88064
GC_PE_SHA = "7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335"
DISP_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
MDE_DEC_SHA = "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31"
SIL_DEC_SHA = "e1d346b8cd55a305e3b4ef3cb3f63471489c674b4343185d615474d5890a99a4"
MDE_GUID_S = "A1AFF049-FDEB-442A-B320-13AB4CB72BBC"
SIL_GUID_S = "055720A6-A739-0047-BEC1-67FC38345453"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails, blocked = [], False


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok:
        fails.append(label)
    return ok


def block(label, detail=""):
    global blocked
    blocked = True
    print(f"BLOCKED  {label}  {detail}")


def a8(x):
    return (x + 7) & ~7


def embedded(img):  # FD17BIN1 quoted method
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d


def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)


def walk(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16):
            break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end:
            break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little")
            st = blob[q + 3]
            if ss < 4 or q + ss > p + size:
                break
            pl = blob[q + 4:q + ss]
            secs.append((st, q + 4, pl))
            if st == 0x15:
                name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(),
                         type=blob[p + 0x12], size=size, name=name, secs=secs,
                         raw=blob[p:p + size]))
        p = a8(p + size)
    return rows


def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le)
    sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])


def pe_of(row):
    return next(d for s, o, d in row["secs"] if s == 0x10)


def find_all(b, pat):
    out, i = [], 0
    while True:
        j = b.find(pat, i)
        if j < 0:
            return out
        out.append(j)
        i = j + 1


def dec_line(path, lineno):
    return path.read_text(errors="replace").splitlines()[lineno - 1].strip()


def guid_from_dec(line):
    nums = [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]+", line)]
    assert len(nums) == 11, nums
    return uuid.UUID(fields=(nums[0], nums[1], nums[2], nums[3], nums[4],
                             nums[5] << 40 | nums[6] << 32 | nums[7] << 24
                             | nums[8] << 16 | nums[9] << 8 | nums[10]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (IMG, DISP_TREE, MDE_DEC, SIL_DEC):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    # DEC definitions (live): GUID strings -> mixed-endian bytes_le patterns.
    mde_dec_line = dec_line(MDE_DEC, 261)
    sil_dec_line = dec_line(SIL_DEC, 11)
    check("DEC gEfiMdeModulePkgTokenSpaceGuid line :261 pinned",
          mde_dec_line == "gEfiMdeModulePkgTokenSpaceGuid       = { 0xA1AFF049, 0xFDEB, 0x442a, { 0xB3, 0x20, 0x13, 0xAB, 0x4C, 0xB7, 0x2B, 0xBC }}",
          mde_dec_line)
    check("DEC gSiliciumPkgTokenSpaceGuid line :11 pinned",
          sil_dec_line == "gSiliciumPkgTokenSpaceGuid          = { 0x055720A6, 0xA739, 0x0047, { 0xBE, 0xC1, 0x67, 0xFC, 0x38, 0x34, 0x54, 0x53 } }",
          sil_dec_line)
    check("DEC PcdVideoH :1986 / V :1991 tokens pinned",
          dec_line(MDE_DEC, 1986) == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009"
          and dec_line(MDE_DEC, 1991) == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a")
    check("DEC control PcdFrameBufferWidth :39 pinned",
          dec_line(SIL_DEC, 39) == "gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|0|UINT32|0x0000A000")
    check("DEC file shas pinned (read-only trees)",
          sha(MDE_DEC.read_bytes()) == MDE_DEC_SHA and sha(SIL_DEC.read_bytes()) == SIL_DEC_SHA)
    mde, sil = guid_from_dec(mde_dec_line), guid_from_dec(sil_dec_line)
    check("parsed DEC GUIDs correct (first 3 fields LE = bytes_le)",
          str(mde).upper() == MDE_GUID_S and str(sil).upper() == SIL_GUID_S
          and mde.bytes_le.hex() == "49f0afa1ebfd2a44b32013ab4cb72bbc"
          and sil.bytes_le.hex() == "a620570539a74700bec167fc38345453",
          f"{mde} {sil}")
    # FD17 extraction (FD17BIN1 method).
    img = IMG.read_bytes()
    check("FD17 img size+sha pinned", len(img) == 1564672 and sha(img) == IMG_SHA, sha(img)[:12])
    plain, fd, dec = embedded(img)
    check("BootShim+FD sha/size pinned, gzip EOF, unused 388050",
          sha(plain[:464]) == SHIM_SHA and len(fd) == 3145728 and sha(fd) == FD_SHA
          and dec.eof and len(dec.unused_data) == 388050)
    inn = inner_of(fd)
    check("inner FV len+sha pinned", len(inn) == 9232392 and sha(inn) == INNER_SHA,
          f"{len(inn)} {sha(inn)[:12]}")
    rows = walk(inn, 8)
    check("inner FFS count=97", len(rows) == 97, str(len(rows)))
    by_name = {r["name"]: r for r in rows}
    gc = by_name["GraphicsConsoleDxe"]
    gc_pe = pe_of(gc)
    check("GraphicsConsoleDxe row guid/type/FFS/PE size+sha pinned",
          gc["guid"] == GC_GUID and gc["type"] == 0x07 and gc["size"] == GC_FFS_SIZE
          and len(gc_pe) == GC_PE_SIZE and sha(gc_pe) == GC_PE_SHA,
          f"guid={gc['guid']} ffs={gc['size']} pe={len(gc_pe)} sha={sha(gc_pe)[:12]}")
    disp = DISP_TREE.read_bytes()
    check("tree DisplayDxe.efi size+sha pinned", len(disp) == 323584 and sha(disp) == DISP_SHA)
    check("FD17 DisplayDxe PE byte-identical to tree file",
          pe_of(by_name["DisplayDxe"]) == disp)
    # GUID byte census. H and V share ONE token-space GUID pattern.
    pats = {"H=Mde": mde.bytes_le, "V=Mde": mde.bytes_le, "control=Sil": sil.bytes_le,
            "MdeBE": mde.bytes, "SilBE": sil.bytes}
    for label, blob in (("GC-PE", gc_pe), ("GC-FFSraw", gc["raw"]), ("DisplayDxe-treePE", disp)):
        for pname, pat in pats.items():
            offs = find_all(blob, pat)
            want = 0
            check(f"{label} {pname} bytes_le/be count={want}", offs == [], f"offs={offsets_str(offs)}")
    # Positive controls: same patterns DO hit where GUID is embedded.
    check("inner FV Mde bytes_le =3 offsets pinned",
          find_all(inn, mde.bytes_le) == [0x35224, 0x3E600, 0x1F3234],
          str([hex(x) for x in find_all(inn, mde.bytes_le)]))
    check("inner FV Sil bytes_le =1 offset pinned",
          find_all(inn, sil.bytes_le) == [0x68EF34],
          str([hex(x) for x in find_all(inn, sil.bytes_le)]))
    check("inner FV bytes_be Mde=0 Sil=0 (encoding discriminates)",
          find_all(inn, mde.bytes) == [] and find_all(inn, sil.bytes) == [])
    check("PcdDxe PE Mde bytes_le =1 @0x9390",
          find_all(pe_of(by_name["PcdDxe"]), mde.bytes_le) == [0x9390])
    check("HiiDatabase PE Mde bytes_le =1 @0x1e448",
          find_all(pe_of(by_name["HiiDatabase"]), mde.bytes_le) == [0x1E448])
    check("SmBiosTableDxe PE Sil bytes_le =1 @0x3c48",
          find_all(pe_of(by_name["SmBiosTableDxe"]), sil.bytes_le) == [0x3C48])
    audit_path = AUDIT
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        audit_path = SCRATCH / "seed-PCDGUID1-AUDIT.md"
        audit_path.write_text(AUDIT.read_text(errors="replace").replace("PCDGUID-ABSENT", "PCDGUID-SEEDFLIP"))
        print(f"SEED  flipped verdict in {audit_path}")
    if AUDIT.exists() or args.seed:
        txt = audit_path.read_text(errors="replace")
        need = ("PCDGUID-ABSENT", "GC_FFS=88134", "GC_PE=88064", f"GC_PE_SHA={GC_PE_SHA}",
                "GC_MDE_LE=0", "GC_MDE_BE=0", "GC_SIL_LE=0", "DISP_MDE_LE=0", "DISP_SIL_LE=0",
                "INNER_MDE_LE=3", "INNER_SIL_LE=1", MDE_GUID_S, SIL_GUID_S,
                "49f0afa1ebfd2a44b32013ab4cb72bbc", "a620570539a74700bec167fc38345453",
                GC_GUID, DISP_SHA, IMG_SHA, "0x9390", "0x1e448", "0x3c48")
        check("audit tokens present", all(t in txt for t in need),
              "missing:" + ",".join(t for t in need if t not in txt))
    else:
        print("SKIP  audit tokens (PCDGUID1-AUDIT.md not written yet)")
    if args.seed:
        audit_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("seed scratch cleaned, production img untouched",
              not SCRATCH.exists() and sha(IMG.read_bytes()) == IMG_SHA
              and sha(DISP_TREE.read_bytes()) == DISP_SHA)
    else:
        check("scratch absent (clean)", not SCRATCH.exists())
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


def offsets_str(offs):
    return str([hex(x) for x in offs])


if __name__ == "__main__":
    sys.exit(main())
