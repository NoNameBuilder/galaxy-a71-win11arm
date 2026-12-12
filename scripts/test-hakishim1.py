#!/usr/bin/env python3
"""HAKISHIM1 harness (stdlib only, read-only on out/ + live a71Pkg).

Live re-extraction per FD2BIN1 method (quoted in HAKISHIM1-AUDIT.md):
Android boot header v1, kernel size at img+8, kernel at offset 2048,
gzip via zlib.decompressobj(31) to gzip EOF; plain = 464 B BootShim +
3145728 B FD; inner FV = LZMA FORMAT_ALONE decompress of FV_IMAGE
(9E21FD93-9C72-4C15-8C4B-E77F1DB2D792) GUID_DEFINED section; FFS walk
per PiFirmwareVolume.h/PiFirmwareFile.h (walk reused from
scripts/test-fd2bin1.py / test-fd2modadd1.py). Asserts pinned img/FD/
inner shas, HakiShim orig-only 55348 B / PE 55296 B / no DEPEX section,
APRIORI 71 both + HakiShim GUID absent, PE string token counts
(localizer/loader/payload tokens present, display/fb/dt tokens 0,
BdsDxe HakiShim strings orig=2 FD2=0), live a71Pkg source grep
29 hits/8 files + INF/C shas + DSC/FDF/DeviceBootManagerLib tokens,
windows-acpi patch removal tokens. --seed: flips a byte inside
HakiShim PE in a tmp copy of orig inner FV
(tmp/phase-hakishim1/seed-inner.bin, removed by harness); pinned
FFS sha must mismatch -> FAIL rc1, production imgs untouched.
Exit 0 PASS, 1 FAIL, 2 BLOCKED.
"""
import argparse, hashlib, lzma, re, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-hakishim1"
ORIG_IMG = ROOT / "out/Mu-hakios-orig.img"
FD2_IMG = ROOT / "out/Mu-a71-boot-bisect.img"
AUDIT = ROOT / "HAKISHIM1-AUDIT.md"
A71PKG = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg")
INF = A71PKG / "Application/HakiShim/HakiShim.inf"
SRC = A71PKG / "Application/HakiShim/HakiShim.c"
PATCH = ROOT / "patches/a71pkg-windows-acpi.patch"
ORIG_IMG_SHA = "82aad9fb61a666f9bed2690724eaacd032bdd5ae4c9c18706e9c2db8dfb07188"
ORIG_FD_SHA = "b908c66581218b2f500acc383b9b5a4d24cb557e60a9db745a8bd97f1ceec721"
FD2_IMG_SHA = "c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82"
FD2_FD_SHA = "0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f"
ORIG_INNER_SHA = "665ba6c76afb058b9873327ed6807b12a854fe709ed69b763b651ae4e0b1d8a6"
FD2_INNER_SHA = "3e985b629a2aff01d41cb6fcb30763cd94b0eced5303856bf83137314f517c9c"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
APRIORI_GUID = "FC510EE7-FFDC-11D4-BD41-0080C73C8881"
APRIORI_FFS_SHA = "405231cc2c7fa5e7bd43dfe9f54d6c7baf4e89ec986efe46d266fac45db61e28"
HAKISHIM_GUID = "64478724-56DA-44F8-A2D8-0ADCE48D4F4D"
HAKISHIM_FFS_SHA = "77b28ec8b9fc27aba70136ba27ff35e940bfabeb59672f7e1aa2647e76aea122"
HAKISHIM_PE_SHA = "89a57af6cc24a405196deea56e6eb7a607ddb45802925ff728ee71bf85333c45"
INF_SHA = "b1762e86379cf32e289bc0e2c947aeb62ce8df5c48545d3e0724eaf2b83d0c15"
SRC_SHA = "d651109ce13d4c39b463476aef0bd62bab366c0841711b7d088f23708497a7a5"
PATCH_SHA = "ce60346abdc8709cf97e85901acb4e33d088b0cea3d5a58f5da63100e79949e2"
ZERO_TOKS = [b"Display", b"display", b"framebuffer", b"Framebuffer",
             b"GraphicsConsole", b"GOP", b"ConSplitter", b"DeviceTree",
             b"Fdt", b"DTB", b"LoadImage"]
PRESENT_TOKS = [b"loader.efi", b"HAKISHIM: ", b"AllocatePages",
                b"AllocateAddressPages", b"payload: ", b"loader: "]
UNI_EXPECTED = {
    "\\EFI\\HakiOS\\haki.payload",
    "HakiShim: loader returned %r",
    "HakiShim: no %u pages: %r",
    "HakiShim: no volume with %s: %r",
    "HakiShim: open %s: %r",
    "HakiShim: payload %u bytes at %x",
    "HakiShim: payload GetInfo: %r",
    "HakiShim: payload is %u bytes, the loader's window is %u",
    "HakiShim: payload read: %r",
}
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


def depex_guids(b):
    out, i = [], 0
    while i < len(b):
        op = b[i]
        if op == 0x08:
            break
        if op == 0x02 and i + 17 <= len(b):
            out.append(str(uuid.UUID(bytes_le=b[i + 1:i + 17])).upper())
            i += 17
            continue
        i += 1
    return out


def side(tag, path, img_sha, fd_sha, inner_sha, exp_n):
    img = path.read_bytes()
    check(f"{tag} img sha pinned", sha(img) == img_sha, sha(img)[:12])
    plain, fd, dec = embedded(img)
    check(f"{tag} FD sha+size pinned", len(fd) == 3145728 and sha(fd) == fd_sha)
    inn = inner_of(fd)
    check(f"{tag} inner len+sha pinned", sha(inn) == inner_sha, f"len={len(inn)} sha={sha(inn)[:12]}")
    rows = walk(inn, 8)
    check(f"{tag} inner count={exp_n}", len(rows) == exp_n, str(len(rows)))
    return inn, rows


def line_at(p, n):
    return p.read_text(errors="ignore").splitlines()[n - 1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", action="store_true")
    args = ap.parse_args()
    for p in (ORIG_IMG, FD2_IMG, INF, SRC, PATCH, A71PKG / "a71.dsc",
              A71PKG / "a71.fdf",
              A71PKG / "Library/DeviceBootManagerLib/DeviceBootManagerLib.c"):
        if not p.exists():
            block(f"missing {p}")
    if blocked:
        print("RESULT BLOCKED")
        return 2
    o_inn, o_rows = side("orig", ORIG_IMG, ORIG_IMG_SHA, ORIG_FD_SHA, ORIG_INNER_SHA, 92)
    f_inn, f_rows = side("fd2", FD2_IMG, FD2_IMG_SHA, FD2_FD_SHA, FD2_INNER_SHA, 94)
    om = {r["guid"]: r for r in o_rows}
    fm = {r["guid"]: r for r in f_rows}
    check("only-orig={HakiShim} only-fd2=3ACC common=91",
          set(om) - set(fm) == {HAKISHIM_GUID} and len(set(fm) - set(om)) == 3
          and len(set(om) & set(fm)) == 91)
    hs = om[HAKISHIM_GUID]
    pe = next((d for s, o, d in hs["secs"] if s == 0x10), b"")
    depsecs = [d for s, o, d in hs["secs"] if s == 0x13]
    check("HakiShim orig type0x09 size55348 off4711464 name",
          hs["type"] == 0x09 and hs["size"] == 55348 and hs["off"] == 4711464
          and hs["name"] == "HakiShim", f"{hex(hs['type'])} {hs['size']} @{hs['off']}")
    check("HakiShim FFS sha + PE 55296 sha pinned",
          sha(hs["raw"]) == HAKISHIM_FFS_SHA and len(pe) == 55296 and sha(pe) == HAKISHIM_PE_SHA)
    check("HakiShim sections=[0x15,0x10] DEPEX=0 GUIDs=0 (MODULE-ONLY)",
          [s for s, o, d in hs["secs"]] == [0x15, 0x10] and not depsecs
          and depex_guids(depsecs[0] if depsecs else b"") == [])
    check("HakiShim absent FD2 (GUID+name)",
          HAKISHIM_GUID not in fm and not any(r["name"] == "HakiShim" for r in f_rows))
    # APRIORI both sides (APRIORI1 method)
    for tag, rows in (("orig", o_rows), ("fd2", f_rows)):
        a = next(r for r in rows if r["guid"] == APRIORI_GUID)
        raw = next(d for s, o, d in a["secs"] if s == 0x19)
        lst = [str(uuid.UUID(bytes_le=raw[i:i + 16])).upper() for i in range(0, len(raw), 16)]
        check(f"{tag} APRIORI 71 sha pinned HakiShim absent",
              len(lst) == 71 and sha(a["raw"]) == APRIORI_FFS_SHA and HAKISHIM_GUID not in lst)
    # PE string tokens (probe extractor: ascii>=6, utf16>=4)
    asc = [m.group().decode() for m in re.finditer(rb"[ -~]{6,}", pe)]
    uni = []
    for m in re.finditer(rb"(?:[ -~]\x00){4,}", pe):
        uni.append(m.group().decode("utf-16-le"))
    check("PE ascii>=6 count=208 uni>=4 count=9", len(asc) == 208 and len(uni) == 9,
          f"asc={len(asc)} uni={len(uni)}")
    check("PE uni set = payload path + 8 HakiShim: prints (exact)",
          set(uni) == UNI_EXPECTED, str(sorted(set(uni))))
    zero = {t.decode(): pe.count(t) for t in ZERO_TOKS}
    check("PE display/fb/dt/LoadImage byte tokens all 0", all(v == 0 for v in zero.values()), str(zero))
    pres = {t.decode(): pe.count(t) for t in PRESENT_TOKS}
    check("PE loader/payload/alloc tokens present >=1", all(v >= 1 for v in pres.values()), str(pres))
    check("PE b'loader.efi' count=2 b'HAKISHIM: ' count=1",
          pe.count(b"loader.efi") == 2 and pe.count(b"HAKISHIM: ") == 1)
    ascset = set(asc)
    need = {"loader: AllocateAddressPages %u at %x begin",
            "loader: PE entry=%x image=%x size=%x",
            "loader: sections copied",
            "loader: icache flushed, calling entry",
            "payload: shim copy %u bytes at %x",
            "payload: allocate %u pages",
            "HAKISHIM: ", "loader.efi"}
    check("PE asc representative tokens present (8)", need <= ascset, str(sorted(need - ascset)))
    # BdsDxe reference orig vs FD2
    for tag, rows, exp in (("orig", o_rows, 2), ("fd2", f_rows, 0)):
        bds = next(r for r in rows if r["name"] == "BdsDxe")
        bpe = next(d for s, o, d in bds["secs"] if s == 0x10)
        check(f"{tag} BdsDxe PE HakiShim strings={exp}",
              bpe.count(b"HakiShim") == exp and bpe.count(b"DeviceBootManager: HakiShim") == exp,
              f"HakiShim={bpe.count(b'HakiShim')}")
    # Source grep: live a71Pkg (text only, same skip-suffix rule as probe)
    hits, files = 0, set()
    for p in A71PKG.rglob("*"):
        if not p.is_file() or ".git" in p.parts:
            continue
        if p.suffix.lower() in {".efi", ".img", ".bin", ".aml", ".o", ".a"}:
            continue
        try:
            txt = p.read_text(errors="ignore")
        except OSError:
            continue
        for ln in txt.splitlines():
            if "HakiShim" in ln:
                hits += 1
                files.add(str(p))
    check("live a71Pkg HakiShim grep hits=29 files=8 (SOURCE-PRESENT)",
          hits == 29 and len(files) == 8, f"hits={hits} files={len(files)}")
    check("INF sha pinned (b1762e86..) + module lines",
          sha(INF.read_bytes()) == INF_SHA
          and "Copy the HakiOS payload" in line_at(INF, 2)
          and "FILE_GUID" in line_at(INF, 11) and HAKISHIM_GUID in line_at(INF, 11)
          and "MODULE_TYPE" in line_at(INF, 12) and "UEFI_APPLICATION" in line_at(INF, 12)
          and "ENTRY_POINT" in line_at(INF, 14) and "HakiShimEntry" in line_at(INF, 14)
          and "gEfiSimpleFileSystemProtocolGuid" in line_at(INF, 34) and "CONSUMES" in line_at(INF, 34)
          and "PRODUCES" not in INF.read_text(errors="ignore"))
    check("C sha pinned + role lines (payload base/manual map/entry)",
          sha(SRC.read_bytes()) == SRC_SHA
          and "HAKIOS_PAYLOAD_BASE" in line_at(SRC, 52) and "0xF0000000ULL" in line_at(SRC, 52)
          and "Start HakiOS from the UniXNU boot menu" in line_at(SRC, 2)
          and "StartLoaderMapped" in line_at(SRC, 322)
          and "AllocateAddress" in line_at(SRC, 399) and "0xC0000000ULL" in line_at(SRC, 397)
          and "HakiShimEntry" in line_at(SRC, 577))
    dsc, fdf = A71PKG / "a71.dsc", A71PKG / "a71.fdf"
    dbm = A71PKG / "Library/DeviceBootManagerLib/DeviceBootManagerLib.c"
    check("DSC:153+FDF:87+DeviceBootManagerLib boot-option tokens",
          "HakiShim.inf" in line_at(dsc, 153) and "HakiShim.inf" in line_at(fdf, 87)
          and "register HakiShim" in line_at(dbm, 2)
          and "0x64478724" in line_at(dbm, 38)
          and "HakiShim boot option" in line_at(dbm, 249))
    check("windows-acpi patch sha + R03/R04 removal lines",
          sha(PATCH.read_bytes()) == PATCH_SHA
          and "HakiShim.inf" in line_at(PATCH, 37)
          and "INF a71Pkg/Application/HakiShim/HakiShim.inf" in line_at(PATCH, 45)
          and "Windows variant (phase 3): HakiShim removed (HakiOS/XNU loader)" in line_at(PATCH, 46)
          and "only registered HakiShim first" in line_at(PATCH, 13))
    if AUDIT.exists():
        txt = AUDIT.read_text(errors="replace")
        toks = ("HAKISHIM-ROLE-NAMED", HAKISHIM_GUID, HAKISHIM_FFS_SHA,
                HAKISHIM_PE_SHA, "55348", "55296", "4711464")
        check("audit tokens present", all(t in txt for t in toks))
    else:
        print("SKIP  audit tokens (HAKISHIM1-AUDIT.md not written yet)")
    if args.seed:
        SCRATCH.mkdir(parents=True, exist_ok=True)
        seed_path = SCRATCH / "seed-inner.bin"
        tampered = bytearray(o_inn)
        rows_t = walk(bytes(tampered), 8)
        r = next(x for x in rows_t if x["guid"] == HAKISHIM_GUID)
        pe_off = next(o for s, o, d in r["secs"] if s == 0x10)
        tampered[pe_off] ^= 0xFF
        seed_path.write_bytes(bytes(tampered))
        print(f"SEED  flipped byte at inner off {pe_off:#x} in {seed_path}")
        trows = walk(seed_path.read_bytes(), 8)
        tr = next(x for x in trows if x["guid"] == HAKISHIM_GUID)
        bad = sha(tr["raw"]) != HAKISHIM_FFS_SHA
        check("HakiShim FFS sha pinned (seed copy)", not bad, sha(tr["raw"])[:12])
        seed_path.unlink(missing_ok=True)
        try:
            SCRATCH.rmdir()
        except OSError:
            pass
        check("production orig img untouched by seed", sha(ORIG_IMG.read_bytes()) == ORIG_IMG_SHA)
    if blocked:
        print("RESULT BLOCKED")
        return 2
    if fails:
        print(f"RESULT FAIL ({len(fails)}): {fails}")
        return 1
    print("RESULT PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
