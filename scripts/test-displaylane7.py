#!/usr/bin/env python3
"""DISPLAYLANE7 harness (stdlib only, read-only, nice -n 10, <=90s).

PCD token numbers + datum values around MdeModulePkg token-space GUID hits
in PcdDxe/HiiDatabase (FD17 inner modules).
Parser reuse basis (quoted): embedded/fv_start/walk/inner_of/pe_of
verbatim-pattern from scripts/test-displaylane6.py:58-97, itself based on
scripts/test-fd2bin1.py:81-131 (Android boot header v1 kernel@gzip2048,
BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name from section 0x15, PE32 section 0x10).
Methods: GUID canonical LE (uuid.bytes_le). Token numbers parsed from DEC
field 4 after '|': name|default|type|token_number (hex).
First-16-words table: for k in 0..15, u32 LE unpack '<I' at PE hit+4*k.
Window search: byte-exact find_all of struct.pack('<I',value) in
PE[hit-half:hit+half], absolute offsets; aligned subset = offsets %4==0,
listed separately. --seed injects tokenH u32 into scratch PcdDxe PE copy
at hit+64 -> window assert must FAIL rc1.
Scratch tmp/phase-displaylane7/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, re, shutil, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane7"
IMG = ROOT / "out/Mu-hakios-fd17.img"
DEC = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DEC_SHA = "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31"
PCDXE_PE_SHA = "88ac42a3ad2da4d85bb1631317ad9a08155a4ff0aa122c45eba29e436c002878"
HII_PE_SHA = "ebb8cce3bfff0b8e63085e74ba3c0d8586c11753c8219606c92b5ab4b95058f4"
MDE_GUID_STR = "A1AFF049-FDEB-442A-B320-13AB4CB72BBC"
MDE_HEX = "49f0afa1ebfd2a44b32013ab4cb72bbc"
TOKEN_H = 0x40000009  # 1073741833
TOKEN_V = 0x4000000A  # 1073741834
VERDICT = "DISPLAYLANE7-NO-TOKEN-OR-DATUM-IN-128B-WINDOWS"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

# Expected first-16 u32 LE words after GUID start (offset:hex from w[0]).
PCDXE_WORDS = [0xA1AFF049, 0x442AFDEB, 0xAB1320B3, 0xBC2BB74C, 0x3C7D193C,
               0x4C14682C, 0x2D558FA6, 0x7E434FEA, 0x81D1675C, 0x48DF86F6,
               0x6E9A95BD, 0xC325094F, 0x5B1B31A1, 0x11D29562, 0xA0003F8E,
               0x3B7269C9]
HII_WORDS = [0xA1AFF049, 0x442AFDEB, 0xAB1320B3, 0xBC2BB74C, 0x82DDD68B,
             0x41879163, 0xA820279B, 0x1DA760FD, 0x330D4706, 0x4E4FF2A0,
             0x6FB669A3, 0x8543D5A8, 0x09576E91, 0x11D26D3F, 0xA000398E,
             0x3B7269C9]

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
def win_hits(pe, hit, half, value):
    lo = hit - half
    hits = [lo + x for x in find_all(pe[lo:hit + half], struct.pack("<I", value))]
    return hits, [x for x in hits if x % 4 == 0]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        for p in (IMG, DEC):
            ck(p.exists(), f"exists {p}")
        if fails: raise SystemExit(2)
        # ---- DEC token numbers + surrounding lines ----
        print("-- DEC surrounding lines (centre+-3) --")
        for centre in (261, 1986, 1991):
            for n in range(centre - 3, centre + 4):
                print(f"{DEC}:{n}: {line(DEC, n).strip()}")
        ck(DEC.stat().st_size == 156367 and sha(DEC.read_bytes()) == DEC_SHA, "DEC size/sha 156367 e9ec98a7")
        ck(line(DEC, 259).strip() == "## MdeModule package token space guid" and line(DEC, 260).strip() == "# Include/Guid/MdeModulePkgTokenSpace.h", "DEC:259-260 token-space header verbatim")
        ck(line(DEC, 261).strip() == "gEfiMdeModulePkgTokenSpaceGuid       = { 0xA1AFF049, 0xFDEB, 0x442a, { 0xB3, 0x20, 0x13, 0xAB, 0x4C, 0xB7, 0x2B, 0xBC }}", "DEC:261 token-space GUID line verbatim")
        ck(line(DEC, 263).strip() == "## Hob guid for Pcd DataBase" and line(DEC, 264).strip() == "#  Include/Guid/PcdDataBaseHobGuid.h" and line(DEC, 258).strip() == "" and line(DEC, 262).strip() == "", "DEC:258/262 blank + 263-264 Hob header verbatim")
        ck(line(DEC, 1983).strip() == "## This PCD defines the video horizontal resolution." and line(DEC, 1984).strip() == "#  If this PCD is set to 0 then video resolution would be at highest resolution." and line(DEC, 1985).strip() == "# @Prompt Video horizontal resolution.", "DEC:1983-1985 H comment verbatim")
        ck(line(DEC, 1986).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009", "DEC:1986 H verbatim name|800|UINT32|0x40000009")
        ck(line(DEC, 1988).strip() == "## This PCD defines the video vertical resolution." and line(DEC, 1989).strip() == "#  If this PCD is set to 0 then video resolution would be at highest resolution." and line(DEC, 1990).strip() == "# @Prompt Video vertical resolution.", "DEC:1988-1990 V comment verbatim")
        ck(line(DEC, 1991).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a", "DEC:1991 V verbatim name|600|UINT32|0x4000000a")
        for ln, name, default, tok in [(1986, "PcdVideoHorizontalResolution", "800", TOKEN_H),
                                       (1991, "PcdVideoVerticalResolution", "600", TOKEN_V)]:
            parts = line(DEC, ln).strip().split("|")
            ck(len(parts) == 4 and parts[0] == f"gEfiMdeModulePkgTokenSpaceGuid.{name}" and parts[1] == default and parts[2] == "UINT32" and int(parts[3], 16) == tok,
               f"DEC:{ln} split name|default|type|token -> {parts} token={tok} ({hex(tok)})")
        print(f"TOKEN-NUMBERS H=PcdVideoHorizontalResolution token={TOKEN_H} ({hex(TOKEN_H)}) V=PcdVideoVerticalResolution token={TOKEN_V} ({hex(TOKEN_V)}) syntax=name|default|type|0xtoken")
        mde = guid_from_nums_text(line(DEC, 261))
        ck(str(mde).upper() == MDE_GUID_STR and mde.bytes_le.hex() == MDE_HEX, f"Mde GUID {MDE_GUID_STR} bytes_le {MDE_HEX}")
        # ---- FD17 extraction ----
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        by = {r["name"]: r for r in rows}
        pes = {}
        for nm, guid, ffs, pe_len, pe_sha, pe_hits, raw_hits in [
            ("PcdDxe", "80CF7257-87AB-47F9-A3FE-D50B76D89541", 91426, 91136, PCDXE_PE_SHA, [37776], [196, 38048]),
            ("HiiDatabase", "348C4D62-BFBD-4882-9ECE-C80BB1C4783B", 178256, 178176, HII_PE_SHA, [123976], [124028])]:
            r = by[nm]; pe, _ = pe_of(r); pes[nm] = pe
            ck(r["guid"] == guid and r["type"] == 0x07 and r["size"] == ffs and len(pe) == pe_len and sha(pe) == pe_sha,
               f"{nm} guid/type/FFS/pe_len/pe_sha MATCH len={len(pe)} sha={sha(pe)}")
            ck(find_all(pe, mde.bytes_le) == pe_hits, f"{nm} PE GUID offsets={find_all(pe, mde.bytes_le)} count={len(find_all(pe, mde.bytes_le))}")
            ck(find_all(r["raw"], mde.bytes_le) == raw_hits, f"{nm} FFS-raw GUID offsets={find_all(r['raw'], mde.bytes_le)} count={len(find_all(r['raw'], mde.bytes_le))}")
            print(f"GUID-COUNT {nm} PE count={len(find_all(pe, mde.bytes_le))} offsets={find_all(pe, mde.bytes_le)} raw count={len(find_all(r['raw'], mde.bytes_le))} offsets={find_all(r['raw'], mde.bytes_le)}")
        # ---- first-16-words tables + +-128 windows (method in docstring) ----
        print("method: words = u32 LE unpack '<I' at hit+4*k k=0..15; window search = byte-exact pack('<I',v) in PE[hit-half:hit+half], aligned subset offset%4==0")
        values = [("tokenH", TOKEN_H), ("tokenV", TOKEN_V), ("datum4096", 4096), ("datum1080", 1080), ("datum800", 800), ("datum600", 600)]
        for nm, hit, exp_words in [("PcdDxe", 37776, PCDXE_WORDS), ("HiiDatabase", 123976, HII_WORDS)]:
            pe = pes[nm]
            words = [struct.unpack_from("<I", pe, hit + 4 * k)[0] for k in range(16)]
            for k, w in enumerate(words):
                print(f"{nm} word[{k}] PE{hit + 4 * k}:{hex(w)}={w}")
            ck(words == exp_words, f"{nm} first16 words exact {[hex(x) for x in words]}")
            for label, v in values:
                hits, aligned = win_hits(pe, hit, 128, v)
                print(f"{nm} +-128 PE[{hit - 128}:{hit + 128}] {label}={v} ({hex(v)}) byte_hits={hits} aligned_hits={aligned}")
                ck(hits == [], f"{nm} +-128 {label} x0 byte_hits={hits}")
        # ---- extended +-512 PcdDxe only, {4096,1080} ----
        pe = pes["PcdDxe"]; hit = 37776
        for label, v, exp_byte, exp_aligned in [("datum4096", 4096, [37297, 37440], [37440]), ("datum1080", 1080, [], [])]:
            hits, aligned = win_hits(pe, hit, 512, v)
            print(f"PcdDxe +-512 PE[{hit - 512}:{hit + 512}] {label}={v} ({hex(v)}) byte_hits={hits} aligned_hits={aligned} rel={[x - hit for x in hits]}")
            ck(hits == exp_byte and aligned == exp_aligned, f"PcdDxe +-512 {label} byte={hits} aligned={aligned} expect byte={exp_byte} aligned={exp_aligned}")
        # ---- seed ----
        if args.seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            seeded = bytearray(pes["PcdDxe"]); seeded[hit + 64:hit + 68] = struct.pack("<I", TOKEN_H)
            sp = SCRATCH / "seed-pcddxe-pe.bin"; sp.write_bytes(bytes(seeded))
            shits, saligned = win_hits(sp.read_bytes(), hit, 128, TOKEN_H)
            print(f"SEED injected tokenH {hex(TOKEN_H)} at PcdDxe PE copy offset {hit + 64} in {sp}; +-128 hits={shits} aligned={saligned}")
            ck(shits == [], "seeded PcdDxe PE copy +-128 tokenH x0 (must FAIL)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} TOKENS H={TOKEN_H} V={TOKEN_V} MDE={MDE_HEX} PCDXE_PE_HIT=37776 HII_PE_HIT=123976")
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
