#!/usr/bin/env python3
"""SECTE1 harness (stdlib only, read-only on out/).

Live re-extract + re-hash of embedded FDs in out/Mu-hakios-orig.img and
out/Mu-a71-boot-bisect.img; outer FV/FFS walk per FD2BIN1 method
(PiFirmwareVolume.h / PiFirmwareFile.h, see SECTE1-AUDIT.md); SEC TE
header + IMAGE_SECTION_HEADER table per PeImage.h EFI_TE_IMAGE_HEADER;
asserts pinned img/FD/SEC-FFS/SEC-TE shas+sizes, TE section growth
(79->111 sections, +32, virt +1968, raw +131072, file +135168),
new-section virt multiset, SEC TE ASCII/UTF16 strings census,
DxeCore cross-check (FFS 189488->214576, PE sections 75->107, same
+32 new (name,virt) sections). Seed (--seed): flip ArmArchTimerLib.c
byte in a tmp copy of FD2 SEC TE, sha check must FAIL rc1.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-secte1"
ORIG_IMG = ROOT / "out/Mu-hakios-orig.img"
FD2_IMG = ROOT / "out/Mu-a71-boot-bisect.img"
AUDIT = ROOT / "SECTE1-AUDIT.md"
ORIG_IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
ORIG_IMG_SIZE = 1488896
ORIG_FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
FD2_IMG_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
FD2_IMG_SIZE = 1517568
FD2_FD_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
SHIM_SHA = "3346506092b16984854fcb17d74b91ce76384a5507597e07ae0cef2803ce4bfd"
ORIG_TE_SHA = "1338b760ce238630626eeec5a069950c8a3d776842cdf18ceb3d648425124b42"
FD2_TE_SHA = "451d762c609ccec8b4b2564012723c7025723c7ce4d047331d349f5853eea5f7"
ORIG_FFS_SHA = "dabeb0ef1e09482cc06460ca2db4e451a59783de0805c0d004cc85c697d5e710"
FD2_FFS_SHA = "eeea3a8d9c28bc1e1091e8218d3708857aa13ee6e33a3cc5dd9a5d67c7d38be1"
OTHER240_SHA = "7e9cd99f327c35acc2622af533b8e15fc0f99005e16fd3f2486983c9c73a71da"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
SEC_GUID = "9AFFB503-E643-4141-8B90-17E8588B1D35"
DXECORE_GUID = "D6A2CB7F-6A18-4E2F-B43B-9920A733700A"
FD2_ONLY_STRINGS = {
    "/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/MdePkg/Library/BaseLib/SafeString.c",
    "/home/signalss/galaxy-a71-win11arm/tmp/phase-fd2/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/SiliciumPkg/Sec/Sec/DEBUG/Sec.pdb",
    "00:00:00", "ArmArchTimerLib.c", "Jan  1 1970", "TimerFreq != 0",
    "`.text.Ar ", "`.text.Re", "uHLLD PDB.",
}
ORIG_ONLY_STRINGS = {
    "/home/signalss/galaxy-a71-win11arm/tmp/phase-hakiosorig1/UniXNU/out/feeds/mu_basecore-8f10084c/MdePkg/Library/BaseLib/SafeString.c",
    "/home/signalss/galaxy-a71-win11arm/tmp/phase-hakiosorig1/uefi/Build/a71Pkg/DEBUG_CLANGPDB/AARCH64/SiliciumPkg/Sec/Sec/DEBUG/Sec.pdb",
    "21:24:31", "Dec 10 2026", "tLLD PDB.",
}
NEW_SECS = Counter({(".text.Ar", 8): 8, (".text.Ar", 12): 9, (".text.Ar", 20): 1,
                    (".text.Ar", 32): 12, (".text.Re", 16): 1, (".text.Re", 8): 1})
fails = []
blocked = False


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


def embedded(img):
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


def te_parse(te):
    # EFI_TE_IMAGE_HEADER (PeImage.h): <HHBBHIIQ + 2*EFI_IMAGE_DATA_DIRECTORY(II) = 40B
    sig, mach, nsec, sub, stripped, entry, basecode, imgbase, dd0va, dd0sz, dd1va, dd1sz = \
        struct.unpack_from("<HHBBHIIQIIII", te, 0)
    secs = []
    for i in range(nsec):
        o = 0x28 + i * 40
        nm = te[o:o + 8].rstrip(b"\x00").decode(errors="replace")
        vs, va, rs, rp = struct.unpack_from("<IIII", te, o + 8)
        secs.append(dict(idx=i, name=nm, virt=vs, va=va, raw=rs, ptr=rp))
    hdr = dict(sig=sig, mach=mach, nsec=nsec, sub=sub, stripped=stripped, entry=entry,
               basecode=basecode, imgbase=imgbase, dd0=(dd0va, dd0sz), dd1=(dd1va, dd1sz))
    return hdr, secs


def pe_secs(pe):
    po, = struct.unpack_from("<I", pe, 0x3c)
    n, = struct.unpack_from("<H", pe, po + 6)
    osz, = struct.unpack_from("<H", pe, po + 20)
    base = po + 24 + osz
    out = []
    for i in range(n):
        o = base + i * 40
        nm = pe[o:o + 8].rstrip(b"\x00").decode(errors="replace")
        vs, va, rs, rp = struct.unpack_from("<IIII", pe, o + 8)
        out.append(dict(name=nm, virt=vs, va=va, raw=rs, ptr=rp))
    return po, out


def side(tag, path, img_sha, img_size, fd_sha, te_sha, ffs_sha, ffs_size, te_len, exp_hdr, exp_secs):
    img = path.read_bytes()
    check(f"{tag} img size+sha pinned", len(img) == img_size and sha(img) == img_sha,
          f"{len(img)} {sha(img)[:12]}")
    plain, fd, dec = embedded(img)
    check(f"{tag} BootShim sha pinned", sha(plain[:464]) == SHIM_SHA)
    check(f"{tag} gzip EOF + unused 388050", dec.eof and len(dec.unused_data) == 388050)
    check(f"{tag} FD sha+size pinned", len(fd) == 3145728 and sha(fd) == fd_sha, sha(fd)[:12])
    orows = walk(fd, 0)
    check(f"{tag} outer FFS=2 SEC type0x03 first",
          len(orows) == 2 and orows[0]["guid"] == SEC_GUID and orows[0]["type"] == 0x03
          and orows[1]["type"] == 0x0B)
    sec = orows[0]
    check(f"{tag} SEC FFS size+sha pinned", sec["size"] == ffs_size and sha(sec["raw"]) == ffs_sha,
          f"off={sec['off']:#x} size={sec['size']}")
    check(f"{tag} SEC FFS sections 0x18 240B payload + 0x12 TE",
          [(s, len(d)) for s, o, d in sec["secs"]] == [(0x18, 240), (0x12, te_len)])
    other = next(d for s, o, d in sec["secs"] if s == 0x18)
    check(f"{tag} SEC 0x18 payload 240B sha pinned", sha(other) == OTHER240_SHA)
    te = next(d for s, o, d in sec["secs"] if s == 0x12)
    check(f"{tag} SEC TE size+sha pinned (FD2BIN1)", len(te) == te_len and sha(te) == te_sha,
          f"len={len(te)}")
    hdr, secs = te_parse(te)
    check(f"{tag} TE header VZ/AA64/sub11/stripped384/imgbase/entry/basecode",
          (hdr["sig"], hdr["mach"], hdr["sub"], hdr["stripped"], hdr["imgbase"],
           hdr["entry"], hdr["basecode"]) == exp_hdr,
          f"nsec={hdr['nsec']} entry={hdr['entry']:#x} basecode={hdr['basecode']:#x} dd1={hdr['dd1']}")
    check(f"{tag} TE section count", hdr["nsec"] == len(exp_secs) and len(secs) == len(exp_secs))
    got = [(s["name"], s["virt"], s["raw"]) for s in secs]
    check(f"{tag} TE (name,virt,raw) table <= first4+tail pinned",
          got[:4] == exp_secs[:4] and got[-1] == exp_secs[-1],
          f"first4={got[:4]} last={got[-1]}")
    return dict(fd=fd, inn=inner_of(fd), te=te, hdr=hdr, secs=secs)


EXP_O_HDR = (0x5A56, 0xAA64, 11, 384, 0x9FC00000, 0x57000, 0x1000)
EXP_F_HDR = (0x5A56, 0xAA64, 11, 384, 0x9FC00000, 0x78000, 0x2000)
EXP_O_SECS = [(".text", 31084, 32768), (".rdata", 6628, 8192), (".data", 7792, 8192),
              (".pdata", 544, 4096)]
EXP_F_SECS = [(".text", 31656, 32768), (".rdata", 7408, 8192), (".data", 7792, 8192),
              (".pdata", 560, 4096)]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (ORIG_IMG, FD2_IMG):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    o = side("orig", ORIG_IMG, ORIG_IMG_SHA, ORIG_IMG_SIZE, ORIG_FD_SHA, ORIG_TE_SHA,
             ORIG_FFS_SHA, 360376, 360104, EXP_O_HDR, EXP_O_SECS + [None] * 74 + [(".reloc", 0, 0)])
    f = side("fd2", FD2_IMG, FD2_IMG_SHA, FD2_IMG_SIZE, FD2_FD_SHA, FD2_TE_SHA,
             FD2_FFS_SHA, 495544, 495272, EXP_F_HDR, EXP_F_SECS + [None] * 106 + [(".reloc", 0, 0)])
    # fix exp last-element check above: side() only compares first4+last; counts len(exp) used.
    so, sf = o["secs"], f["secs"]
    check("SEC TE section counts 79->111 (+32)",
          len(so) == 79 and len(sf) == 111 and len(sf) - len(so) == 32)
    co = Counter(s["name"] for s in so)
    cf = Counter(s["name"] for s in sf)
    check("SEC TE name counts Ar69->99 Re0->2 others same",
          co[".text.Ar"] == 69 and cf[".text.Ar"] == 99 and co[".text.Re"] == 0 and cf[".text.Re"] == 2
          and all(co[k] == cf[k] == 1 for k in (".text", ".rdata", ".data", ".pdata", ".text.Pl", ".text._M", ".reloc"))
          and co[".text.Se"] == cf[".text.Se"] == 3, f"{dict(cf)}")
    def virt(secs, nm):
        return sum(s["virt"] for s in secs if s["name"] == nm)
    def raw(secs, nm):
        return sum(s["raw"] for s in secs if s["name"] == nm)
    check(".text virt 31084->31656 (+572) raw same 32768",
          (virt(so, ".text"), virt(sf, ".text"), raw(so, ".text"), raw(sf, ".text")) == (31084, 31656, 32768, 32768))
    check(".rdata virt 6628->7408 (+780) raw same 8192",
          (virt(so, ".rdata"), virt(sf, ".rdata"), raw(so, ".rdata"), raw(sf, ".rdata")) == (6628, 7408, 8192, 8192))
    check(".data virt/raw identical 7792/8192",
          (virt(so, ".data"), virt(sf, ".data"), raw(so, ".data"), raw(sf, ".data")) == (7792, 7792, 8192, 8192))
    check(".pdata virt 544->560 (+16) raw same 4096",
          (virt(so, ".pdata"), virt(sf, ".pdata"), raw(so, ".pdata"), raw(sf, ".pdata")) == (544, 560, 4096, 4096))
    check(".text.Ar virt 2636->3212 (+576) raw 282624->405504 (+122880)",
          (virt(so, ".text.Ar"), virt(sf, ".text.Ar"), raw(so, ".text.Ar"), raw(sf, ".text.Ar"))
          == (2636, 3212, 282624, 405504))
    check(".text.Re virt 0->24 raw 0->8192",
          (virt(so, ".text.Re"), virt(sf, ".text.Re"), raw(so, ".text.Re"), raw(sf, ".text.Re")) == (0, 24, 0, 8192))
    tvo, tvf = sum(s["virt"] for s in so), sum(s["virt"] for s in sf)
    tro, trf = sum(s["raw"] for s in so), sum(s["raw"] for s in sf)
    check("TE virt sums 50956->52924 (+1968) raw sums 356352->487424 (+131072)",
          (tvo, tvf, tro, trf) == (50956, 52924, 356352, 487424),
          f"virt {tvo}->{tvf} raw {tro}->{trf}")
    check("virt delta decomposition 572+780+16+576+24==1968",
          572 + 780 + 16 + 576 + 24 == tvf - tvo)
    new_o = Counter((s["name"], s["virt"]) for s in so)
    new_f = Counter((s["name"], s["virt"]) for s in sf)
    sec_new = new_f - new_o
    for k in ((".text", 31656), (".rdata", 7408), (".pdata", 560)):
        sec_new.pop(k, None)
    check("SEC new-section (name,virt) multiset == Ar 8x8,12x9,20,32x12 + Re 16,8 (32)",
          sec_new == NEW_SECS, f"fd2only={dict(sec_new)}")
    check("SEC new-section orig-only multiset == main-text/rdata/pdata size changes only",
          (new_o - new_f) == Counter({(".text", 31084): 1, (".rdata", 6628): 1, (".pdata", 544): 1}))
    fo, ff = so[0]["ptr"], sf[0]["ptr"]
    lo = max(s["ptr"] + s["raw"] for s in so)
    lf = max(s["ptr"] + s["raw"] for s in sf)
    check("TE hdr+tbl 3200->4480 crosses 4096 page, firstPtr 0x1000->0x2000",
          (40 + 79 * 40, 40 + 111 * 40, fo, ff) == (3200, 4480, 0x1000, 0x2000))
    check("TE file delta +135168 == rawSumDelta131072 + firstPtr4096; lastEnd 0x58000->0x79000",
          (len(f["te"]) - len(o["te"]), lf - lo) == (135168, 135168) and (lo, lf) == (0x58000, 0x79000),
          f"len {len(o['te'])}->{len(f['te'])}")
    sa = lambda b: set(m.group().decode() for m in re.finditer(rb"[ -~]{8,}", b))
    su = lambda b: set(m.group().decode("utf-16-le") for m in re.finditer(rb"(?:[ -~]\x00){8,}", b)
                       if _ok_utf16(m.group()))
    so_a, sf_a = sa(o["te"]), sa(f["te"])
    check("SEC TE ASCII>=8 census orig272 fd2 276 common267 onlyOrig5 onlyFd2 9",
          len(so_a) == 272 and len(sf_a) == 276 and len(so_a & sf_a) == 267
          and len(so_a - sf_a) == 5 and len(sf_a - so_a) == 9,
          f"{len(so_a)}/{len(sf_a)} only {len(so_a-sf_a)}/{len(sf_a-so_a)}")
    check("SEC TE only-FD2 ASCII set exact (9 pinned)",
          sf_a - so_a == FD2_ONLY_STRINGS, str(sorted(sf_a - so_a)))
    check("SEC TE only-orig ASCII set exact (5 pinned)",
          so_a - sf_a == ORIG_ONLY_STRINGS, str(sorted(so_a - sf_a)))
    check("SEC TE UTF16>=8 census 0/0",
          len(set(m.group() for m in re.finditer(rb"(?:[ -~]\x00){8,}", o["te"]))) == 0
          and len(set(m.group() for m in re.finditer(rb"(?:[ -~]\x00){8,}", f["te"]))) == 0)
    check("TimerLib assert tokens FD2-only (ArmArchTimerLib.c, TimerFreq != 0)",
          o["te"].count(b"ArmArchTimerLib.c") == 0 and f["te"].count(b"ArmArchTimerLib.c") == 1
          and o["te"].count(b"TimerFreq != 0") == 0 and f["te"].count(b"TimerFreq != 0") == 1)
    # DxeCore cross-check (own inner parse, same walk method)
    def dxecore(inn):
        rows = walk(inn, 8)
        r = next(x for x in rows if x["guid"] == DXECORE_GUID)
        pe = next(d for s, oo, d in r["secs"] if s == 0x10)
        po, ss = pe_secs(pe)
        return r, pe, ss
    dco, peco, sseco = dxecore(o["inn"])
    dcf, pecf, ssecf = dxecore(f["inn"])
    check("DxeCore FFS type0x05 189488->214576 (+25088)",
          dco["type"] == 0x05 and dcf["type"] == 0x05 and dco["size"] == 189488 and dcf["size"] == 214576,
          f"{dco['size']}->{dcf['size']}")
    check("DxeCore PE sections 75->107 (+32)",
          len(sseco) == 75 and len(ssecf) == 107, f"{len(sseco)}->{len(ssecf)}")
    def pvirt(ss, nm): return next(s["virt"] for s in ss if s["name"] == nm)
    def praw(ss, nm): return next(s["raw"] for s in ss if s["name"] == nm)
    check("DxeCore .data virt 18480->23600 (+5120) raw 5120->10240",
          (pvirt(sseco, ".data"), pvirt(ssecf, ".data"), praw(sseco, ".data"), praw(ssecf, ".data"))
          == (18480, 23600, 5120, 10240))
    dc_new = Counter((s["name"], s["virt"]) for s in ssecf) - Counter((s["name"], s["virt"]) for s in sseco)
    for k in ((".text", 109396), (".rdata", 32424), (".data", 23600), (".pdata", 2272), (".reloc", 452)):
        dc_new.pop(k, None)
    check("DxeCore new-section (name,virt) multiset == SEC new sections (same +32)",
          dc_new == NEW_SECS, f"dc={dict(dc_new)}")
    check("DxeCore ArmArchTimerLib.c 0->1, DXE Heap\\0 record 0->1 (PE)",
          peco.count(b"ArmArchTimerLib.c") == 0 and pecf.count(b"ArmArchTimerLib.c") == 1
          and peco.count(b"DXE Heap\x00") == 0 and pecf.count(b"DXE Heap\x00") == 1)
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        check("audit tokens present", all(t in txt for t in
              ("SECTE-GROWTH-ATTRIBUTED", "135168", "1968", "ArmArchTimerLib.c",
               "TimerFreq != 0", "25088", ORIG_TE_SHA, FD2_TE_SHA)))
    else:
        print("SKIP  audit tokens (SECTE1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-sec-te.bin"
        tampered = bytearray(f["te"])
        off = tampered.find(b"ArmArchTimerLib.c")
        tampered[off] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        print(f"SEED  flipped byte at TE off {off:#x} in {seed_path}")
        check("FD2 SEC TE sha pinned (seed copy)", sha(seed_path.read_bytes()) == FD2_TE_SHA,
              sha(seed_path.read_bytes())[:12])
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production fd2 img untouched by seed", sha(FD2_IMG.read_bytes()) == FD2_IMG_SHA)
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


def _ok_utf16(b):
    try:
        b.decode("utf-16-le")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    sys.exit(main())
