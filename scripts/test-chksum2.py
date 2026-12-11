#!/usr/bin/env python3
"""CHKSUM2 harness (stdlib only, host-only).

Reparses every FV header in windows10.fd (+ windows11.fd diff): raw fd
signature scan, decompressed inner blob, nested-FV census (FV_IMAGE
files/sections, GUIDED/COMPRESSION sections). Asserts all valid
HeaderLengths even (8-multiple), counts, Sum16==0, sha256 pin.
Source checks: CheckSum.c:118, Ffs.c:98 sole caller, GetFwVolHeader
callers, GenFv HeaderLength construction (56 + 8*k).

Seed: --seed flips outer HeaderLength low byte (0x48 -> 0x49) in a tmp
fd copy under tmp/phase-chksum2/ and re-checks: odd-detect must FAIL.
Exit: 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, os, re, struct, sys, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASECORE = Path("/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c")
FDS = {  # name: (path, sha256, inner FvLength, inner FFS count)
    "windows10": ("out/SILICIUM_UEFI-windows10.fd",
                  "11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd", 0x8AC000, 95),
    "windows11": ("out/SILICIUM_UEFI-windows11.fd",
                  "5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1", 0x8CE000, 97),
}
FV_IMAGE_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
LZMA_GUID = uuid.UUID("EE4E5898-3914-4259-9D6E-DC7BD79403CF")
FFS2_GUID = "8C8CE578-8A3D-4F1C-9935-896185C32DD3"
fails, blocked = [], False

def check(label, ok, detail=""):
    print(f"{'PASS' if ok else 'FAIL'}  {label}" + (f"  {detail}" if detail else ""))
    if not ok: fails.append(label)
    return ok

def block(label):
    global blocked; blocked = True; print(f"BLOCKED  {label}")

def a8(x): return (x + 7) & ~7

def find_all(b, pat):
    out, s = [], 0
    while True:
        i = b.find(pat, s)
        if i < 0: return out
        out.append(i); s = i + 1

def fv_valid(b, base):
    """Return dict if b[base:] is a well-formed FV header, else None."""
    if base < 0 or base + 0x38 > len(b): return None
    if b[base+0x28:base+0x2C] != b"_FVH": return None
    fvlen, = struct.unpack_from("<Q", b, base + 0x20)
    hlen, = struct.unpack_from("<H", b, base + 0x30)
    ext, = struct.unpack_from("<H", b, base + 0x34)
    if b[base+0x37] != 2: return None                      # Revision
    if str(uuid.UUID(bytes_le=b[base+0x10:base+0x20])).upper() != FFS2_GUID: return None
    if hlen < 0x38 or hlen % 8 != 0: return None           # 56 + 8*k
    bm, k = [], 0
    while base + 0x38 + 8*(k+1) <= base + hlen and k < 64:
        nb, ln = struct.unpack_from("<II", b, base + 0x38 + 8*k)
        bm.append((nb, ln)); k += 1
        if nb == 0 and ln == 0: break
    else:
        return None
    if 0x38 + 8*k != hlen: return None                     # BlockMap ends at HeaderLength
    if fvlen < hlen or base + fvlen > len(b) + 8: return None  # blob has fvlen+8 slack (8B prefix)
    s16 = sum(struct.unpack_from(f"<{hlen//2}H", b, base)) & 0xFFFF
    return dict(base=base, fvlen=fvlen, hlen=hlen, ext=ext, bm=bm, sum16=s16)

def decompress_inner(fd):
    st = 0
    while True:
        i = fd.find(FV_IMAGE_GUID.bytes_le, st)
        if i < 0: raise ValueError("FV_IMAGE GUID not found")
        st = i + 1; sec = i + 24
        size = int.from_bytes(fd[sec:sec+3], "little")
        if fd[sec+3] != 0x02 or fd[sec+4:sec+20] != LZMA_GUID.bytes_le: continue
        doff, = struct.unpack_from("<H", fd, sec + 20)
        blob = lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec+doff:sec+size])
        return blob

def walk_ffs(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext:
        esz, = struct.unpack_from("<I", blob, base + ext + 16); start = a8(base + ext + esz)
    else:
        start = a8(base + hlen)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p+16]
        if g in (b"\xff"*16, b"\x00"*16): break
        size = int.from_bytes(blob[p+0x14:p+0x17], "little")
        if size < 24 or p + size > end: break
        name, q = "", p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q+3], "little"); sst = blob[q+3]
            if ss < 4 or q + ss > p + size: break
            if sst == 0x15: name = blob[q+4:q+ss].decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(), size=size,
                         type=blob[p+0x12], name=name))
        p = a8(p + size)
    return rows

def section_types(buf, rows):
    out = []
    for r in rows:
        q, end = r["off"] + 24, r["off"] + r["size"]
        while q + 4 <= end:
            ss = int.from_bytes(buf[q:q+3], "little"); sst = buf[q+3]
            if ss < 4 or q + ss > end: break
            out.append(sst); q = (q + ss + 3) & ~3
    return out

def check_fd(name, path, expect_sha, expect_inner_len, expect_ffs):
    print(f"--- {name}: {path} ---")
    if not path.is_file(): block(f"FD missing {path}"); return
    fd = path.read_bytes()
    check(f"{name} size 3145728", len(fd) == 3145728, str(len(fd)))
    check(f"{name} sha256 pinned", hashlib.sha256(fd).hexdigest() == expect_sha,
          hashlib.sha256(fd).hexdigest()[:16] + "...")
    # every _FVH hit, raw + decompressed layers
    try: blob = decompress_inner(fd)
    except Exception as e: block(f"{name} decompress: {e}"); return
    valid, odd_cand = [], []
    for layer, buf in (("fd", fd), ("blob", blob)):
        for h in find_all(buf, b"_FVH"):
            v = fv_valid(buf, h - 0x28)
            tag = f"{layer} sig@0x{h:x} fvbase=0x{h-0x28:x}"
            hl_raw, = struct.unpack_from("<H", buf, h - 0x28 + 0x30) if h >= 0x28 else (None,)
            if hl_raw is not None and hl_raw & 1: odd_cand.append((layer, hex(hl_raw)))
            if v:
                valid.append(v)
                print(f"  FV {name} {tag}: HeaderLength=0x{v['hlen']:x} FvLength=0x{v['fvlen']:x} "
                      f"ExtOff=0x{v['ext']:x} Sum16=0x{v['sum16']:04x} BlockMap={v['bm']}")
            else:
                print(f"  REJ {name} {tag}: not a well-formed FV header (raw HeaderLength={hl_raw})")
    check(f"{name} valid FV count == 2 (outer+inner, no nested)", len(valid) == 2, str(len(valid)))
    check(f"{name} all candidate HeaderLengths even (odd count 0)", len(odd_cand) == 0,
          f"odd={odd_cand}")
    check(f"{name} all HeaderLengths %8==0", all(v["hlen"] % 8 == 0 for v in valid))
    check(f"{name} all Sum16==0", all(v["sum16"] == 0 for v in valid))
    check(f"{name} raw _FVH x1 @0x28, blob _FVH x1 @0x30",
          find_all(fd, b"_FVH") == [0x28] and find_all(blob, b"_FVH") == [0x30],
          f"fd={[hex(x) for x in find_all(fd, b'_FVH')]} blob={[hex(x) for x in find_all(blob, b'_FVH')]}")
    if len(valid) == 2:
        check(f"{name} outer FV: HL 0x48 FvLength 0x300000", valid[0]["hlen"] == 0x48 and valid[0]["fvlen"] == 0x300000)
        check(f"{name} inner FV: HL 0x48 FvLength 0x{expect_inner_len:x} ExtOff 0x60",
              valid[1]["hlen"] == 0x48 and valid[1]["fvlen"] == expect_inner_len and valid[1]["ext"] == 0x60)
    # nested census: no FV_IMAGE file/section, no compressed section inside inner FV
    rows = walk_ffs(blob, 8)
    check(f"{name} inner FFS count {expect_ffs}", len(rows) == expect_ffs, str(len(rows)))
    check(f"{name} inner FV_IMAGE-type FFS == 0", sum(r["type"] == 0x0B for r in rows) == 0)
    sts = section_types(blob, rows)
    check(f"{name} inner sections: no FV_IMAGE(0x17)/GUIDED(0x02)/COMPRESSION(0x01)",
          0x17 not in sts and 0x02 not in sts and 0x01 not in sts,
          f"types={sorted(set(hex(s) for s in sts))}")

def check_source(base):
    print("--- source (basecore feed) ---")
    cs = base/"MdePkg/Library/BaseLib/CheckSum.c"
    ffs = base/"MdeModulePkg/Core/Dxe/FwVol/Ffs.c"
    fw = base/"MdeModulePkg/Core/Dxe/FwVol/FwVol.c"
    if not (cs.is_file() and ffs.is_file() and fw.is_file()):
        print("FALLBACK source absent, binary checks stand"); return
    cl = cs.read_text(errors="ignore").splitlines()
    check("CheckSum.c:118 ASSERT ((Length & 0x1) == 0)",
          cl[117].strip() == "ASSERT ((Length & 0x1) == 0);")
    fl = ffs.read_text(errors="ignore").splitlines()
    check("Ffs.c:98 CalculateSum16(FvHeader, HeaderLength)",
          "CalculateSum16 ((UINT16 *)FvHeader, FvHeader->HeaderLength)" in fl[97])
    wl = fw.read_text(errors="ignore").splitlines()
    seg = "\n".join(wl[174:242])  # GetFwVolHeader def :175-242
    check("GetFwVolHeader: sig :201 + FS-GUID :209 checks only, no HeaderLength guard",
          "TempFvh.Signature != EFI_FVH_SIGNATURE" in seg and "HeaderLength &" not in seg
          and "% 8" not in seg and "AllocatePool (TempFvh.HeaderLength)" in seg)
    hits = []
    for sub in ("MdePkg", "MdeModulePkg"):
        for p in (base/sub).rglob("*.c"):
            for n, l in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                if re.search(r"\bCalculateSum16\s*\(", l): hits.append((str(p.relative_to(base)), n))
    check("CalculateSum16 firmware callers: CheckSum.c def/wrapper + Ffs.c:98 only",
          sorted(h[0] for h in hits) == sorted(["MdePkg/Library/BaseLib/CheckSum.c"]*2
                                              + ["MdeModulePkg/Core/Dxe/FwVol/Ffs.c"]), str(hits))
    gf = base/"BaseTools/Source/C/GenFv/GenFvInternalLib.c"
    gl = gf.read_text(errors="ignore").splitlines()
    check("GenFvInternalLib.c:2730 HeaderLength = &(BlockMap[Index+1]) - FvImage (=56+8k)",
          "FvHeader->HeaderLength" in gl[2729] and "&(FvHeader->BlockMap[Index + 1])" in gl[2729])
    check("GenFvInternalLib.c:2732 checksum over HeaderLength/sizeof(UINT16)",
          "HeaderLength / sizeof (UINT16)" in gl[2731])
    ph = (base/"MdePkg/Include/Pi/PiFirmwareVolume.h").read_text(errors="ignore")
    check("PiFirmwareVolume.h fixed part ends BlockMap[1], entry={UINT32,UINT32}",
          "EFI_FV_BLOCK_MAP_ENTRY    BlockMap[1];" in ph and ph.count("UINT32") >= 2)

def apply_seed(src, dst):
    fd = bytearray(src.read_bytes())
    assert fd[0x30] == 0x48, hex(fd[0x30])
    fd[0x30] ^= 0x01  # outer HeaderLength 0x48 -> 0x49 (odd)
    dst.parent.mkdir(parents=True, exist_ok=True); dst.write_bytes(bytes(fd))
    print(f"SEED applied: outer HeaderLength byte fd@0x30 0x48->0x49 in {dst}")

def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--seed", action="store_true", help="flip HeaderLength byte in tmp copy, expect FAIL")
    ap.add_argument("--seed-fd", default=str(ROOT/"tmp/phase-chksum2/seed.fd"))
    args = ap.parse_args()
    if os.environ.get("CHKSUM2_SEED") == "1": args.seed = True
    win10 = ROOT/FDS["windows10"][0]
    if args.seed:
        allowed = (ROOT/"tmp/phase-chksum2").resolve()
        sp = Path(args.seed_fd)
        if not sp.resolve().is_relative_to(allowed):
            block(f"seed path must be under tmp/phase-chksum2/: {sp}"); print("RESULT: BLOCKED"); return 2
        if not win10.is_file(): block(f"seed src missing {win10}"); print("RESULT: BLOCKED"); return 2
        apply_seed(win10, sp)
        check_source(BASECORE)
        check_fd("seed10", sp, FDS["windows10"][1], FDS["windows10"][2], FDS["windows10"][3])
    else:
        check_source(BASECORE)
        check_fd("windows10", win10, *FDS["windows10"][1:])
        p11 = ROOT/FDS["windows11"][0]
        if p11.is_file():
            check_fd("windows11", p11, *FDS["windows11"][1:])
        else:
            block(f"windows11.fd missing {p11} (diff check skipped)")
    if fails: print(f"RESULT: FAIL ({len(fails)}: {fails})"); return 1
    if blocked: print("RESULT: BLOCKED"); return 2
    print("RESULT: PASS"); return 0

if __name__ == "__main__": sys.exit(main())
