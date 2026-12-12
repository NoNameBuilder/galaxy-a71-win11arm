#!/usr/bin/env python3
"""DISPLAYLANE6 harness (stdlib only, read-only, nice -n 10, <=90s).

PcdVideo* GUID byte census across all FD17 inner modules.
Parser reuse basis: embedded/fv_start/walk/inner_of verbatim-pattern from
scripts/test-fd2bin1.py:81-131 (Android boot header v1 kernel@gzip2048,
BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name from section 0x15, PE32 section 0x10).
GUID encoding method: canonical LE = first 3 fields LE, rest as-is
(uuid.UUID.bytes_le). H/V share one token-space GUID (DEC:261), so both
labels search identical 16B pattern; token numbers differ (DEC:1986/1991).
--seed: inject Mde pattern into scratch copy of GC PE -> census must FAIL rc1.
Scratch tmp/phase-displaylane6/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, re, shutil, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane6"
IMG = ROOT / "out/Mu-hakios-fd17.img"
DEC = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")
GOP_H = Path("/home/signalss/a71/uefi/Mu_Basecore/MdePkg/Include/Protocol/GraphicsOutput.h")
SIL_INC = Path("/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc")
A71_DSC = Path("/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DEC_SHA = "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31"
SIL_INC_SHA = "8938eec290b9e4c9e478c75f9ca948156b067a5e11e3b5bfb6dfeb2f2ee48132"
A71_DSC_SHA = "ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53"
GOP_H_SHA = "1f63d49ac45dbc1c00464cff900c61952610d648e551e478428ef2ff601f4092"
GC_GUID = "CCCB0C28-4B24-11D5-9A5A-0090273FC14D"
GC_PE_SHA = "7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335"
PCDXE_PE_SHA = "88ac42a3ad2da4d85bb1631317ad9a08155a4ff0aa122c45eba29e436c002878"
HII_PE_SHA = "ebb8cce3bfff0b8e63085e74ba3c0d8586c11753c8219606c92b5ab4b95058f4"
DISP_PE_SHA = "d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6"
MDE_GUID_STR = "A1AFF049-FDEB-442A-B320-13AB4CB72BBC"
MDE_HEX = "49f0afa1ebfd2a44b32013ab4cb72bbc"
GOP_GUID_STR = "9042A9DE-23DC-4A38-96FB-7ADED080516A"
GOP_HEX = "dea94290dc23384a96fb7aded080516a"
VERDICT = "DISPLAYLANE6-CENSUS-NAMED-GC0-PCDXE-HII-ONLY"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

def sha(b): return hashlib.sha256(b).hexdigest()
def ck(cond, msg):
    print(("ok   " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)
    return cond
def a8(x): return (x + 7) & ~7
def find_all(b, pat):
    out, i = [], 0
    while True:
        j = b.find(pat, i)
        if j < 0: return out
        out.append(j); i = j + 1
def embedded(img):
    ks = struct.unpack_from("<I", img, 8)[0]
    d = zlib.decompressobj(31)
    plain = d.decompress(img[2048:2048 + ks])
    return plain, plain[464:], d
def fv_start(blob, base):
    fvlen, = struct.unpack_from("<Q", blob, base + 0x20)
    hlen, = struct.unpack_from("<H", blob, base + 0x30)
    ext, = struct.unpack_from("<H", blob, base + 0x34)
    if ext: return fvlen, a8(base + ext + struct.unpack_from("<I", blob, base + ext + 16)[0])
    return fvlen, a8(base + hlen)
def walk(blob, base):
    fvlen, start = fv_start(blob, base)
    rows, p, end = [], start, base + fvlen
    while p + 24 <= end:
        g = blob[p:p + 16]
        if g in (b"\xff" * 16, b"\x00" * 16): break
        size = int.from_bytes(blob[p + 0x14:p + 0x17], "little")
        if size < 24 or p + size > end: break
        name, secs, q = "", [], p + 24
        while q + 4 <= p + size:
            ss = int.from_bytes(blob[q:q + 3], "little"); st = blob[q + 3]
            if ss < 4 or q + ss > p + size: break
            pl = blob[q + 4:q + ss]; secs.append((st, q + 4, pl))
            if st == 0x15: name = pl.decode("utf-16-le", "replace").rstrip("\x00")
            q = (q + ss + 3) & ~3
        rows.append(dict(off=p, guid=str(uuid.UUID(bytes_le=g)).upper(),
                         type=blob[p + 0x12], size=size, name=name, secs=secs,
                         raw=blob[p:p + size]))
        p = a8(p + size)
    return rows
def inner_of(fd):
    i = fd.find(FV_GUID.bytes_le); sec = i + 24
    size = int.from_bytes(fd[sec:sec + 3], "little")
    doff, = struct.unpack_from("<H", fd, sec + 20)
    return lzma.LZMADecompressor(format=lzma.FORMAT_ALONE).decompress(fd[sec + doff:sec + size])
def pe_of(row):
    for s, o, d in row["secs"]:
        if s == 0x10: return d, o
    return None, None
def line(path, n): return path.read_text(errors="replace").splitlines()[n - 1]
def guid_from_nums_text(text):
    nums = [int(x, 16) for x in re.findall(r"0x[0-9A-Fa-f]+", text)]
    assert len(nums) == 11, nums
    return uuid.UUID(fields=(nums[0], nums[1], nums[2], nums[3], nums[4],
        nums[5] << 40 | nums[6] << 32 | nums[7] << 24 | nums[8] << 16 | nums[9] << 8 | nums[10]))

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        for p in (IMG, DEC, GOP_H, SIL_INC, A71_DSC):
            ck(p.exists(), f"exists {p}")
        if fails: raise SystemExit(2)
        # ---- source GUID definitions (verbatim file:line) ----
        print("-- evidence GUID definitions --")
        print(f"{DEC}:261: {line(DEC, 261).strip()}")
        print(f"{DEC}:1986: {line(DEC, 1986).strip()}")
        print(f"{DEC}:1991: {line(DEC, 1991).strip()}")
        print(f"{GOP_H}:15: {line(GOP_H, 15).strip()}")
        ck(line(DEC, 261).strip() == "gEfiMdeModulePkgTokenSpaceGuid       = { 0xA1AFF049, 0xFDEB, 0x442a, { 0xB3, 0x20, 0x13, 0xAB, 0x4C, 0xB7, 0x2B, 0xBC }}", "DEC:261 token-space GUID line verbatim")
        ck(line(DEC, 1986).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009", "DEC:1986 PcdVideoHorizontalResolution|800|UINT32|0x40000009 verbatim")
        ck(line(DEC, 1991).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a", "DEC:1991 PcdVideoVerticalResolution|600|UINT32|0x4000000a verbatim")
        ck(line(GOP_H, 15).strip() == "0x9042a9de, 0x23dc, 0x4a38, {0x96, 0xfb, 0x7a, 0xde, 0xd0, 0x80, 0x51, 0x6a } \\", "GraphicsOutput.h:15 GOP GUID line verbatim")
        ck(DEC.stat().st_size == 156367 and sha(DEC.read_bytes()) == DEC_SHA, "DEC size/sha 156367 e9ec98a7")
        ck(GOP_H.stat().st_size == 10368 and sha(GOP_H.read_bytes()) == GOP_H_SHA, "GraphicsOutput.h size/sha 10368 1f63d49a")
        mde = guid_from_nums_text(line(DEC, 261))
        gop = guid_from_nums_text(line(GOP_H, 15))
        print(f"method: canonical LE first3 LE rest as-is (uuid.bytes_le); H pattern={mde.bytes_le.hex()} V pattern={mde.bytes_le.hex()} (shared token-space, identical)")
        print(f"GOP control pattern={gop.bytes_le.hex()}")
        ck(str(mde).upper() == MDE_GUID_STR and mde.bytes_le.hex() == MDE_HEX, f"Mde GUID {MDE_GUID_STR} bytes_le {MDE_HEX} (H and V)")
        ck(str(gop).upper() == GOP_GUID_STR and gop.bytes_le.hex() == GOP_HEX, f"GOP GUID {GOP_GUID_STR} bytes_le {GOP_HEX}")
        # ---- DSC chain ----
        print("-- evidence DSC chain --")
        print(f"{DEC}:1986: {line(DEC, 1986).strip()}")
        print(f"{DEC}:1991: {line(DEC, 1991).strip()}")
        print(f"{SIL_INC}:107: {line(SIL_INC, 107).strip()}")
        print(f"{SIL_INC}:108: {line(SIL_INC, 108).strip()}")
        print(f"{SIL_INC}:109: {line(SIL_INC, 109).strip()}")
        print(f"{A71_DSC}:116: {line(A71_DSC, 116).strip()}")
        print(f"{A71_DSC}:117: {line(A71_DSC, 117).strip()}")
        ck(line(SIL_INC, 107).strip() == "[PcdsDynamicDefault]" and line(SIL_INC, 108).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|0" and line(SIL_INC, 109).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|0", "SiliciumPkg.dsc.inc:107-109 [PcdsDynamicDefault] |0/|0 verbatim")
        ck(line(A71_DSC, 116).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096" and line(A71_DSC, 117).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|1080", "a71.dsc:116-117 pin |4096/|1080 verbatim")
        ck(SIL_INC.stat().st_size == 20259 and sha(SIL_INC.read_bytes()) == SIL_INC_SHA, "SiliciumPkg.dsc.inc size/sha 20259 8938eec2")
        ck(A71_DSC.stat().st_size == 5712 and sha(A71_DSC.read_bytes()) == A71_DSC_SHA, "a71.dsc size/sha 5712 ed82f9d7")
        # ---- FD17 extraction (parser reused test-fd2bin1.py:81-131) ----
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        # ---- census every inner module: H and V labels, shared pattern ----
        print("-- census hit table (Mde bytes_le searched as H and as V; modules with hits only) --")
        print("module name | module GUID | type | FFS size | PE size | H/V raw offsets (in FFS) | H/V PE offsets")
        hit_raw, hit_pe = {}, {}
        for r in rows:
            pe, pe_inner_off = pe_of(r)
            pe_blob = pe if pe is not None else b""
            h_raw = find_all(r["raw"], mde.bytes_le); v_raw = find_all(r["raw"], mde.bytes_le)
            h_pe = find_all(pe_blob, mde.bytes_le) if pe is not None else []
            v_pe = h_pe
            if h_raw or h_pe:
                hit_raw[r["name"]] = h_raw; hit_pe[r["name"]] = h_pe
                print(f"{r['name']} | {r['guid']} | {hex(r['type'])} | {r['size']} | {len(pe_blob) if pe is not None else '-'} | {h_raw} | {h_pe}")
        print(f"census modules with raw hits: {sorted(hit_raw)} count={len(hit_raw)}")
        print(f"census modules with PE hits: {sorted(hit_pe)} count={len(hit_pe)}")
        print(f"census other modules x0: {97 - len(hit_raw)} of 97 inner modules have 0 H/V hits in FFS raw and PE")
        ck(hit_raw == {"PcdDxe": [196, 38048], "HiiDatabase": [124028]}, f"raw hit table exact {hit_raw}")
        ck(hit_pe == {"PcdDxe": [37776], "HiiDatabase": [123976]}, f"PE hit table exact {hit_pe}")
        ck(find_all(inn, mde.bytes_le) == [0x35224, 0x3E600, 0x1F3234], f"inner Mde total x3 @0x35224,0x3e600,0x1f3234 {[hex(x) for x in find_all(inn, mde.bytes_le)]}")
        by = {r["name"]: r for r in rows}
        for nm, guid, ffs, pe_len, pe_sha, raw_exp in [
            ("PcdDxe", "80CF7257-87AB-47F9-A3FE-D50B76D89541", 91426, 91136, PCDXE_PE_SHA, [196, 38048]),
            ("HiiDatabase", "348C4D62-BFBD-4882-9ECE-C80BB1C4783B", 178256, 178176, HII_PE_SHA, [124028])]:
            r = by[nm]; pe, _ = pe_of(r)
            ck(r["guid"] == guid and r["type"] == 0x07 and r["size"] == ffs and len(pe) == pe_len and sha(pe) == pe_sha and find_all(r["raw"], mde.bytes_le) == raw_exp,
               f"{nm} row guid/type/FFS/PE/sha + raw hits {raw_exp} (PE sha {sha(pe)[:12]})")
        # PcdDxe RAW section hit detail (sec 0x19 payload +168 = inner 0x35224)
        pcdxe_raw_secs = [(hex(s), o, find_all(d, mde.bytes_le)) for s, o, d in by["PcdDxe"]["secs"] if find_all(d, mde.bytes_le)]
        print(f"PcdDxe section hits (type, inner_off, payload_offsets): {pcdxe_raw_secs}")
        ck(find_all(by["PcdDxe"]["secs"][0][2], mde.bytes_le) == [168] and by["PcdDxe"]["secs"][0][0] == 0x19, "PcdDxe RAW(0x19) payload Mde @168 (inner 0x35224)")
        # ---- GraphicsConsoleDxe re-verify ----
        gc = by["GraphicsConsoleDxe"]; gc_pe, _ = pe_of(gc)
        print(f"GraphicsConsoleDxe | {gc['guid']} | {hex(gc['type'])} | FFS {gc['size']} | PE {len(gc_pe)} | sha {sha(gc_pe)} | H raw {find_all(gc['raw'], mde.bytes_le)} PE {find_all(gc_pe, mde.bytes_le)} | V raw {find_all(gc['raw'], mde.bytes_le)} PE {find_all(gc_pe, mde.bytes_le)}")
        ck(gc["guid"] == GC_GUID and gc["type"] == 0x07 and gc["size"] == 88134 and len(gc_pe) == 88064 and sha(gc_pe) == GC_PE_SHA, "GC re-verify PE 88064 sha MATCH 7c050fe9...")
        ck(find_all(gc_pe, mde.bytes_le) == [] and find_all(gc['raw'], mde.bytes_le) == [], "GC H x0 PE+[] raw+[] (V identical pattern x0)")
        # ---- positive control GOP ----
        gop_inner = find_all(inn, gop.bytes_le)
        gop_modules = {}
        for r in rows:
            pe, _ = pe_of(r)
            if pe is not None:
                hh = find_all(pe, gop.bytes_le)
                if hh: gop_modules[r["name"]] = hh
        print(f"CONTROL GOP inner hits x{len(gop_inner)} @{[hex(x) for x in gop_inner]}")
        print(f"CONTROL GOP PE modules: {gop_modules}")
        if not gop_inner:
            print("CENSUS INVALID: GOP positive control x0")
        ck(len(gop_inner) > 0, f"positive control GOP hits>{0} count={len(gop_inner)} (else CENSUS INVALID)")
        ck(gop_inner == [0x19B914,0x1B20D4,0x1C7DC4,0x42F7E8,0x432E54,0x443328,0x44343C,0x60B664,0x60B750,0x62C9D0,0x71EC5C,0x782A3C,0x7F27B4,0x856FB8], "GOP inner offsets x14 exact")
        ck(find_all(gc_pe, gop.bytes_le) == [34872], f"GC PE GOP @34872 {find_all(gc_pe, gop.bytes_le)}")
        disp = by["DisplayDxe"]; disp_pe, _ = pe_of(disp)
        ck(len(disp_pe) == 323584 and sha(disp_pe) == DISP_PE_SHA and find_all(disp_pe, gop.bytes_le) == [173648,187580,254352,254628] and find_all(disp_pe, mde.bytes_le) == [], "DisplayDxe PE 323584 sha d4c6d9b0 GOP x4 Mde x0")
        # ---- seed ----
        if args.seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            seeded = bytearray(gc_pe); seeded[4096:4112] = mde.bytes_le
            sp = SCRATCH / "seed-gc-pe.bin"; sp.write_bytes(bytes(seeded))
            seeded_hits = find_all(sp.read_bytes(), mde.bytes_le)
            print(f"SEED injected Mde pattern at GC PE copy offset 4096 in {sp}; seeded hits={seeded_hits}")
            ck(seeded_hits == [], "seeded GC PE copy H/Mde x0 (must FAIL)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} GC_PE_SHA={GC_PE_SHA} MDE={MDE_HEX} GOP={GOP_HEX} INNER_MDE=3 GOP_INNER={len(gop_inner)}")
    finally:
        shutil.rmtree(SCRATCH, ignore_errors=True)
        absent = not SCRATCH.exists()
        print(f"scratch {SCRATCH} absent={absent}")
        if not absent: fails.append("scratch not absent")
    if fails:
        print(f"RESULT FAIL ({len(fails)} failures): {fails}"); return 1
    print("RESULT PASS"); return 0

if __name__ == "__main__":
    sys.exit(main())
