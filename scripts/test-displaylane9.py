#!/usr/bin/env python3
"""DISPLAYLANE9 harness (stdlib only, read-only, nice -n 10, <=90s).

Whole-FD17-image PCD-token census + PcdDxe 4096-aligned neighbourhoods.
Parser reuse basis (quoted): embedded/fv_start/walk/inner_of/pe_of/
aligned_hits/find_all verbatim-pattern from scripts/test-displaylane8.py:65-114
(itself based on scripts/test-displaylane7.py:64-103, itself based on
scripts/test-displaylane6.py:58-97, itself based on scripts/test-fd2bin1.py:81-131:
Android boot header v1 kernel@gzip2048, BootShim 464B + FD, LZMA FORMAT_ALONE
FV_IMAGE 9E21FD93-... decompress, FFS walk base 8, UI name section 0x15,
PE32 section 0x10).
Task1 raw census: byte patterns pack('<I',0x40000009)=09000040 /
pack('<I',0x4000000a)=0a000040 over entire FD17 img file; first 10 offsets
quoted. Coincidence baseline arithmetic only: expected windows (N-3)/2^32
per 4-byte pattern, NO significance claim. Attribution: img regions
[0,2048) RAW-boot-header, [2048,2048+ks) RAW-gzip-compressed-kernel
(ks=u32@img8; raw offset not mappable to inner module), [2048+ks,N)
RAW-post-gzip-trailer; plus decompressed plain/FD/inner censuses and, for
any inner hit, offset->module via walk() row intervals (name) or
FV-header/FV-gap outside rows.
Task2 string census: GUID A1AFF049-FDEB-442A-B320-13AB4CB72BBC upper/lower
ASCII + UTF16LE in GraphicsConsoleDxe PE and PcdDxe PE; binary LE GUID as
control (PcdDxe x1 known from lane8).
Task3 neighbourhoods: PcdDxe aligned-4096 offsets re-derived (stride4 from
PE start, range(0,len(pe)-3,4)); u32 words +-8 around centre = 17 words
[o-32,o+36); u16 scan every 2-byte step in 68-byte window bytes
(range(0,len(window)-1,2)) for 1080(3804)/800(2003)/600(5802) LE.
Task4 overlap: 4096 offset sets across PcdDxe/HiiDatabase/GraphicsConsoleDxe.
--seed injects tokenH u32 into scratch GraphicsConsoleDxe PE copy at
aligned offset 4096 -> whole-PE tokenH assert must FAIL rc1.
Scratch tmp/phase-displaylane9/ self-cleaned + verified absent every run.
"""
import argparse, hashlib, lzma, shutil, struct, sys, uuid, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRATCH = ROOT / "tmp/phase-displaylane9"
IMG = ROOT / "out/Mu-hakios-fd17.img"

IMG_SHA = "f155fde385ac2758ebed2dca18b40861b4107ceaea8d4bc61ff12a4378892d56"
FD_SHA = "1521ec9d51ec47df04c37faa09582e7478dbd7f1dd2d5f07ce5b8699a040775c"
INNER_SHA = "060d51b06c20b12bed205ba3976d169ab075401fdbfc6031da4d8016b21bcfbc"
PCDXE_PE_SHA = "88ac42a3ad2da4d85bb1631317ad9a08155a4ff0aa122c45eba29e436c002878"
HII_PE_SHA = "ebb8cce3bfff0b8e63085e74ba3c0d8586c11753c8219606c92b5ab4b95058f4"
GC_PE_SHA = "7c050fe967e91ec8942804ae5cab74c8f391e0705101a3e4e9c80b98d013b335"
GUID_STR = "A1AFF049-FDEB-442A-B320-13AB4CB72BBC"
TOKEN_H, TOKEN_V = 0x40000009, 0x4000000A
RAW_EXPECT = {"tokenH": [1439013], "tokenV": [1438733]}
VERDICT = "DISPLAYLANE9-RAW-TOKEN1-EACH-GZIP-REGION-STRINGX0-PCDXE4096-U16X0-OVERLAP176"
FV_GUID = uuid.UUID("9E21FD93-9C72-4C15-8C4B-E77F1DB2D792")
fails = []

# name, module GUID, FFS size, PE size, PE sha, binary-GUID offsets, aligned-4096 offsets (lane8)
MODULES = [
    ("PcdDxe", "80CF7257-87AB-47F9-A3FE-D50B76D89541", 91426, 91136, PCDXE_PE_SHA, [37776],
     [176, 33840, 34200, 34416, 35712, 36144, 36216, 36288, 36360, 36432, 36504, 36936, 37008, 37080, 37440]),
    ("HiiDatabase", "348C4D62-BFBD-4882-9ECE-C80BB1C4783B", 178256, 178176, HII_PE_SHA, [123976],
     [176, 119904, 120264, 120480, 121776, 122208, 122280, 122352, 122424, 122496, 122568, 123000, 123072, 123144, 123504]),
    ("GraphicsConsoleDxe", "CCCB0C28-4B24-11D5-9A5A-0090273FC14D", 88134, 88064, GC_PE_SHA, [],
     [176, 30944, 31304, 31520, 32816, 33248, 33320, 33392, 33464, 33536, 33608, 34040, 34112, 34184, 34544]),
]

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
def aligned_hits(pe, value):
    # 4-byte stride from PE start (0); stop len(pe)-3 -> last offset <= len(pe)-4, full u32 inside PE.
    return [o for o in range(0, len(pe) - 3, 4) if struct.unpack_from("<I", pe, o)[0] == value]

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--seed", action="store_true"); args = ap.parse_args()
    try:
        ck(IMG.exists(), f"exists {IMG}")
        if fails: raise SystemExit(2)
        img = IMG.read_bytes()
        ck(len(img) == 1564672 and sha(img) == IMG_SHA, f"FD17 img MATCH size=1564672 sha={sha(img)}")
        ks = struct.unpack_from("<I", img, 8)[0]
        print(f"img-regions bytes: header=[0,2048) gzip-kernel=[2048,{2048 + ks}) ks={ks} post-gzip=[{2048 + ks},{len(img)}) trailer_len={len(img) - 2048 - ks}")
        def img_class(o):
            if o < 2048: return "RAW-boot-header-pre-gzip(not-inner-module)"
            if o < 2048 + ks: return "RAW-gzip-compressed-kernel(not-mappable-to-inner-module-by-raw-offset)"
            return "RAW-post-gzip-trailer(not-inner-module)"
        # ---- task 1: raw whole-image census ----
        for tname, tv in [("tokenH", TOKEN_H), ("tokenV", TOKEN_V)]:
            pat = struct.pack("<I", tv)
            hits = find_all(img, pat)
            print(f"RAW-CENSUS {tname}={hex(tv)} pattern={pat.hex()} total={len(hits)} first10={hits[:10]}")
            for o in hits[:10]:
                print(f"RAW-ATTRIBUTION {tname} img_offset={o} class={img_class(o)}")
            ck(hits == RAW_EXPECT[tname], f"raw whole-img {tname} total={len(hits)} offsets={hits} expect={RAW_EXPECT[tname]}")
        wins = len(img) - 3
        print(f"COINCIDENCE-BASELINE windows={wins} (N-3) expected-per-4byte-pattern={wins}/4294967296={wins / 2**32:.6g} expected-2patterns={2 * wins / 2**32:.6g} arithmetic-only-NO-significance-claim")
        # ---- FD17 extraction (lane8 parser basis) ----
        plain, fd, dec = embedded(img)
        ck(len(fd) == 3145728 and sha(fd) == FD_SHA and dec.eof, f"FD sha={sha(fd)} size=3145728 gzipEOF={dec.eof} plain_size={len(plain)}")
        inn = inner_of(fd)
        ck(len(inn) == 9232392 and sha(inn) == INNER_SHA, f"inner FV sha={sha(inn)} size=9232392")
        rows = walk(inn, 8)
        ck(len(rows) == 97, f"inner FFS count={len(rows)} (expect 97)")
        fvlen, fv_body_start = fv_start(inn, 8)
        def inner_class(o):
            for r in rows:
                if r["off"] <= o < r["off"] + r["size"]:
                    return f"module={r['name'] or r['guid']} FFS@[inner {r['off']},{r['off'] + r['size']}) module_offset={o - r['off']}"
            if o < fv_body_start: return "FV-header-gap(not-module)"
            return "FV-gap/trailer-outside-FFS-rows(not-module)"
        for label, blob in [("plain", plain), ("fd", fd), ("inner", inn)]:
            for tname, tv in [("tokenH", TOKEN_H), ("tokenV", TOKEN_V)]:
                hits = find_all(blob, struct.pack("<I", tv))
                print(f"DECOMP-CENSUS {label} {tname} total={len(hits)} first10={hits[:10]}" +
                      ("" if label != "inner" else " attribution=" + str([inner_class(o) for o in hits[:10]])))
                ck(hits == [], f"decompressed {label} {tname} total={len(hits)} x0 expect=[]")
        # ---- per-module PE extract + task2 string census + task3/4 datum tables ----
        by = {r["name"]: r for r in rows}
        pes, d4096 = {}, {}
        for nm, guid, ffs, pe_len, pe_sha, guid_offs, exp4096 in MODULES:
            r = by[nm]; pe, _ = pe_of(r); pes[nm] = pe
            match = (r["guid"] == guid and r["type"] == 0x07 and r["size"] == ffs
                     and len(pe) == pe_len and sha(pe) == pe_sha)
            print(f"PE-EXTRACT {nm} guid={r['guid']} type={hex(r['type'])} FFS={r['size']} PElen={len(pe)} PEsha={sha(pe)} MATCH={match}")
            ck(match, f"{nm} guid/type/FFS/pe_len/pe_sha MATCH len={len(pe)} sha={sha(pe)}")
            ghits = find_all(pe, uuid.UUID(GUID_STR).bytes_le)
            ck(ghits == guid_offs, f"{nm} binary-LE-GUID control offsets={ghits} expect={guid_offs}")
            d4096[nm] = aligned_hits(pe, 4096)
            print(f"DATUM4096-ALIGNED {nm} total={len(d4096[nm])} offsets={d4096[nm]}")
            ck(d4096[nm] == exp4096, f"{nm} aligned-4096 total={len(d4096[nm])} offsets={d4096[nm]} expect={exp4096}")
        forms = [("upper_ascii", GUID_STR.encode()), ("lower_ascii", GUID_STR.lower().encode()),
                 ("upper_utf16le", GUID_STR.encode("utf-16-le")), ("lower_utf16le", GUID_STR.lower().encode("utf-16-le"))]
        for nm in ("GraphicsConsoleDxe", "PcdDxe"):
            for fname, pat in forms:
                hits = find_all(pes[nm], pat)
                print(f"STRING-CENSUS {nm} form={fname} len={len(pat)} pattern_head={pat[:16].hex()} total={len(hits)} offsets_first10={hits[:10]}")
                ck(hits == [], f"{nm} GUID-string {fname} total={len(hits)} x0 expect=[]")
            ctl = find_all(pes[nm], uuid.UUID(GUID_STR).bytes_le)
            print(f"STRING-CENSUS {nm} form=binary_le_control total={len(ctl)} offsets={ctl}")
        # ---- task 3: PcdDxe neighbourhoods ----
        pe = pes["PcdDxe"]; offs = d4096["PcdDxe"]
        print(f"NEIGHBOURHOOD-METHOD PcdDxe centres={offs} words=17 per centre offsets=[centre-32+4k k=0..16] window-bytes=[centre-32,centre+36) len=68 centre_index=8")
        centres_ok = True
        u16_tot = {1080: [], 800: [], 600: []}  # abs PE offsets across all windows
        for o in offs:
            words = [struct.unpack_from("<I", pe, o - 32 + 4 * k)[0] for k in range(17)]
            centres_ok &= (words[8] == 4096 and 0 <= o - 32 and o + 36 <= len(pe))
            print(f"NEIGHBOURHOOD PcdDxe centre={o} words17={[hex(w) for w in words]}")
            window = pe[o - 32:o + 36]
            per = {}
            for val in (1080, 800, 600):
                pos = [i for i in range(0, len(window) - 1, 2) if struct.unpack_from("<H", window, i)[0] == val]
                per[val] = pos; u16_tot[val] += [o - 32 + p for p in pos]
            print(f"U16-SCAN PcdDxe centre={o} window=[{o - 32},{o + 36}) step2 1080(3804)={per[1080]} 800(2003)={per[800]} 600(5802)={per[600]} (window-relative positions)")
        ck(centres_ok, "PcdDxe neighbourhoods all 15 in-PE, centre word (index8) ==4096 (0x1000)")
        for val, hx in [(1080, "3804"), (800, "2003"), (600, "5802")]:
            print(f"U16-TOTAL PcdDxe value={val} LEhex={hx} across15windows step2 total={len(u16_tot[val])} abs_PE_offsets={u16_tot[val]}")
            ck(u16_tot[val] == [], f"PcdDxe u16 {val} in 4096-windows step2 total={len(u16_tot[val])} x0 expect=[]")
        gaps = [b - a for a, b in zip(offs, offs[1:])]
        print(f"CLUSTER PcdDxe offsets_sorted={offs} gaps_in_order={gaps} min_gap={min(gaps)} max_gap={max(gaps)} tail_excl_first(33840..37440,n=14) gaps={gaps[1:]} min={min(gaps[1:])} max={max(gaps[1:])} tail_span={offs[-1] - offs[1]} first_gap={gaps[0]} (176 isolated by 33664; remaining 14 within 3600B span, gaps 72..1296 - arithmetic quoted)")
        ck(gaps == [33664, 360, 216, 1296, 432, 72, 72, 72, 72, 72, 432, 72, 72, 360], f"PcdDxe 4096 gaps={gaps} min={min(gaps)} max={max(gaps)} expect-lane8-pattern")
        # ---- task 4: cross-PE overlap ----
        sets = {nm: set(d4096[nm]) for nm in pes}
        common = sorted(set.intersection(*sets.values()))
        pairs = {(a, b): sorted(sets[a] & sets[b]) for i, a in enumerate(pes) for b in list(pes)[i + 1:]}
        gap_seqs = {nm: [b - a for a, b in zip(d4096[nm], d4096[nm][1:])] for nm in pes}
        tail_same = len({tuple(g[1:]) for g in gap_seqs.values()}) == 1
        print(f"OVERLAP common_all3={common} count={len(common)} pairwise={pairs}")
        print(f"OVERLAP-STRUCTURAL first_gaps={ {nm: gap_seqs[nm][0] for nm in pes} } tail_gap_sequences={ {nm: gap_seqs[nm][1:] for nm in pes} } tail_identical_across3={tail_same}")
        ck(common == [176], f"cross-PE common 4096 offsets={common} count={len(common)} expect=[176] count=1")
        ck(all(v == [176] for v in pairs.values()), f"cross-PE pairwise 4096 overlaps={pairs} expect each [176]")
        ck(tail_same and gap_seqs["PcdDxe"][1:] == [360, 216, 1296, 432, 72, 72, 72, 72, 72, 432, 72, 72, 360],
           "cross-PE tail gap sequences identical (structural-constant baseline) expect [360,216,1296,432,72,72,72,72,72,432,72,72,360]")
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
