#!/usr/bin/env python3
"""DISPLAYLANE8 harness (stdlib only, read-only, nice -n 10, <=90s).

Whole-PE search for PCD token numbers + datum values in
PcdDxe / HiiDatabase / GraphicsConsoleDxe (FD17 inner modules).
Parser reuse basis (quoted): embedded/fv_start/walk/inner_of/pe_of
verbatim-pattern from scripts/test-displaylane7.py:64-103 (itself based on
scripts/test-displaylane6.py:58-97, itself based on
scripts/test-fd2bin1.py:81-131: Android boot header v1 kernel@gzip2048,
BootShim 464B + FD, LZMA FORMAT_ALONE FV_IMAGE 9E21FD93-... decompress,
FFS walk base 8, UI name from section 0x15, PE32 section 0x10).
Token search: byte-exact LE u32 patterns pack('<I',0x40000009)=09000040 /
pack('<I',0x4000000a)=0a000040 over whole PE; aligned subcount offset%4==0;
quoted offsets capped at first 20 per pattern, total always stated.
Datum search: u32-aligned only, 4-byte stride from PE start (offset 0):
range(0, len(pe)-3, 4), so last offset <= len(pe)-4 and every window is a
full 4 bytes inside the PE (boundary). Counts coincidence-prone: stated
as counts/offsets only, no datum claim.
Paired-proximity: datum4096 aligned hits within +-16B of any token hit.
GUID-to-token geometry: nearest token-pattern hit (H or V) to GUID hit.
--seed injects tokenH u32 into scratch GraphicsConsoleDxe PE copy at
aligned offset 4096 -> whole-PE tokenH assert must FAIL rc1.
Scratch tmp/phase-displaylane8/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, shutil, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane8"
IMG = ROOT / "out/Mu-hakios-fd17.img"
DEC = Path("/home/signalss/a71/uefi/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec")

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
DEC_SHA = "e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31"
PCDXE_PE_SHA = "88ac42a3ad2da4d85bb1631317ad9a08155a4ff0aa122c45eba29e436c002878"
HII_PE_SHA = "ebb8cce3bfff0b8e63085e74ba3c0d8586c11753c8219606c92b5ab4b95058f4"
GC_PE_SHA = "7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335"
MDE_GUID_STR = "A1AFF049-FDEB-442A-B320-13AB4CB72BBC"
MDE_HEX = "49f0afa1ebfd2a44b32013ab4cb72bbc"
TOKEN_H = 0x40000009  # 1073741833, DEC default 800
TOKEN_V = 0x4000000A  # 1073741834, DEC default 600
VERDICT = "DISPLAYLANE8-NO-TOKEN-WHOLEPE-DATUM4096-ALIGNED15-EACH-NOPAIR"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

# name, module GUID, FFS size, PE size, PE sha, MDE GUID PE offsets, datum4096 aligned offsets
MODULES = [
    ("PcdDxe", "80CF7257-87AB-47F9-A3FE-D50B76D89541", 91426, 91136, PCDXE_PE_SHA, [37776],
     [176, 33840, 34200, 34416, 35712, 36144, 36216, 36288, 36360, 36432, 36504, 36936, 37008, 37080, 37440]),
    ("HiiDatabase", "348C4D62-BFBD-4882-9ECE-C80BB1C4783B", 178256, 178176, HII_PE_SHA, [123976],
     [176, 119904, 120264, 120480, 121776, 122208, 122280, 122352, 122424, 122496, 122568, 123000, 123072, 123144, 123504]),
    ("GraphicsConsoleDxe", "CCCB0C28-4B24-11D5-9A5A-0090273FC14D", 88134, 88064, GC_PE_SHA, [],
     [176, 30944, 31304, 31520, 32816, 33248, 33320, 33392, 33464, 33536, 33608, 34040, 34112, 34184, 34544]),
]
DATUMS = [4096, 1080, 800, 600]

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
def aligned_hits(pe, value):
    # 4-byte stride from PE start (0); stop len(pe)-3 -> last offset <= len(pe)-4, full u32 inside PE.
    return [o for o in range(0, len(pe) - 3, 4) if struct.unpack_from("<I", pe, o)[0] == value]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        for p in (IMG, DEC):
            ck(p.exists(), f"exists {p}")
        if fails: raise SystemExit(2)
        # ---- DEC token grounding (verbatim lines from DISPLAYLANE7) ----
        print(f"{DEC}:1986: {line(DEC, 1986).strip()}")
        print(f"{DEC}:1991: {line(DEC, 1991).strip()}")
        ck(DEC.stat().st_size == 156367 and sha(DEC.read_bytes()) == DEC_SHA, "DEC size/sha 156367 e9ec98a7")
        ck(line(DEC, 1986).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|800|UINT32|0x40000009", "DEC:1986 H token 0x40000009 default 800 verbatim")
        ck(line(DEC, 1991).strip() == "gEfiMdeModulePkgTokenSpaceGuid.PcdVideoVerticalResolution|600|UINT32|0x4000000a", "DEC:1991 V token 0x4000000a default 600 verbatim")
        mde = uuid.UUID(MDE_GUID_STR)
        ck(mde.bytes_le.hex() == MDE_HEX, f"Mde GUID {MDE_GUID_STR} bytes_le {MDE_HEX}")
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
        pes, token_hits_all = {}, {}
        for nm, guid, ffs, pe_len, pe_sha, guid_offs, d4096_offs in MODULES:
            r = by[nm]; pe, _ = pe_of(r); pes[nm] = pe
            match = (r["guid"] == guid and r["type"] == 0x07 and r["size"] == ffs
                     and len(pe) == pe_len and sha(pe) == pe_sha)
            print(f"PE-EXTRACT {nm} guid={r['guid']} type={hex(r['type'])} FFS={r['size']} PElen={len(pe)} PEsha={sha(pe)} MATCH={match}")
            ck(match, f"{nm} guid/type/FFS/pe_len/pe_sha MATCH len={len(pe)} sha={sha(pe)}")
            ghits = find_all(pe, mde.bytes_le)
            ck(ghits == guid_offs, f"{nm} MDE GUID PE offsets={ghits} expect={guid_offs}")
            # ---- task 2: whole-PE token search ----
            alltok = []
            for tname, tv in [("tokenH", TOKEN_H), ("tokenV", TOKEN_V)]:
                pat = struct.pack("<I", tv)
                hits = find_all(pe, pat); al = [x for x in hits if x % 4 == 0]
                alltok += hits
                print(f"TOKEN-HIT {nm} {tname}={hex(tv)} pattern={pat.hex()} total={len(hits)} aligned_total={len(al)} offsets_first20={hits[:20]} aligned_first20={al[:20]}")
                ck(hits == [] and al == [], f"{nm} whole-PE {tname} total={len(hits)} aligned={len(al)} x0 (GraphicsConsoleDxe negative-expectation: actuals reported)")
            token_hits_all[nm] = sorted(alltok)
            # ---- task 3: whole-PE datum search, u32-aligned only ----
            print(f"method datum: aligned stride range(0,len(pe)-3,4) from PE start 0, boundary last offset<=len(pe)-4 full u32 inside PE; counts coincidence-prone, no datum claim")
            dtable = {}
            for dv in DATUMS:
                ah = aligned_hits(pe, dv); dtable[dv] = ah
                exp = d4096_offs if dv == 4096 else []
                print(f"DATUM-ALIGNED {nm} value={dv} ({hex(dv)}) total={len(ah)} offsets_first20={ah[:20]}")
                ck(ah == exp, f"{nm} datum-aligned {dv} total={len(ah)} offsets={ah} expect={exp}")
            print(f"DATUM-TABLE {nm} 4096={len(dtable[4096])} 1080={len(dtable[1080])} 800={len(dtable[800])} 600={len(dtable[600])}")
            # ---- task 3 paired-proximity: 4096 aligned within +-16B of any token hit ----
            pairs = [{"token": t, "datum4096": d, "delta": d - t}
                     for d in dtable[4096] for t in token_hits_all[nm] if abs(d - t) <= 16]
            print(f"PAIR-PROXIMITY {nm} datum4096-aligned vs token(H+V) within +-16B total={len(pairs)} pairs={pairs}")
            ck(pairs == [], f"{nm} paired-proximity 4096/token +-16B x0 pairs={pairs}")
            # ---- task 4: GUID-to-token geometry ----
            for g in ghits:
                if token_hits_all[nm]:
                    near = min(token_hits_all[nm], key=lambda t: abs(t - g))
                    print(f"GUID-TOKEN-GEOMETRY {nm} guid@{g} nearest_token@{near} distance={abs(near - g)} signed={near - g}")
                    ck(False, f"{nm} guid@{g} nearest token exists (unexpected)")
                else:
                    print(f"GUID-TOKEN-GEOMETRY {nm} guid@{g} nearest_token=NONE distance=None (no token-pattern hit in PE, total=0)")
                    ck(token_hits_all[nm] == [], f"{nm} guid@{g} no token hit -> no nearest token, distance None")
            if not ghits:
                print(f"GUID-TOKEN-GEOMETRY {nm} guid=NONE x0 token_total={len(token_hits_all[nm])} nearest_token=NONE distance=None")
        # ---- seed ----
        if args.seed:
            SCRATCH.mkdir(parents=True, exist_ok=True)
            seeded = bytearray(pes["GraphicsConsoleDxe"]); seeded[4096:4100] = struct.pack("<I", TOKEN_H)
            sp = SCRATCH / "seed-gc-pe.bin"; sp.write_bytes(bytes(seeded))
            shits = find_all(sp.read_bytes(), struct.pack("<I", TOKEN_H))
            print(f"SEED injected tokenH {hex(TOKEN_H)} pattern={struct.pack('<I', TOKEN_H).hex()} at GraphicsConsoleDxe PE copy offset 4096 in {sp}; whole-PE tokenH hits={shits} total={len(shits)}")
            ck(shits == find_all(pes["GraphicsConsoleDxe"], struct.pack("<I", TOKEN_H)), "seeded GC PE copy tokenH unchanged (must FAIL)")
            ck(sha(IMG.read_bytes()) == IMG_SHA, "production FD17 img untouched by seed")
        print(f"VERDICT={VERDICT}")
        print(f"IMG_SHA={IMG_SHA} PCDXE_PE={PCDXE_PE_SHA} HII_PE={HII_PE_SHA} GC_PE={GC_PE_SHA} TOKENS H={TOKEN_H} V={TOKEN_V}")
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
